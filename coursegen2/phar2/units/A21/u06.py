# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=6,
level='A2.1',
allow=['bare', 'bet', 'boundary', 'patience'],
title='We Do Not Have It Today',
strap='CEFR A2.1  ·  Grammar: we do not have, and can offers — we '
      'can order it in  ·  The medicine is not on the shelf, and the '
      'kind no comes with choices',
threads={'domain': ['the delivery', 'the other pharmacy', 'the '
                    'promise'],
         'function': ['saying the no plainly', 'laying out the '
                      'choices', 'making a promise you can keep']},
can_do=['say we do not have it today, plainly and kindly',
        'offer the real choices with can: we can order it in',
        'make a promise with a time you can stand behind',
        'put a medicine by for a person, and let them know',
        'send nobody away with only a no'],
recycles='Unit 1’s true times and Unit 3’s honest reading. The sign '
         'promised; now the shelf is empty, and the words must still '
         'be true.',
prepares='Unit 7, where the telephone chases what is missing, and '
         'Unit 10, where today’s no is about rules, not shelves.',

warm=['A shop does not have what you came for. What did the good '
      'shops say to you, and what did the bad ones say?',
      'A no with nothing after it feels like a door closing. What '
      'can come after a no to keep the door open?',
      'Why is a promise about tomorrow dangerous — and when is it '
      'safe to make one?'],
warm_fig=F.mini_table('THE KIND NO, STEP BY STEP',
    ['Step', 'What you say'],
    [['the fact', 'we do not have it today — said plainly'],
     ['the reason', 'the delivery comes tomorrow morning'],
     ['the choices', 'we can order it in, or try the other '
      'pharmacy'],
     ['the promise', 'a time you can stand behind: after ten'],
     ['the door', 'we will let you know the moment it '
      'arrives']],
    highlight=[2]),
warm_fig_cap='Five steps. The choices are the heart of it: nobody '
             'leaves with only a no.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE EMPTY SHELF',
    [('the delivery','van'),('the other pharmacy','door'),
     ('the promise','tick'),('to offer','send'),
     ('to put by','shelfunit')], cols=5,
    note='Five words. You will say a whole kind no with them by the '
         'end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five steps of the kind no: the fact, '
             'the reason, the choices, the promise, and the open '
             'door.',

preview_intro='Everything in this unit uses these eight terms and '
              'these ten sentences. Read this page first. Say each '
              'term out loud. Then come back to this page whenever a '
              'task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 6',
set_fig_cap='The eight terms you will be able to use by the end of '
            'this unit.',
set=[
 dict(term='the delivery', pos='noun', thread='domain',
      definition='the van that brings new medicines, usually each '
                 'morning',
      example='The delivery comes tomorrow before ten.',
      collocation='the morning delivery  ·  on the next delivery', recycle=[7, 10]),
 dict(term='the other pharmacy', pos='noun', thread='domain',
      definition='the pharmacy nearby that may have what we do not',
      example='We can phone the other pharmacy for you.',
      collocation='try the other pharmacy  ·  phone the other '
                  'pharmacy', recycle=[7, 9]),
 dict(term='the promise', pos='noun', thread='domain',
      definition='a time or an action you can truly stand behind',
      example='Make no promise the delivery cannot keep.',
      collocation='a safe promise  ·  keep the promise', recycle=[8, 10]),
 dict(term='the choice', pos='noun', thread='domain',
      definition='one of the real ways forward you lay out',
      example='Give the person the choices, and let them choose.',
      collocation='two choices  ·  the person’s choice', recycle=[8, 9]),
 dict(term='to run out', pos='verb', thread='function',
      definition='to have no more left on the shelf',
      example='We have run out of the small size.',
      collocation='run out of it  ·  nearly run out', recycle=[7, 9]),
 dict(term='to offer', pos='verb', thread='function',
      definition='to say what you can do, with can',
      example='Offer what is real: we can order it in.',
      collocation='offer a choice  ·  offer to phone', recycle=[7, 10]),
 dict(term='to put by', pos='verb', thread='function',
      definition='to keep one back for a person, with their name on '
                 'it',
      example='I can put one by for you from the delivery.',
      collocation='put one by  ·  put by with your name', recycle=[8, 10]),
 dict(term='to let know', pos='verb', thread='function',
      definition='to tell the person the moment something changes',
      example='We will let you know when it arrives.',
      collocation='let you know  ·  let them know by phone', recycle=[9, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go '
         'on.',
receptive=[
 dict(term='out of stock', definition='not on the shelf today',
      example='Out of stock is a fact, not a failure.'),
 dict(term='in stock', definition='on the shelf, ready to supply',
      example='The other pharmacy has it in stock.'),
 dict(term='the wholesaler', definition='the company with the van that '
      'brings the deliveries',
      example='The wholesaler delivers every morning but Sunday.'),
 dict(term='the next van', definition='the delivery after this '
      'one',
      example='It can be here on the next van.'),
 dict(term='to order it in', definition='to ask the wholesaler to '
      'send it',
      example='We can order it in today for tomorrow.'),
 dict(term='the name on it', definition='the person’s name on the '
      'put-by medicine',
      example='Your name is on it; nobody else can take it.'),
 dict(term='plainly', definition='clearly and simply, without '
      'hiding',
      example='Say the no plainly, then the choices.'),
 dict(term='the moment it arrives', definition='as soon as the '
      'delivery brings it',
      example='We will phone you the moment it arrives.'),
 dict(term='nothing after it', definition='a no with no choice and '
      'no door',
      example='A no with nothing after it closes the door.'),
 dict(term='to stand behind', definition='to be able to keep what '
      'you said',
      example='Promise only what you can stand behind.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They say a kind no and send nobody '
               'away with nothing.',
phrases=[
 ('Saying the fact',
  ['I am sorry — we do not have it today.',
   'We have run out of that one this week.']),
 ('Laying out the choices',
  ['We can order it in for tomorrow morning.',
   'Or we can phone the other pharmacy for you now.']),
 ('Making the safe promise',
  ['The delivery comes before ten — it can be here after ten.',
   'I can put one by with your name on it.']),
 ('Keeping the door open',
  ['We will let you know the moment it arrives.',
   'Is tomorrow after ten all right for you?']),
],
phrase_note='We do not have carries the fact; can carries every '
            'choice. The promise takes a time you can stand behind '
            '— the delivery’s time, not a hope.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the kind-no table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the delivery', 'the van that brings new medicines'),
         ('the other pharmacy', 'the pharmacy nearby that may '
          'have it'),
         ('the promise', 'a time you can truly stand behind'),
         ('to run out', 'to have no more left on the shelf'),
         ('to put by', 'to keep one back with a name on it'),
         ('to let know', 'to tell the person the moment it '
          'changes')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='The delivery comes tomorrow before ten.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ comes tomorrow before ten.', 'delivery'),
             ('We can phone the ____________ ____________ for '
              'you.', 'other pharmacy'),
             ('Make no ____________ the delivery cannot '
              'keep.', 'promise'),
             ('Give the person the ____________s, and let them '
              'choose.', 'choice'),
             ('We have ____________ ____________ of the small '
              'size.', 'run out'),
             ('____________ what is real: we can order it '
              'in.', 'Offer'),
             ('I can ____________ one ____________ for you from '
              'the delivery.', 'put … by'),
             ('We will ____________ you ____________ when it '
              'arrives.', 'let … know')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one '
             'that does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='the delivery / the promise / the choice / to offer  '
              '—  to offer is a verb, the others are nouns',
      bank=['a thing or place', 'something you do', 'a time '
            'word', 'a promise word'],
      bank_head='The four groups these words fall into',
      pics=['van', 'send', 'clock', 'tick'],
      pairs=[('the delivery / the promise / the choice / to '
              'offer', 'to offer'),
             ('to run out / to offer / to put by / the other '
              'pharmacy', 'the other pharmacy'),
             ('tomorrow / after ten / the moment it arrives / '
              'the wholesaler', 'the wholesaler'),
             ('keep / stand behind / let know / run out', 'run out'),
             ('in stock / out of stock / on the next van / the '
              'choice', 'the choice')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the morning delivery',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('the morning ____________', 'delivery'),
             ('phone the ____________ pharmacy', 'other'),
             ('keep the ____________', 'promise'),
             ('put one ____________', 'by'),
             ('let you ____________', 'know'),
             ('run ____________ of it', 'out')]),
 dict(kind='short', rubric='Say these out loud to your partner. '
                           'Then write them.',
      example='Say the fact.  (I am sorry — we do not have it '
              'today.)',
      how='Use the sentences from the preview page. Then, in your '
          'own words, say a kind no for a thing your own shop or '
          'school ran out of.',
      pairs=[('Say the fact.',
              'I am sorry — we do not have it today.'),
             ('Give the first choice.',
              'We can order it in for tomorrow morning.'),
             ('Give the second choice.',
              'Or we can phone the other pharmacy for you '
              'now.'),
             ('Make the safe promise.',
              'The delivery comes before ten — it can be here '
              'after ten.'),
             ('Put one by.',
              'I can put one by with your name on it.'),
             ('Keep the door open.',
              'We will let you know the moment it '
              'arrives.')]),
],

g_point='we do not have, and offers with can',
g_source='the kind-no sentences on the preview page',
g_rule=['The fact takes do not: we do not have it today.',
        'He and she take does not: the wholesaler does not deliver '
        'on Sunday.',
        'Every choice takes can: we can order it in.',
        'The offer question turns can round: can I put one by for '
        'you?',
        'Short answers keep the shape: no, we do not; yes, we '
        'can.'],
g_mnemonic_title='FOUR SHAPES OF THE KIND NO',
g_mnemonic=[('we do not have …', 'the fact, said plainly',
             'We do not have it today.', 'cross'),
            ('we can …', 'a real choice',
             'We can order it in for tomorrow.', 'tick'),
            ('can I …?', 'the offer as a question',
             'Can I put one by for you?', 'book'),
            ('we will …', 'the open door',
             'We will let you know the moment it arrives.', 'send')],
g_mnemonic_cap='The fact, the choice, the offer, and the open door: '
               'four shapes carry any empty shelf.',
g_mnemonic_note='If you only learn one thing, learn that can comes '
                'straight after the no — the choices are what make '
                'the no kind.',
g_fig=('TWO WAYS TO SAY AN EMPTY SHELF', 'THE CLOSED DOOR',
       ['No, we do not have it.',
        'Try somewhere else.',
        'Maybe next week.',
        'Next, please.'],
       'THE OPEN DOOR',
       ['We do not have it today — the delivery comes at ten.',
        'We can order it in, or phone the other pharmacy.',
        'I can put one by with your name on it.',
        'We will let you know the moment it arrives.'],
       'a no with nothing after it', 'a no with three doors in '
       'it'),
g_fig_cap='The same empty shelf, said two ways. Only one sends the '
          'person away with a plan.',
g_tasks=[
 dict(kind='gap', rubric='Write do not, does not, or can.',
      example='We ____________ have it today.  →  do not',
      pairs=[('We ____________ have it today.', 'do not'),
             ('The wholesaler ____________ deliver on '
              'Sunday.', 'does not'),
             ('We ____________ order it in for tomorrow.', 'can'),
             ('She ____________ take that size.', 'does not'),
             ('____________ I put one by for you?', 'Can'),
             ('We ____________ phone the other pharmacy '
              'now.', 'can')]),
 dict(kind='short', rubric='Rewrite the closed-door line as an '
                           'open-door line.',
      example='No, we do not have it.  →  We do not have it today — '
              'and we can order it in for tomorrow.',
      pairs=[('No, we do not have it.',
              'We do not have it today — and we can order it in '
              'for tomorrow.'),
             ('Try somewhere else.',
              'We can phone the other pharmacy for you now.'),
             ('Maybe next week.',
              'The delivery comes tomorrow before ten.'),
             ('Come back later.',
              'I can put one by with your name on it.'),
             ('That is all I can do.',
              'We will let you know the moment it arrives.'),
             ('Next, please.',
              'Is tomorrow after ten all right for you?')]),
 dict(kind='short', rubric='Answer from the kind-no table at the '
                           'start of this unit.',
      example='What comes first?  (the fact, said plainly)',
      pairs=[('What comes first?', 'the fact, said plainly'),
             ('What comes straight after the fact?', 'the reason '
              '— the delivery comes tomorrow'),
             ('What is the heart of the kind no?', 'the choices '
              '— nobody leaves with only a no'),
             ('What makes a promise safe?', 'a time you can '
              'stand behind'),
             ('What keeps the door open?', 'we will let you know '
              'the moment it arrives'),
             ('Who chooses between the choices?', 'the person, '
              'not the counter')]),
 dict(kind='gap', rubric='Find what is wrong in each line and write '
                         'the right word.',
      example='We does not have it today.  →  do',
      pairs=[('We does not have it today.', 'do'),
             ('The wholesaler do not deliver on Sunday.', 'does'),
             ('We can to order it in.', 'order'),
             ('I can put one by for she.', 'her'),
             ('Promise the time you hope for.', 'can stand '
              'behind'),
             ('A no with nothing after it opens the door.', 'closes')]),
],

listen_intro='Three recordings. Each one is short. Do the task '
             'before you listen, then the task while you listen, '
             'then the task after. The transcripts are at the back '
             'of this book, but do not read them first.',
listening=[
 dict(title='An empty shelf, said whole', genre='counter '
            'exchange',
      what='Grace telling Mrs Abadi the medicine is out, with the '
           'choices and a safe promise',
      speakers=['Grace Mensah', 'Mrs Abadi'],
      conv_lines=[('L', 'I am sorry — we do not have it '
                        'today.'),
                  ('R', 'Oh no. I take it every day.'),
                  ('L', 'Two choices. We can order it in for '
                        'tomorrow.'),
                  ('R', 'And the other?'),
                  ('L', 'We can phone the other pharmacy '
                        'now.'),
                  ('R', 'Tomorrow is fine — put one by for '
                        'me.')],
      conv_note='Six turns: the fact, the worry, the choices, '
                'the choosing.',
      conv_cap='A whole kind no, ending in a plan the person '
               'chose.',
      fig=F.step_sequence('THE KIND NO, MOVE BY MOVE',
            ['The fact: we do not have it today.',
             'The reason: the delivery comes before ten.',
             'The choices: order it in, or phone the other '
             'pharmacy.',
             'The person chooses.',
             'The promise and the door: put by, and we will '
             'let you know.'],
            note='Five moves. Listen for who makes the choice.'),
      fig_cap='The shape of the kind no, before you hear it.',
      script=[('Mrs Abadi', 'Just my usual one, please, '
               'Grace.'),
              ('Grace', 'Let me check the shelf for you.'),
              ('Grace', 'I am sorry — we do not have it '
               'today.'),
              ('Mrs Abadi', 'Oh no. I take it every day, you '
               'know.'),
              ('Grace', 'I know. How many days do you have '
               'left at home?'),
              ('Mrs Abadi', 'Three days, I think. Maybe '
               'four.'),
              ('Grace', 'Good — then we have time. Two '
               'choices.'),
              ('Grace', 'We can order it in. The delivery '
               'comes tomorrow before ten.'),
              ('Mrs Abadi', 'And the second choice?'),
              ('Grace', 'We can phone the other pharmacy '
               'now. They may have it today.'),
              ('Mrs Abadi', 'Tomorrow is fine, if it is '
               'sure.'),
              ('Grace', 'The van comes every morning. After '
               'ten is a safe time.'),
              ('Mrs Abadi', 'Then order it in, please.'),
              ('Grace', 'Done. And I will put one by with '
               'your name on it.'),
              ('Mrs Abadi', 'So nobody else takes it.'),
              ('Grace', 'Nobody else. We will let you know '
               'the moment it arrives.'),
              ('Mrs Abadi', 'And if the van is late '
               'tomorrow?'),
              ('Grace', 'Then we phone you first, before '
               'you set out.'),
              ('Mrs Abadi', 'So I never travel for '
               'nothing.'),
              ('Grace', 'That is the idea. After ten is '
               'still the safe time.'),
              ('Mrs Abadi', 'You make an empty shelf feel '
               'very small, Grace.'),
              ('Grace', 'That is the whole job on days like '
               'this.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose who makes the '
                 'choice.',
          how='Use the move-by-move figure. Decide, then '
              'listen.',
          example='The choice is made by   a) Grace   b) Mrs Abadi '
                  '  c) the wholesaler.   Answer: b',
          bank=['the fact', 'the choices', 'the promise', 'the '
                'door'],
          bank_head='The moves of the kind no',
          pics=['cross', 'tick', 'clock', 'send'],
          pairs=[('Mrs Abadi has medicine at home for   a) no '
                  'days   b) three or four days   c) two '
                  'weeks', 'b'),
                 ('The delivery comes   a) tonight   b) tomorrow '
                  'before ten   c) next week', 'b'),
                 ('Grace puts one by with   a) a note   b) her '
                  'name on it   c) no mark', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Let me check the shelf for you.',
               pairs=[('How many days do you have left at '
                       '____________?', 'home'),
                      ('Good — then we have ____________.', 'time'),
                      ('The delivery comes tomorrow before '
                       '____________.', 'ten'),
                      ('They may have it ____________.', 'today'),
                      ('And I will put one by with your '
                       '____________ on it.', 'name'),
                      ('You make an empty shelf feel very '
                       '____________.', 'small')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does Grace ask before the choices?  '
                       '(how many days are left at home)',
               pairs=[('What does Grace ask before the '
                       'choices?',
                       'how many days Mrs Abadi has left at '
                       'home'),
                      ('Why does that question matter?',
                       'it shows whether there is time to '
                       'wait'),
                      ('What are the two choices?',
                       'order it in for tomorrow, or phone the '
                       'other pharmacy'),
                      ('Who decides between them?',
                       'Mrs Abadi — the person, not the '
                       'counter'),
                      ('What two things close the visit?',
                       'one put by with her name, and we will '
                       'let you know')])),
 dict(title='Why the no needs choices', genre='colleague '
            'coaching',
      what='Petra teaching Rosa the three parts of the kind no, '
           'and the promise rule',
      speakers=['Petra Horakova', 'Rosa Almeida'],
      conv_lines=[('L', 'A no with nothing after it closes a '
                        'door.'),
                  ('R', 'So the choices come straight '
                        'after.'),
                  ('L', 'Fact, choices, promise. In that '
                        'order.'),
                  ('R', 'And the promise?'),
                  ('L', 'Only a time the delivery can keep. '
                        'Never a hope.'),
                  ('R', 'Promise the van, not the wish.')],
      conv_cap='Fact, choices, promise — and the rule that keeps '
               'promises true.',
      fig=F.mini_table('THE THREE PARTS, AND THE RULE',
            ['Part', 'What it does'],
            [['the fact', 'tells the truth at once, with no '
              'hiding'],
             ['the choices', 'turns the no into two or three '
              'doors'],
             ['the promise', 'gives a time the delivery can '
              'keep'],
             ['the rule', 'promise the van, not the wish'],
             ['the door', 'we will let you know — it never '
              'closes']],
            highlight=[3]),
      fig_cap='Three parts and one rule. The rule is what makes '
              'tomorrow’s words still true.',
      script=[('Rosa', 'Why do you always give choices '
               'after a no?'),
              ('Rosa', 'The shelf is empty either way.'),
              ('Petra', 'Because the person is not asking '
               'about the shelf.'),
              ('Petra', 'They are asking: what happens to me '
               'now?'),
              ('Rosa', 'And a bare no does not answer '
               'that.'),
              ('Petra', 'A bare no says: that is your '
               'problem.'),
              ('Petra', 'The choices say: it is ours.'),
              ('Rosa', 'So the order is fact, then choices.'),
              ('Petra', 'Fact first, always. No hiding, no '
               'long sorry story.'),
              ('Petra', 'Then two real choices. Order it in, '
               'or the other pharmacy.'),
              ('Rosa', 'Why two? Why not just the best '
               'one?'),
              ('Petra', 'Because choosing gives the person '
               'their day back.'),
              ('Petra', 'They lost the medicine. They should '
               'not lose the choice too.'),
              ('Rosa', 'And then the promise.'),
              ('Petra', 'The promise is the dangerous part. '
               'Say it carefully.'),
              ('Rosa', 'Why dangerous?'),
              ('Petra', 'Because hope talks. “It should come '
               'tomorrow.” “It usually does.”'),
              ('Petra', 'Promise only the van. The van comes '
               'before ten. That is real.'),
              ('Rosa', 'Promise the van, not the wish.'),
              ('Petra', 'And if the van fails, we phone '
               'them first.'),
              ('Petra', 'The door never closes.'),
              ('Rosa', 'Fact, choices, promise, door.'),
              ('Petra', 'Four small things.'),
              ('Petra', 'They are the difference between a '
               'bad day and a bad pharmacy.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the person is '
                 'really asking.',
          how='Use the three-parts table. Decide, then listen.',
          example='The person is asking   a) about the shelf   b) '
                  'what happens to me now   c) about the van.   '
                  'Answer: b',
          bank=['the fact', 'the choices', 'the promise', 'the '
                'rule'],
          bank_head='The parts of the kind no',
          pics=['cross', 'tick', 'clock', 'balance'],
          pairs=[('A bare no says   a) it is ours   b) that is '
                  'your problem   c) come back', 'b'),
                 ('The choices give the person back   a) their '
                  'money   b) their choice   c) their '
                  'medicine', 'b'),
                 ('The promise rule is: promise   a) the wish   '
                  'b) the van   c) nothing', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Because the person is not asking about '
                       'the shelf.',
               pairs=[('They are asking: what happens to me '
                       '____________?', 'now'),
                      ('A bare no says: that is your '
                       '____________.', 'problem'),
                      ('Because choosing gives the person '
                       'their day ____________.', 'back'),
                      ('The promise is the ____________ '
                       'part.', 'dangerous'),
                      ('Promise only the ____________.', 'van'),
                      ('And if the van fails, we phone them '
                       '____________.', 'first')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is the person really asking?  (what '
                       'happens to me now?)',
               pairs=[('What is the person really asking?',
                       'what happens to me now?'),
                      ('What does a bare no say?',
                       'that is your problem'),
                      ('Why two choices and not one?',
                       'choosing gives the person their day '
                       'back'),
                      ('Why is the promise dangerous?',
                       'hope talks — “it should come '
                       'tomorrow”'),
                      ('What happens if the van fails?',
                       'we phone them first; the door never '
                       'closes')])),
 dict(title='The morning the van was late', genre='told '
            'experience',
      what='Samir telling the story of a failed delivery, and '
           'what the first phone calls did',
      speakers=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'One morning the van did not come at '
                        'ten.'),
                  ('R', 'And people had been promised '
                        'ten.'),
                  ('L', 'Six people. All promised “after '
                        'ten”.'),
                  ('R', 'So what did you do at five past '
                        'ten?'),
                  ('L', 'We phoned all six, before they set '
                        'out.'),
                  ('R', 'The door stayed open.')],
      conv_cap='A failed promise, caught by six phone calls '
               'before it broke.',
      fig=F.contrast('ONE LATE VAN, TWO MORNINGS',
            'WAIT AND HOPE', ['The van is late; say '
                              'nothing.',
                              'Six people arrive after '
                              'ten.',
                              'Six people hear a second '
                              'no.',
                              'The promise is now worth '
                              'nothing.'],
            'PHONE FIRST', ['The van is late; phone all '
                            'six now.',
                            'Nobody sets out for '
                            'nothing.',
                            'The new time is a new, true '
                            'promise.',
                            'The promise is worth more '
                            'than before.'],
            'a broken promise, found at the counter', 'a promise fixed, sent ahead'),
      fig_cap='The same late van, two mornings. Phoning first '
              'turns a broken promise into a kept one.',
      script=[('Rosa', 'Tell me about the morning the van '
               'was late. Grace mentioned it.'),
              ('Samir', 'Last winter. Snow on the roads, '
               'and the van stuck in it.'),
              ('Rosa', 'How many people were waiting on '
               'that delivery?'),
              ('Samir', 'Six had medicines put by. All '
               'promised “after ten”.'),
              ('Rosa', 'And at ten there was no van.'),
              ('Samir', 'At five past ten, Petra made the '
               'call.'),
              ('Rosa', 'To the wholesaler?'),
              ('Samir', 'First to the wholesaler. New time: '
               'two o’clock.'),
              ('Samir', 'Then to all six people, one by '
               'one.'),
              ('Rosa', 'Before they set out.'),
              ('Samir', 'That was the point. Nobody walks '
               'through snow for a second no.'),
              ('Rosa', 'What did you say on the phone?'),
              ('Samir', 'The van is late — snow. The new '
               'time is two o’clock.'),
              ('Samir', 'Your medicine is still put by, '
               'your name still on it.'),
              ('Rosa', 'And they were angry?'),
              ('Samir', 'One was cross for a minute. Five '
               'thanked us for phoning.'),
              ('Rosa', 'Because the promise broke, but you '
               'caught it.'),
              ('Samir', 'A promise that breaks quietly '
               'kills trust.'),
              ('Samir', 'A promise that phones first can '
               'grow it.'),
              ('Rosa', 'And the one who was cross?'),
              ('Samir', 'He came at two, and his medicine '
               'was ready.'),
              ('Samir', 'His name was on it, as promised.'),
              ('Samir', 'He has come back every month '
               'since.'),
              ('Rosa', 'So the door never closes.'),
              ('Samir', 'Not while we hold the phone, '
               'no.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what saved the '
                 'morning.',
          how='Look at the two-mornings figure. Decide, then '
              'listen.',
          example='The morning was saved by   a) the van   b) '
                  'phoning first   c) luck.   Answer: b',
          bank=['the snow', 'the six people', 'the calls',
                'the new time'],
          bank_head='The four pieces of the story',
          pics=['van', 'person', 'phone', 'clock'],
          pairs=[('The van was late because of   a) snow   b) a '
                  'strike   c) a mistake', 'a'),
                 ('The people put by numbered   a) two   b) six '
                  '  c) ten', 'b'),
                 ('The new time was   a) noon   b) two o’clock '
                  '  c) the next day', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Last winter. Snow on the roads.',
               pairs=[('All promised “after '
                       '____________”.', 'ten'),
                      ('At five past ten, Petra made the '
                       '____________.', 'call'),
                      ('Then to all six people, one by '
                       '____________.', 'one'),
                      ('Nobody walks through snow for a '
                       'second ____________.', 'no'),
                      ('Your medicine is still put by, your '
                       'name still on ____________.', 'it'),
                      ('A promise that breaks quietly kills '
                       '____________.', 'trust')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why was the van late?  (snow on the '
                       'roads)',
               pairs=[('Why was the van late?',
                       'snow on the roads'),
                      ('What was the first call, and the '
                       'next six?',
                       'the wholesaler for a new time, then '
                       'the six people'),
                      ('Why phone before they set out?',
                       'nobody should walk through snow for a '
                       'second no'),
                      ('How did the six people take it?',
                       'one cross for a minute; five thanked '
                       'the pharmacy'),
                      ('What kills trust, and what grows '
                       'it?',
                       'a promise that breaks quietly kills '
                       'it; one that phones first grows '
                       'it')])),
],

speaking=[
 dict(title='The kind no, said whole', genre='scripted model',
      rubric='Say a whole kind no: fact, reason, choices, '
             'promise, door.',
      how='Work in pairs. Read the model twice. Then close the '
          'book and say the kind no for your partner’s card in '
          'your own words.',
      model=[('You', 'I am sorry — we do not have it today.'),
             ('You', 'The delivery comes tomorrow before '
              'ten.'),
             ('You', 'We can order it in, or phone the other '
              'pharmacy now.'),
             ('Person', 'Tomorrow is fine.'),
             ('You', 'Then I will put one by with your name on '
              'it.'),
             ('You', 'And we will let you know the moment it '
              'arrives.')],
      conv=['Grace Mensah', 'Mrs Abadi'],
      conv_lines=[('L', 'We can order it in, or phone the '
                        'other pharmacy.'),
                  ('R', 'Tomorrow is fine, if it is sure.'),
                  ('L', 'The van comes before ten. After ten '
                        'is safe.'),
                  ('R', 'Then put one by for me.')],
      frame=[['Change this', 'To this'],
             ['tomorrow before ten', 'your card’s delivery '
              'time'],
             ['order it in', 'your card’s first choice'],
             ['the other pharmacy', 'your card’s second '
              'choice'],
             ['put one by', 'your own promise']],
      fig=F.phrase_box('THE KIND NO, IN FIVE LINES', [
          ('Fact', ['I am sorry — we do not have it today.']),
          ('Reason', ['The delivery comes tomorrow before '
                      'ten.']),
          ('Choices', ['We can order it in, or phone the other '
                       'pharmacy.']),
          ('Promise', ['I will put one by with your name on '
                       'it.']),
          ('Door', ['We will let you know the moment it '
                    'arrives.'])]),
      fig_cap='A whole kind no in five spoken lines, ending with '
              'an open door.',
      checklist=['the fact came first, plainly',
                 'two real choices were offered with can',
                 'the person made the choice, not you',
                 'the promise was a time the van can keep']),
 dict(title='The closed door, opened', genre='register shift',
      rubric='A partner says the closed-door lines; you open each '
             'one with a can.',
      how='Your partner reads the closed column from the grammar '
          'figure. You answer each line with a choice or a '
          'promise. Then swap.',
      model=[('Partner', 'No, we do not have it.'),
             ('You', 'We do not have it today — and we can '
              'order it in for tomorrow.'),
             ('Partner', 'Try somewhere else.'),
             ('You', 'We can phone the other pharmacy for you '
              'now.'),
             ('Partner', 'Maybe next week.'),
             ('You', 'The delivery comes tomorrow before '
              'ten.')],
      frame=[['Change this', 'To this'],
             ['no, full stop', 'the no plus a can'],
             ['somewhere else', 'we phone them for you'],
             ['maybe', 'the van’s real time'],
             ['come back later', 'put by, with a name on '
              'it']],
      fig=F.contrast('THE SAME SHELF, TWO VOICES',
            'CLOSED', ['No, we do not have it.',
                       'Try somewhere else.',
                       'Maybe next week.'],
            'OPEN', ['We do not have it — and we can order it '
                     'in.',
                     'We can phone the other pharmacy for '
                     'you.',
                     'The van comes tomorrow before ten.'],
            'the person leaves with nothing', 'the person '
            'leaves with a plan'),
      fig_cap='Every closed line has an open answer. The can is the '
              'hinge of the door.',
      checklist=['every closed line got an open answer',
                 'can appeared in every answer',
                 'no promise went past what the van can keep',
                 'the voice stayed warm at speed']),
 dict(title='Empty shelves from the cards', genre='role-play '
            'with a task',
      rubric='Run a kind no from a card — and keep the promise '
             'safe when the person pushes for more.',
      how='Student A plays the person, who pushes: “can you be '
          'sure?” Student B holds the line: promise the van, '
          'not the wish. Then swap.',
      model=[('You', 'We do not have it today. The delivery '
              'comes before ten tomorrow.'),
             ('Person', 'Can you promise it will be here at '
              'ten?'),
             ('You', 'I can promise the van comes before '
              'ten.'),
             ('You', 'After ten is a safe time to come in.'),
             ('Person', 'And if the van is late?'),
             ('You', 'Then we phone you first, before you set '
              'out.')],
      conv=['Rosa Almeida', 'Mr Novak'],
      conv_lines=[('L', 'After ten is a safe time to '
                        'come in.'),
                  ('R', 'Can you be completely sure?'),
                  ('L', 'I can promise the van, not the '
                        'weather.'),
                  ('R', 'And if it is late, you phone me. '
                        'Good.')],
      cards=[dict(who='Person card 1', brief='Your usual '
                  'medicine is out. You have five days left at '
                  'home, but you are a worrier: you push for a '
                  'promise of “exactly ten o’clock”. The '
                  'student promises the van’s real time and '
                  'the phone-first rule, nothing more.'),
             dict(who='Person card 2', brief='You need it '
                  'sooner than tomorrow. The student offers '
                  'the other-pharmacy call now — and if that '
                  'fails, brings the pharmacist in to decide '
                  'what else can be done.')],
      fig=F.step_sequence('WHEN THE PERSON PUSHES THE PROMISE',
            ['Hear the worry under the push.',
             'Say what you can promise: the van’s time.',
             'Say what you cannot: the weather, the roads.',
             'Add the phone-first rule: we call you before '
             'you set out.',
             'If they need more than the van can give, bring '
             'the pharmacist in.'],
            stop_points=[4],
            note='The marked step is the boundary: what can be '
                 'done past the shelf and the van is the '
                 'pharmacist’s to decide.'),
      fig_cap='Five moves when a promise is pushed. The promise '
              'bends to the truth, never past it.',
      checklist=['the worry was heard, not argued with',
                 'the promise stayed at the van’s real time',
                 'the phone-first rule was offered',
                 'anything more than the shelf went to the pharmacist']),
],

reading=[
 dict(title='Why the no comes with choices',
      genre='textbook extract',
      fig=F.mini_table('WHAT EACH PART OF THE KIND NO DOES',
            ['Part', 'What it does'],
            [['the fact, first', 'tells the truth before '
              'anything else'],
             ['the reason', 'shows the no is about a shelf, '
              'not about them'],
             ['the choices', 'turns one closed door into two '
              'open ones'],
             ['the safe promise', 'gives a time that will '
              'still be true tomorrow'],
             ['the open door', 'keeps the pharmacy holding '
              'the problem']],
            highlight=[2]),
      fig_cap='Five parts, one job: nobody leaves an empty shelf '
              'with empty hands.',
      pre=dict(rubric='Look at the table. Find two things before '
                      'you read.',
               how='Thirty seconds. Do not read every word '
                   'yet.',
               items=['Which part turns one closed door into '
                      'two open ones?',
                      'What does the open door keep the '
                      'pharmacy doing?']),
      text=[
       'Every pharmacy runs out of something, every week. The '
       'van is late. The maker is short. A sudden cold '
       'empties a shelf in two days. The empty shelf is '
       'normal. What is not normal is the sentence after we '
       'do not have it. That sentence separates pharmacies.',
       'Think about what the person hears in a bare no. They '
       'did not ask about your shelf. Under the words, they '
       'asked: what happens to me now? A no with nothing '
       'after it answers: that is your problem. The person '
       'walks out with the whole weight. They must find '
       'another pharmacy. They must start again as a '
       'stranger.',
       'The kind no moves that weight. The fact comes first, '
       'plainly: we do not have it today. No long sorry '
       'story. Then the reason, in one line: the delivery '
       'comes tomorrow before ten. The reason matters. It '
       'shows the no is about a shelf and a van — not about '
       'the person.',
       'Then the heart: the choices. We can order it in. We '
       'can phone the other pharmacy for you now. Two doors, '
       'offered with can. The person — not the counter — '
       'picks one. Choosing is the one thing the person can '
       'still do. So the kind no hands the choosing back.',
       'Last, the promise and the door. The promise takes '
       'the van’s real time, never a hope: after ten is '
       'safe, because the van comes before ten. Then one is '
       'put by with their name on it. We will let you know '
       'the moment it arrives. From that moment the pharmacy '
       'holds the problem, not the person. The shelf stays '
       'empty, but the person is carried.',
       'So learn the five parts in order: fact, reason, '
       'choices, promise, door. Say them on every empty '
       'shelf. The shops people love are not the ones '
       'that never run out. '
       'They are the ones that run out well.'],
      source=('Where an item is unavailable, staff offer '
              'alternatives such as ordering in or signposting, '
              'and give realistic timescales.',
              'Common pharmacy practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is normal, every week?  (the empty '
                       'shelf)',
               pairs=[('What is normal, every week?',
                       'the empty shelf — every pharmacy runs '
                       'out'),
                      ('What is the person really asking?',
                       'what happens to me now?'),
                      ('What does a bare no answer?',
                       'that is your problem'),
                      ('Why does the reason matter?',
                       'it shows the no is about a shelf, not the person'),
                      ('Why hand the choosing back?',
                       'choosing is the one thing the person '
                       'can still do'),
                      ('Who holds the problem after the kind '
                       'no?',
                       'the pharmacy, not the person')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why does the fact come first?  (the truth '
                       'before anything else)',
               pairs=[('Why does the fact come first?',
                       'the truth comes before anything else, '
                       'with no hiding'),
                      ('Why two choices instead of the best '
                       'one?',
                       'the person keeps the choosing'),
                      ('Why must the promise take the van’s '
                       'time?',
                       'so tomorrow’s words are still true'),
                      ('What separates pharmacies?',
                       'not running out — running out '
                       'well')])),
 dict(title='One empty shelf, two counters', genre='annotated '
            'scene',
      fig=F.contrast('THE SAME EMPTY SHELF, TWICE',
            'COUNTER ONE', ['“No, we do not have it.”',
                            'The person asks where to try.',
                            '“Maybe the big one in town.”',
                            'The person leaves, carrying '
                            'everything.'],
            'COUNTER TWO', ['“We do not have it today — the '
                            'van comes at ten tomorrow.”',
                            '“We can order it in, or phone '
                            'the other pharmacy now.”',
                            'The person picks tomorrow; one '
                            'is put by.',
                            'The person leaves, carrying '
                            'nothing.'],
            'the problem walks out with them', 'the problem '
            'stays behind the counter'),
      fig_cap='The same shelf at two counters. The difference is '
              'who carries the problem home.',
      pre=dict(rubric='Look at the two counters. Find three '
                      'things.',
               how='Twenty seconds. You will read about each '
                   'one next.',
               items=['what each counter says first',
                      'who carries the problem at each',
                      'what “maybe the big one in town” '
                      'really offers']),
      text=[
       'Here is one empty shelf, met at two counters. The '
       'medicine is the same. The van is the same. Both '
       'assistants are sorry. The difference is a handful of '
       'sentences — and who carries the problem home.',
       'Counter one is honest and bare. No, we do not have '
       'it. The person asks where to try. Maybe the big one '
       'in town, says the counter. That sounds like help and '
       'is really nothing. Nobody phones. Nobody checks. The '
       'person leaves with a guess, a bus ride, and the real '
       'chance of a second no at the other end. The counter '
       'said nothing unkind. It just did nothing, politely.',
       'Counter two says the same fact and then keeps '
       'talking. The van comes at ten tomorrow. We can '
       'order it in — or we can phone the other pharmacy '
       'right now, so you do not travel for nothing. One '
       'phone call from behind the counter does the work of '
       'the person’s bus ride and hour. If the answer there '
       'is yes, the person goes with a sure answer, not a '
       'guess. If it is no, tomorrow’s van is ordered and '
       'one is put by.',
       'Look at what moved between the two counters. Not '
       'the medicine — neither counter has it. What moved '
       'is the work. At counter one, the person does the '
       'phoning, the travelling and the worrying. At '
       'counter two, the pharmacy does it. The pharmacy has '
       'tools the person does not have: the numbers, the '
       'put-by shelf, and a promise people believe.',
       'So the kind no is not extra politeness. It is the '
       'day’s real work, moved to the right side of the '
       'counter. The pharmacy can do in four minutes what '
       'costs the person an afternoon. Say the fact, and '
       'then keep talking. Offer the call. Offer the van. '
       'Put one by. The medicine is missing either way. The '
       'only question is who carries the missing.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the difference between the '
                       'counters?  (a handful of sentences)',
               pairs=[('What is the difference between the '
                       'counters?',
                       'a handful of sentences — and who '
                       'carries the problem'),
                      ('What is “maybe the big one in town”?',
                       'it sounds like help and is really nothing'),
                      ('What does counter two’s phone call '
                       'replace?',
                       'the person’s bus ride, hour, and possible second no'),
                      ('What actually moved between the '
                       'counters?',
                       'the work — not the medicine'),
                      ('What tools does the pharmacy have '
                       'that the person does not?',
                       'the numbers, the put-by shelf, and a promise people believe'),
                      ('What is the only question when a '
                       'shelf fails?',
                       'who carries the missing')])},
      post=dict(kind='short', rubric='What is missing? Write what '
                                     'counter two does instead.',
               example='“Maybe the big one in town.”  (we can '
                       'phone the other pharmacy for you '
                       'now)',
               pairs=[('“Maybe the big one in town.”',
                       'we can phone the other pharmacy for '
                       'you now'),
                      ('“The person leaves with a guess.”',
                       'the person leaves with a sure answer or a put-by'),
                      ('“Nobody phones. Nobody checks.”',
                       'one call from behind the counter '
                       'does the person’s afternoon'),
                      ('“The problem walks out with them.”',
                       'the problem stays behind the '
                       'counter')])),
 dict(title='The promise that must not break', genre='explainer',
      fig=F.step_sequence('HOW A PROMISE STAYS TRUE',
            ['Promise the van, not the wish: its real time '
             'only.',
             'Add room: the van comes before ten, so say '
             '“after ten”.',
             'Write the person’s name on what is put by.',
             'If the van fails, phone first — before they set '
             'out.',
             'Never let a promise break quietly.'],
            note='Five habits that keep tomorrow’s words true. '
                 'The last one is the one people remember.'),
      fig_cap='A promise is a thing you will have to stand '
              'behind tomorrow. Build it to survive.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with how shops in your own country '
                   'handle a promise that fails.',
               items=['When did a broken promise cost a shop '
                      'your trust?',
                      'What could they have done when it '
                      'broke?']),
      text=[
       'The most dangerous sentence on an empty-shelf day is '
       'not the no. It is the promise that follows the no. '
       'The no is about today, and today is known. The '
       'promise is about tomorrow. Tomorrow belongs to vans, '
       'roads and weather.',
       'The first rule is the one Petra gives every new '
       'starter: promise the van, not the wish. Hope has a '
       'voice, and it is a friendly one: it should be here '
       'by nine; it usually comes early. But the person '
       'builds their morning on them. They come at nine. '
       'The van comes at ten. The pharmacy broke its word '
       'without touching the medicine.',
       'So the safe promise starts from a fact: the van '
       'comes before ten. Then it adds room: come after '
       'ten, and it will be waiting. The room is not '
       'weakness. It is the difference between a promise '
       'and a bet. A person told “by nine” who waits an '
       'hour thinks the pharmacy is careless. A person told '
       '“after ten” thinks it is exact.',
       'The second rule covers the day the van truly fails. '
       'Some morning — snow, a breakdown — the fact itself '
       'will break. The rule is simple: phone first, before '
       'the person sets out. The pharmacy knows the van is '
       'late an hour before the person would find out. That '
       'hour is a gift. Used well, the broken fact becomes '
       'a kept promise. Because the real promise was never '
       '“ten o’clock”. It was: we are holding your problem, '
       'and you will never be surprised.',
       'A promise kept quietly earns a customer. A promise '
       'fixed loudly — phoned, explained — earns something '
       'better: a person who saw what the pharmacy does '
       'when things go wrong. So make few promises. Make '
       'them from the van’s real time, and leave room. Put '
       'names on things. And when the morning breaks the '
       'fact, reach for the phone before the person reaches '
       'for their coat.'],
      source=('Realistic timescales and proactive contact when '
              'supply fails are standard good practice in '
              'community pharmacy.',
              'Common pharmacy practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the most dangerous sentence?  '
                       '(the promise after the no)',
               pairs=[('What is the most dangerous sentence?',
                       'the promise that follows the no'),
                      ('What voice does hope have?',
                       'a friendly one — “it should be here '
                       'by nine”'),
                      ('What is the room in a promise?',
                       'the difference between a promise and '
                       'a bet'),
                      ('What is the rule when the van truly '
                       'fails?',
                       'phone first, before the person sets '
                       'out'),
                      ('What was the real promise all along?',
                       'we are holding your problem; you will '
                       'never be surprised'),
                      ('What does a loudly fixed promise '
                       'earn?',
                       'a person who saw what the pharmacy '
                       'does when things go wrong')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the promise-the-van idea in your own '
              'words.',
          example='The room in a promise is weakness.  —  false: '
                  'it is what makes it a promise, not a bet',
          bank=['the van', 'the room', 'phone first', 'the '
                'name'],
          bank_head='The four ideas of the reading',
          pics=['van', 'clock', 'phone', 'pen'],
          pairs=[('Hope’s sentences feel kind and cost nothing '
                  'today.', 'true'),
                 ('“By nine” and “after ten” describe '
                  'different vans.',
                  'false — the same van; only the room '
                  'differs'),
                 ('The pharmacy learns a van is late after '
                  'the person does.',
                  'false — a full hour before; that hour is a '
                  'gift'),
                 ('Phoning first can make a broken fact into '
                  'a kept promise.', 'true'),
                 ('The put-by shelf is mostly about '
                  'medicine.',
                  'false — it lets a worried person stop '
                  'thinking')])),
],

writing=[
 dict(title='The kind-no card', genre='script card',
      rubric='Write the five lines of the kind no on a card for '
             'a new starter.',
      how='One line per part: fact, reason, choices, promise, '
          'door.',
      fig=F.form_annotated('THE CARD, LINE BY LINE', 'FIVE '
            'LINES',
            [('Fact', 'I am sorry — we do not have it today'),
             ('Reason', 'the delivery comes tomorrow before '
              'ten'),
             ('Choices', 'we can order it in, or phone the '
              'other pharmacy'),
             ('Promise', 'put by, with your name on it — safe '
              'after ten'),
             ('Door', 'we will let you know the moment it '
              'arrives')],
            callouts=[(2, 'two choices, both with can'),
                      (3, 'the van’s real time, with room')]),
      fig_cap='Five lines on one card. The choices line is the '
              'one that makes the no kind.',
      model=['I am sorry — we do not have it today.',
             'The delivery comes tomorrow before ten.',
             'We can order it in, or phone the other pharmacy '
             'for you now.',
             'I can put one by with your name on it — safe '
             'after ten.',
             'We will let you know the moment it arrives.'],
      scaffold=['The fact', 'The reason', 'The two choices',
                'The safe promise', 'The open door'],
      checklist=['the fact came first, with no long story',
                 'both choices used can',
                 'the promise took the van’s time, with room',
                 'the door line ended the card']),
 dict(title='The put-by note', genre='note',
      rubric='Write the note that goes on a put-by medicine.',
      how='Four short lines: who it is for, what was promised, when it is safe to collect, and what happens if the '
          'van fails.',
      fig=F.contrast('TWO PUT-BY NOTES',
            'THE BARE NOTE', ['Abadi.',
                              'Came in asking.',
                              'Give when it arrives.'],
            'THE WORKING NOTE', ['Mrs M. Abadi — ordered in '
                                 '30 Nov.',
                                 'Promised: safe after ten, '
                                 '1 Dec.',
                                 'Phone 0770… the moment it '
                                 'arrives.',
                                 'If the van fails: phone '
                                 'FIRST, before ten.'],
            'a name and a hope', 'a promise anyone on the '
            'team can keep'),
      fig_cap='The working note lets any colleague keep your '
              'promise exactly.',
      model=['Mrs M. Abadi — ordered in, 30 November.',
             'Promised: safe to collect after ten, 1 '
             'December.',
             'Phone her the moment it arrives.',
             'If the van fails: phone first, before ten.'],
      scaffold=['Who it is for, and when ordered', 'What was '
                'promised', 'The let-know line', 'The '
                'van-fails line'],
      checklist=['the name and the order date were there',
                 'the promise was written as said',
                 'the let-know job was clear',
                 'the van-fails line said phone first']),
 dict(title='The sorry-it-is-late call', genre='pocket lines',
      rubric='Write the three sentences of the phone-first call '
             'for a late van.',
      how='Your own words: the fact and the new time, the '
          'promise said again, and the thanks.',
      fig=F.mini_table('THE POCKET LINES',
            ['Moment', 'The line'],
            [['the fact and new time', 'the van is late — the '
              'new time is two o’clock'],
             ['the promise again', 'your medicine is still put '
              'by, your name on it'],
             ['the thanks', 'thank you for your patience — '
              'see you after two'],
             ['the rule under them', 'phone before they set '
              'out, always']],
            highlight=[3]),
      fig_cap='Three spoken lines and one rule. The call costs '
              'a minute and saves the promise.',
      model=['Good morning — it is the pharmacy. The van is '
             'late today; the new time is two o’clock.',
             'Your medicine is still put by, with your name on '
             'it.',
             'Thank you for your patience — see you after '
             'two.'],
      scaffold=['The fact and the new time', 'The promise said again', 'The thanks with the new time'],
      checklist=['the call opened with the fact, not a sorry '
                 'story',
                 'the new time was exact',
                 'the put-by promise was said again',
                 'the call came before the person set out']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are '
             'the same, the sentences are new. Do them in order. '
             'They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The kind no, rebuilt',
   kind='order', rubric='Put the five parts of the kind no in '
                        'order.',
   how='Then say why the fact must come before the choices.',
   example='I am sorry — we do not have it today.  —  1',
   bank=['the fact', 'the reason', 'the choices', 'the '
         'promise', 'the door'],
   bank_head='The five parts these lines belong to',
   pics=['cross', 'van', 'tick', 'send'],
   pairs=[('I am sorry — we do not have it today.', '1'),
          ('The delivery comes tomorrow before ten.', '2'),
          ('We can order it in, or phone the other '
           'pharmacy.', '3'),
          ('I can put one by with your name on it.', '4'),
          ('We will let you know the moment it arrives.', '5')],
   fig=F.step_sequence('THE KIND NO, IN ORDER',
     ['Fact.', 'Reason.', 'Choices.', 'Promise.', 'Door.'],
     stop_points=[2],
     note='The marked part is the choices — the heart that '
          'turns a closed door into two open ones.'),
   fig_cap='Five parts, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and circle a, '
                         'b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part 5.',
   example='The story happened in   a) summer   b) winter   c) '
           'spring.   Answer: b',
   bank=['the season', 'the first call', 'the feelings', 'the '
         'last line'],
   bank_head='The four small things to listen for this time',
   pics=['calendar', 'phone', 'person', 'speech'],
   pairs=[('The first call went to   a) the six people   b) the '
           'wholesaler   c) the doctor', 'b'),
          ('Who made the first call?   a) Samir   b) Grace   c) '
           'Petra', 'c'),
          ('How many thanked the pharmacy?   a) one   b) five   '
           'c) six', 'b'),
          ('The door never closes while   a) the van runs   b) '
           'we hold the phone   c) the shelf is full', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'who was phoned first'],
      ['the rule', 'who made the call'],
      ['the moral', 'how many said thank you']]),
   fig_cap='The same story, listened to for different things.'),
 dict(skill='speaking', title='The person who needs it today',
   rubric='The medicine is out and the person cannot wait for '
          'tomorrow. Offer what the counter truly can — and '
          'bring the pharmacist in for the rest.',
   how='Student B plays the person, worried and in a hurry. '
       'Three minutes, then swap.',
   model=[('Person', 'Tomorrow is no good — I take the last '
           'one tonight.'),
          ('You', 'Then let us not wait. We can phone the '
           'other pharmacy right now.'),
          ('Person', 'And if they do not have it either?'),
          ('You', 'Then our pharmacist takes over — one '
           'moment, please.'),
          ('Person', 'So I will not just be sent away?'),
          ('You', 'Not from here. Someone holds this until it '
           'is solved.')],
   checklist=['the real urgency was heard first',
              'the now-choice came before the tomorrow-choice',
              'no advice was given about the medicine itself',
              'the pharmacist was brought in before the '
              'person ran out of road'],
   fig=F.conversation('THE NO THAT CANNOT WAIT',
     dict(name='You', role='offering the now-choices', skin='4',
          hair='black', style='short', tunic='teal'),
     dict(name='The person', role='out of medicine tonight', skin='2',
          hair='grey', style='short', tunic='plum'),
     [('R', 'Tomorrow is no good — I finish them tonight.'),
      ('L', 'Then we phone the other pharmacy right now.'),
      ('R', 'And if they are out too?'),
      ('L', 'Then our pharmacist takes over. One moment.')],
     note='When tomorrow is too late, the order of choices '
          'changes — and the pharmacist comes in early.'),
   fig_cap='The hardest empty shelf: the one that cannot wait '
           'for the van.'),
 dict(skill='writing', title='The order-book line',
   rubric='Write the one line that goes in the order book for '
          'Mrs Abadi’s medicine.',
   how='One line a colleague could use alone: what, who it is for, promised when, and the let-know job.',
   model=['Ordered in for Mrs M. Abadi — promised safe after '
          'ten, 1 Dec — put by on arrival and phone her.'],
   scaffold=['What, and who it is for', 'The promised time', 'The '
             'action on arrival'],
   checklist=['a colleague could keep the promise from this '
              'line alone',
              'the promised time matched what was said',
              'the on-arrival action was named',
              'the line fit in the book — one line'],
   fig=F.mini_table('THE ORDER-BOOK LINE',
     ['Part', 'Why it is there'],
     [['who it is for', 'the promise has an owner'],
      ['promised when', 'tomorrow’s colleague can repeat it '
       'exactly'],
      ['on arrival', 'put by and phone — the door stays '
       'open']],
     highlight=[1]),
   fig_cap='One line, three jobs. The promise must survive a '
           'change of shift.'),
 dict(skill='reading', title='Promise or hope?',
   kind='sort', rubric='Sort the sentences: write P for a safe '
                       'promise and H for hope wearing a '
                       'promise’s clothes.',
   columns=('P', 'H'),
   how='The test: can the van’s timetable keep it? Then turn '
       'two H sentences into P ones.',
   example='The van comes before ten; after ten is safe.  —  P',
   bank=['the van can keep it', 'only luck can keep it', 'has '
         'room in it', 'built on “usually”'],
   bank_head='What stands behind each sentence',
   pics=['van', 'cross', 'clock', 'tick'],
   pairs=[('The van comes before ten; after ten is safe.', 'P'),
          ('It should be here by nine.', 'H'),
          ('It usually comes early.', 'H'),
          ('I can put one by with your name on it.', 'P'),
          ('I am sure it will be fine.', 'H'),
          ('If the van is late, we phone you first.', 'P')],
   fig=F.contrast('PROMISE AND HOPE',
     'PROMISE', ['after ten is safe',
                 'put by, with your name on it',
                 'we phone you first if it fails'],
     'HOPE', ['should be here by nine',
              'usually comes early',
              'I am sure it will be fine'],
     'the van stands behind it', 'only luck stands behind '
     'it'),
   fig_cap='A promise has a van behind it. Hope has only '
           '“usually”. Sort them fast, every time.'),
],

fluency=dict(
  title='The kind no, three times',
  rubric='Say the whole kind no out loud, with three different '
         'partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same kind no every time. '
      'Nothing new goes in.',
  content=['I am sorry — we do not have it today.',
           'The delivery comes tomorrow before ten.',
           'We can order it in, or phone the other pharmacy for '
           'you now.',
           'I can put one by with your name on it.',
           'After ten is a safe time to come in.',
           'We will let you know the moment it arrives.'],
  words=['the delivery', 'the other pharmacy', 'the promise',
         'the choice', 'to run out', 'to offer', 'to put by',
         'to let know'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can say a whole kind no: the fact first, two '
        'choices with can, a promise the van can keep, and a '
        'door that never closes.',
  ask='Which part fell out first when you spoke faster — and '
      'what does the person lose when that part goes?',
  icons=['cross', 'van', 'tick', 'send']),

cases_intro='Three short cases from real counters. Each one can be '
            'answered in more than one way. Work in threes. Say '
            'what you would do, and give a reason every time. The '
            'words you need are under each case.',
cases=[
 dict(tier='B', title='The Friday evening shelf',
  situation=['Half past five on a Friday. A regular’s repeat '
             'medicine is out, the next delivery is Monday '
             'morning, and the person has two days of tablets '
             'left at home — enough for the weekend, and nothing more.',
             'Grace must build a kind no where the van is two '
             'days away, not one.'],
  who=['Grace Mensah'],
  facts=['The next van comes Monday before ten.',
         'The person has exactly the weekend covered at home.',
         'The other pharmacy is open until six tonight.',
         'Whether anything more can be done is the '
         'pharmacist’s call.'],
  question='What does the kind no look like when the gap is '
           'two days?',
  questions=['Why does “how many days do you have left?” come '
             'first?',
             'Which choice moves to the front on a Friday '
             'evening?',
             'When does the pharmacist come in, and why '
             'early?'],
  words=['the delivery', 'the other pharmacy', 'to run out',
         'to offer', 'the choice'],
  language=[('Measuring the gap', ['How many days do you have '
                                   'at home?',
                                   'The next van is Monday — '
                                   'that is the gap we are '
                                   'working with.']),
            ('Moving the choices', ['The other pharmacy is '
                                    'open until six — we can '
                                    'phone them now.',
                                    'And I will tell our '
                                    'pharmacist — two days is '
                                    'her kind of question.'])],
  how='In threes. Five minutes. One person is the clock at '
      'half past five; the phone call must beat it.',
  point='You can resize the kind no to the real gap: measure '
        'the days first, move the now-choice to the front when '
        'the van is far, and bring the pharmacist in early when '
        'the weekend is thin.',
  ask='Say the measuring question, and the choice you offer '
      'first on a Friday evening.',
  note='Nothing has gone wrong yet — the person is covered. '
       'The case is about not letting a thin weekend become '
       'Monday’s emergency.',
  icons=['calendar', 'phone', 'van', 'tick'],
  guidance=('Common practice', 'Supply gaps are assessed '
            'against the patient’s remaining supply, with '
            'referral to the pharmacist where cover is '
            'short',
            'Common pharmacy practice, 2025–2026.')),
 dict(tier='C', title='The person who asks what to take '
                      'instead',
  situation=['The medicine is out until tomorrow, the kind no '
             'is said, and then comes the question: “What can '
             'I take instead, just for tonight?” The shelf '
             'behind Rosa is full of medicines that are, in '
             'fact, in stock.',
             'Rosa can offer vans, phone calls and put-bys — '
             'and must not offer medicines.'],
  who=['Rosa Almeida'],
  facts=['The question sounds small and is a weighing '
         'question.',
         'What can replace a medicine is the pharmacist’s '
         'decision.',
         'The kind no’s choices are about supply, never about '
         'treatment.',
         'The pharmacist is in the building and can answer '
         'now.'],
  question='How does Rosa refuse the instead-question and still '
           'hold the person?',
  questions=['Why is “just for tonight” still a weighing '
             'question?',
             'What is the difference between supply choices '
             'and treatment choices?',
             'How does the door line change when the '
             'pharmacist takes over?'],
  words=['to offer', 'the choice', 'the promise', 'to let '
         'know', 'the other pharmacy'],
  language=[('Holding the boundary', ['That is a question for '
                                      'our pharmacist, not '
                                      'for me.',
                                      'My choices are vans '
                                      'and phone calls — hers '
                                      'are medicines.']),
            ('Keeping the warmth', ['It is a good question — '
                                    'let me bring her now.',
                                    'You will leave with an '
                                    'answer, not with a '
                                    'no.'])],
  how='In threes. Five minutes. The person is tired, and the full shelf behind the counter is close; the boundary must hold warmly.',
  point='You can keep the kind no’s choices on the supply side '
        '— vans, calls, put-bys — and hand every '
        'instead-question to the pharmacist, with the person '
        'still warm and still held.',
  ask='Say the boundary sentence, and the warm line that goes '
      'with it.',
  note='The person is not asking for anything wrong. The case '
       'is about which counter the question belongs to — '
       'recycling Unit 4’s door, on a harder day.',
  icons=['cross', 'person', 'door', 'tick']),
 dict(tier='C', title='The promise somebody else made',
  situation=['A man arrives at nine, cross and certain: “The '
             'other assistant promised it would be here at '
             'nine.” The van is not due until ten. Whoever '
             'said nine — and nobody can check now — the '
             'person built their morning on it.',
             'Grace must fix a promise she did not make, with no word against a colleague she cannot ask.'],
  who=['Grace Mensah'],
  facts=['The van’s real time is ten, and it has not failed.',
         'The man heard nine, from somebody, and believed it.',
         'A word against the colleague fixes nothing and costs much.',
         'The put-by with his name on it is real and '
         'waiting.'],
  question='How is a promise put right when it was wrong from the start?',
  questions=['Why does it not matter, right now, who said '
             'nine?',
             'What can Grace offer the man for the hour he '
             'has lost?',
             'What does the team fix later, so nine never '
             'happens again?'],
  words=['the promise', 'the delivery', 'to put by', 'to let '
         'know', 'to stand behind'],
  language=[('Putting it right now', ['You were told nine, and I am '
                                'sorry — the van comes at '
                                'ten.',
                                'Your medicine is put by; '
                                'your name is on it.']),
            ('Offering the hour back', ['We can phone you the '
                                        'moment it arrives — '
                                        'no second trip '
                                        'wasted.',
                                        'Later, we will look at how that nine '
                                        'happened.'])],
  how='In threes. Five minutes. The man starts cross; the fix must work without one word against the colleague.',
  point='You can fix a wrong promise by owning it as the '
        'pharmacy’s — sorry, the real time is ten, your '
        'medicine is safe — and offering the lost hour back '
        'with a phone call, while the team fixes the cause '
        'later.',
  ask='Say the put-right sentence, and the offer that gives him '
      'his hour back.',
  note='The case never finds out who said nine — on purpose. '
       'The counter speaks for the pharmacy, and the pharmacy '
       'has one voice.',
  icons=['clock', 'person', 'phone', 'tick']),
],

end_fig_title='THE KIND NO, IN ONE PICTURE',
end_fig_steps=['The fact first: we do not have it today — '
               'plainly, with no hiding.',
               'The reason: a shelf and a van, not the person.',
               'The choices, with can: order it in, or phone the '
               'other pharmacy.',
               'The promise: the van’s real time, with room — '
               'and a name on what is put by.',
               'The door: we will let you know the moment it '
               'arrives.',
               'The rule under it all: promise the van, not the '
               'wish — and phone first when it fails.'],
end_fig_note='Six lines. If you only remember one, remember: '
             'nobody leaves with only a no — the choices are what '
             'make it kind.',
end_fig_cap='The whole of Unit 6 on one page.',

p1_recap=['You have met the five parts of the kind no, and the '
          'promise rule that keeps tomorrow true.',
          'You have met the idea under it all: the shelf stays '
          'empty, but the person is carried.'],
p1_ask='Which of the three warm-up questions was hardest to '
       'answer in English?',
p1_icons=['cross', 'van', 'tick', 'send'],
p2_recap=['Eight terms you can now use: the delivery, the other '
          'pharmacy, the promise, the choice, to run out, to '
          'offer, to put by, to let know.',
          'Ten sentences that say a kind no and send nobody away '
          'with nothing.'],
p2_ask='Which three of the eight terms would you need for one '
       'empty shelf?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, '
          'so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p4_recap=['We do not have carries the fact; can carries every '
          'choice.',
          'The offer question turns can round: can I put one by '
          'for you?'],
p4_ask='Tell the person next to you about something your home '
       'does not have — and offer two choices with can.',
p10_recap=['You can say the kind no whole: fact, reason, '
           'choices, promise, door.',
           'You can write the card, the put-by note, and the '
           'phone-first call.',
           'Unit 7 picks up the telephone — the tool that went after the gaps and fixed the promises all through this unit.'],
p10_ask='Say the kind no to the person next to you for a thing '
        'that ran out this week, ending with the open door.',
)

for _i, _pt in enumerate([
    'You now know the whole kind no at a real counter — and who '
    'makes the choice.',
    'You now know the three parts and the rule: promise the '
    'van, not the wish.',
    'You now know what phone-first does: it turns a broken '
    'promise into a kept one.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What does Grace ask before the '\
                           'choices, and who chooses?'
U['listening'][1]['ask'] = 'What is the person really asking, '\
                           'and what answers it?'
U['listening'][2]['ask'] = 'What did the six phone calls save, '\
                           'and when were they made?'

for _i, _pt in enumerate([
    'You can say the kind no in five lines, ending with an open '
    'door.',
    'You can open every closed-door line with a can.',
    'You can hold a pushed promise at the van’s real time, and '
    'bring the pharmacist in past it.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The kind no moves the weight: the shelf stays empty, but '
    'the person is carried.',
    'What moves between the two counters is the work — and the '
    'pharmacy has the tools for it.',
    'Promise the van, not the wish — and when the van fails, '
    'phone before the person sets out.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The kind-no card holds five lines, and the choices line '
    'is the heart.',
    'The put-by note lets any colleague keep your promise '
    'exactly.',
    'The phone-first call costs a minute and saves the '
    'promise.']):
    U['writing'][_i]['point'] = _pt
