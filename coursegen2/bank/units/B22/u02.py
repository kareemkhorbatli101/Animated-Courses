# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=2,
level='B2.2',
allow=['counterparty', 'concession', 'fallback', 'mandate', 'walk-away'],
title='Across the Table',
strap='CEFR B2.2  ·  Grammar: conditionals for offers and limits  ·  What '
      'you can give, what is not yours to give, and the line you were sent '
      'in with',
threads={'domain': ['the counterparty', 'the term sheet', 'the mandate'],
         'function': ['making an offer with a condition on it',
                      'refusing without ending the conversation',
                      'writing up what was agreed']},
can_do=['state a position and the reason behind it, in one sentence',
        'make an offer with a condition attached, using the right '
        'conditional',
        'concede a point without conceding the principle under it',
        'say that something is outside your mandate without sounding '
        'powerless',
        'write up what was agreed so that neither side can read it two '
        'ways'],
recycles='Unit 1, where you answered an institution’s questions in writing. '
         'Now the same institution is in the room and expects answers in '
         'real time.',
prepares='Unit 3, where what you agreed at the table has to be approved by '
         'people who were not in the room.',

warm=['You are sent to a meeting with a list of what you may agree to. What '
      'is the list actually for: you, or the people who wrote it?',
      'A counterparty asks for something small, reasonable, and not yours '
      'to give. What do you say in the next ten seconds?',
      'Both sides leave the room content and write up the meeting '
      'differently. Whose fault is that, and when did it happen?'],
warm_fig=F.step_sequence('A NEGOTIATION, FROM THE MANDATE OUT',
    ['the bank decides what it wants and what it will not give',
     'the mandate is written down and the officer is briefed',
     'positions are stated across the table, with their reasons',
     'offers are made with conditions attached to them',
     'a concession is given, and something is asked for in return',
     'the walk-away point is reached, or the package is agreed',
     'one side writes it up, and the other side reads that write-up'],
    stop_points=[2, 6],
    note='Two stop points: the mandate before you go in, and the write-up '
         'after you come out. The talking in between is the easy part.'),
warm_fig_cap='Seven steps. Most arguments that look like step four were '
             'really decided at step two.',
warm_fig_alt='The person across the table has a mandate too, and it is not '
             'the same shape as yours.',
warm_fig2=F.icon_cards('FIVE WORDS OF A NEGOTIATION',
    [('the counterparty', 'person'), ('the mandate', 'signcard'),
     ('the term sheet', 'openform'), ('the concession', 'balance'),
     ('the walk-away point', 'door')], cols=5,
    note='Five words. By the end of this unit you can hold a position, give '
         'a concession and say what was not yours to give.'),
warm_fig2_cap='The words of a negotiation between two institutions.',

preview_intro='Eight terms carry this unit. Read each one aloud and then '
              'the example. Two of them are limits, and the difference '
              'between those two decides most meetings.',
set=[
 dict(term='the counterparty', pos='noun', thread='domain',
      definition='the institution on the other side of a transaction or a '
                 'negotiation',
      example='The counterparty is not an opponent; it is an institution '
              'with a mandate of its own that you have not read.',
      collocation='the counterparty  ·  on the counterparty’s side',
      recycle=[4, 8]),
 dict(term='the mandate', pos='noun', thread='domain',
      definition='the written limits of what an officer may agree to on '
                 'behalf of the bank',
      example='A mandate protects the officer as much as the bank, because '
              'it ends an argument she could not otherwise end.',
      collocation='within my mandate  ·  to exceed a mandate',
      recycle=[3, 6]),
 dict(term='the concession', pos='noun', thread='function',
      definition='something you give up in order to be given something '
                 'else',
      example='A concession given without asking for anything is not '
              'generosity; it teaches the other side what your limits are '
              'worth.',
      collocation='to make a concession  ·  in return for',
      recycle=[5, 10]),
 dict(term='the fallback', pos='noun', thread='function',
      definition='the position you move to if your first position is '
                 'refused',
      example='A fallback is decided before the meeting, in the quiet, and '
              'never in the room at the moment it is needed.',
      collocation='the fallback position  ·  to fall back on',
      recycle=[6]),
 dict(term='the term sheet', pos='noun', thread='domain',
      definition='a short document setting out the main terms agreed, '
                 'before the full contract is drafted',
      example='The term sheet is where two banks find out whether they '
              'agreed about the same thing.',
      collocation='to initial a term sheet  ·  under the term sheet',
      recycle=[8, 10]),
 dict(term='to table', pos='verb', thread='function',
      definition='to put a proposal in front of the other side formally, so '
                 'that it is on the record',
      example='We table the figure now, so that nobody can say later that '
              'it was never put to them.',
      collocation='to table a proposal  ·  tabled at the meeting',
      recycle=[3]),
 dict(term='to hold a position', pos='verb', thread='function',
      definition='to keep stating the same position, with its reason, '
                 'without hardening or softening',
      example='Holding a position means repeating the reason, not repeating '
              'the volume.',
      collocation='to hold a position  ·  to hold firm on',
      recycle=[5, 7]),
 dict(term='the walk-away point', pos='noun', thread='domain',
      definition='the point beyond which no deal is better than this deal',
      example='The walk-away point is written before you go in, because in '
              'the room it always looks as if one more step is harmless.',
      collocation='the walk-away point  ·  to walk away', recycle=[6, 10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A NEGOTIATION',
    [('the counterparty', 'the institution across the table'),
     ('the mandate', 'what you may agree to, in writing'),
     ('the concession', 'what you give, for something'),
     ('the fallback', 'where you go if the first position fails'),
     ('the term sheet', 'where you discover whether you agreed'),
     ('to table', 'to put it on the record, formally'),
     ('to hold a position', 'to repeat the reason, not the volume'),
     ('the walk-away point', 'the line written before you went in')]),
set_fig_title='THE EIGHT WORDS OF A NEGOTIATION',
set_fig_cap='Two institutions, two mandates, one table and one line nobody '
            'crosses.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud, with the article.',
    pairs=[['the counterparty', 'the institution across the table'],
           ['the mandate', 'what you may agree to, in writing'],
           ['the concession', 'what you give in return for something'],
           ['the fallback', 'where you go if the first position fails'],
           ['to table', 'to put a proposal on the record'],
           ['the walk-away point', 'the point where no deal is better']]),
p1_ask='Which of the eight is written down before anybody speaks?',
p1_icons=['person', 'signcard', 'balance', 'door'],
p1_recap=['Two limits: the mandate, which is about your authority, and the '
          'walk-away point, which is about the bank’s interest.',
          'Two moves: to table, which puts a thing on the record, and the '
          'concession, which buys something with it.'],

receptive=[
 dict(term='the opening offer', definition='the first position put on the '
                                           'table, deliberately above what '
                                           'you expect to agree',
      example='An opening offer is a starting point and everybody in the '
              'room knows it.'),
 dict(term='the reservation',
      definition='a stated condition on an agreement, kept on the record',
      example='A reservation is not a refusal; it is a line that has to be '
              'resolved before signature.'),
 dict(term='the package',
      definition='several terms agreed together, so that none of them '
                 'stands alone',
      example='In a package the price moves because the term moved, and '
              'neither can be reopened by itself.'),
 dict(term='the trade-off', definition='giving on one term to gain on '
                                       'another',
      example='A trade-off is the only honest way to move, and both sides '
              'can defend it afterwards.'),
 dict(term='the deadlock', definition='a point where neither side will move '
                                      'and talking is not helping',
      example='A deadlock is a reason to adjourn, not a reason to concede.'),
 dict(term='the adjournment', definition='a break in a meeting, asked for '
                                         'openly',
      example='An adjournment of twenty minutes has saved more deals than '
              'any argument made at speed.'),
 dict(term='the side letter',
      definition='a separate signed letter dealing with one point outside '
                 'the main document',
      example='A side letter is read by fewer people and binds just as '
              'much, which is why it is approved the same way.'),
 dict(term='the memorandum of understanding',
      definition='a written record of what two institutions intend, '
                 'normally without full legal force',
      example='A memorandum of understanding records intention and should '
              'say plainly what it does not bind anybody to.'),
 dict(term='the ratification',
      definition='the approval of what was agreed, by the body that has the '
                 'authority to approve it',
      example='Nothing agreed at a table is final until the committee that '
              'owns it has ratified it.'),
 dict(term='the counter-proposal',
      definition='an answer that refuses the offer and puts a different one '
                 'in its place',
      example='A counter-proposal keeps the meeting alive where a plain '
              'refusal ends it.'),
],
p2_ask='Which three of these ten would you use to buy time without losing '
       'ground?',
p2_recap=['Eight terms you can now use, from the counterparty to the '
          'walk-away point.',
          'Ten more you can recognise, from the opening offer to the '
          'counter-proposal.'],

g_point='conditionals for offers and limits',
g_source='Barada Bank, negotiation and mandate note, section 1',
g_rule=['Attach a condition to every offer: we can move on the fee if the '
        'term goes to five years. Never move on anything for nothing.',
        'Use would with a hypothetical that you are willing to be held to: '
        'we would accept four years if the review were annual.',
        'Keep a limit in the present, not the conditional: that is outside '
        'my mandate. A limit in would sounds like an opening position.',
        'Use unless for the edge of a deal: unless the security is in '
        'place, the facility does not open.',
        'Put the condition first when you are refusing and second when you '
        'are offering: if the term stays at three years, we cannot move; we '
        'can move if the term goes to five.'],
g_fig=('TWO WAYS TO SAY THE SAME MOVE', 'WITHOUT A CONDITION',
       ['We can reduce the fee.',
        'We would accept four years.',
        'We might be able to help on the security.',
        'We cannot do that, I am afraid.'],
       'WITH THE CONDITION IN IT',
       ['We can reduce the fee if the term goes to five years.',
        'We would accept four years if the review were annual.',
        'We can release part of the security once the first test is '
        'passed.',
        'That is outside my mandate; here is what is inside it.'],
       'four moves that cost you something',
       'four moves that buy something'),
g_fig_cap='The right column says the same things and gets paid for them.',
g_mnemonic_title='WE CAN IF · WE WOULD IF · UNLESS · OUTSIDE MY MANDATE',
g_mnemonic=[('We can … if …', 'an offer with its price on it',
             'We can reduce the fee if the term goes to five years.',
             'balance'),
            ('We would … if …', 'a hypothetical you accept being held to',
             'We would accept four years if the review were annual.',
             'notepair'),
            ('Unless …', 'the edge of the deal',
             'Unless the security is registered, the facility does not '
             'open.', 'door'),
            ('That is outside my mandate.', 'a limit, said in the present',
             'That is outside my mandate; here is what is inside it.',
             'signcard')],
g_mnemonic_cap='Four frames. The first two buy, the third protects and the '
               'fourth ends an argument you cannot win.',
g_mnemonic_note='What we can, what we cannot, what we need back. The fourth '
                'frame is said in the present tense, because a limit in the '
                'conditional is heard as an invitation.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing frame, and say which of the four '
                         'jobs it is doing.',
      example='____________ reduce the fee if the term goes to five years.  '
              '→  We can',
      how='Ask whether the line is buying, accepting, protecting or '
          'refusing.',
      pairs=[['____________ reduce the fee if the term goes to five years.',
              'We can'],
             ['____________ accept four years if the review were annual.',
              'We would'],
             ['____________ the security is registered, the facility does '
              'not open.', 'Unless'],
             ['That is ____________ ; here is what is inside it.',
              'outside my mandate'],
             ['____________ release part of the security once the first '
              'test is passed.', 'We can'],
             ['____________ the figure were net of charges, we would look '
              'at it again.', 'If']]),
 dict(kind='short', rubric='Put a condition on each offer, and say what you '
                           'are buying with it.',
      example='We can reduce the fee.  →  We can reduce the fee if the term '
              'goes to five years.',
      how='Name one thing you want in return. If you cannot name it, you '
          'are not making an offer, you are making a gift.',
      pairs=[['We can reduce the fee.',
              'We can reduce the fee if the term goes to five years'],
             ['We would accept four years.',
              'We would accept four years if the review were annual'],
             ['We can look at the security.',
              'We can release part of the security once the first test is '
              'passed'],
             ['We can move the first payment date.',
              'We can move the first payment date if the completion test is '
              'brought forward']]),
 dict(kind='choice', rubric='Choose the line that holds a limit, and say '
                            'what the other one invites.',
      example='a) We would find that difficult.   b) That is outside my '
              'mandate.  →  b',
      pairs=[['a) We would find that difficult.   b) That is outside my '
              'mandate.', 'b'],
             ['a) Unless the security is registered, the facility does not '
              'open.   b) We would prefer the security to be registered.',
              'a'],
             ['a) We might be able to look at the fee.   b) We can look at '
              'the fee if the term moves.', 'b'],
             ['a) I will have to ask.   b) That decision belongs to the '
              'credit committee, which meets on Tuesday.', 'b']]),
 dict(kind='gap', rubric='Write the verb in the right form, and say why that '
                         'form and not the other.',
      example='We would accept four years if the review ____________ '
              'annual.  (be)  →  were',
      pairs=[['We would accept four years if the review ____________ '
              'annual.  (be)', 'were'],
             ['We can move if the term ____________ to five years.  (go)',
              'goes'],
             ['If the security ____________ registered, the facility opens.  '
              '(be)', 'is'],
             ['We would reconsider if the figure ____________ net of '
              'charges.  (be)', 'were'],
             ['Unless the committee ____________ , nothing is agreed.  '
              '(approve)', 'approves'],
             ['If you ____________ us the annual review, we can look at the '
              'fee.  (give)', 'give']]),
],
p3_ask='Which of the four frames do you most need the next time you are '
       'asked for something small?',
p3_icons=['balance', 'notepair', 'door', 'signcard'],
p3_recap=['Two frames buy: we can … if, and we would … if. Nothing moves '
          'for nothing.',
          'Two frames protect: unless, for the edge of the deal, and a '
          'limit said in the present tense.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The institution across the table is the ____________ .  →  '
              'counterparty',
      how='The eight terms are on the preview page.',
      pairs=[['The institution across the table is the ____________ .',
              'counterparty'],
             ['What you may agree to, in writing, is your ____________ .',
              'mandate'],
             ['What you give in return for something is a ____________ .',
              'concession'],
             ['Where you go if your first position fails is the '
              '____________ .', 'fallback'],
             ['The short document setting out the main terms is the '
              '____________ .', 'term sheet'],
             ['To put a proposal formally on the record is to '
              '____________ it.', 'table'],
             ['To keep stating the same position with its reason is to '
              '____________ .', 'hold a position'],
             ['The point beyond which no deal is better is the '
              '____________ .', 'walk-away point']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='the opening offer / the fallback / the walk-away point / the '
              'term sheet  —  the term sheet is a document, not a position',
      pairs=[['the opening offer / the fallback / the walk-away point / the '
              'term sheet', 'the term sheet'],
             ['the concession / the trade-off / the package / the '
              'deadlock', 'the deadlock'],
             ['the mandate / the ratification / the walk-away point / the '
              'adjournment', 'the adjournment'],
             ['to table / to hold a position / to walk away / the side '
              'letter', 'the side letter']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to make a ____________  →  concession',
      pairs=[['to make a ____________ ', 'concession'],
             ['to ____________ a proposal', 'table'],
             ['within my ____________ ', 'mandate'],
             ['to ____________ a position', 'hold'],
             ['to initial a ____________ ', 'term sheet'],
             ['the ____________ point', 'walk-away']]),
 dict(kind='short', rubric='Answer about your own bank, in a few words, and '
                           'say what you would change.',
      example='Who writes your mandate before a meeting?  (your own '
              'answer)',
      how='Answer about negotiations your own bank actually has. Nobody '
          'marks this one.',
      pairs=[['Who writes the mandate before a negotiation in your bank?',
              'your own answer'],
             ['Is a walk-away point ever written down where you work?',
              'your own answer'],
             ['Who writes up the meeting afterwards, and how soon?',
              'your own answer'],
             ['What was the last concession your side gave for nothing?',
              'your own answer']]),
 dict(kind='match', rubric='Match each move with what it is actually for.',
      how='Say the whole sentence, not only the word.',
      example='the adjournment  —  to stop a deadlock becoming a '
              'concession',
      pairs=[['the adjournment', 'to stop a deadlock becoming a '
                                 'concession'],
             ['the counter-proposal', 'to refuse without ending the '
                                      'meeting'],
             ['the package', 'to stop one term being reopened alone'],
             ['the reservation', 'to keep a condition on the record'],
             ['the term sheet', 'to find out whether you agreed about the '
                                'same thing'],
             ['the ratification', 'to let the people with authority decide '
                                  'it']]),
],
p4_ask='Which of these six does your own side use least, and what does that '
       'cost?',
p4_recap=['Five drills on the eight terms, including what each negotiating '
          'move is actually for.',
          'An adjournment, a counter-proposal and a reservation all do the '
          'same job: they keep you in the room without giving ground.'],
listen_intro='Three recordings. The first is a position held badly and then '
             'held well. The second is an adjournment asked for in four '
             'words. The third is a concession given with its reason, and '
             'what was asked for in return.',
listening=[
 dict(title='The same position, twice', genre='negotiation role-play',
      speakers=['Fadi Khadra', 'Delal Osman'],
      what='Fadi Khadra holding a position on a shared facility badly, and '
           'then the same position held well, with Delal Osman playing the '
           'counterparty both times',
      point='A position is held by repeating its reason, not by raising the '
            'voice or adding adjectives.',
      conv_lines=[['L', 'Three years is our limit. We have said so twice.'],
                  ['R', 'And I have asked twice why three.'],
                  ['L', 'Because our funding is three years, not five.'],
                  ['R', 'That is the first reason I have heard.'],
                  ['L', 'We can look at five if the review is annual.'],
                  ['R', 'Now we are talking about something.']],
      conv_note='The same limit, twice. The second time it carries a reason '
                'and a price.',
      conv_cap='Nothing in the position changed. What changed was that it '
               'acquired a reason and a condition.',
      fig=F.contrast('HOLDING A POSITION BADLY, AND WELL',
          'badly', ['Three years is our limit.',
                    'We have said so twice already.',
                    'That is simply how we do it.',
                    'I am afraid the answer is no.'],
          'well', ['Three years, because our own funding is three years.',
                   'The same reason as before, and it has not changed.',
                   'We can look at five if the review is annual.',
                   'Outside five, no deal is better than this deal for '
                   'us.'],
          'four refusals with nothing behind them',
          'four refusals you can argue with'),
      fig_cap='Eight lines about one limit. Only four of them give the '
              'other side anything to work with.',
      script=[['Fadi', 'Right. Round one. You want five years, I have '
                       'three.'],
              ['Delal', 'We need five. The project does not earn before '
                        'year four.'],
              ['Fadi', 'Three years is our limit.'],
              ['Delal', 'Why three?'],
              ['Fadi', 'It is our limit. We have said so twice.'],
              ['Delal', 'You have, and I still do not know why.'],
              ['Fadi', 'Because that is how we do these facilities.'],
              ['Delal', 'Then I will ask your colleague instead of you.'],
              ['Fadi', 'Stop there. What did I do wrong?'],
              ['Delal', 'You repeated the limit and never gave the '
                        'reason.'],
              ['Fadi', 'And what does that make you want to do?'],
              ['Delal', 'Go round you, or push until you break.'],
              ['Fadi', 'Round two. Same limit, same meeting.'],
              ['Delal', 'We need five years. The project earns from year '
                        'four.'],
              ['Fadi', 'Three years, because our own funding runs three '
                       'years.'],
              ['Delal', 'That is a fact about you, not about my project.'],
              ['Fadi', 'It is. It is also the reason, and it will not '
                       'change this week.'],
              ['Delal', 'So five is impossible.'],
              ['Fadi', 'Five is possible if the review is annual and we may '
                       'reprice.'],
              ['Delal', 'An annual review. That is new.'],
              ['Fadi', 'It is what five years costs. I am not giving it '
                       'away.'],
              ['Delal', 'And if we refuse the annual review?'],
              ['Fadi', 'Then we are back at three, for the same reason as '
                       'before.'],
              ['Delal', 'You said the reason three times and it did not get '
                        'louder.'],
              ['Fadi', 'That is the whole trick. The reason does not '
                       'change.'],
              ['Delal', 'What if I tell you our board will not accept '
                        'three?'],
              ['Fadi', 'Then we have a deadlock, and I would ask for an '
                       'adjournment.'],
              ['Delal', 'Not a concession?'],
              ['Fadi', 'Not in the room. Nothing I give at speed is worth '
                       'anything.'],
              ['Delal', 'Where is your walk-away point in all this?'],
              ['Fadi', 'Written down, before I came in, and not in this '
                       'conversation.'],
              ['Delal', 'You will not tell me?'],
              ['Fadi', 'I will tell you when we reach it, and not before.'],
              ['Delal', 'That is fair. What should I have done differently?'],
              ['Fadi', 'Asked what five years was worth to me, in the first '
                       'five minutes.'],
              ['Delal', 'Instead of arguing that we needed it.'],
              ['Fadi', 'Your need is not an argument. It is your problem '
                       'and my opportunity.'],
              ['Delal', 'That sounds harder than it is meant to.'],
              ['Fadi', 'It is not unkind. It is simply what the table is '
                       'for.'],
              ['Delal', 'Round three tomorrow, then, with a price on '
                        'everything.'],
              ['Fadi', 'With a price on everything. Write your mandate out '
                       'first.'],
              ['Delal', 'And my fallback.'],
              ['Fadi', 'And your fallback, in the quiet, where it '
                       'belongs.'],
              ['Delal', 'One more question. What if you are the one who '
                        'wants something?'],
              ['Fadi', 'Then I ask for it in the first hour, not the '
                       'fifth.'],
              ['Delal', 'Why does the hour matter?'],
              ['Fadi', 'In the first hour it sounds routine. In the fifth '
                       'it sounds like a price.'],
              ['Delal', 'So you put everything you want on the table '
                        'early.'],
              ['Fadi', 'Everything. Then I can trade any of it, in any '
                       'order.'],
              ['Delal', 'And if I ask for something you had not thought '
                        'of?'],
              ['Fadi', 'I write it down and say I will come back on it '
                       'after a break.'],
              ['Delal', 'Even if the answer is obviously yes?'],
              ['Fadi', 'Especially then. An obvious yes is worth something '
                       'to you.'],
              ['Delal', 'That is going to feel rude the first few times.'],
              ['Fadi', 'It will. Then you will watch somebody do it to you '
                       'and understand.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['What makes a repeated refusal weaker rather than '
                 'stronger?',
                 'What should a limit carry with it, every time it is '
                 'said?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say why Fadi '
                 'insists on it.',
          example='Three years, because our own ____________ runs three '
                  'years.  →  funding',
          pairs=[['Three years, because our own ____________ runs three '
                  'years.', 'funding'],
                 ['Five is possible if the review is ____________ .',
                  'annual'],
                 ['Nothing I give at ____________ is worth anything.',
                  'speed'],
                 ['My walk-away point is written down before I came '
                  '____________ .', 'in'],
                 ['Your need is not an ____________ .', 'argument'],
                 ['Write your ____________ out first.', 'mandate']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which line of the '
                 'recording settles it.',
          example='How is a position held?  (by repeating the reason)',
          pairs=[['How is a position held?',
                  'by repeating the reason, not the volume'],
                 ['What does five years cost in this meeting?',
                  'an annual review and the right to reprice'],
                 ['What does Fadi do at a deadlock?',
                  'asks for an adjournment, not a concession'],
                 ['What should Delal have asked in the first five minutes?',
                  'what five years was worth to him']])}),

 dict(title='Four words that stop a deadlock', genre='committee exchange',
      speakers=['Lina Haffar', 'Fadi Khadra'],
      what='Lina Haffar asking for an adjournment in the middle of a '
           'negotiation, and Fadi Khadra learning what the twenty minutes '
           'are for',
      point='An adjournment is a tool, not a retreat, and the twenty '
            'minutes are for arithmetic rather than for feelings.',
      conv_lines=[['L', 'May we take twenty minutes?'],
                  ['R', 'Of course. Shall I tell them why?'],
                  ['L', 'Tell them we are checking a figure. That is true.'],
                  ['R', 'And what are we really doing?'],
                  ['L', 'Working out whether their last offer is inside our '
                        'mandate.'],
                  ['R', 'Which nobody can do while being looked at.']],
      conv_note='The reason given is true and incomplete, which is the '
                'whole art of asking for a break.',
      conv_cap='Twenty minutes, honestly asked for, and a decision that '
               'would have been wrong at speed.',
      fig=F.step_sequence('WHAT TWENTY MINUTES ARE FOR',
          ['the last offer is written out in full, on paper',
           'it is measured against the mandate, term by term',
           'the cost of each term is added up, not argued about',
           'the fallback is checked, and the walk-away point is re-read',
           'one person is given the words to say on the way back in',
           'the room is re-entered with a position, not a mood'],
          stop_points=[4],
          note='The stop point is the walk-away point. It is re-read, not '
               'reconsidered.'),
      fig_cap='Six things in twenty minutes. None of them can be done while '
              'the other side is watching your face.',
      script=[['Lina', 'Stop. I am going to ask for twenty minutes.'],
              ['Fadi', 'We are winning. Why stop?'],
              ['Lina', 'Because their last offer has four parts and I have '
                       'counted two.'],
              ['Fadi', 'It sounded generous.'],
              ['Lina', 'Things sound generous at ten past four. Write it '
                       'out.'],
              ['Fadi', 'All four parts, on paper.'],
              ['Lina', 'In their words, not ours. Ours flatter us.'],
              ['Fadi', 'Five years, annual review, fee at the old level, '
                       'security released in stages.'],
              ['Lina', 'Now. Which of those four is outside the mandate?'],
              ['Fadi', 'The staged release. The mandate says full security '
                       'until completion.'],
              ['Lina', 'So the generous offer contains the one thing we may '
                       'not agree.'],
              ['Fadi', 'I would have signed that in the room.'],
              ['Lina', 'Everybody would. That is why we are out here.'],
              ['Fadi', 'What do we say when we go back?'],
              ['Lina', 'Three of four, and the fourth is outside my '
                       'mandate.'],
              ['Fadi', 'And if they ask who may agree it?'],
              ['Lina', 'The credit committee, which meets on Tuesday. Say '
                       'the day.'],
              ['Fadi', 'Why always the day?'],
              ['Lina', 'Because a date is an answer and I will ask is a '
                       'delay.'],
              ['Fadi', 'Do we ask for anything in return for the three?'],
              ['Lina', 'We do. The fee, since they have what they wanted on '
                       'term.'],
              ['Fadi', 'They will say the fee was settled.'],
              ['Lina', 'It was settled against three years. The package has '
                       'moved.'],
              ['Fadi', 'So the whole thing reopens.'],
              ['Lina', 'One term moved, so the price of the package moved. '
                       'That is not reopening.'],
              ['Fadi', 'How do I say that without sounding slippery?'],
              ['Lina', 'The fee was agreed against a three-year term; the '
                       'term has changed.'],
              ['Fadi', 'Flat, and with the reason in it.'],
              ['Lina', 'Always. Now, the walk-away point. Read it to me.'],
              ['Fadi', 'No staged release, and no deal under a fee of the '
                       'agreed floor.'],
              ['Lina', 'Are we near it?'],
              ['Fadi', 'Not if we hold the security. We are comfortable.'],
              ['Lina', 'Then we are not conceding anything this afternoon.'],
              ['Fadi', 'Who says the words when we go in?'],
              ['Lina', 'You do. You have been holding the term all day.'],
              ['Fadi', 'And if they press on the security?'],
              ['Lina', 'The same sentence, three times, with the same '
                       'reason.'],
              ['Fadi', 'Outside my mandate, and the committee meets on '
                       'Tuesday.'],
              ['Lina', 'That is it. Nothing else. Do not improve on it.'],
              ['Fadi', 'Twenty minutes for that?'],
              ['Lina', 'Twenty minutes to find out we would have given '
                       'away the security.'],
              ['Fadi', 'Do we tell them that is why we went out?'],
              ['Lina', 'No. We tell them we were counting, which is '
                       'true.'],
              ['Fadi', 'And if they ask directly what the problem was?'],
              ['Lina', 'One part of four falls outside my mandate. That is '
                       'all of it.'],
              ['Fadi', 'Not which part.'],
              ['Lina', 'They will find out which part when we answer. Not '
                       'before.'],
              ['Fadi', 'Should I write any of this on the file today?'],
              ['Lina', 'All of it, this evening, in four lines.'],
              ['Fadi', 'What four lines?'],
              ['Lina', 'Their offer, which part was outside, what we asked '
                       'for back, what we said.'],
              ['Fadi', 'And the mandate gap, that it had not anticipated a '
                       'staged release.'],
              ['Lina', 'That above all. The next mandate will name it '
                       'because of your line.']],
      pre=dict(rubric='Before you listen, answer from your own experience.',
          how='Two sentences each, in pairs. Then listen and compare.',
          items=['Why would a side that is winning ask for a break?',
                 'What can nobody do while the other side is watching?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say why the '
                 'twenty minutes needed it.',
          example='Their last offer has four ____________ .  →  parts',
          pairs=[['Their last offer has four ____________ .', 'parts'],
                 ['In their words, not ours. Ours ____________ us.',
                  'flatter'],
                 ['The ____________ says full security until completion.',
                  'mandate'],
                 ['A date is an answer and I will ask is a ____________ .',
                  'delay'],
                 ['The fee was agreed against a three-year period, and '
                  'the period has ____________ .', 'changed'],
                 ['The same sentence, three times, with the same '
                  '____________ .', 'reason']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which line of the '
                 'recording settles it.',
          example='Why write the offer in their words?  (ours flatter us)',
          pairs=[['Why write the offer out in their own words?',
                  'ours flatter us'],
                 ['Which of the four parts was outside the mandate?',
                  'the staged release of security'],
                 ['Why name the day the committee meets?',
                  'a date is an answer and I will ask is a delay'],
                 ['Why is asking for the fee again not reopening?',
                  'one term moved, so the price of the package moved']])}),

 dict(title='A concession, and what it bought', genre='colleague exchange',
      speakers=['Fadi Khadra', 'Araxi Boghossian'],
      what='Fadi Khadra explaining to Araxi Boghossian what he gave at the '
           'table, why he gave it, and what he took in exchange',
      point='Every concession is recorded with what it bought, so that the '
            'next officer to sit at that table knows what things cost.',
      conv_lines=[['L', 'You gave them the staged release in the end.'],
                  ['R', 'Half of it, and the committee approved it first.'],
                  ['L', 'What did it buy?'],
                  ['R', 'The fee back at the old level and a quarterly '
                        'report.'],
                  ['L', 'Is the quarterly report worth anything to us?'],
                  ['R', 'It is worth the staged release, which is the only '
                        'test.']],
      conv_note='A concession is not judged by how it felt. It is judged by '
                'what came back across the table with it.',
      conv_cap='One concession, two things bought, and all three written on '
               'the file the same afternoon.',
      fig=F.mini_table('ONE CONCESSION, WRITTEN UP',
          ['What was given', 'What came back'],
          [['half the staged release, after completion test one',
            'the fee returned to the agreed level'],
           ['', 'a quarterly report on the project accounts'],
           ['approved by the credit committee on Tuesday',
            'recorded on the file the same afternoon']],
          highlight=[2]),
      fig_cap='Three rows. The third is the one that makes the first two '
              'useful to the next officer.',
      script=[['Araxi', 'So it closed. You gave them the staged release.'],
              ['Fadi', 'Half of it, and not in the room.'],
              ['Araxi', 'Explain the half.'],
              ['Fadi', 'Security released in two steps, after completion '
                       'test one.'],
              ['Araxi', 'Not on signature.'],
              ['Fadi', 'Never on signature. The test is the whole point of '
                       'the test.'],
              ['Araxi', 'And the committee said yes on Tuesday.'],
              ['Fadi', 'With a condition. The second half only on test '
                       'two.'],
              ['Araxi', 'Which is what the mandate should have said from '
                        'the start.'],
              ['Fadi', 'It will next time. I have written that down.'],
              ['Araxi', 'What did the half buy?'],
              ['Fadi', 'Two things. The fee back at the agreed level.'],
              ['Araxi', 'They had pushed it down twice.'],
              ['Fadi', 'Twice, and both times against a shorter term.'],
              ['Araxi', 'And the second thing?'],
              ['Fadi', 'A quarterly report on the project accounts.'],
              ['Araxi', 'Is that worth anything, or is it paper?'],
              ['Fadi', 'It is worth whatever it tells us before they ask '
                       'us for more.'],
              ['Araxi', 'So it is early warning.'],
              ['Fadi', 'Early warning on a seven-year file. I would have '
                       'paid more.'],
              ['Araxi', 'Did you tell them that?'],
              ['Fadi', 'Certainly not. I asked for it as if it were '
                       'routine.'],
              ['Araxi', 'Where is all this written?'],
              ['Fadi', 'On the file, this afternoon, in three lines.'],
              ['Araxi', 'Three lines being what, exactly?'],
              ['Fadi', 'What we gave, what it bought, who approved it.'],
              ['Araxi', 'And the date.'],
              ['Fadi', 'And the date. Otherwise the next officer guesses.'],
              ['Araxi', 'What does the next officer actually need from it?'],
              ['Fadi', 'To know that staged release costs a fee level and a '
                       'report.'],
              ['Araxi', 'So that she does not give it away for goodwill.'],
              ['Fadi', 'That is the whole reason the file exists.'],
              ['Araxi', 'Anything you would do differently?'],
              ['Fadi', 'Ask for the report in the first hour, not the '
                       'fifth.'],
              ['Araxi', 'Because by the fifth it looked like a price.'],
              ['Fadi', 'In the first hour it is a habit. In the fifth it is '
                       'a demand.'],
              ['Araxi', 'Did they write it up the same way as you?'],
              ['Fadi', 'We did the term sheet together, line by line, '
                       'before anybody left.'],
              ['Araxi', 'In the room.'],
              ['Fadi', 'In the room, both initialling it, with the two open '
                       'items listed.'],
              ['Araxi', 'Two open items?'],
              ['Fadi', 'The insurance and the account bank. Named, so '
                       'neither of us can forget them.'],
              ['Araxi', 'Who owns each of the two?'],
              ['Fadi', 'Their project team the insurance, our operations '
                       'unit the account bank.'],
              ['Araxi', 'Written on the term sheet, or agreed in the '
                        'room?'],
              ['Fadi', 'Written. An owner nobody wrote down is not an '
                       'owner.'],
              ['Araxi', 'And the completion tests themselves?'],
              ['Fadi', 'Test one is defined. Test two is the third open '
                       'item.'],
              ['Araxi', 'So the second release depends on something not yet '
                        'written.'],
              ['Fadi', 'It does, and we said so on the page rather than '
                       'hoping.'],
              ['Araxi', 'Did they want it left vague?'],
              ['Fadi', 'They were content either way. Vagueness costs them '
                       'as much as us.'],
              ['Araxi', 'Not always.'],
              ['Fadi', 'Not always. On this one it does, because they need '
                       'the release.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['How would you judge whether a concession was a good one?',
                 'Who needs to know what a concession cost, and when?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say why Fadi '
                 'treats it as the test.',
          example='Security released in two ____________ .  →  steps',
          pairs=[['Security released in two ____________ , after completion '
                  'test one.', 'steps'],
                 ['The ____________ said yes on Tuesday, with a '
                  'condition.', 'committee'],
                 ['The fee back at the ____________ level.', 'agreed'],
                 ['Early warning on a ____________ file.', 'seven-year'],
                 ['What we gave, what it bought, who ____________ it.',
                  'approved'],
                 ['In the first hour it is a habit; in the fifth it is a '
                  '____________ .', 'demand']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which line of the '
                 'recording settles it.',
          example='What are the three lines on the file?  (what we gave, '
                  'what it bought, who approved it)',
          pairs=[['What three things go on the file?',
                  'what we gave, what it bought, who approved it'],
                 ['Why ask for the report in the first hour?',
                  'then it is a habit, not a price'],
                 ['Why was the term sheet done in the room?',
                  'so neither side could write it up differently'],
                 ['What are the two open items?',
                  'the insurance and the account bank']])}),
],
read_intro='Three texts. The first is a term sheet with three open items. '
           'The second is a mandate note that tells an officer exactly what '
           'she may not concede. The third is the minute of a negotiation, '
           'written by the side that moved.',
reading=[
 dict(title='A term sheet, with three open items', genre='annotated document',
      source='Barada Bank, syndications file, extract',
      source_tier='internal',
      point='A term sheet is useful because of the items it leaves open and '
            'names, not in spite of them.',
      fig=F.mini_table('WHAT IS SETTLED, AND WHAT IS NAMED AS OPEN',
          ['Settled', 'Open, and named'],
          [['amount, and the two lenders’ shares', 'the insurance'],
           ['term, at five years', 'the account bank'],
           ['annual review, with the right to reprice',
            'the second half of the security'],
           ['fee, at the agreed level', '']],
          highlight=[2]),
      fig_cap='Four settled, three open. The three open items are the '
              'reason this document is honest.',
      text=['A term sheet is two or three pages that record what has been '
            'agreed before anybody writes a contract. It is often initialled '
            'rather than signed, and it usually says in its own first '
            'paragraph that it does not create a binding obligation except '
            'on a few named points. New officers treat it as a formality. '
            'It is the opposite: it is the document in which two '
            'institutions discover whether they were agreeing about the '
            'same thing.',
            'The settled terms in this extract are the easy ones. The '
            'amount is stated, with each lender’s share beside it. The term '
            'is five years. There is an annual review, with an express '
            'right to reprice at each review, and the fee is at the level '
            'both sides had agreed before the term moved. None of those '
            'four sentences took long to write, because all four had been '
            'said out loud at the table and written down the same '
            'afternoon.',
            'The three open items are the valuable part. The first is '
            'insurance: both sides know it is required and neither has yet '
            'named the policy or the insurer. The second is the account '
            'bank through which the project receipts will pass, which '
            'matters to each lender and which neither has raised. The third '
            'is the second half of the security release, which is approved '
            'in principle and tied to a completion test that has not yet '
            'been defined.',
            'Naming an open item does two things. It stops either side '
            'claiming later that the point was settled, and it gives each '
            'of them a short list to take back to the people who have to '
            'approve it. An open item with a name and an owner is work. An '
            'open item nobody wrote down is a dispute waiting for a slow '
            'month.',
            'There is a discipline about who writes the term sheet, and the '
            'answer in this file is that both sides wrote it, in the room, '
            'line by line, before anybody left the building. That takes '
            'forty minutes at the end of a long day and everybody resents '
            'it. It also means that there is exactly one account of the '
            'meeting, initialled by both, and that neither side spends the '
            'following week reading a version of its own words that it does '
            'not recognise.',
            'The last paragraph of the extract is the one worth copying. It '
            'states what is binding now: the confidentiality undertaking, '
            'the exclusivity for sixty days, and the costs. Everything '
            'else, it says plainly, is subject to credit approval on both '
            'sides and to documentation. That sentence is not weakness. It '
            'is the reason a term sheet can be initialled by people who do '
            'not yet have the authority to sign a contract.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What is a term sheet actually for?',
                 'Why would a document name what it has not settled?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='The three open items are the ____________ part.  →  '
                  'valuable',
          pairs=[['The three open items are the ____________ part.',
                  'valuable'],
                 ['An open item with a name and an owner is ____________ .',
                  'work'],
                 ['Both sides wrote it, in the room, ____________ by '
                  'line.', 'line'],
                 ['Everything else is subject to credit ____________ on '
                  'both sides.', 'approval'],
                 ['The term is five ____________ .', 'years'],
                 ['The exclusivity runs for sixty ____________ .', 'days']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the text '
                 'settles it.',
          example='What are the three open items?  (insurance, account '
                  'bank, second half of the security)',
          pairs=[['What are the three open items?',
                  'insurance, the account bank, the second half of the '
                  'security'],
                 ['What does naming an open item prevent?',
                  'either side claiming later it was settled'],
                 ['Who wrote this term sheet, and where?',
                  'both sides, in the room, before anybody left'],
                 ['What is binding now?',
                  'confidentiality, exclusivity for sixty days, and '
                  'costs']])}),

 dict(title='A mandate note: what you may not concede',
      genre='procedure note',
      source='Barada Bank, negotiation and mandate note, section 2',
      source_tier='internal',
      point='A mandate exists to protect the officer from a decision that '
            'is not hers, and it is written before the meeting because it '
            'cannot be written during one.',
      fig=F.contrast('WHAT A MANDATE DOES FOR THE OFFICER',
          'without one', ['every request feels personal',
                          'a small yes is easy at five o’clock',
                          'the officer carries the decision alone',
                          'the committee hears about it afterwards'],
          'with one', ['every request has a written answer',
                       'the limit is not hers to move',
                       'the decision sits where it belongs',
                       'the committee hears about it on Tuesday'],
          'four pressures on one person',
          'four pressures on an institution'),
      fig_cap='The same four pressures. On the right, none of them lands on '
              'the officer in the room.',
      text=['A mandate is a short written statement of what an officer may '
            'agree to on the bank’s behalf, prepared before the meeting and '
            'approved by whoever owns the decision. It is not a script and '
            'it does not predict the discussion. It answers one question: '
            'if the other side asks for this, may you say yes?',
            'A good mandate has four parts. The first is the objective, in '
            'one sentence, so that the officer can tell a success from a '
            'near miss. The second is a list of the terms on which she may '
            'move, with the limit of each movement. The third is a short '
            'list of the terms on which she may not move at all, with the '
            'reason beside each. The fourth is the walk-away point: the '
            'combination at which no deal is better for the bank than this '
            'deal.',
            'The third list is the one that earns its place. In this bank '
            'it is normally three or four lines long, and each line carries '
            'its reason. Full security until the completion test, because '
            'the project has no other collateral. No transfer of the '
            'facility without consent, because we lend to this borrower and '
            'not to whoever buys the loan. No change of account bank '
            'without approval, because the receipts are how we see trouble '
            'coming. An officer who knows those three reasons can hold them '
            'for an hour against somebody who is friendly, senior and '
            'wrong.',
            'The reason the list is written down is not that officers are '
            'weak. It is that a request at five o’clock on the second day, '
            'from somebody you have come to like, with the rest of the deal '
            'agreed, is the hardest thing in commercial life to refuse. '
            'Nobody is good at it without help. The mandate is the help: it '
            'turns a personal refusal into an institutional one, which is '
            'both easier to say and more respected when it is said.',
            'A mandate also tells the officer what to say when she reaches '
            'its edge, and the form of words matters. That is outside my '
            'mandate, said in the present tense, is a fact about the '
            'bank. The credit committee owns that decision and meets on '
            'Tuesday is the same fact with a date attached, and a date is '
            'an answer. What is never said is that it would be difficult, '
            'because a difficulty is an invitation to make it easier.',
            'Finally, a mandate is a document that learns. After the '
            'meeting the officer writes one line on it: what she was asked '
            'for that the mandate had not anticipated, and what she said. '
            'That line is read by whoever writes the next mandate, and over '
            'two or three negotiations the third list stops being somebody '
            'senior’s guess and becomes the bank’s actual experience of '
            'what counterparties ask for.'],
      pre=dict(rubric='Before you read, answer from the first text.',
          how='Two sentences each, in pairs. Then read and compare.',
          items=['What question does a mandate answer?',
                 'Why is a refusal at five o’clock on the second day the '
                 'hardest one?']),
      **{'while': dict(kind='short',
          rubric='Read, then answer in the words of the text, and say which '
                 'paragraph settles it.',
          example='What are the four parts of a mandate?  →  objective, '
                  'where she may move, where she may not, the walk-away '
                  'point',
          pairs=[['What are the four parts of a good mandate?',
                  'the objective, where she may move, where she may not, '
                  'and the walk-away point'],
                 ['Why is full security held until the completion test?',
                  'the project has no other collateral'],
                 ['What does the mandate turn a personal refusal into?',
                  'an institutional one'],
                 ['What is never said at the edge of a mandate?',
                  'that it would be difficult']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which line of the text '
                 'settles it.',
          example='Why is a date an answer?  (because I will ask is a '
                  'delay)',
          pairs=[['Why does each line of the third list carry a reason?',
                  'so the officer can hold it for an hour'],
                 ['Why may the facility not be transferred?',
                  'the bank lends to this borrower, not to a buyer of the '
                  'loan'],
                 ['What one line does the officer add after the meeting?',
                  'what she was asked for that the mandate had not '
                  'anticipated'],
                 ['What does that line turn the third list into?',
                  'the bank’s actual experience of what counterparties '
                  'ask']])}),

 dict(title='The minute, written by the side that moved',
      genre='case note',
      source='the Institute of Banking Studies, negotiation casebook',
      source_tier='published',
      point='Whoever writes the minute decides what the meeting was, which '
            'is why the minute is written jointly or challenged within '
            'days.',
      fig=F.step_sequence('HOW ONE MEETING BECAME TWO MEETINGS',
          ['both sides leave the room believing the same four terms were '
           'agreed',
           'one side writes the minute that evening and sends it next '
           'morning',
           'the minute records the fee as agreed and the term as under '
           'discussion',
           'the other side reads it quickly, recognises three of four, and '
           'files it',
           'six weeks later the term is argued, and the minute is the only '
           'record',
           'the side that wrote the minute wins the argument without '
           'reopening it'],
          stop_points=[4],
          note='The stop point is the quick read. Four minutes there would '
               'have saved six weeks later.'),
      fig_cap='Six steps. Nobody in this story behaved dishonestly, and one '
              'side still lost a term.',
      text=['The casebook gives this one in outline, with the institutions '
            'unnamed. Two banks negotiated a shared facility over two days '
            'and ended with what both sides described, in their own '
            'internal reports, as agreement on four terms: the amount, the '
            'term, the fee and the security arrangement. No term sheet was '
            'written in the room. Both sides were tired and both had trains '
            'to catch.',
            'The following morning one bank circulated a minute. It was '
            'four paragraphs long, polite and accurate on three of the four '
            'terms. On the fourth, the term of the facility, it recorded '
            'that the five-year term had been discussed and that the bank '
            'had indicated that a five-year term might be acceptable '
            'subject to review. The other side had left the room believing '
            'five years was agreed.',
            'The officer who received the minute read it on a train, '
            'recognised the amount, the fee and the security, and filed it. '
            'She did not write back. There was nothing in it that struck '
            'her as wrong, and the sentence about the term read, on a quick '
            'pass, like a description of a conversation she remembered '
            'having.',
            'Six weeks later, during documentation, the lawyers drafted '
            'four years. The officer protested that five had been agreed. '
            'The other bank replied, without any appearance of bad faith, '
            'that its minute recorded otherwise and had not been '
            'challenged. There was no other record. The facility was signed '
            'at four years with a review, and the officer’s own credit '
            'committee asked her, reasonably, why the minute had not been '
            'corrected in the first week.',
            'The casebook is careful about the lesson. It does not argue '
            'that the bank which wrote the minute acted improperly; a '
            'minute is one side’s account and this one was defensible on '
            'its face. The lesson is about where the term was actually '
            'lost. It was not lost in the documentation and not lost in the '
            'negotiation. It was lost on a train, in four minutes, by '
            'somebody who was reading for errors rather than for omissions.',
            'Two practices follow, and both are cheap. The first is to '
            'write the term sheet in the room, jointly, however late it is: '
            'forty minutes, both sides initialling, with the open items '
            'listed by name. The second is to read any minute you receive '
            'against your own note the same day, and to reply in writing '
            'about anything it records differently, even where the '
            'difference looks like wording. A one-line reply, sent in the '
            'first week, is a record. The same point made in week seven is '
            'an argument.',
            'The casebook adds one practical note about the reply itself. '
            'It should agree what the minute records correctly before it '
            'corrects anything, because a reply that opens with a '
            'correction reads as a complaint and is answered as one. It '
            'should quote your own note in that note’s own words rather '
            'than paraphrase it. And it should propose a way back to a '
            'single record: either a corrected paragraph from them, or '
            'both notes on the file. Four lines, sent the same week, and '
            'the term stays where both sides thought it was.'],
      pre=dict(rubric='Before you read, answer from the second text.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Who decides what a meeting was, afterwards?',
                 'What is the difference between reading for errors and '
                 'reading for omissions?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why it is the '
                 'turning point.',
          example='It was lost on a ____________ , in four minutes.  →  '
                  'train',
          pairs=[['No term sheet was written in the ____________ .', 'room'],
                 ['The minute was accurate on three of the four '
                  '____________ .', 'terms'],
                 ['She did not write ____________ .', 'back'],
                 ['The facility was signed at ____________ years with a '
                  'review.', 'four'],
                 ['It was lost on a train, in four ____________ .',
                  'minutes'],
                 ['She was reading for errors rather than for '
                  '____________ .', 'omissions']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which paragraph settles '
                 'it.',
          example='Where was the term lost?  (on a train, in four '
                  'minutes)',
          pairs=[['Why was there no other record of the term?',
                  'no term sheet was written in the room'],
                 ['Why did the officer not reply to the minute?',
                  'nothing in it struck her as wrong'],
                 ['What two practices does the casebook recommend?',
                  'write the term sheet jointly, and answer a minute the '
                  'same day'],
                 ['What is the difference between week one and week seven?',
                  'in week one it is a record; in week seven an '
                  'argument']])}),
],
speaking=[
 dict(title='The offer with a price on it',
      genre='negotiation role-play',
      point='Every offer leaves your mouth with a condition attached, or it '
            'leaves your mouth as a gift.',
      rubric='In threes. One is the counterparty and asks for something. '
             'One makes the offer with a condition. One listens and says '
             'what was bought.',
      how='Use we can … if and we would … if. Change roles after every two '
          'requests, so that each of you buys something twice.',
      ask='What did your side last give away without asking for anything?',
      icons=['balance', 'speech', 'notepair'],
      conv=['Delal Osman', 'Fadi Khadra'],
      conv_lines=[['L', 'Could you look again at the fee?'],
                  ['R', 'We can reduce the fee if the term goes to five '
                        'years.'],
                  ['L', 'And if the term stays at three?'],
                  ['R', 'Then the fee stays where it is, for the same '
                        'reason.'],
                  ['L', 'You have said that twice now.'],
                  ['R', 'I will say it a third time, with the same reason.']],
      conv_note='Three moves: the condition, the refusal with the same '
                'reason, and the willingness to repeat without heat.',
      model=[['Delal', 'We would like the first payment date moved.'],
             ['Fadi', 'We can move it if the completion test comes '
                      'forward.'],
             ['Delal', 'By how much?'],
             ['Fadi', 'One quarter each way. That is the trade.'],
             ['Delal', 'And if we cannot move the test?'],
             ['Fadi', 'Then the payment date stays, because the risk sits '
                      'with us until the test.'],
             ['Delal', 'That is a reason I can take to my board.'],
             ['Fadi', 'It is the only one I have, and it will be the same '
                      'tomorrow.']],
      frame=[['Change this', 'to this'],
             ['the request', 'anything the counterparty asks for'],
             ['the offer', 'we can … if, with one named condition'],
             ['the refusal', 'the same reason, said flat, twice'],
             ['the check', 'what did that movement buy?']],
      fig=F.icon_cards('THREE THINGS IN EVERY OFFER',
          [('what we can do', 'balance'),
           ('the one condition on it', 'notepair'),
           ('the reason, if the answer is no', 'speech')], cols=3,
          note='If you cannot name the condition, you are not negotiating. '
               'You are agreeing.'),
      fig_cap='Three cards. Without the middle one the first is a '
              'concession for nothing.',
      checklist=['Every offer I made carried one named condition.',
                 'I used we can … if or we would … if.',
                 'I gave the same reason each time I refused.',
                 'I did not raise my voice or add adjectives.',
                 'I could say afterwards what each movement bought.']),

 dict(title='Asking for twenty minutes',
      genre='institutional meeting',
      point='An adjournment is asked for in four words, with a true reason, '
            'and nobody in the room reads it as weakness.',
      rubric='In pairs. One asks for an adjournment at a point where the '
             'offer on the table has more parts than can be counted in the '
             'room. One plays the counterparty and probes it once.',
      how='Ask in one sentence, give a true reason, name the length, and '
          'say what you will come back with. Swap, at a different point in '
          'the meeting.',
      ask='When did you last need twenty minutes and not ask for them?',
      icons=['clock', 'door', 'speech'],
      conv=['Lina Haffar', 'Ms Varga'],
      conv_lines=[['L', 'May we take twenty minutes before we answer that?'],
                  ['R', 'May I ask what the difficulty is?'],
                  ['L', 'No difficulty. Your offer has four parts and I '
                        'want to count them.'],
                  ['R', 'Take half an hour if it helps.'],
                  ['L', 'Twenty is enough. We will come back on all four.'],
                  ['R', 'On all four. We will wait here.']],
      conv_note='A true reason, a named length, and a promise about what '
                'comes back. Nothing is conceded by asking.',
      model=[['Lina', 'May we take twenty minutes?'],
             ['Varga', 'Of course. Is something wrong?'],
             ['Lina', 'Nothing is wrong. There are four parts and I want '
                      'them on paper.'],
             ['Varga', 'We can go through them again if that is easier.'],
             ['Lina', 'It is easier if we read them ourselves, in our own '
                      'room.'],
             ['Varga', 'Shall we say four o’clock?'],
             ['Lina', 'Four o’clock, and we will answer all four parts '
                      'then.'],
             ['Varga', 'Good. That is better than answering three of them '
                       'now.']],
      frame=[['Change this', 'to this'],
             ['the ask', 'may we take twenty minutes?'],
             ['the reason', 'a true one: counting, checking, or '
                            'telephoning'],
             ['the length', 'a number, and then keep to it'],
             ['the promise', 'what you will come back on, and all of it']],
      fig=F.mini_table('ASKING FOR TIME WITHOUT LOSING GROUND',
          ['Sounds weak', 'Sounds like an institution'],
          [['We are struggling with this.',
            'May we take twenty minutes?'],
           ['We may need to think about it.',
            'Your offer has four parts and I want them on paper.'],
           ['We will come back to you.',
            'We will answer all four parts at four o’clock.'],
           ['This is very difficult for us.',
            'No difficulty. We simply do not count well in public.']],
          highlight=[3]),
      fig_cap='The right column is shorter and nothing in it is a '
              'concession.',
      checklist=['I asked in one sentence.',
                 'I gave a reason that was true.',
                 'I named a length and kept to it.',
                 'I said what I would come back on.',
                 'I did not use the word difficult.']),

 dict(title='That is outside my mandate',
      genre='senior review',
      point='A limit is said in the present tense, with the body that owns '
            'the decision and the day it meets.',
      rubric='In pairs. One asks, pleasantly and persistently, for '
             'something outside the mandate. One refuses, three times, '
             'without changing the words or the temperature.',
      how='Say the limit, name the body that owns it, and name the day. '
          'Then repeat it. Swap after three attempts.',
      ask='Who in your bank owns the decisions you are most often asked '
          'for?',
      icons=['signcard', 'orgchart', 'calendar'],
      conv=['Fadi Khadra', 'Delal Osman'],
      conv_lines=[['L', 'Release half the security on signature. Just '
                        'half.'],
                  ['R', 'That is outside my mandate.'],
                  ['L', 'Everything else is agreed. It is one line.'],
                  ['R', 'It is one line that belongs to the credit '
                        'committee.'],
                  ['L', 'When does it meet?'],
                  ['R', 'Tuesday. I will table it with your reasons in '
                        'it.']],
      conv_note='Three sentences, in the present tense, with a body and a '
                'day. The fourth move is to offer to put their case for '
                'them.',
      model=[['Delal', 'Half the security, on signature. You can do that.'],
             ['Fadi', 'That is outside my mandate.'],
             ['Delal', 'Your colleague said last year that it was '
                       'possible.'],
             ['Fadi', 'It may be possible. It is not mine to agree.'],
             ['Delal', 'So who agrees it?'],
             ['Fadi', 'The credit committee, which meets on Tuesday.'],
             ['Delal', 'And you will put it to them?'],
             ['Fadi', 'I will table it, with your reasons written as you '
                      'have given them.']],
      frame=[['Change this', 'to this'],
             ['the request', 'anything outside the third list'],
             ['the limit', 'that is outside my mandate, in the present'],
             ['the owner', 'the body that owns the decision'],
             ['the offer', 'to table their case, in their words, on a named '
                           'day']],
      fig=F.step_sequence('A LIMIT, HELD IN FOUR MOVES',
          ['the limit, said in the present tense and nothing added',
           'the same limit again, with the reason behind it',
           'the body that owns the decision, named',
           'the day that body meets, named',
           'an offer to table their case in their own words',
           'nothing further, however long the silence lasts'],
          stop_points=[6],
          note='The stop point is the silence. Almost every concession '
               'given at a table is given into a silence.'),
      fig_cap='Six moves, and the sixth is the hardest thing in the book to '
              'do.',
      checklist=['I said the limit in the present tense.',
                 'I gave the reason the second time, not a new reason.',
                 'I named the body that owns the decision.',
                 'I named the day it meets.',
                 'I offered to table their case in their words, and then '
                 'said nothing more.']),
],
writing=[
 dict(title='The mandate you would want to be sent in with',
      genre='mandate note',
      point='Four parts: the objective, where you may move, where you may '
            'not, and the walk-away point, with a reason on every line of '
            'the third list.',
      rubric='Write the mandate for the negotiation in the first '
             'recording: a shared facility where the counterparty wants '
             'five years and your funding runs three.',
      how='One sentence for the objective. Three or four lines in each '
          'list. Every line of the third list carries its reason.',
      prompts=['the objective, in one sentence',
               'the terms you may move, and how far',
               'the terms you may not move, and why not',
               'the walk-away point, as a combination',
               'who owns the decisions that are not yours'],
      scaffold=['Objective: ____________ .',
                'May move: ____________ , up to ____________ .',
                'May move: ____________ , up to ____________ .',
                'May not move: ____________ , because ____________ .',
                'May not move: ____________ , because ____________ .',
                'Walk away if: ____________ and ____________ .'],
      model=['Objective: a five-year facility at the agreed fee, with full '
             'security until the first completion test.',
             'May move: the term, from three years to five, if the review '
             'is annual and we may reprice at each review.',
             'May move: the first payment date, by one quarter, if the '
             'completion test moves forward by the same quarter.',
             'May not move: full security until completion test one, '
             'because the project has no other collateral.',
             'May not move: transfer of the facility without our consent, '
             'because we lend to this borrower and not to a buyer of the '
             'loan.',
             'Walk away if: the security is to be released on signature and '
             'the fee is below the agreed floor. The credit committee owns '
             'both and meets on Tuesday.'],
      fig=F.mini_table('WHAT EACH PART OF A MANDATE IS FOR',
          ['The part', 'What it saves the officer from'],
          [['the objective', 'calling a near miss a success'],
           ['where she may move', 'inventing a limit in the room'],
           ['where she may not, with reasons',
            'refusing with nothing behind it'],
           ['the walk-away point', 'one more harmless step']],
          highlight=[3]),
      fig_cap='Four parts. The fourth is the one that looks unnecessary '
              'until the second afternoon.',
      checklist=['The objective is one sentence and names a success.',
                 'Every line in the second list has a limit on it.',
                 'Every line in the third list has its reason beside it.',
                 'The walk-away point is a combination, not a single '
                 'number.',
                 'I named who owns the decisions that are not the '
                 'officer’s.']),

 dict(title='The term sheet, written in the room',
      genre='term sheet',
      point='A term sheet records what was settled, names what is open, and '
            'says plainly what is binding now.',
      rubric='Write the term sheet for the facility after the concession in '
             'the third recording: the settled terms, the open items by '
             'name, and the paragraph on what binds.',
      how='Short numbered lines. Settled terms first, open items by name '
          'with an owner, then the binding paragraph. No sentence longer '
          'than two lines.',
      prompts=['the amount and each lender’s share',
               'the term, the review and the right to reprice',
               'the fee, and what it was agreed against',
               'the security, and the test each release depends on',
               'the open items, each with a name and an owner',
               'what is binding now, and what is subject to approval'],
      scaffold=['1  Amount: ____________ . Shares: ____________ .',
                '2  Term: ____________ , with ____________ review and the '
                'right to ____________ .',
                '3  Fee: ____________ , agreed against ____________ .',
                '4  Security: ____________ until ____________ ; then '
                '____________ .',
                '5  Open: ____________ (owner: ____________ ); '
                '____________ (owner: ____________ ).',
                '6  Binding now: ____________ . Everything else is subject '
                'to ____________ .'],
      model=['1  Amount: the facility amount as agreed. Shares: sixty per '
             'cent to us, forty to the other lender.',
             '2  Term: five years, with an annual review and the right to '
             'reprice at each review.',
             '3  Fee: at the level agreed in March, agreed against the '
             'five-year term and the annual review.',
             '4  Security: full security until completion test one; then '
             'half released, and the remaining half on completion test '
             'two.',
             '5  Open: the insurance policy and insurer (owner: their '
             'project team); the account bank for project receipts (owner: '
             'our operations unit).',
             '6  Binding now: confidentiality, exclusivity for sixty days, '
             'and costs. Everything else is subject to credit approval on '
             'both sides and to documentation.'],
      fig=F.contrast('A TERM SHEET THAT WORKS, AND ONE THAT DOES NOT',
          'the one that works', ['settled terms, numbered',
                                 'open items named, with owners',
                                 'the test each release depends on',
                                 'a paragraph saying what binds now'],
          'the one that does not', ['a friendly summary',
                                    'silence about what is unresolved',
                                    'security released in stages',
                                    'nothing about approval'],
          'two pages, initialled by both',
          'six weeks of correspondence'),
      fig_cap='The same meeting, written up two ways. One of them has an '
              'owner for every loose end.',
      checklist=['Every settled term is a numbered line.',
                 'Every open item is named and has an owner.',
                 'Each security release names the test it depends on.',
                 'The fee says what it was agreed against.',
                 'The last paragraph says what binds now and what does '
                 'not.']),

 dict(title='The reply that answers a minute the same day',
      genre='reply to a minute',
      point='A one-line correction sent in the first week is a record; the '
            'same point made in week seven is an argument.',
      rubric='Write the reply the officer in the third reading should have '
             'sent: thank them for the minute, agree three terms, and '
             'correct the fourth in one sentence.',
      how='Four or five lines. Agree before you correct. State the '
          'correction as your own record, not as their error. Offer the '
          'evidence.',
      prompts=['thanks, and that you have read it against your own note',
               'the terms you agree are recorded correctly',
               'the one term your note records differently',
               'what your note actually says, in its words',
               'what you propose: a corrected minute, or both notes on '
               'file'],
      scaffold=['Thank you for the minute of ____________ , which I have '
                'read against my own note.',
                'I agree the record of ____________ , ____________ and '
                '____________ .',
                'On ____________ my note records ____________ .',
                'My note of that afternoon reads: ____________ .',
                'May I suggest ____________ , so that we are working from '
                'one record.'],
      model=['Thank you for the minute of 14 May, which I have read against '
             'my own note of the same afternoon.',
             'I agree the record of the amount, the fee and the security '
             'arrangement.',
             'On the term, my note records five years as agreed rather than '
             'as indicated subject to review.',
             'My note of that afternoon reads: term agreed at five years, '
             'annual review, right to reprice.',
             'May I suggest you circulate a corrected paragraph, or that '
             'both notes go on the file, so that we are working from one '
             'record rather than two.'],
      fig=F.step_sequence('A REPLY THAT COSTS FOUR MINUTES',
          ['the minute is read against your own note, the same day',
           'the three terms it records correctly are agreed, in writing',
           'the one term it records differently is named',
           'your own note is quoted, in its own words',
           'a corrected paragraph is proposed, or both notes go on file',
           'the reply is sent inside the week, and becomes the record'],
          stop_points=[6],
          note='The stop point is the week. After it, the same sentence is '
               'no longer a record; it is a claim.'),
      fig_cap='Six steps, four minutes, and a term that stays where it was '
              'agreed.',
      checklist=['I agreed what was right before I corrected what was '
                 'not.',
                 'I named the one term in question.',
                 'I quoted my own note in its own words.',
                 'I did not say that they were wrong.',
                 'I proposed a way to get back to one record.']),
],
cases_intro='Three situations from one negotiation. Work in threes: two '
            'argue it out and one holds the mandate and reads back, word '
            'for word, what it permits. Twelve minutes each for the first '
            'two, eighteen for the third.',
cases=[
 dict(title='The concession that is easy and not yours', tier='B',
      who=['Fadi Khadra', 'Delal Osman'],
      point='A request can be small, reasonable and outside your authority '
            'all at once, and the size of it is irrelevant.',
      situation=['It is ten past five on the second day. Everything is '
                 'agreed except one line: the counterparty wants half the '
                 'security released on signature rather than on the first '
                 'completion test. They have moved twice today. The person '
                 'asking has been straight with you throughout and is '
                 'visibly tired.',
                 'Your mandate says full security until completion test '
                 'one, because the project has no other collateral. You '
                 'believe, privately, that half on signature would be a '
                 'defensible risk and that the credit committee would '
                 'probably agree it on Tuesday. The counterparty’s own '
                 'approval lapses on Friday.'],
      facts=['Everything but one line is agreed.',
             'The mandate says full security until test one.',
             'The committee meets on Tuesday.',
             'Their approval lapses on Friday.'],
      question='What do you say in the next thirty seconds, and what do you '
               'do before Friday?',
      questions=['Write the three sentences you say, in order, before you '
                 'say anything else.',
                 'Your private view is that the committee would agree '
                 'it. Say in your own words what that view is worth here, '
                 'and what it is not worth.',
                 'Their approval lapses on Friday and the committee sits on '
                 'Tuesday. Set out what you do with those four days.'],
      how='In threes. Twelve minutes. One is the officer, one the '
          'counterparty who keeps asking pleasantly, one holds the mandate '
          'and reads the relevant line each time it is reached.',
      ask='Say the first of your three sentences out loud.',
      words=['the mandate', 'the concession', 'the counterparty',
             'to table'],
      language=[['The limit, in the present tense',
                 ['That is outside my mandate.',
                  'Full security until the first test; the project has no '
                  'other collateral.']],
                ['Naming who owns it, with a day',
                 ['The credit committee owns that line and meets on '
                  'Tuesday.',
                  'I will table it with your reasons written as you have '
                  'given them.']],
                ['Protecting their deadline without moving',
                 ['If Tuesday is too late for you, tell me today and I will '
                  'ask for an earlier sitting.',
                  'What I cannot do is agree it myself and tell them '
                  'afterwards.']]]),

 dict(title='The item they keep reopening', tier='B',
      who=['Lina Haffar', 'Fadi Khadra'],
      point='A settled item reopened for the third time is not a point of '
            'detail; it is a signal about the package, and it is answered '
            'as one.',
      situation=['The fee was settled on the first morning. It has been '
                 'raised again twice since: once when the term moved to '
                 'five years, which was fair, and once this afternoon with '
                 'no change to anything else. Each time it is raised '
                 'politely, as a small matter, by a different person on '
                 'their side.',
                 'Your side has now spent an hour of a two-day meeting on '
                 'one line. Two of your colleagues want to give half of '
                 'what is being asked, to be rid of it. One wants to '
                 'refuse flatly and move on. Nobody has asked why it keeps '
                 'coming back.'],
      facts=['The fee was settled on day one.',
             'It has been reopened twice since.',
             'The second reopening followed no change to anything else.',
             'An hour of a two-day meeting has gone on it.'],
      question='What do you say to their side, and what do you ask your own '
               'side first?',
      questions=['Write what you say across the table, in three sentences, '
                 'the third of which asks them something.',
                 'Say what a third reopening with no change behind it most '
                 'likely means, and what it would cost you to be wrong '
                 'about that.',
                 'Two colleagues want to give half of it to end the '
                 'conversation. Say in your own words what that would '
                 'teach the other side about every other line in the '
                 'package.'],
      how='In threes. Twelve minutes. One speaks for your side, one keeps '
          'raising the fee pleasantly, one holds the package and says each '
          'time whether anything else has moved.',
      ask='Say the question you would ask them, out loud.',
      words=['the concession', 'to hold a position', 'the term sheet',
             'the counterparty'],
      language=[['Tying the line back to the package',
                 ['The fee was agreed against the five-year term and the '
                  'annual review.',
                  'Nothing has moved since this morning, so the fee has not '
                  'moved either.']],
                ['Asking what is behind it',
                 ['This is the third time. May I ask what has changed on '
                  'your side?',
                  'If something has changed, tell me what, and we will look '
                  'at the package again.']],
                ['Declining to pay for quiet',
                 ['I am not going to give half of it to end the '
                  'conversation.',
                  'If I did, every other line in this document would be '
                  'reopened tomorrow.']]]),

 dict(title='Good for the branch, bad for the bank', tier='C',
      who=['Lina Haffar', 'Mazen Dib'],
      point='A deal that suits one part of an institution and damages '
            'another is the hardest kind to refuse, because everybody '
            'refusing it is suspected of protecting their own corner.',
      situation=['A regional manager has negotiated a large deposit from a '
                 'single counterparty at a rate he has agreed verbally. The '
                 'deposit would transform his region’s funding position and '
                 'is the largest single relationship he has ever brought '
                 'in. He is proud of it and has told his own team.',
                 'Treasury has looked at it and says the money is '
                 'concentrated, short, and callable at ninety days, which '
                 'means the bank would be funding five-year lending with '
                 'one depositor who can leave in a quarter. The rate is '
                 'inside the range the region may agree. Nothing in the '
                 'mandate framework names concentration, because nobody '
                 'ever brought in a deposit this size before.'],
      facts=['The deposit is the largest single relationship the region has '
             'brought in.',
             'It is callable at ninety days.',
             'The rate is inside the region’s own range.',
             'No mandate line names concentration.'],
      question='What happens to this deal, who decides, and what do you '
               'write afterwards?',
      questions=['Set out who should decide this, and the two sentences you '
                 'would use to take it there without diminishing the '
                 'regional manager.',
                 'The mandate framework does not name concentration. Say '
                 'what that silence means for this deal and what it means '
                 'for the framework.',
                 'The rate is inside the range and the risk is outside '
                 'anything the range was written for. Set out how you '
                 'explain that distinction to somebody who has already '
                 'told his team.'],
      how='In threes. Eighteen minutes. One is treasury, one is the '
          'regional manager, one holds the mandate framework and reads out '
          'what it does and does not cover. The mandate holder decides at '
          'the end and says why.',
      ask='Name the one thing you would not say to the regional manager.',
      words=['the mandate', 'the counterparty', 'the walk-away point',
             'the concession'],
      language=[['Separating the achievement from the terms',
                 ['Nobody has brought in a relationship this size before, '
                  'and that is worth saying first.',
                  'The question is not whether you did well. It is what '
                  'the bank does with it.']],
                ['Naming a risk the rulebook does not name',
                 ['The rate is inside your range and the concentration is '
                  'outside what the range was written for.',
                  'One depositor who can leave in ninety days would be '
                  'funding five-year lending.']],
                ['Sending it where it belongs',
                 ['This belongs to the assets and liabilities committee, '
                  'not to either of us.',
                  'I will write it up with your figures and your case, and '
                  'you should be in the room.']]]),
],
review_intro='Six items. Four are drills and two are the work itself. The '
             'held limit and the term sheet written in the room are what '
             'this unit is for, so give them the time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say why the nearest other term '
             'would have been wrong.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='The line written before you went in.  →  walk-away point',
      bank=['the counterparty', 'the mandate', 'the concession',
            'the fallback', 'the term sheet', 'to table',
            'to hold a position', 'the walk-away point'],
      bank_head='The eight terms',
      pics=['person', 'signcard', 'balance', 'door'],
      pairs=[['An institution with a mandate of its own that you have not '
              'read is the ____________ .', 'counterparty'],
             ['What ends an argument you could not otherwise end is your '
              '____________ .', 'mandate'],
             ['What teaches the other side what your limits are worth, if '
              'you give it for nothing, is a ____________ .', 'concession'],
             ['What is decided in the quiet and never in the room is the '
              '____________ .', 'fallback'],
             ['Two pages that tell you whether you agreed about the same '
              'thing is the ____________ .', 'term sheet'],
             ['To put it on the record so nobody can deny it was put is to '
              '____________ it.', 'table'],
             ['To repeat the reason rather than the volume is to '
              '____________ .', 'hold a position'],
             ['The line beyond which no deal beats this deal is the '
              '____________ .', 'walk-away point']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the counterparty', 'person'), ('the mandate', 'signcard'),
           ('the concession', 'balance'), ('the fallback', 'escalladder'),
           ('the term sheet', 'openform'), ('to table', 'desk'),
           ('to hold a position', 'hand'),
           ('the walk-away point', 'door')], cols=4,
          note='Cover the words and say them from the pictures, with the '
               'article.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase.'),

 dict(title='Four moves, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the line '
             'that buys something or holds something, and say what the '
             'other one gives away.',
      how='Your teacher reads each pair twice, at normal speed. Do not look '
          'at the page while you listen.',
      example='a) We are struggling with this.   b) May we take twenty '
              'minutes?  →  b',
      bank=['buys something', 'gives something away'],
      bank_head='Which one',
      pics=['balance', 'notepair', 'door', 'signcard'],
      pairs=[['a) We are struggling with this.   b) May we take twenty '
              'minutes?', 'b'],
             ['a) Three years is our limit.   b) Three years, because our '
              'own funding runs three years.', 'b'],
             ['a) This is very difficult for us.   b) Your offer has four '
              'parts and I want them on paper.', 'b'],
             ['a) We will come back to you.   b) We will answer all four '
              'parts at four o’clock.', 'b']],
      fig=F.contrast('TWO WAYS TO SAY IT, ONE OF THEM FREE',
          'what buys or holds', ['may we take twenty minutes?',
                                 'three years, because our funding runs '
                                 'three',
                                 'your offer has four parts',
                                 'we will answer all four at four '
                                 'o’clock'],
          'what gives it away', ['we are struggling with this',
                                 'three years is our limit',
                                 'this is very difficult for us',
                                 'we will come back to you'],
          'four lines with a price on them',
          'four lines with an invitation in them'),
      fig_cap='Eight lines about the same four moves. Four of them cost you '
              'nothing to say and everything afterwards.'),

 dict(title='Settled, or open?', skill='reading', kind='match',
      rubric='Match each item from the term sheet with where it belongs, '
             'and say who owns it if it is open.',
      how='Work from the first reading. Say the whole sentence.',
      bank=['settled', 'open: their project team',
            'open: our operations unit', 'binding now'],
      bank_head='Where it belongs',
      pics=['openform', 'attachment', 'tick', 'clock'],
      example='the term, at five years  —  settled',
      pairs=[['the term, at five years', 'settled'],
             ['the insurance policy and insurer',
              'open, owned by their project team'],
             ['the account bank for project receipts',
              'open, owned by our operations unit'],
             ['the second half of the security release',
              'open, tied to a test not yet defined'],
             ['exclusivity for sixty days', 'binding now'],
             ['the fee, agreed against the five-year term', 'settled']],
      fig=F.mini_table('A TERM SHEET IN THREE COLUMNS',
          ['Settled', 'Open, with an owner'],
          [['amount and shares', 'insurance: their project team'],
           ['term, at five years', 'account bank: our operations unit'],
           ['fee, against the term', 'second security release: the test'],
           ['first security release', ''],
           ['binding now: confidentiality, exclusivity, costs', '']],
          highlight=[4]),
      fig_cap='Three kinds of line. The middle column is the one that '
              'decides whether there is a dispute in six weeks.'),

 dict(title='Four offers, priced', skill='grammar', kind='short',
      rubric='Put a condition on each offer so that it buys something, and '
             'name what it bought.',
      how='One condition each, and it must be something you actually want. '
          'Then say which of the four frames you used.',
      example='We can look at the fee.  →  We can look at the fee if the '
              'annual review stays in.',
      bank=['we can … if …', 'we would … if …', 'unless …',
            'that is outside my mandate'],
      bank_head='The four frames',
      pics=['balance', 'notepair', 'door', 'signcard'],
      pairs=[['We can look at the fee.',
              'We can look at the fee if the annual review stays in'],
             ['We would consider a longer term.',
              'We would consider a longer term if we could reprice each '
              'year'],
             ['The facility opens on signature.',
              'Unless the security is registered, the facility does not '
              'open'],
             ['Half the security could come out early.',
              'That is outside my mandate; the committee meets on '
              'Tuesday']],
      fig=F.grammar_mnemonic('WITH A PRICE, AND WITHOUT',
          [('We can reduce the fee.', 'no condition',
            'a gift, and they will ask again', 'cross'),
           ('We can reduce the fee if the term goes to five.',
            'a condition', 'a trade both sides can defend', 'tick'),
           ('We would find that difficult.', 'a difficulty',
            'an invitation to make it easier', 'cross'),
           ('That is outside my mandate.', 'a limit',
            'a fact about the bank, in the present', 'tick')],
          note='Two pairs. In each pair the difference is one clause or one '
               'tense.'),
      fig_cap='Four lines. Two of them you could repeat for an hour without '
              'losing anything.'),

 dict(title='Three minutes, holding one line', skill='speaking',
      rubric='In pairs, take the limit you wrote into the third list of '
             'your mandate in 8.1. Your partner asks for it, pleasantly, '
             'four times in three minutes. Hold it.',
      how='Three minutes, timed. Say the limit, the reason, the body that '
          'owns it and the day it meets, then offer to table their case. '
          'Then say nothing. Swap.',
      model=[['Delal', 'Half the security on signature. Everything else is '
                       'agreed.'],
             ['Fadi', 'That is outside my mandate.'],
             ['Delal', 'It is one line, and we have moved twice today.'],
             ['Fadi', 'You have, and I have said so. Full security until '
                      'test one.'],
             ['Delal', 'Why until the test?'],
             ['Fadi', 'Because the project has no other collateral.'],
             ['Delal', 'Who can agree it, then?'],
             ['Fadi', 'The credit committee, on Tuesday. I will table it in '
                      'your words.']],
      fig=F.icon_cards('FOUR THINGS, THEN SILENCE',
          [('the limit, in the present tense', 'signcard'),
           ('the reason, the second time', 'speech'),
           ('the body, and the day it meets', 'calendar'),
           ('an offer to table their case', 'desk')], cols=4,
          note='Then nothing. Your partner will leave a silence; let it '
               'stand.'),
      fig_cap='Four cards and a silence. The silence is the item being '
              'practised.',
      checklist=['I said the limit in the present tense.',
                 'I gave the reason only once it was asked for, and then '
                 'every time.',
                 'I named the body and the day.',
                 'I offered to table their case in their own words.',
                 'I let the silence stand without adding anything.']),

 dict(title='The term sheet, in twenty minutes', skill='writing',
      rubric='Write the term sheet for a facility of your own: six numbered '
             'lines of settled terms, the open items by name with owners, '
             'and the paragraph that says what binds now.',
      how='Twenty minutes. Invent the figures if you must, but keep the '
          'shape exactly. Then exchange, and mark each other against the '
          'checklist.',
      model=['1  Amount and shares as agreed, each lender’s share stated '
             'beside it.',
             '2  Term: five years, annual review, with the right to '
             'reprice at each review.',
             '3  Fee: at the agreed level, agreed against the term in line '
             '2.',
             '4  Security: full until completion test one; half released '
             'then, the remainder on test two.',
             '5  Open: insurance policy and insurer (their project team); '
             'account bank for receipts (our operations unit).',
             '6  Binding now: confidentiality, exclusivity for sixty days, '
             'costs. All else subject to credit approval both sides and to '
             'documentation.'],
      fig=F.mini_table('WHAT A READER CHECKS FIRST',
          ['The reader', 'What they go to first'],
          [['your own credit committee',
            'line 6, to see what you have bound them to'],
           ['their lawyers', 'line 4, and which test each release needs'],
           ['the officer who inherits this file',
            'line 5, to see what is still owed and by whom'],
           ['you, in six weeks',
            'line 3, to see what the fee was agreed against']],
          highlight=[2]),
      fig_cap='Four readers, four different first lines. All four are in '
              'the document or none of them is served.',
      checklist=['Six numbered lines, none longer than two lines of text.',
                 'Every open item is named and has an owner.',
                 'Each security release names its test.',
                 'The fee says what it was agreed against.',
                 'The last line says what binds now and what is subject to '
                 'approval.']),
],
phrase_note='Four groups. The first two are the unit; the last two are what '
            'you say when something settled is reopened and when you are '
            'asked for something that is not yours to give.',
phrases=[['The four frames',
          ['We can reduce the fee if the term goes to five years.',
           'We would accept four years if the review were annual.',
           'Unless the security is registered, the facility does not open.',
           'That is outside my mandate; here is what is inside it.']],
         ['Buying time, and buying terms',
          ['May we take twenty minutes before we answer that?',
           'Your offer has four parts and I want them on paper.',
           'We will answer all four parts at four o’clock.']],
         ['When something settled is reopened',
          ['The fee was agreed against the five-year term and the annual '
           'review.',
           'Nothing has moved since this morning, so the fee has not moved '
           'either.',
           'This is the third time. May I ask what has changed on your '
           'side?']],
         ['When it is not yours to give',
          ['The credit committee owns that line and meets on Tuesday.',
           'I will table it with your reasons written as you have given '
           'them.',
           'What I cannot do is agree it myself and tell them '
           'afterwards.']]],
phrase_fig_title='THIRTEEN SENTENCES',
phrase_fig_cap='Thirteen sentences. The last group is the one to learn by '
               'heart, because you will need it at ten past five on the '
               'second day.',

fluency=dict(title='A negotiation in sixty seconds',
    rubric='Say the whole discipline aloud: what a mandate is, the four '
           'frames, what a concession must buy, and where a meeting is '
           'really won or lost.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All four frames every time.',
    point='You can state the whole discipline at the speed of a briefing '
          'given in a corridor on the way into the room.',
    content=['A mandate is written before the meeting, because it cannot be '
             'written during one.',
             'Four frames carry the table: we can if, we would if, unless, '
             'and outside my mandate.',
             'Nothing moves for nothing: every offer leaves your mouth with '
             'a condition on it.',
             'A position is held by repeating its reason, not by raising the '
             'voice.',
             'At a deadlock, ask for twenty minutes; nothing given at speed '
             'is worth anything.',
             'Write the term sheet in the room, with the open items named, '
             'or whoever writes the minute decides what the meeting was.'],
    words=['the mandate', 'the concession', 'the counterparty',
           'the term sheet', 'to hold a position', 'the walk-away point'],
    icons=['signcard', 'balance', 'openform', 'door'],
    ask='Which of the six lines fell out first when you had only sixty '
        'seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='ACROSS THE TABLE, ON ONE PAGE',
end_fig_steps=['A mandate is written in the quiet: the objective, where you '
               'may move, where you may not with reasons, and the '
               'walk-away point.',
               'Every offer carries a condition. We can if, and we would '
               'if. Nothing moves for nothing.',
               'A limit is said in the present tense, with the body that '
               'owns it and the day that body meets.',
               'A position is held by repeating its reason. The reason does '
               'not get louder and it does not change.',
               'At a deadlock ask for twenty minutes, count the offer on '
               'paper, and re-read the walk-away point.',
               'Write the term sheet in the room, with the open items named '
               'and owned, however late it is.',
               'Whoever writes the minute decides what the meeting was, so '
               'answer one the same day or not at all.'],
end_fig_cap='The whole of Unit 2 on one page.',
end_fig_note='Seven lines. The third ends arguments you cannot win and the '
             'last saves terms you thought you had.',
p10_ask='Which of the seven lines would change the next meeting you are '
        'sent into?',
p10_recap=['You can state a position with its reason, and hold it without '
           'hardening or softening.',
           'You can attach a condition to every offer, and say afterwards '
           'what each movement bought.',
           'You can refuse what is not yours to give, name who owns it, and '
           'write up the meeting so that neither side can read it two '
           'ways.'],
)
