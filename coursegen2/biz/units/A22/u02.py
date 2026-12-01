# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=2,
level='A2.2',
allow=['title', 'titles', 'abbreviation', 'abbreviations', 'bare', 'blur'],
title='Jobs, Teams and What We Call Them',
strap='CEFR A2.2  ·  Grammar: is a …, is called …, and the '
      'plurals  ·  The people of the floor, named by job, by '
      'team and by the letters on the door',
threads={'domain': ['the job title', 'the team', 'the '
                    'colleague'],
         'function': ['naming a job', 'placing a person in a '
                      'team', 'asking what the letters stand '
                      'for']},
can_do=['say what somebody is: she is a buyer; he is the '
        'office manager',
        'say what a thing or team is called, and what its '
        'short name stands for',
        'use the plurals that work does not forgive: person '
        'and people, one of us, all of them',
        'introduce a colleague by name, title and team',
        'ask what a job title actually means, kindly'],
recycles='the floor from Unit 1. The rooms are drawn; this '
         'unit fills them with people and names.',
prepares='Unit 3, where these names head the emails, and Unit '
         '4, where the calendar fills with their meetings.',

warm=['Think of a job title you have heard but never '
      'understood. What did the words say, and what did they '
      'hide?',
      'In some companies everyone uses first names; in '
      'others, family names and titles. What does each way '
      'say about the place?',
      'Offices love short names — letters for teams, '
      'nicknames for rooms. What do short names make faster, '
      'and what do they make harder?'],
warm_fig=F.mini_table('ONE PERSON, FOUR NAMES',
    ['Name', 'When it is used'],
    [['Priya', 'across the desk, between colleagues'],
     ['Priya Nair', 'on the email and the badge'],
     ['the new buyer', 'the job title — what she does'],
     ['purchasing', 'the team — where she belongs'],
     ['“ask P.N. in PUR”', 'the short forms — fast, and '
      'closed to newcomers']],
    highlight=[2]),
warm_fig_cap='One person, four working names. The job title is '
             'the one that explains her.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE PEOPLE',
    [('the job title', 'badge'), ('the team', 'person'),
     ('the manager', 'person'), ('the colleague', 'person'),
     ('to introduce', 'speech')], cols=5,
    note='Five words. By the end of this unit you will '
         'introduce anybody on the floor with them.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of one person’s four names: first name, '
             'full name, job title, team, and the short forms.',

preview_intro='Everything in this unit uses these eight terms '
              'and these ten sentences. Read this page first. '
              'Say each term out loud. Then come back to this '
              'page whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 2',
set_fig_cap='The eight terms you will be able to use by the '
            'end of this unit.',
set=[
 dict(term='the job title', pos='noun', thread='domain',
      definition='the name of what a person does: buyer, '
                 'driver, office manager',
      example='Her job title is buyer; her job is '
              'everything.',
      collocation='a job title  ·  what is your title?', recycle=[3, 9]),
 dict(term='the team', pos='noun', thread='domain',
      definition='the group of people who share one kind of '
                 'work',
      example='The sales team sits by the windows.',
      collocation='the sales team  ·  join the team', recycle=[4, 10]),
 dict(term='the manager', pos='noun', thread='domain',
      definition='the person who leads a team and answers '
                 'for it',
      example='Ingrid is the office manager — the calendar '
              'is hers.',
      collocation='the office manager  ·  my manager', recycle=[4, 7]),
 dict(term='the colleague', pos='noun', thread='domain',
      definition='a person you work with',
      example='Carlos is a colleague from the warehouse.',
      collocation='a colleague of mine  ·  colleagues from '
                  'sales', recycle=[3, 8]),
 dict(term='to be called', pos='verb', thread='function',
      definition='to have a name — said of people, teams and '
                 'things',
      example='The small room is called the fish tank.',
      collocation='is called  ·  what is it called?', recycle=[3, 9]),
 dict(term='to belong to', pos='verb', thread='function',
      definition='to be part of a team or group',
      example='The two drivers belong to dispatch.',
      collocation='belong to a team  ·  it belongs to '
                  'accounts', recycle=[4, 9]),
 dict(term='to introduce', pos='verb', thread='function',
      definition='to tell people who somebody is',
      example='Let me introduce Priya, our new buyer.',
      collocation='introduce a colleague  ·  may I '
                  'introduce …', recycle=[4, 8]),
 dict(term='to stand for', pos='verb', thread='function',
      definition='to be the long meaning of short letters',
      example='HR stands for human resources — the people '
              'team.',
      collocation='what does it stand for?  ·  the letters '
                  'stand for', recycle=[3, 9]),
],
set_note='Eight terms. Say each one out loud twice before you '
         'go on.',
receptive=[
 dict(term='the buyer', definition='the person who buys for '
      'the company',
      example='The buyer talks to the suppliers all day.'),
 dict(term='the accountant', definition='the person who keeps '
      'the numbers',
      example='The accountants sit next to the printer, and '
              'feed it.'),
 dict(term='the driver', definition='the person who moves the '
      'goods',
      example='Both drivers belong to dispatch.'),
 dict(term='the head of …', definition='the leader of a whole '
      'department',
      example='Ms Tanaka is the head of the department.'),
 dict(term='the new starter', definition='the person in their '
      'first weeks',
      example='Be kind to the new starter; you were one.'),
 dict(term='HR', definition='the people team — human '
      'resources',
      example='HR holds the contracts and the holidays.'),
 dict(term='IT', definition='the computer team',
      example='When the screen dies, you call IT.'),
 dict(term='person and people', definition='one person, two '
      'people — the plural with no s',
      example='One person is away; three people are in.'),
 dict(term='the first name', definition='Priya, Omar, Carlos '
      '— the across-the-desk name',
      example='First names cross the desk; titles cross the '
              'building.'),
 dict(term='the family name', definition='Nair, Haddad, '
      'Tanaka — the formal name',
      example='Ms Tanaka is the family name with its '
              'title.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They name everyone on the '
               'floor, and ask about the names you do not '
               'know.',
phrases=[
 ('Saying what somebody is',
  ['Priya is a buyer. She is the new one.',
   'Ingrid is the office manager.']),
 ('Saying what things are called',
  ['The small room is called the fish tank.',
   'The people team is called HR.']),
 ('Asking about names and letters',
  ['What is your title, if I may ask?',
   'What does HR stand for?']),
 ('Introducing a colleague',
  ['Let me introduce Priya, our new buyer.',
   'She belongs to purchasing — Omar’s team.']),
],
phrase_note='Is a gives the job; is called gives the name; '
            'stands for opens the letters. The plurals do '
            'quiet work all day: one person, two people — '
            'learn that pair first.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the one-person-four-names table above. Do this '
      'before you read anything else in this unit.',
  pairs=[('the job title', 'the name of what a person '
          'does'),
         ('the team', 'the group that shares one kind of '
          'work'),
         ('the manager', 'the person who leads and '
          'answers'),
         ('the colleague', 'a person you work with'),
         ('to belong to', 'to be part of a team'),
         ('to stand for', 'to be the long meaning of short '
          'letters')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term '
                         'is used once.',
      example='Her job title is buyer; her job is '
              'everything.',
      how='The eight terms are on the preview page.',
      pairs=[('Her ____________ ____________ is '
              'buyer.', 'job title'),
             ('The sales ____________ sits by the '
              'windows.', 'team'),
             ('Ingrid is the office ____________.', 'manager'),
             ('Carlos is a ____________ from the '
              'warehouse.', 'colleague'),
             ('The small room ____________ ____________ the fish tank.', 'is called'),
             ('The two drivers ____________ ____________ '
              'dispatch.', 'belong to'),
             ('Let me ____________ Priya, our new '
              'buyer.', 'introduce'),
             ('HR ____________s ____________ human '
              'resources.', 'stand … for')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the '
             'one that does not, and say why.',
      how='Say your reason out loud. More than one reason '
          'can be right.',
      example='the buyer / the driver / the accountant / '
              'the team  —  the team is a group, the others '
              'are single jobs',
      bank=['a job', 'a group', 'something you do', 'a '
            'name'],
      bank_head='The four groups these words fall into',
      pics=['badge', 'person', 'speech', 'book'],
      pairs=[('the buyer / the driver / the accountant / '
              'the team', 'the team'),
             ('to introduce / to belong to / to stand for '
              '/ the manager', 'the manager'),
             ('HR / IT / the fish tank / the '
              'colleague', 'the colleague'),
             ('the first name / the family name / the job '
              'title / to be called', 'to be called'),
             ('team / manager / colleague / '
              'introduce', 'introduce')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the job title',
      how='These are the words that live together. Learn '
          'them in pairs.',
      pairs=[('the job ____________', 'title'),
             ('join the ____________', 'team'),
             ('the office ____________', 'manager'),
             ('a ____________ of mine', 'colleague'),
             ('What does it ____________ for?', 'stand'),
             ('____________ to dispatch', 'belong')]),
 dict(kind='short', rubric='Say these out loud to your '
                           'partner. Then write them.',
      example='Say what Priya is.  (Priya is a buyer. She '
              'is the new one.)',
      how='Use the sentences from the preview page. Then '
          'say the same sentences about three jobs people '
          'do in your own family or your own town.',
      pairs=[('Say what Priya is.',
              'Priya is a buyer. She is the new one.'),
             ('Say what Ingrid is.',
              'Ingrid is the office manager.'),
             ('Say what the room is called.',
              'The small room is called the fish '
              'tank.'),
             ('Ask about the letters.',
              'What does HR stand for?'),
             ('Introduce Priya.',
              'Let me introduce Priya, our new '
              'buyer.'),
             ('Place her in a team.',
              'She belongs to purchasing — Omar’s '
              'team.')]),
],

g_point='is a …, is called …, and the plurals',
g_source='the naming sentences on the preview page',
g_rule=['A job takes is a: Priya is a buyer.',
        'The one-of-a-kind job takes the: Ingrid is the '
        'office manager.',
        'A name takes is called: the room is called the '
        'fish tank.',
        'Letters take stands for: HR stands for human '
        'resources.',
        'The plurals carry the floor: one person, two '
        'people; one team of ten colleagues.'],
g_mnemonic_title='FOUR SHAPES OF NAMING',
g_mnemonic=[('is a …', 'the job, one of many',
             'Priya is a buyer.', 'badge'),
            ('is the …', 'the job, one of a kind',
             'Ingrid is the office manager.', 'star'),
            ('is called …', 'the name, given',
             'The room is called the fish tank.', 'speech'),
            ('stands for …', 'the letters, opened',
             'HR stands for human resources.', 'book')],
g_mnemonic_cap='One of many, one of a kind, the given name, '
               'and the opened letters: four shapes name a '
               'whole company.',
g_mnemonic_note='If you only learn one thing, learn a '
                'against the: a buyer is one of several; '
                'the office manager is the only one.',
g_fig=('TWO WAYS TO MEET A FLOOR OF PEOPLE', 'THE BLUR',
       ['Lots of people work here.',
        'That man does something with numbers.',
        'Somebody called it the fish tank once.',
        'Ask around, you will learn eventually.'],
       'THE NAMED FLOOR',
       ['Priya is a buyer; Omar is her manager.',
        'The man with the numbers is called Felix — an '
        'accountant.',
        'The small room is called the fish tank.',
        'HR stands for human resources — ask them about '
        'holidays.'],
       'people stay a blur, and the blur stays strange',
       'everyone is named, and the floor becomes yours'),
g_fig_cap='The same floor, met two ways. Named people stop '
          'being furniture.',
g_tasks=[
 dict(kind='gap', rubric='Write is a, is the, is called, or '
                         'stands for.',
      example='Priya ____________ buyer.  →  is a',
      pairs=[('Priya ____________ buyer.', 'is a'),
             ('Ingrid ____________ office manager.', 'is '
              'the'),
             ('The small room ____________ the fish '
              'tank.', 'is called'),
             ('HR ____________ human resources.', 'stands '
              'for'),
             ('Carlos ____________ driver — one of '
              'two.', 'is a'),
             ('Ms Tanaka ____________ head of the '
              'department.', 'is the')]),
 dict(kind='short', rubric='Rewrite each blur line as a '
                           'named line.',
      example='Lots of people work here.  →  Twelve people '
              'work on this floor, in four teams.',
      pairs=[('Lots of people work here.',
              'Twelve people work on this floor, in four '
              'teams.'),
             ('That man does something with numbers.',
              'Felix is an accountant — he keeps the '
              'numbers.'),
             ('Somebody called it the fish tank once.',
              'The small meeting room is called the fish '
              'tank.'),
             ('Ask around, you will learn eventually.',
              'What does PUR stand for? — purchasing. '
              'Now you know.'),
             ('The woman at the top runs things.',
              'Ms Tanaka is the head of the '
              'department.'),
             ('Some new girl started.',
              'Priya is the new buyer — she belongs to '
              'purchasing.')]),
 dict(kind='short', rubric='Answer from the one-person-'
                           'four-names table at the start '
                           'of this unit.',
      example='Which name crosses the desk?  (the first '
              'name — Priya)',
      pairs=[('Which name crosses the desk?', 'the first '
              'name — Priya'),
             ('Which name is on the badge?', 'the full '
              'name — Priya Nair'),
             ('Which name explains her?', 'the job title '
              '— the new buyer'),
             ('Which name places her?', 'the team — '
              'purchasing'),
             ('Which names are closed to newcomers?',
              'the short forms — P.N. in PUR'),
             ('Which name should a newcomer learn '
              'first?', 'the job title — it explains the '
              'person')]),
 dict(kind='gap', rubric='Find what is wrong in each line '
                         'and write the right word.',
      example='Priya is buyer.  →  a',
      pairs=[('Priya is buyer.', 'a'),
             ('Ingrid is a office manager — the only '
              'one.', 'the'),
             ('The room is calling the fish tank.', 'is called'),
             ('HR stands of human resources.', 'for'),
             ('Three persons are away today.', 'people'),
             ('The drivers belongs to dispatch.', 'belong')]),
],

listen_intro='Three recordings. Each one is short. Do the '
             'task before you listen, then the task while '
             'you listen, then the task after. The '
             'transcripts are at the back of this book, but '
             'do not read them first.',
listening=[
 dict(title='The people, introduced', genre='orientation '
            'briefing',
      what='Ingrid walking Priya through the people of the '
           'floor: names, titles, teams',
      speakers=['Ingrid Olsen', 'Priya Nair'],
      conv_lines=[('L', 'Yesterday the rooms; today the '
                        'people in them.'),
                  ('R', 'The part I am nervous about.'),
                  ('L', 'Names first, titles second, '
                        'teams third. It all fits.'),
                  ('R', 'And the letters on the doors?'),
                  ('L', 'Every letter stands for '
                        'something. Ask, and they '
                        'open.'),
                  ('R', 'Then I will be asking all '
                        'week.')],
      conv_note='Six turns: the plan for meeting a floor '
                'of people.',
      conv_cap='People, named in the right order: name, '
               'title, team.',
      fig=F.step_sequence('MEETING A FLOOR OF PEOPLE',
            ['Start with the ones you will see daily: '
             'your team.',
             'For each person: the name, then the title, '
             'then the team.',
             'The one-of-a-kind jobs take the: the office '
             'manager, the head.',
             'Open every short form: what does it stand '
             'for?',
             'Say each new name back — the Unit 1 habit, '
             'at work.'],
            note='Five moves. Listen for which job takes '
                 'the, and why.'),
      fig_cap='The shape of the people-walk, before you '
              'hear it.',
      script=[('Ingrid', 'Yesterday you learned the '
               'rooms. Today, the people in them.'),
              ('Priya', 'The part I am nervous about. '
               'Rooms do not mind a wrong name.'),
              ('Ingrid', 'People mind less than you '
               'fear, if you ask. Come — your own team '
               'first.'),
              ('Ingrid', 'This is Omar Haddad. He is '
               'your manager, and the calmest person on '
               'the floor.'),
              ('Priya', 'Omar. Nice to meet you — Priya.'),
              ('Ingrid', 'Omar is a team lead. There are '
               'three team leads, so he is a, not '
               'the.'),
              ('Priya', 'But you are the office '
               'manager.'),
              ('Ingrid', 'The only one, so I take the. '
               'The grammar is the org chart, if you '
               'listen to it.'),
              ('Ingrid', 'By the windows: the sales '
               'team. Six people, one of them always on '
               'the phone.'),
              ('Priya', 'And the man with the '
               'spreadsheets?'),
              ('Ingrid', 'Felix. He is an accountant. '
               'Two accountants, one printer, endless '
               'paper.'),
              ('Priya', 'Noted. And Ms Tanaka?'),
              ('Ingrid', 'The head of the whole '
               'department. Family name and title until '
               'she says otherwise — she will say '
               'otherwise on Friday.'),
              ('Priya', 'What happens on Friday?'),
              ('Ingrid', 'Coffee at ten. Everything '
               'softens on Friday.'),
              ('Priya', 'And the letters on that door — '
               'PUR?'),
              ('Ingrid', 'Purchasing. Your own team, '
               'Priya. Every short form stands for '
               'something; ask and they open.'),
              ('Priya', 'So: name, title, team — and ask '
               'about the letters.'),
              ('Ingrid', 'And say each name back as you '
               'get it. You did it with Omar. I '
               'noticed.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose which job takes '
                 'the.',
          how='Use the meeting-a-floor figure. Decide, then '
              'listen.',
          example='The job that takes the is   a) one of '
                  'three   b) one of a kind   c) new.   '
                  'Answer: b',
          bank=['the names', 'the titles', 'the teams',
                'the letters'],
          bank_head='What the walk covers, in order',
          pics=['badge', 'star', 'person', 'book'],
          pairs=[('Omar is   a) the team lead   b) a team '
                  'lead, one of three   c) the head', 'b'),
                 ('Ingrid takes the because she is   a) '
                  'older   b) the only office manager   '
                  'c) louder', 'b'),
                 ('PUR stands for   a) pure water   b) '
                  'purchasing   c) nothing', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write '
                                          'the missing '
                                          'word.',
               example='Yesterday you learned the rooms.',
               pairs=[('Rooms do not mind a wrong '
                       '____________.', 'name'),
                      ('He is your manager, and the '
                       '____________ person on the '
                       'floor.', 'calmest'),
                      ('There are three team leads, so he '
                       'is a, not ____________.', 'the'),
                      ('The grammar is the org chart, if '
                       'you ____________ to it.', 'listen'),
                      ('Family name and title until she '
                       'says ____________.', 'otherwise'),
                      ('Every short form stands for '
                       'something; ask and they '
                       '____________.', 'open')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What is today’s lesson, after '
                       'yesterday’s rooms?  (the people in '
                       'them)',
               pairs=[('What order does Ingrid teach '
                       'people in?',
                       'name, then title, then team'),
                      ('Why is Omar “a” team lead?',
                       'there are three — he is one of '
                       'many'),
                      ('Why does Ingrid take “the”?',
                       'she is the only office manager'),
                      ('What is the rule for Ms Tanaka’s '
                       'name?',
                       'family name and title, until she '
                       'says otherwise'),
                      ('What Unit 1 habit does Priya use '
                       'with Omar?',
                       'saying the new name back at '
                       'once')])),
 dict(title='What a title tells you, and what it hides',
      genre='desk-side coaching',
      what='Omar explaining to Priya how to read job titles '
           '— and when to ask past them',
      speakers=['Omar Haddad', 'Priya Nair'],
      conv_lines=[('L', 'A title tells you the job. It '
                        'does not tell you the '
                        'person.'),
                  ('R', 'So “buyer” says what I do, not '
                        'what I am like.'),
                  ('L', 'And not even all of what you '
                        'do. Titles are small doors to '
                        'big rooms.'),
                  ('R', 'Then how do I learn the '
                        'room?'),
                  ('L', 'One kind question: what does '
                        'your week actually look '
                        'like?'),
                  ('R', 'Past the title, into the '
                        'work.')],
      conv_cap='Titles are small doors; the kind question '
               'opens them.',
      fig=F.mini_table('WHAT A TITLE DOES AND DOES NOT '
                       'DO',
            ['It does', 'It does not'],
            [['name the job in two words', 'name the '
              'person doing it'],
             ['place them on the chart', 'tell you what '
              'their week holds'],
             ['tell you who to ask', 'tell you how to '
              'ask them'],
             ['open doors in email', 'open the person '
              'behind the door'],
             ['sort the floor for newcomers', 'finish '
              'the sorting — asking does that']],
            highlight=[1]),
      fig_cap='A title is a map pin, not a biography. The '
              'kind question does the rest.',
      script=[('Priya', 'Omar, can I ask a new-starter '
               'question? What does a job title '
               'actually tell me?'),
              ('Omar', 'The job, in two words or '
               'three. Never the person.'),
              ('Priya', 'So “buyer” says what I do—'),
              ('Omar', 'And nothing about how you do '
               'it, or what your Tuesdays hold, or '
               'that you say every new name back like '
               'a professional.'),
              ('Priya', 'Ingrid told you.'),
              ('Omar', 'Ingrid tells everyone '
               'everything. That is not in her title '
               'either.'),
              ('Omar', 'Here is the real use of '
               'titles. They tell you who to ask.'),
              ('Priya', 'A price question goes to a '
               'buyer; a number question goes to an '
               'accountant.'),
              ('Omar', 'Exactly. The title is a door '
               'with a small sign. For the rest, you '
               'need one kind question.'),
              ('Priya', 'Which is?'),
              ('Omar', 'What does your week actually '
               'look like? Ask it over coffee, and '
               'listen.'),
              ('Priya', 'Does anybody mind the '
               'question?'),
              ('Omar', 'Nobody has ever minded. '
               'People love explaining their real '
               'work. The title never fits it, and '
               'they know.'),
              ('Priya', 'So titles sort the floor, and '
               'the question finishes the sorting.'),
              ('Omar', 'And one warning. The big '
               'title is not always the big job, '
               'and the plain title is not always '
               'plain.'),
              ('Priya', 'Meaning Carlos?'),
              ('Omar', 'Carlos is called a '
               'coordinator. Carlos is the reason the '
               'warehouse works. Watch what people '
               'do, not what they are called.'),
              ('Priya', 'The title opens the door. The '
               'week tells the truth.'),
              ('Omar', 'Put that on a card. You are '
               'ahead of half the building.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a title '
                 'tells you.',
          how='Use the does-and-does-not table. Decide, '
              'then listen.',
          example='A title tells you   a) the person   b) '
                  'the job   c) everything.   Answer: b',
          bank=['the two words', 'the real use', 'the '
                'kind question', 'the warning'],
          bank_head='The four parts of the coaching',
          pics=['badge', 'door', 'speech', 'star'],
          pairs=[('The real use of a title: it tells you  '
                  ' a) who to ask   b) who is best   c) '
                  'who is paid most', 'a'),
                 ('The kind question is about   a) the '
                  'title   b) the week   c) the '
                  'manager', 'b'),
                 ('Carlos is called   a) a manager   b) a '
                  'coordinator   c) the head', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write '
                                          'the missing '
                                          'word.',
               example='The job, in two words or three. '
                       'Never the person.',
               pairs=[('They tell you who to '
                       '____________.', 'ask'),
                      ('The title is a door with a small '
                       '____________.', 'sign'),
                      ('What does your week actually look '
                       '____________?', 'like'),
                      ('People love explaining their real '
                       '____________.', 'work'),
                      ('The big title is not always the '
                       'big ____________.', 'job'),
                      ('Watch what people do, not what they ____________ ____________.', 'are called')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What is the real use of a title?  '
                       '(it tells you who to ask)',
               pairs=[('What does a title never tell '
                       'you?',
                       'the person — or what their week '
                       'holds'),
                      ('What is the real use of a '
                       'title?',
                       'it tells you who to ask'),
                      ('What is the one kind question?',
                       'what does your week actually look '
                       'like?'),
                      ('Why does nobody mind it?',
                       'people love explaining their real '
                       'work'),
                      ('What is the warning about big '
                       'titles?',
                       'they are not always the big job '
                       '— watch what people do')])),
 dict(title='The day the letters opened', genre='told '
            'experience',
      what='Carlos telling Priya about his own first month, '
           'and the abbreviation he was afraid to ask '
           'about',
      speakers=['Carlos Rivera', 'Priya Nair'],
      conv_lines=[('L', 'My whole first month, I was '
                        'afraid of three letters.'),
                  ('R', 'Which three?'),
                  ('L', 'GRN. It was on every paper in '
                        'the warehouse.'),
                  ('R', 'And you never asked?'),
                  ('L', 'For a month I nodded like I '
                        'knew. Then one day I asked.'),
                  ('R', 'And the letters opened.')],
      conv_cap='A month of nodding, ended by one small '
               'question.',
      fig=F.contrast('THE LETTERS, TWO WAYS',
            'NODDING ALONG', ['The letters are on every '
                              'paper.',
                              'You nod, and hope.',
                              'Each week, asking gets '
                              'harder.',
                              'The work stays half '
                              'dark.'],
            'ASKING EARLY', ['The letters are on every '
                             'paper.',
                             'Day one: what does GRN '
                             'stand for?',
                             'Ten seconds, one answer, '
                             'done.',
                             'The paper speaks to you '
                             'from then on.'],
            'a month in the half-dark', 'ten seconds in '
            'the light'),
      fig_cap='The same three letters, two first months. '
              'Asking early is the whole difference.',
      script=[('Priya', 'Carlos, Omar says your first '
               'month has a story in it.'),
              ('Carlos', 'The GRN story. He tells '
               'everyone. Fine — it is a good story.'),
              ('Priya', 'GRN?'),
              ('Carlos', 'Three letters. They were on '
               'every paper in my warehouse. Every '
               'single one.'),
              ('Priya', 'And you did not know what they '
               'meant.'),
              ('Carlos', 'No idea. And on day one, I did '
               'not ask. Day two, I did not ask.'),
              ('Priya', 'And each day made it worse.'),
              ('Carlos', 'By week two, asking felt '
               'impossible. I had nodded too many '
               'times. I was a man who knew, '
               'officially.'),
              ('Priya', 'So what did you do?'),
              ('Carlos', 'I worked around it. For a '
               'month I moved papers I could not read, '
               'like a postman who cannot open the letters.'),
              ('Priya', 'A whole month.'),
              ('Carlos', 'Then one morning an old '
               'driver saw my face and said: son, ask '
               'me anything. And I said, very quietly: '
               'what does GRN stand for?'),
              ('Priya', 'And?'),
              ('Carlos', 'Goods received note. The '
               'paper that says: it arrived, we '
               'checked it, this many, this day.'),
              ('Priya', 'Ten seconds.'),
              ('Carlos', 'Ten seconds, after thirty '
               'days. And the warehouse turned its '
               'lights on. Every paper spoke.'),
              ('Priya', 'So now, when a new starter '
               'nods too smoothly—'),
              ('Carlos', 'I say: ask me anything, '
               'especially the letters. Nobody is '
               'born knowing GRN.'),
              ('Priya', 'What does PO stand for?'),
              ('Carlos', 'Purchase order — your own '
               'team’s paper. See? Ten seconds. You '
               'just saved a month.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what made the '
                 'asking harder.',
          how='Look at the two-ways figure. Decide, then '
              'listen.',
          example='The asking got harder because of   a) '
                  'the letters   b) the nodding   c) the '
                  'drivers.   Answer: b',
          bank=['the letters', 'the nodding', 'the old '
                'driver', 'the answer'],
          bank_head='The four parts of the story',
          pics=['book', 'person', 'van', 'tick'],
          pairs=[('GRN was on   a) one paper   b) every '
                  'paper   c) the door', 'b'),
                 ('Carlos worked around it for   a) a day  '
                  ' b) a week   c) a month', 'c'),
                 ('GRN stands for   a) goods received '
                  'note   b) green   c) a name', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write '
                                          'the missing '
                                          'word.',
               example='The GRN story. He tells everyone.',
               pairs=[('By week two, asking felt '
                       '____________.', 'impossible'),
                      ('I was a man who knew, '
                       '____________.', 'officially'),
                      ('…like a postman who cannot open the ____________.', 'letters'),
                      ('…son, ask me ____________.', 'anything'),
                      ('And the warehouse turned its '
                       '____________ on.', 'lights'),
                      ('Nobody is born knowing '
                       '____________.', 'GRN')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What are the three letters?  (GRN '
                       '— goods received note)',
               pairs=[('Why did the asking get harder '
                       'each day?',
                       'he had nodded too many times — he '
                       '“knew”, officially'),
                      ('What was the month like?',
                       'moving papers he could not read, '
                       'in the half-dark'),
                      ('Who ended it, and how?',
                       'an old driver: son, ask me '
                       'anything'),
                      ('What does GRN stand for?',
                       'goods received note — arrived, '
                       'checked, this many, this day'),
                      ('What does Carlos tell new '
                       'starters now?',
                       'ask me anything, especially the '
                       'letters')])),
],

speaking=[
 dict(title='The floor, introduced', genre='scripted model',
      rubric='Introduce four people of the floor: name, '
             'title, team.',
      how='Work in pairs. Read the model twice. Then close '
          'the book and introduce four people from a '
          'workplace, school or family you know.',
      model=[('You', 'Let me introduce the floor.'),
             ('You', 'Priya is a buyer — the new one. '
              'She belongs to purchasing.'),
             ('You', 'Omar is a team lead, one of '
              'three.'),
             ('You', 'Ingrid is the office manager — the '
              'only one, so she takes the.'),
             ('Partner', 'And the head?'),
             ('You', 'Ms Tanaka is the head of the whole '
              'department.')],
      conv=['Priya Nair', 'Carlos Rivera'],
      conv_lines=[('L', 'Priya is a buyer — the new '
                        'one.'),
                  ('R', 'And Ingrid?'),
                  ('L', 'The office manager. The only '
                        'one, so: the.'),
                  ('R', 'You listened to the '
                        'grammar.')],
      frame=[['Change this', 'To this'],
             ['Priya the buyer', 'your own four people'],
             ['purchasing', 'their real teams'],
             ['a / the', 'kept exactly: many take a, the '
              'only one takes the'],
             ['the department', 'your own place']],
      fig=F.phrase_box('THE INTRODUCTION, IN FOUR LINES', [
          ('The name', ['This is Priya Nair.']),
          ('The job', ['She is a buyer — the new one.']),
          ('The team', ['She belongs to purchasing.']),
          ('The one of a kind', ['Ingrid is the office '
                                 'manager.'])]),
      fig_cap='Name, job, team — and the a/the line held '
              'all the way.',
      checklist=['every person got name, title and team',
                 'a and the matched one-of-many and '
                 'one-of-a-kind',
                 'one short form was opened: stands '
                 'for …',
                 'each new name was said back once']),
 dict(title='The blur, named', genre='register shift',
      rubric='A partner speaks in blur; you answer with '
             'names.',
      how='Your partner reads the blur column from the '
          'grammar figure. You answer each line with named, '
          'sorted people. Then swap.',
      model=[('Partner', 'Lots of people work here.'),
             ('You', 'Twelve people, in four teams.'),
             ('Partner', 'That man does something with '
              'numbers.'),
             ('You', 'Felix is an accountant — he keeps '
              'the numbers.'),
             ('Partner', 'Some new girl started.'),
             ('You', 'Priya is the new buyer. She belongs '
              'to purchasing.')],
      frame=[['Change this', 'To this'],
             ['lots of people', 'a number and the teams'],
             ['that man', 'a name and a title'],
             ['something with numbers', 'the job, named'],
             ['some new girl', 'the person, named and '
              'placed']],
      fig=F.contrast('THE SAME FLOOR, TWO VOICES',
            'BLUR', ['lots of people',
                     'that man with the numbers',
                     'some new girl'],
            'NAMED', ['twelve people, four teams',
                      'Felix, an accountant',
                      'Priya, the new buyer'],
            'nobody can be found or thanked', 'everyone '
            'can be found, asked and thanked'),
      fig_cap='Blur cannot be thanked. Names can. The '
              'difference is this unit.',
      checklist=['every blur line got a named answer',
                 'every answer held a title or a team',
                 'is a and is called did the work',
                 'no answer said “somebody” or '
                 '“something”']),
 dict(title='Introductions from the cards', genre=
      'role-play with a task',
      rubric='Introduce a visitor to the right person — '
             'and open one set of letters on the way.',
      how='Student A is a visitor with a need; student B '
          'walks the floor and introduces. One '
          'abbreviation must come up and be opened. Then '
          'swap.',
      model=[('Visitor', 'I have a question about an '
              'unpaid invoice.'),
             ('You', 'Then you need Felix. He is an '
              'accountant — numbers live with him.'),
             ('You', 'Felix, may I introduce Mr Mensah '
              'from Brightwell?'),
             ('Visitor', 'The invoice says FAO '
              'Accounts. FAO?'),
             ('You', 'It stands for “for the attention '
              'of”. So — for the attention of '
              'Felix.'),
             ('Visitor', 'Then I am in the right '
              'hands.')],
      conv=['Priya Nair', 'Mr Mensah'],
      conv_lines=[('L', 'Then you need Felix. He is an '
                        'accountant.'),
                  ('R', 'And FAO, on the letter?'),
                  ('L', 'For the attention of. For the '
                        'attention of Felix, '
                        'today.'),
                  ('R', 'Letters open easily '
                        'here.')],
      cards=[dict(who='Visitor card 1', brief='You are a '
                  'supplier’s driver with a delivery '
                  'question. The student routes you to '
                  'the right person by title — a '
                  'coordinator in dispatch — and opens '
                  'one abbreviation from your paperwork: '
                  'GRN.'),
             dict(who='Visitor card 2', brief='You are a '
                  'new client who knows nobody. You need '
                  '“whoever handles prices”. The student '
                  'names the buyer, introduces you '
                  'properly — name, title, team — and '
                  'answers what PO stands for.')],
      fig=F.step_sequence('THE INTRODUCTION WALK',
            ['Hear the need; match it to a title.',
             'Name the person: X is a …, from …',
             'Introduce both ways: may I introduce …',
             'Open any letters that surface: it stands '
             'for …',
             'Leave them together, by name.'],
            stop_points=[0],
            note='The marked step is the sorting: the '
                 'need finds the title, and the title '
                 'finds the person.'),
      fig_cap='Five moves of the introduction walk. '
              'Titles sort; names connect.',
      checklist=['the need was matched to a title, out '
                 'loud',
                 'the introduction carried name, title '
                 'and team',
                 'one abbreviation was opened with '
                 'stands for',
                 'the hand-over ended with both names '
                 'used']),
],

reading=[
 dict(title='What a job title is for', genre='textbook '
            'extract',
      fig=F.mini_table('THE FOUR NAMES, AND THEIR JOBS',
            ['Name', 'Its job'],
            [['the first name', 'crosses the desk — '
              'warmth and speed'],
             ['the full name', 'signs the work — emails '
              'and badges'],
             ['the job title', 'sorts the floor — who '
              'to ask for what'],
             ['the team name', 'places the person on '
              'the map'],
             ['the short forms', 'speed for insiders — '
              'walls for newcomers']],
            highlight=[2]),
      fig_cap='Five kinds of name, five jobs. The job '
              'title is the one that sorts.',
      pre=dict(rubric='Look at the table. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every '
                   'word yet.',
               items=['Which name sorts the floor?',
                      'What are the short forms to a '
                      'newcomer?']),
      text=[
       'A new workplace is, before anything else, a '
       'crowd of strangers who all seem to know '
       'something you do not. The fastest way through that crowd is not a warm smile, and it is not even hard work. It is names — and a workplace runs '
       'on four kinds of them at once.',
       'The first name crosses the desk. It is the '
       'warm, fast name: Priya, Omar, Felix. The full '
       'name signs the work; it lives on badges, '
       'emails and the top of documents. Both of '
       'these you know from ordinary life. The next '
       'two are what make a workplace a workplace.',
       'The job title is the sorting name. Buyer, '
       'accountant, coordinator, office manager: two '
       'or three words that answer the only question '
       'a busy floor constantly asks — who should I '
       'go to for this? A price question walks to a '
       'buyer. A number question walks to an '
       'accountant. When you learn the titles, the '
       'crowd sorts itself into doors, each with a '
       'small sign.',
       'But read the small signs carefully, because '
       'English hides a rule in them. A job that '
       'several people hold takes a: Omar is a team '
       'lead, one of three. A job that only one '
       'person holds takes the: Ingrid is the office '
       'manager. The grammar quietly draws the org '
       'chart. Say a when there are many, the when '
       'there is one, and you will sound like '
       'somebody who understands the building.',
       'The team name places people on the map you '
       'learned in Unit 1: she belongs to '
       'purchasing; the drivers belong to dispatch. '
       'English adds one more quiet trap here: the plural. One person, two people — the most useful strange plural in working life, because every floor counts people all day. And note what the team does to the verb: the team is six people, but the team sits by the windows — one thing, made of many. Get person and people right and half the floor’s grammar is already yours. Say the pair out loud now — one person, two people — ten times on the stairs, and it is yours for life. And then there are the short forms — HR, IT, PO, GRN — the letters that make insiders fast and newcomers quiet. Every one of them '
       'stands for something, and every one opens '
       'with a ten-second question: what does it '
       'stand for? Nobody minds the question. '
       'People mind the month of nodding that '
       'replaces it.',
       'So collect the names in order: first names for the warm start, titles for sorting, teams for '
       'the map, and the letters opened as they '
       'come. A floor where you can name everyone is a floor where you can ask everyone — and asking, in the end, is what a new job is made of.'],
      source=('Job titles, team names and workplace '
              'abbreviations function as described in '
              'standard business-English usage.',
              'Common workplace practice, described for '
              'learners.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with '
                                            'a few '
                                            'words.',
               example='What is the fastest way through '
                       'the crowd?  (names — four kinds '
                       'at once)',
               pairs=[('What is the fastest way through '
                       'the crowd?',
                       'names — four kinds at once'),
                      ('What question does the job title '
                       'answer?',
                       'who should I go to for this?'),
                      ('When does a job take a, and when '
                       'the?',
                       'a when many hold it; the when '
                       'only one does'),
                      ('What does the grammar quietly '
                       'draw?',
                       'the org chart'),
                      ('What do the short forms do to '
                       'newcomers?',
                       'make them quiet — until the '
                       'letters are opened'),
                      ('What is a new job made of, in '
                       'the end?',
                       'asking')])},
      post=dict(kind='short', rubric='Why is it built '
                                     'this way? Answer in '
                                     'a few words.',
               example='Why learn titles before '
                       'charm?  (titles sort the crowd '
                       'into doors)',
               pairs=[('Why learn titles before charm?',
                       'titles sort the crowd into '
                       'doors, each with a sign'),
                      ('Why does a/the matter so much '
                       'here?',
                       'it draws the org chart — many '
                       'take a, the only one takes '
                       'the'),
                      ('Why open every abbreviation at '
                       'once?',
                       'ten seconds of asking beats a '
                       'month of nodding'),
                      ('What does naming everyone make '
                       'possible?',
                       'asking anybody')])),
 dict(title='The email that went to nobody', genre=
      'annotated scene',
      fig=F.contrast('ONE QUESTION, TWO EMAILS',
            'EMAIL ONE', ['To: the office.',
                          '“Can someone look at this '
                          'price?”',
                          'Everyone assumes someone '
                          'else.',
                          'Four days of silence, then '
                          'a small crisis.'],
            'EMAIL TWO', ['To: Priya Nair, buyer.',
                          '“Priya — could you check '
                          'this price?”',
                          'One owner, named by title '
                          'and name.',
                          'Answered before lunch.'],
            'addressed to everyone, owned by no one',
            'addressed to one name, owned at once'),
      fig_cap='The same question, sent two ways. Names '
              'create owners; “someone” creates '
              'silence.',
      pre=dict(rubric='Look at the two emails. Find three '
                      'things.',
               how='Twenty seconds. You will read about '
                   'each one next.',
               items=['who each email is addressed to',
                      'how long each one waits',
                      'what “someone” does to a '
                      'question']),
      text=[
       'Here is one small question — is this price '
       'right? — sent through one office in two '
       'different ways. The question is the same. '
       'The two weeks that follow are not.',
       'The first email goes to the whole floor. '
       'Can someone look at this price? It is '
       'polite, clear, and addressed to nobody. '
       'Everyone reads it. Everyone agrees it '
       'matters. And everyone assumes that someone '
       '— that busy, capable, unseen colleague — '
       'is already on it. Someone is the hardest '
       'worker in every office and does not '
       'exist.',
       'Four days later the price goes out wrong, '
       'and now there is a small crisis, a '
       'meeting, and that worst of office '
       'sentences: I thought someone was handling '
       'it. Nobody lied. Nobody was lazy. The '
       'question simply had no name on it, and '
       'questions without names fall between desks '
       'forever.',
       'The second email takes ten seconds longer '
       'to write, because the sender stops to '
       'think: whose job is this? A price — so, a '
       'buyer. Which buyer? The new one, Priya '
       'Nair. To: Priya Nair. Priya — could you '
       'check this price for the Brightwell order? '
       'One owner, named by name and chosen by '
       'title.',
       'Priya answers before lunch. Not because '
       'she is faster or kinder than her '
       'colleagues, but because the question '
       'landed on her desk and no other. A named '
       'question has a place to live. It cannot '
       'fall between desks, and it cannot be '
       'someone’s — it is hers.',
       'Watch also what Priya does after answering, because it is the other half of the lesson. She replies to the sender, and she says what she did: checked, corrected, confirmed — so the question is not only answered but visibly closed. And she does not copy the whole floor on the reply. The first email went to everyone and reached no one; the common repair — copying everyone on everything afterwards — just builds a wall of unread mail. One name on the question, one name on the answer: the thread stays light, and everybody else’s morning stays theirs. And when you truly cannot tell whose job a question is, there is still one named door: the office manager, asked plainly — whose desk should this land on? That is not weakness. That is the address system asking for directions, once, out loud, instead of guessing quietly forever — and the office manager would far rather be asked. This is what Unit 2’s names are actually for. Titles are not politeness and they '
       'are not decoration on a door. They are the '
       'address system of the working day. Learn '
       'who is a buyer and who is an accountant '
       'and who is the office manager, and your '
       'questions start arriving — and so, '
       'quietly, do you.'],
      **{'while': dict(kind='short', rubric='Answer with '
                                            'a few '
                                            'words.',
               example='Who is “someone”?  (the hardest '
                       'worker in every office — who '
                       'does not exist)',
               pairs=[('Who is “someone”?',
                       'the hardest worker in every '
                       'office — who does not exist'),
                      ('What happens to questions '
                       'without names?',
                       'they fall between desks '
                       'forever'),
                      ('What does the second sender '
                       'stop to think?',
                       'whose job is this? — a price, '
                       'so a buyer'),
                      ('Why does Priya answer before '
                       'lunch?',
                       'the question landed on her desk '
                       'and no other'),
                      ('What are titles, in the last '
                       'paragraph?',
                       'the address system of the '
                       'working day'),
                      ('What was the worst office '
                       'sentence?',
                       'I thought someone was handling '
                       'it')])},
      post=dict(kind='short', rubric='What is missing? '
                                     'Write what email '
                                     'two does instead.',
               example='To: the office.  (To: Priya '
                       'Nair, chosen by title)',
               pairs=[('To: the office.',
                       'To: Priya Nair — one owner, '
                       'chosen by title'),
                      ('“Can someone look at this?”',
                       '“Priya — could you check this '
                       'price?”'),
                      ('Everyone assumes someone '
                       'else.',
                       'one person knows it is hers'),
                      ('Four days, then a crisis.',
                       'answered before lunch')])),
 dict(title='First names, family names and the line '
            'between', genre='explainer',
      fig=F.step_sequence('NAMES AT WORK, PLACE BY '
                          'PLACE',
            ['Some workplaces are first-name from the '
             'door; some are title-and-family-name for '
             'years.',
             'The safe start everywhere: title and '
             'family name for seniors, and follow.',
             'The invitation usually comes: call me '
             'Ken. Accept it — refusing is its own '
             'small insult.',
             'Letters and emails are more formal than '
             'corridors, everywhere.',
             'When unsure, listen for thirty seconds: '
             'the floor will tell you its rule.'],
            note='Five facts about workplace names. The '
                 'second is the one that never '
                 'embarrasses anybody.'),
      fig_cap='The name line moves from country to '
              'country and company to company. Listening '
              'finds it in thirty seconds.',
      pre=dict(rubric='Before you read: one minute with '
                      'your partner.',
               how='Answer in your own words. Then read, '
                   'and compare with workplaces in your '
                   'own country.',
               items=['In your country, who may use a manager’s first name, and when?',
                      'What happens when somebody gets '
                      'it wrong?']),
      text=[
       'Every workplace has a hidden line running through its names. On one side: first names, speed, the warm start. On the other: '
       'titles and family names, distance, '
       'respect. Where exactly the line runs is one of the first things a newcomer must learn. The line moves, from country to country and from company to company, and crossing it carelessly is felt at once.',
       'In some business cultures, everyone from the cleaner to the head is a first name by the second sentence. The first-name '
       'rule there is not disrespect; it is the '
       'local shape of respect — we are all '
       'colleagues here. In others, the title and '
       'family name carry real weight: Ms Tanaka '
       'is Ms Tanaka in every meeting, and may '
       'be Ms Tanaka for years. That weight is '
       'not coldness; it is the local shape of politeness.',
       'The newcomer’s problem is that both '
       'mistakes are possible. Use a first name too early and it can land as pushing. Hold the title too long after the invitation and that lands too — as cold, or as refusing a small gift. '
       'The line punishes both sides of '
       'carelessness.',
       'So use the rule that never hurts anybody. Start seniors at title and '
       'family name: Ms Tanaka, Mr Mensah. '
       'Colleagues at your own level usually '
       'offer first names at once — accept. And when the invitation comes from above — please, call me Ken — take it warmly and use it from the next sentence. The invitation is a door opened on purpose, and standing in an opened door is its own small rudeness.',
       'Two more rules travel everywhere. '
       'Writing is one step more formal than '
       'speech: many a Ken in the corridor is '
       'still Dear Mr Harada at the top of a '
       'first email. And introductions borrow the formal shape even in relaxed places: '
       'may I introduce Priya Nair, our new '
       'buyer — after which everyone relaxes '
       'back to Priya.',
       'The email greeting has its own small ladder, worth learning once. Dear Mr Harada is the formal top. Dear Ken and then Hi Ken sit in the friendly middle, where most working mail lives. The bare name — Ken — is for fast threads between people who already know each other well. Answer one step from where the other person wrote, and you will never be far wrong. A thread can warm one step at a time as it grows friendly — but it should never jump two steps in one morning. And when you truly cannot tell? Listen for thirty seconds. The floor says its '
       'own rule out loud, all day long — in '
       'every greeting, every email, every '
       'introduction. The newcomer who listens '
       'first and names second crosses the line '
       'exactly once: at the right place.'],
      source=('Address norms in international workplaces '
              'vary as described; the defer-and-follow '
              'strategy is standard intercultural '
              'guidance.',
              'General workplace practice, described '
              'for learners.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with '
                                            'a few '
                                            'words.',
               example='What runs through every '
                       'workplace?  (an invisible line '
                       'through its names)',
               pairs=[('What is on each side of the '
                       'line?',
                       'first names and warmth; titles '
                       'and respect'),
                      ('What is the first-name rule, '
                       'where it rules?',
                       'the local shape of respect — we '
                       'are all colleagues'),
                      ('What are the two possible '
                       'mistakes?',
                       'first name too early; title too '
                       'long after the invitation'),
                      ('What is the rule that never '
                       'embarrasses?',
                       'start seniors at title and '
                       'family name, and follow'),
                      ('What is one step more formal '
                       'than speech?',
                       'writing — Ken may still be Dear '
                       'Mr Harada'),
                      ('How do you find the line when '
                       'unsure?',
                       'listen for thirty seconds; the '
                       'floor says its rule')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write '
                 'the correction in ten words or fewer.',
          how='Then say the listen-first rule in your own '
              'words.',
          example='The name line is in the same place '
                  'everywhere.  —  false: it moves by '
                  'country and company',
          bank=['the line', 'the two mistakes', 'the '
                'invitation', 'the writing'],
          bank_head='The four ideas of the reading',
          pics=['balance', 'cross', 'star', 'pen'],
          pairs=[('Holding a title too long can be as '
                  'wrong as dropping it too early.', 'true'),
                 ('Refusing “call me Ken” is extra '
                  'polite.',
                  'false — it refuses a small gift, '
                  'warmly offered'),
                 ('Writing follows the same register as '
                  'the corridor.',
                  'false — writing is one step more '
                  'formal'),
                 ('Introductions stay formal even in relaxed offices.', 'true'),
                 ('The only way to learn the line is to '
                  'cross it.',
                  'false — listen thirty seconds; the '
                  'floor says it')])),
],

writing=[
 dict(title='The who-is-who card', genre='reference card',
      rubric='Write the six-line card a new starter gets '
             'on day one: who is who.',
      how='Name, title, team for four people, then the two '
          'short forms a starter meets first, opened.',
      fig=F.form_annotated('THE CARD, LINE BY LINE', 'SIX '
            'LINES',
            [('The manager', 'Omar Haddad — team lead, '
              'purchasing'),
             ('The one of a kind', 'Ingrid Olsen — the '
              'office manager'),
             ('The neighbour team', 'Felix Berg — '
              'accountant, accounts'),
             ('The head', 'Ms Tanaka — head of the '
              'department'),
             ('The letters', 'PO stands for purchase '
              'order'),
             ('More letters', 'GRN stands for goods '
              'received note')],
            callouts=[(1, 'the only one takes the'),
                      (4, 'every short form opened, not '
                          'assumed')]),
      fig_cap='Six lines that replace a month of nodding. '
              'The letters are opened before they can '
              'close.',
      model=['Omar Haddad is your team lead — one of '
             'three.',
             'Ingrid Olsen is the office manager; the '
             'calendar is hers.',
             'Felix Berg is an accountant — numbers '
             'questions go to him.',
             'Ms Tanaka is the head of the department: '
             'family name and title.',
             'PO stands for purchase order — your own '
             'paper.',
             'GRN stands for goods received note — the '
             'warehouse’s paper.'],
      scaffold=['Your manager', 'The one-of-a-kind jobs',
                'The neighbour you will need', 'The '
                'head, with the name rule', 'Two short '
                'forms, opened'],
      checklist=['every person had name, title and team',
                 'a and the followed the one-of-many '
                 'rule',
                 'both short forms were opened with '
                 'stands for',
                 'a stranger could use the card '
                 'alone']),
 dict(title='The introduction email', genre='email',
      rubric='Write the four-line email that introduces a '
             'new colleague to the team.',
      how='Subject line, who she is — name, title, team — '
          'one human line, and where to find her.',
      fig=F.contrast('TWO INTRODUCTION EMAILS',
            'THE THIN ONE', ['Subject: new starter',
                             'Priya starts today.',
                             'Make her welcome.'],
            'THE WORKING ONE', ['Subject: Priya Nair '
                                'joins purchasing',
                                'Priya Nair is our new '
                                'buyer, in Omar’s '
                                'team.',
                                'She has just moved to '
                                'the city — coffee '
                                'recommendations '
                                'welcome.',
                                'She sits by the '
                                'printer; say hello '
                                'today.'],
            'a name with no handles', 'a person the '
            'floor can greet, place and find'),
      fig_cap='Both emails are kind. Only one gives the '
              'floor something to hold.',
      model=['Subject: Priya Nair joins purchasing.',
             'Priya Nair is our new buyer, in Omar '
             'Haddad’s team.',
             'She has just moved to the city — coffee '
             'recommendations welcome.',
             'She sits by the printer. Say hello '
             'today.'],
      scaffold=['The subject with name and team', 'Name, '
                'title, team in one line', 'One human '
                'line', 'Where to find her'],
      checklist=['the subject named her and her team',
                 'the title line used is a correctly',
                 'one human line invited real hellos',
                 'the floor knows where she sits']),
 dict(title='The letters list', genre='pocket lines',
      rubric='Write your own letters list: three short '
             'forms from any world you know, opened.',
      how='School, work, games, transport — any letters. '
          'Each line: the letters, stands for, and one '
          'use.',
      fig=F.mini_table('THE POCKET LINES',
            ['The letters', 'Opened'],
            [['PO', 'stands for purchase order — the '
              'paper that asks'],
             ['GRN', 'stands for goods received note — '
              'the paper that confirms'],
             ['FAO', 'stands for “for the attention '
              'of” — the aiming line'],
             ['the rule under them', 'ask on day one; '
              'ten seconds beats a month']],
            highlight=[3]),
      fig_cap='Three letters opened per line. The rule '
              'under them is the real content.',
      model=['PO stands for purchase order — the paper '
             'that asks for goods.',
             'FAO stands for “for the attention of” — it '
             'aims a letter at a person.',
             'HR stands for human resources — the team '
             'that holds the contracts.'],
      scaffold=['Letters from this unit', 'Letters from '
                'your own work or school', 'Letters '
                'from anywhere in your life'],
      checklist=['each line used stands for',
                 'each line added one real use',
                 'at least one came from your own '
                 'world',
                 'you could say each line aloud in ten '
                 'seconds']),
],

review_intro='Five activities, one for each skill. None of '
             'them repeats a task you have already done: '
             'the terms are the same, the sentences are '
             'new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='The four names, rebuilt',
   kind='order', rubric='Put the five naming moves in the '
                        'order a newcomer should learn '
                        'them.',
   how='Then say why the titles come before the short '
       'forms.',
   example='The first names of your own team.  —  1',
   bank=['warmth', 'sorting', 'the map', 'the letters'],
   bank_head='What each kind of name gives',
   pics=['badge', 'star', 'person', 'book'],
   pairs=[('The first names of your own team.', '1'),
          ('The job titles — who to ask for what.', '2'),
          ('The teams — who belongs where.', '3'),
          ('The one-of-a-kind jobs, with the.', '4'),
          ('The short forms, opened one by one.', '5')],
   fig=F.step_sequence('THE NAMES, IN ORDER',
     ['Your team’s first names.', 'The titles.',
      'The teams.', 'The the-jobs.', 'The letters.'],
     stop_points=[1],
     note='The marked move is the titles — the sorting '
          'layer the whole floor runs on.'),
   fig_cap='Five moves, once they are in the right '
           'order.'),
 dict(skill='listening', title='Four small things from '
                               '5.3',
   kind='choice', rubric='Listen to 5.3 once more and '
                         'circle a, b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part '
       '5.',
   example='Carlos worked in   a) sales   b) the '
           'warehouse   c) accounts.   Answer: b',
   bank=['the papers', 'the nodding', 'the driver', 'the '
         'present day'],
   bank_head='The four small things to listen for this '
             'time',
   pics=['form', 'person', 'van', 'tick'],
   pairs=[('GRN was on   a) some papers   b) every single '
           'paper   c) the lift', 'b'),
          ('Carlos compares himself to   a) a stone   b) a postman who cannot open the letters   c) a '
           'driver', 'b'),
          ('The old driver said:   a) read the manual   '
           'b) son, ask me anything   c) wait a '
           'month', 'b'),
          ('Priya’s own letters, PO, stand for   a) post '
           'office   b) purchase order   c) '
           'nothing', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'where the letters appeared'],
      ['the shame', 'what Carlos compares himself '
       'to'],
      ['the relief', 'the old driver’s exact '
       'words']]),
   fig_cap='The same story, listened to for different '
           'things.'),
 dict(skill='speaking', title='The visitor with three '
                              'needs',
   rubric='Route one visitor to three right people, by '
          'title, in three minutes.',
   how='Student B is the visitor: a price question, a '
       'broken screen, a holiday form. You name the '
       'right person for each — title, name, team. Then '
       'swap.',
   model=[('Visitor', 'First: is this price right?'),
          ('You', 'A price goes to a buyer — Priya '
           'Nair, in purchasing.'),
          ('Visitor', 'My screen died this morning.'),
          ('You', 'That is IT — ask for Lena, second '
           'floor.'),
          ('Visitor', 'And who holds holiday forms?'),
          ('You', 'HR. It stands for human resources — '
           'end of the corridor.')],
   checklist=['each need found a title before a name',
              'each answer carried name, title or team',
              'one short form was opened on the way',
              'no answer said “somebody somewhere”'],
   fig=F.conversation('THREE NEEDS, THREE DOORS',
     dict(name='You', role='routing by title', skin='4',
          hair='black', style='tied', tunic='teal'),
     dict(name='The visitor', role='three questions in '
          'one visit', skin='5', hair='black',
          style='short', tunic='plum'),
     [('R', 'Is this price right?'),
      ('L', 'A price goes to a buyer — Priya, in '
            'purchasing.'),
      ('R', 'And my dead screen?'),
      ('L', 'IT, second floor. Ask for Lena.')],
     note='Titles are the address system: the need finds '
          'the title, the title finds the person.'),
   fig_cap='The routing test: three needs, three right '
           'doors, no “someone”.'),
 dict(skill='writing', title='The one-line introduction',
   rubric='Write the one line that introduces you — name, '
          'what you are, where you belong.',
   how='Your real life or an invented job. One sentence, '
       'with is a or is the in it.',
   model=['I am Priya Nair — a buyer at Northgate, in '
          'Omar Haddad’s team.'],
   scaffold=['Your name', 'What you are: a … / the …',
             'Where you belong'],
   checklist=['one sentence carried all three parts',
              'a or the matched one-of-many or '
              'one-of-a-kind',
              'a stranger could place you from it',
              'it fitted in one breath'],
   fig=F.mini_table('THE ONE LINE',
     ['Part', 'Why it is there'],
     [['the name', 'who you are'],
      ['is a / is the', 'what you are — counted '
       'honestly'],
      ['the team or place', 'where you belong on the '
       'map']],
     highlight=[1]),
   fig_cap='One line, three jobs. The a/the choice is '
           'the quiet skill in it.'),
 dict(skill='reading', title='Named or blur?',
   kind='sort', rubric='Sort the lines: write N for named '
                       'and B for blur.',
   columns=('N', 'B'),
   how='The test: could the person be found and thanked? '
       'Then name two of the blur lines.',
   example='Felix is an accountant, in accounts.  —  N',
   bank=['can be found', 'cannot be found', 'has a '
         'title', 'has only fog'],
   bank_head='What makes each line named or blur',
   pics=['badge', 'cross', 'tick', 'speech'],
   pairs=[('Felix is an accountant, in accounts.', 'N'),
          ('Some man handles that.', 'B'),
          ('Priya is the new buyer.', 'N'),
          ('Ask whoever does the numbers.', 'B'),
          ('Ms Tanaka is the head of the '
           'department.', 'N'),
          ('They deal with it somewhere upstairs.', 'B')],
   fig=F.contrast('NAMED AND BLUR',
     'NAMED', ['Felix, an accountant',
               'Priya, the new buyer',
               'Ms Tanaka, the head'],
     'BLUR', ['some guy',
              'whoever does the numbers',
              'somewhere upstairs'],
     'questions arrive and come back answered',
     'questions fall between desks'),
   fig_cap='Named people can be asked and thanked. Blur '
           'cannot. Sort them fast, every time.'),
],

fluency=dict(
  title='The floor’s people, three times',
  rubric='Introduce the whole floor out loud, with three '
         'different partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same people every '
      'time. Nothing new goes in.',
  content=['Priya is a buyer — the new one. She belongs '
           'to purchasing.',
           'Omar is a team lead, one of three.',
           'Ingrid is the office manager — the only '
           'one.',
           'Felix is an accountant; the numbers live '
           'with him.',
           'Ms Tanaka is the head of the department.',
           'And PO stands for purchase order — our own '
           'paper.'],
  words=['the job title', 'the team', 'the manager',
         'the colleague', 'to be called', 'to belong '
         'to', 'to introduce', 'to stand for'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can name a whole floor: jobs with is a and '
        'is the, teams with belongs to, rooms with is '
        'called, and every set of letters opened with '
        'stands for.',
  ask='Which person fell out first when you spoke faster '
      '— and what does a newcomer lose when that one '
      'goes?',
  icons=['badge', 'person', 'star', 'book']),

cases_intro='Three short cases from real floors. Each one '
            'can be answered in more than one way. Work in '
            'threes. Say what you would do, and give a '
            'reason every time. The words you need are '
            'under each case.',
cases=[
 dict(tier='B', title='The title nobody understands',
  situation=['A colleague’s email signs off: Strategic '
             'Alignment Facilitator. You have read it '
             'four times. You have a question that might '
             'be his — or might not, because you cannot '
             'tell what he does.',
             'Asking “what do you actually do?” feels '
             'dangerous. Not asking means guessing with '
             'your question.'],
  who=['Priya Nair'],
  facts=['Big titles often hide ordinary, useful '
         'jobs.',
         'The kind question exists: what does your week '
         'actually look like?',
         'People love explaining their real work.',
         'A question sent to the wrong title falls '
         'between desks.'],
  question='How do you find out what he does — kindly?',
  questions=['Why does “what do you actually do?” sound '
             'dangerous, and is it?',
             'What makes the week question kinder than '
             'the title question?',
             'What do you do with your real question '
             'meanwhile?'],
  words=['the job title', 'to be called', 'the '
         'colleague', 'to introduce'],
  language=[('Asking past the title', ['I keep seeing '
                                       'your title and '
                                       'wondering — what '
                                       'does your week '
                                       'actually look '
                                       'like?',
                                       'I want to send '
                                       'questions to the '
                                       'right door.']),
            ('Placing your question', ['Then this one is '
                                       'yours, I think — '
                                       'may I send it?',
                                       'And if not, '
                                       'whose door '
                                       'should it '
                                       'knock on?'])],
  how='In threes. Five minutes. One person holds the '
      'big title and a perfectly ordinary job under '
      'it.',
  point='You can ask past any title with the week '
        'question — kind, flattering, and always '
        'answered — and then place your real question '
        'on the right desk, or ask whose desk it '
        'belongs on.',
  ask='Say the week question out loud, and the follow-up '
      'that places your question.',
  note='The title in this case is not a joke about its '
       'owner. Big titles are given, not chosen — the '
       'person under one is usually relieved to be '
       'asked.',
  icons=['badge', 'speech', 'door', 'tick']),
 dict(tier='C', title='The first name, one day early',
  situation=['Friday coffee. Ms Tanaka, relaxed, tells a '
             'story about her first job. On Monday '
             'morning, in a full meeting, you answer her '
             'with: “I agree with Keiko.” The room goes '
             'one degree cooler.',
             'Nobody says anything at all. The meeting moves on without a pause. The one cold degree stays in the room.'],
  who=['Priya Nair'],
  facts=['Friday’s warm hour did not move Monday’s line.',
         'Nobody corrected you, which means you must '
         'correct yourself.',
         'Over-apologising makes a small slip into a '
         'big event.',
         'The repair is one small step of distance, not a speech.'],
  question='How do you repair a name used one day '
           'early?',
  questions=['What exactly changed between Friday and '
             'Monday?',
             'Why is a long sorry speech worse than the slip itself?',
             'What does the next sentence to Ms Tanaka '
             'sound like?'],
  words=['the manager', 'the first name', 'the family '
         'name', 'to introduce'],
  language=[('The quiet repair', ['Returning to Ms '
                                  'Tanaka in the very '
                                  'next sentence, '
                                  'without comment.',
                                  'As Ms Tanaka said '
                                  'earlier — I think '
                                  'the numbers support '
                                  'it.']),
            ('If it needs words', ['One line, '
                                   'privately: I was a '
                                   'day early with your '
                                   'first name — thank '
                                   'you for letting it '
                                   'pass.'])],
  how='In threes. Five minutes. Ms Tanaka never mentions '
      'it; the repair must work without her help.',
  point='You can repair an early first name by walking '
        'it back quietly — the title returns in your '
        'next sentence, no speech attached — and the '
        'one-line private word is there if the air '
        'needs it.',
  ask='Say the next-sentence repair out loud, and the '
      'one private line you would keep in reserve.',
  note='The room cooled one degree, not ten. The case '
       'is about matching the repair to the slip — '
       'small, quiet, done.',
  icons=['person', 'balance', 'speech', 'tick']),
 dict(tier='C', title='The letters you are expected to '
                      'know',
  situation=['Your third week. In a fast meeting, Ms '
             'Tanaka says: “Priya, where are we on the '
             'Brightwell PO?” Every face turns to you. '
             'You know the Brightwell order — but in '
             'this second, PO is two letters from a '
             'wall.',
             'Six people are waiting. The clock is '
             'loud.'],
  who=['Priya Nair', 'Ms Tanaka'],
  facts=['Asking in the meeting costs ten seconds of '
         'six people’s time.',
         'Guessing wrong in a meeting costs far more, '
         'later.',
         'The letters can be opened in the question '
         'itself: the PO — the purchase order?',
         'Afterwards beats never; the meeting beats '
         'the month.'],
  question='Ask now, guess, or ask after?',
  questions=['What does a wrong guess cost, and when '
             'does the cost arrive?',
             'How can the asking be folded into the answer?',
             'When is “after the meeting” good enough — '
             'and when is it the nodding month again?'],
  words=['to stand for', 'the team', 'the manager',
         'the colleague'],
  language=[('Opening it in passing', ['The Brightwell '
                                      'PO — the '
                                      'purchase order? '
                                      'Confirmed '
                                      'Tuesday; '
                                      'delivery is '
                                      'Friday.',
                                      'One breath: the '
                                      'check and the '
                                      'answer '
                                      'together.']),
            ('The honest stop', ['Quick check — PO '
                                 'stands for purchase '
                                 'order? Then: '
                                 'confirmed Tuesday.',
                                 'Ten seconds, once, '
                                 'and never '
                                 'again.'])],
  how='In threes. Five minutes. The meeting is fast but '
      'not unkind; the clock pressure is real.',
  point='You can open letters in passing — the PO, the purchase order? — folding the check into your answer, and when that fails, the honest '
        'ten-second stop still beats a wrong guess by '
        'a week of unwinding.',
  ask='Say the in-passing version out loud, then the honest-stop version. Feel the difference in '
      'cost.',
  note='This is Carlos’s GRN story, pressed into one meeting. The month and the ten seconds '
       'are the same choice at different speeds.',
  icons=['book', 'clock', 'speech', 'tick']),
],

end_fig_title='THE PEOPLE, IN ONE PICTURE',
end_fig_steps=['The four names: first name for the desk, '
               'full name for the work, title for the '
               'sorting, team for the map.',
               'The grammar of the chart: many take a; '
               'the only one takes the.',
               'The given names: the room is called the '
               'fish tank; the team is called HR.',
               'The letters, always opened: what does it '
               'stand for? Ten seconds beats a month.',
               'The introduction: may I introduce Priya '
               'Nair, our new buyer.',
               'The rule under it all: titles sort the '
               'floor; the kind question opens the '
               'person.'],
end_fig_note='Six lines. If you only remember one, '
             'remember: ask about the letters on day one '
             '— nobody is born knowing GRN.',
end_fig_cap='The whole of Unit 2 on one page.',

p1_recap=['You have met the four working names, and the '
          'job each one does.',
          'You have met the idea under it all: titles '
          'sort the floor; questions open the people.'],
p1_ask='Which of the three warm-up questions was hardest '
       'to answer in English?',
p1_icons=['badge', 'person', 'star', 'book'],
p2_recap=['Eight terms you can now use: the job title, '
          'the team, the manager, the colleague, to be '
          'called, to belong to, to introduce, to stand '
          'for.',
          'Ten sentences that name a whole floor and '
          'open its letters.'],
p2_ask='Which three of the eight terms would you need to '
       'introduce one colleague?',
p3_recap=['You have gone from knowing a term when you '
          'see it to using it yourself.',
          'Every term in this part comes back in the '
          'listening, so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at '
       'the page.',
p4_recap=['Is a for one of many; is the for one of a '
          'kind; is called for the given names.',
          'The plurals carry the floor: one person, two '
          'people.'],
p4_ask='Name three people you know by job — one is a, '
       'one is the, one is called something.',
p10_recap=['You can introduce anybody: name, title, team '
           '— and open any letters on the way.',
           'You can write the who-is-who card, the '
           'introduction email, and the letters list.',
           'Unit 3 opens the email itself — where these '
           'names head every message.'],
p10_ask='Introduce the person next to you to the class: '
        'name, a real or invented title, and a team.',
)

for _i, _pt in enumerate([
    'You now know the people of the floor — and which '
    'job takes a, and which takes the.',
    'You now know what a title tells you, what it '
    'hides, and the kind question that opens it.',
    'You now know the cost of nodding and the price of '
    'asking: a month against ten seconds.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What order does Ingrid teach '\
                           'the people in?'
U['listening'][1]['ask'] = 'Say the kind question — and '\
                           'the warning about big '\
                           'titles.'
U['listening'][2]['ask'] = 'What does GRN stand for, and '\
                           'how long did the asking '\
                           'take?'

for _i, _pt in enumerate([
    'You can introduce four people with the a/the line '
    'held all the way.',
    'You can turn any blur into named, placed people.',
    'You can route a stranger by title and open the '
    'letters on the way.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'Titles are the sorting names: they turn a crowd '
    'into doors with signs.',
    'Names create owners; “someone” creates silence.',
    'The name line moves by country and company; '
    'listening finds it in thirty seconds.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The who-is-who card replaces a month of nodding.',
    'The introduction email gives the floor something '
    'to hold.',
    'The letters list opens three walls, ten seconds '
    'each.']):
    U['writing'][_i]['point'] = _pt
