# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=9,
level='B1.2',
allow=['authority', 'escalation', 'obligation', 'threshold'],
title='A Concern, and Who Holds It',
strap='CEFR B1.2  ·  Grammar: obligation and the language of escalation  '
      '·  What you must do, what is not yours to decide, and by when',
threads={'domain': ['the concern', 'the escalation', 'the authority'],
         'function': ['saying what you must do', 'saying whose decision it '
                      'is', 'naming a deadline']},
can_do=['say what you must do and what you may not do, in plain English',
        'say whose decision something is, without arguing about it',
        'raise a concern in writing, with a date and a named person',
        'explain to a customer why you cannot decide his question',
        'name the deadline you are working to and what happens at it'],
recycles='Unit 8, where you wrote down half an hour. A concern is the same '
         'discipline applied to something that has not gone wrong yet.',
prepares='Unit 10, where you bring the whole book together and summarise a '
         'file that is ready.',

warm=['You have a concern you cannot prove. Is that worth raising, and who '
      'to?',
      'A customer asks you to decide something that is not yours to decide. '
      'What do you say first?',
      'What is the difference between telling somebody and escalating '
      'something?'],
warm_fig=F.step_sequence('WHAT HAPPENS TO A CONCERN',
    ['you notice something you cannot settle yourself',
     'you write down what you saw, in order, with the times',
     'you pass it to the person whose decision it is',
     'that person has a deadline, and so do you',
     'the answer comes back and goes on the file',
     'if no answer comes, you raise it again, higher'],
    stop_points=[3, 6],
    note='The two stop points are the two moments an officer is on his '
         'own: the handing over, and the second time of asking.'),
warm_fig_cap='Six steps. Only the first one happens by itself; every other '
             'one is somebody doing something on purpose.',
warm_fig_alt='Raising a concern is not an accusation. It is a question '
             'handed to the person who is paid to answer it.',
warm_fig2=F.icon_cards('FIVE WORDS OF AN ESCALATION',
    [('the concern', 'flash'), ('the obligation', 'balance'),
     ('the escalation', 'escalladder'), ('the authority', 'signcard'),
     ('the second note', 'envelope')], cols=5,
    note='Five words. By the end of this unit you can raise a concern in '
         'writing, to the right person, with a date on it.'),
warm_fig2_cap='The words of an escalation.',

preview_intro='Eight terms carry this unit. Read each one aloud and then the '
              'example. Two of them are about whose job something is, and '
              'that is the heart of the unit.',
set=[
 dict(term='the concern', pos='noun', thread='domain',
      definition='something you have noticed that may be wrong and that you '
                 'cannot settle yourself',
      example='A concern is not an accusation and it does not have to be '
              'proved before it is written down.',
      collocation='to have a concern  ·  a concern about', recycle=[10]),
 dict(term='to raise', pos='verb', thread='function',
      definition='to put a concern in front of somebody, in writing, on a '
                 'named day',
      example='I raised it with the operations officer on Tuesday and wrote '
              'the time on the file.',
      collocation='to raise a concern  ·  raised with', recycle=[10]),
 dict(term='the obligation', pos='noun', thread='domain',
      definition='something you must do, whether you want to or not and '
                 'whoever asks you not to',
      example='An obligation does not get smaller because the customer is '
              'an old friend of the branch.',
      collocation='to be under an obligation  ·  it is an obligation to',
      recycle=[10]),
 dict(term='the escalation', pos='noun', thread='domain',
      definition='passing something up to somebody with more authority, '
                 'because of what it is',
      example='An escalation happens because of what the thing is, not '
              'because somebody has lost his temper.',
      collocation='to escalate  ·  the escalation route', recycle=[10]),
 dict(term='the authority', pos='noun', thread='domain',
      definition='the right to decide something, given to a named person in '
                 'writing',
      example='Nobody has the authority to agree it this afternoon, and '
              'saying so is not refusing.',
      collocation='to have the authority  ·  within his authority',
      recycle=[10]),
 dict(term='the threshold', pos='noun', thread='domain',
      definition='the amount or the point at which a different rule starts '
                 'to apply',
      example='Above the threshold the decision moves upstairs, and the '
              'threshold is not a target to stay under.',
      collocation='above the threshold  ·  to reach a threshold',
      recycle=[10]),
 dict(term='the second note', pos='noun', thread='domain',
      definition='the note you send the day after a deadline has passed, '
                 'with the first note attached to it',
      example='A second note is four lines of dates, and sending it is the '
              'officer own decision.',
      collocation='to send a second note  ·  the second time of asking',
      recycle=[10]),
 dict(term='the record', pos='noun', thread='domain',
      definition='what is written down, with dates, that can be read by '
                 'somebody who was not there',
      example='The record is what is left when everybody who remembers has '
              'gone somewhere else.',
      collocation='for the record  ·  on the record', recycle=[10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF AN ESCALATION',
    [('the concern', 'something you cannot settle'),
     ('to raise', 'to put it in front of somebody'),
     ('the obligation', 'what you must do anyway'),
     ('the escalation', 'upwards, because of what it is'),
     ('the authority', 'the right to decide, in writing'),
     ('the threshold', 'where a different rule starts'),
     ('the second note', 'the day after the deadline'),
     ('the record', 'what is left when memory has gone')]),
set_fig_title='THE EIGHT WORDS OF AN ESCALATION',
set_fig_cap='Three words about what you do, three about who decides and '
            'when, and two about what is written down.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud.',
    pairs=[['the concern', 'something you cannot settle yourself'],
           ['to raise', 'to put it in front of somebody, in writing'],
           ['the obligation', 'something you must do anyway'],
           ['the escalation', 'passing it up because of what it is'],
           ['the authority', 'the right to decide, given in writing'],
           ['the threshold', 'the point where a different rule starts']]),
p1_ask='Which two of the eight are about whose job a decision is?',
p1_icons=['flash', 'balance', 'escalladder', 'signcard'],
p1_recap=['Three words about what you do: the concern, to raise, the '
          'obligation.',
          'Three about who decides and when, and two about what is written '
          'down afterwards.'],

receptive=[
 dict(term='the escalation route', definition='the named order of people a '
                                              'concern goes up through',
      example='An escalation route with no names on it stops at the first '
              'person who is on leave.'),
 dict(term='the authority list', definition='the written list of who may '
                                             'decide what, by name',
      example='An authority list is read twice a year and remembered on '
              'the day somebody asks for something unusual.'),
 dict(term='the exception', definition='something agreed outside the usual '
                                       'rule, in writing, by somebody with '
                                       'the authority',
      example='An exception that was never written down is not an '
              'exception; it is a problem waiting for an examiner.'),
 dict(term='the conflict of interest',
      definition='a position where somebody decides about something he has '
                 'a personal share in',
      example='A conflict of interest is not a wrong thing done; it is a '
              'position that has to be declared.'),
 dict(term='to declare', definition='to say in writing that something '
                                    'about you touches the decision',
      example='You declare it and then stand out of the decision, and both '
              'halves matter.'),
 dict(term='to withhold', definition='to keep something back that somebody '
                                     'is entitled to',
      example='Nobody is asked to withhold a record from the people whose '
              'job it is to read it.'),
 dict(term='the whistle-blowing policy',
      definition='the written route for raising a concern when the usual '
                 'route is the problem',
      example='A whistle-blowing policy is most useful in a bank where '
              'nobody has ever had to use it.'),
 dict(term='the regulator', definition='the public body that supervises '
                                       'banks and can ask for anything',
      example='The regulator reads the record, and the record is all it '
              'reads.'),
 dict(term='the breach', definition='a rule that has actually been broken',
      example='A breach is reported upwards on a named day, whatever else '
              'is happening that week.'),
 dict(term='the protection', definition='the rule that somebody who raises '
                                        'a concern properly is not '
                                        'punished for it',
      example='Protection is written into the policy because a bank wants '
              'the twelfth concern as much as the first.'),
],
p2_ask='Which three of these ten are written documents, and which two are '
       'things you do?',
p2_recap=['Eight terms you can now use, from the concern to the record.',
          'Ten more you can recognise, from the escalation route to the '
          'protection.'],

g_point='obligation and the language of escalation',
g_source='Barada Bank, compliance manual, section 1',
g_rule=['Say a duty with must or have to: you must raise it the same day; '
        'you have to write the time down.',
        'Say a thing you may not do yet with may not or cannot: you may not '
        'agree it until the limit has been raised.',
        'Say whose decision it is with it is for: it is for the committee '
        'to decide, not for the branch.',
        'Say a condition that starts a duty with if or where: if the amount '
        'is above the threshold, you are required to escalate it.',
        'Keep must for the rule and I will for your own promise: you must '
        'be told by Thursday; I will write to you on Wednesday.'],
g_fig=('TWO WAYS TO SAY THE SAME RULE', 'AS A FEELING',
       ['I think somebody should look at this.',
        'I would rather not agree it today.',
        'It is probably not my decision.',
        'Maybe we should tell compliance.'],
       'AS AN OBLIGATION',
       ['This must be raised with compliance today.',
        'I may not agree it until the limit has been raised.',
        'It is for the credit committee to decide.',
        'Where the amount is above the threshold, I am required to '
        'escalate it.'],
       'four sentences about what I feel',
       'four sentences about what the rule says'),
g_fig_cap='The right column is not harder or colder. It is the same four '
          'sentences with the speaker taken out of them.',
g_mnemonic_title='MUST, MAY NOT, IT IS FOR, REQUIRED TO',
g_mnemonic=[('You must …', 'the duty on you',
             'You must raise it the same day.', 'balance'),
            ('You may not … until …', 'what you may not do yet',
             'You may not agree it until the limit has been raised.',
             'cross'),
            ('It is for … to …', 'whose decision it is',
             'It is for the credit committee to decide.', 'signcard'),
            ('Where … , you are required to …', 'the condition that '
                                                'starts the duty',
             'Where the amount is above the threshold, you are required '
             'to escalate it.', 'escalladder')],
g_mnemonic_cap='Four frames. The third one ends more arguments than the '
               'other three together.',
g_mnemonic_note='Must, may not, it is for, required to. None of the four '
                'has the word I in it, and that is the point of them.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing word, and say which of the four '
                         'frames you have used.',
      example='You ____________ raise it the same day.  →  must',
      how='Ask whether the sentence is a duty, a thing you may not do, somebody '
          'else decision, or a condition.',
      pairs=[['You ____________ raise it the same day.', 'must'],
             ['I ____________ not agree it until the limit has been '
              'raised.', 'may'],
             ['It is ____________ the credit committee to decide.', 'for'],
             ['____________ the amount is above the threshold, you are '
              'required to escalate it.', 'Where'],
             ['You ____________ to write the time down as well.', 'have'],
             ['Nobody in this branch has the ____________ to agree it '
              'today.', 'authority']]),
 dict(kind='short', rubric='Rewrite each feeling as an obligation, and say '
                           'what you took out.',
      example='I think somebody should look at this.  →  This must be '
              'raised with compliance today.',
      how='Take the speaker out and put the rule in. One sentence each.',
      pairs=[['I think somebody should look at this.',
              'This must be raised with compliance today'],
             ['I would rather not agree it today.',
              'I may not agree it until the limit has been raised'],
             ['It is probably not my decision.',
              'It is for the credit committee to decide'],
             ['Maybe we should tell compliance about the amount.',
              'Where the amount is above the threshold we are required to '
              'tell compliance']]),
 dict(kind='choice', rubric='Choose the sentence that says whose decision '
                            'it is, and say what the other one leaves open.',
      example='a) I cannot really agree that.   b) It is for the committee '
              'to agree it.  →  b',
      how='Ask who is named in the sentence as the decider.',
      pairs=[['a) I cannot really agree that.   b) It is for the committee '
              'to agree it.', 'b'],
             ['a) Somebody will have to look at it.   b) It is for the head '
              'of compliance to look at it.', 'b'],
             ['a) That is above my level.   b) Amounts above the threshold '
              'are for the committee.', 'b'],
             ['a) I am not allowed, I think.   b) I may not agree it until '
              'the limit is raised.', 'b']]),
 dict(kind='sort', rubric='Sort each sentence into what it does, and say '
                          'which frame carried it.',
      example='You must raise it the same day.  →  a duty on you',
      how='Four groups. Say the frame aloud before you sort.',
      pairs=[['You must raise it the same day.', 'a duty on you'],
             ['You may not agree it until the limit is raised.',
              'something you may not do yet'],
             ['It is for the committee to decide.',
              'whose decision it is'],
             ['Where the amount is above the threshold, you must '
              'escalate.', 'a condition that starts a duty'],
             ['You have to write the time down.', 'a duty on you'],
             ['Nobody here has the authority to agree it.',
              'whose decision it is']]),
],
p3_ask='Which of the four frames would you use with a customer who is in a '
       'hurry and not unreasonable?',
p3_icons=['balance', 'cross', 'signcard', 'escalladder'],
p3_recap=['Four frames: must, may not, it is for, and required to.',
          'None of the four contains the word I, which is why none of them '
          'can be argued with as an opinion.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      how='The eight terms are on the preview page.',
      example='The right to decide, given in writing.  →  authority',
      pairs=[['Something you have noticed and cannot settle yourself is a '
              '____________ .', 'concern'],
             ['To put it in front of somebody in writing is to '
              '____________ it.', 'raise'],
             ['Something you must do whoever asks you not to is an '
              '____________ .', 'obligation'],
             ['Passing something up because of what it is, is an '
              '____________ .', 'escalation'],
             ['The right to decide, given to a named person in writing, is '
              'the ____________ .', 'authority'],
             ['The point at which a different rule starts is the '
              '____________ .', 'threshold'],
             ['The four lines you send the day after a deadline are the '
              '____________ .', 'second note'],
             ['What is left when everybody who remembers has gone is the '
              '____________ .', 'record']]),
 dict(kind='odd', rubric='Circle the one that does not belong, and say what '
                         'the other three have in common.',
      how='Say the whole group aloud first.',
      example='must · have to · required to · would rather  →  would '
              'rather',
      pairs=[['must · have to · required to · would rather',
              'would rather'],
             ['the concern · the breach · the near miss · the deadline',
              'the deadline'],
             ['the committee · the head of compliance · the manager · the '
              'customer', 'the customer'],
             ['Tuesday · by Thursday · the fifth · as soon as possible',
              'as soon as possible']]),
 dict(kind='match', rubric='Match the term with the question it answers.',
      how='Say the whole sentence, not only the word.',
      example='the authority  —  who may decide this?',
      pairs=[['the concern', 'what have you noticed?'],
             ['to raise', 'what did you do about it?'],
             ['the obligation', 'what must you do anyway?'],
             ['the authority', 'who may decide this?'],
             ['the threshold', 'where does a different rule start?'],
             ['the second note', 'what goes out the day after?']]),
 dict(kind='short', rubric='Answer about your own branch, in a few words, '
                           'and say why that is so.',
      how='Answer about the branch you actually work in.',
      example='Who do you raise a concern with?  (your own answer)',
      pairs=[['Who do you raise a concern with first?',
              'your own answer'],
             ['What is the threshold above which a decision moves upstairs?',
              'your own answer'],
             ['Is the escalation route written down where you work?',
              'your own answer'],
             ['What deadline do you work to when you raise something?',
              'your own answer']]),
 dict(kind='tf', rubric='True or false, and say which word in the sentence '
                        'settles it.',
      how='One sentence each. Correct the false ones out loud.',
      example='A concern has to be proved before it is raised.  →  false',
      pairs=[['A concern has to be proved before it is raised.', 'false'],
             ['An escalation happens because of what the thing is.',
              'true'],
             ['The threshold is a figure to try to stay under.', 'false'],
             ['Authority is given to a named person in writing.', 'true'],
             ['A deadline with nobody name against it is a deadline.',
              'false'],
             ['An obligation is smaller if the customer is an old friend.',
              'false']]),
],
p4_ask='Which of the eight terms is the one people most often use when they '
       'mean something else?',
p4_recap=['Five drills on the eight terms, including the difference between '
          'a concern and a breach.',
          'A concern does not have to be proved, a threshold is not a '
          'target, and a deadline needs a name against it.'],
listen_intro='Three recordings. The first is an officer learning whose '
             'decision a thing is. The second is a customer who wants you '
             'to decide it anyway. The third is what you do when the person '
             'you raised it with has not answered.',
listening=[
 dict(title='Whose decision is it?', genre='colleague exchange',
      speakers=['Nour Tannous', 'Delal Osman'],
      what='Nour Tannous taking Delal through a concern and asking, at '
           'every step, whose decision the next thing is',
      point='Most of an escalation is knowing whose decision each step is, '
            'and almost none of it is yours.',
      conv_lines=[['L', 'You have a concern. Whose decision is the first '
                        'one?'],
                  ['R', 'Mine. Whether to write it down at all.'],
                  ['L', 'Good. And the second?'],
                  ['R', 'Not mine. Whether it is a breach.'],
                  ['L', 'So what do you do with the second one?'],
                  ['R', 'I hand it to you, in writing, today.']],
      conv_note='Two decisions, and only the first one belongs to the '
                'officer. That is the shape of every escalation.',
      conv_cap='The first decision is yours and the rest are not. Knowing '
               'that is most of the work.',
      fig=F.step_sequence('WHOSE DECISION, AT EACH STEP',
          ['whether to write it down — yours',
           'whether it is a breach — the head of compliance',
           'whether the limit moves — the credit committee',
           'whether to tell the regulator — the head of compliance',
           'whether to raise it again on Friday — yours'],
          stop_points=[1, 5],
          note='The two steps that are yours are the first and the last. '
               'Both of them are about writing, not deciding.'),
      fig_cap='Five steps, two of them yours. Both of yours are things '
              'nobody can do for you.',
      script=[['Nour', 'Tell me the concern in one sentence.'],
              ['Delal', 'Three transfers in a week, all just under the '
                        'threshold.'],
              ['Nour', 'Just under. How far under?'],
              ['Delal', 'Nine thousand eight hundred, three times.'],
              ['Nour', 'And the threshold is ten thousand.'],
              ['Delal', 'Yes. I may be seeing something that is not '
                        'there.'],
              ['Nour', 'You may be. Does that change what you do?'],
              ['Delal', 'No. I write it down either way.'],
              ['Nour', 'That is the first decision, and it is yours.'],
              ['Delal', 'Whether to write it down at all.'],
              ['Nour', 'Now the second. Is it a breach?'],
              ['Delal', 'I do not know. Nothing was over the threshold.'],
              ['Nour', 'Whose decision is that one?'],
              ['Delal', 'Yours. It is for compliance to say.'],
              ['Nour', 'Say it as a sentence, with it is for.'],
              ['Delal', 'It is for the head of compliance to decide.'],
              ['Nour', 'Good. What may you not do in the meantime?'],
              ['Delal', 'I may not tell the customer what I have noticed.'],
              ['Nour', 'Correct, and that is not rudeness. It is the rule.'],
              ['Delal', 'May I ask him about the three transfers at all?'],
              ['Nour', 'You may ask about his business. You say no more.'],
              ['Delal', 'And if he asks me why I am asking?'],
              ['Nour', 'You say the bank asks every customer in this '
                       'position.'],
              ['Delal', 'Which is true. We ask everybody.'],
              ['Nour', 'Which is why that sentence is safe to say.'],
              ['Delal', 'Then the third decision. Does his limit change?'],
              ['Nour', 'Not mine either. That is the credit committee.'],
              ['Delal', 'So I hand the same note to two places.'],
              ['Nour', 'One note. Two readers, both named on it.'],
              ['Delal', 'And a deadline. What deadline do I put?'],
              ['Nour', 'Mine is two working days. Write that in.'],
              ['Delal', 'Two working days. So Thursday.'],
              ['Nour', 'Thursday. And what happens on Friday?'],
              ['Delal', 'If nothing has come back, I raise it again.'],
              ['Nour', 'Higher. And that is your decision as well.'],
              ['Delal', 'The first and the last are mine. The middle is '
                        'not.'],
              ['Nour', 'Say that to your tellers. They will remember it.']],
      pre=dict(rubric='Before you listen, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs.',
          items=['Which decisions about a concern do you think are yours?',
                 'May you tell a customer what you have noticed?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say whose decision '
                 'that step is.',
          example='Three transfers in a week, all just under the '
                  '____________ .  →  threshold',
          pairs=[['Three transfers in a week, all just under the '
                  '____________ .', 'threshold'],
                 ['No. I write it ____________ either way.', 'down'],
                 ['It is for the head of ____________ to decide.',
                  'compliance'],
                 ['I may not ____________ the customer what I have '
                  'noticed.', 'tell'],
                 ['You may ask about his business. You say no '
                  '____________ .', 'more'],
                 ['If nothing has come back, I ____________ it again.',
                  'raise']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that person decides '
                 'it.',
          example='Whose is the first decision?  (yours, whether to write '
                  'it down)',
          pairs=[['Whose is the first decision, and what is it?',
                  'yours: whether to write it down'],
                 ['Who decides whether it is a breach?',
                  'the head of compliance'],
                 ['What may you not do while it is with compliance?',
                  'tell the customer what you have noticed'],
                 ['What happens on Friday if no answer comes?',
                  'you raise it again, higher']])}),

 dict(title='The customer who wants you to decide',
      genre='customer explanation',
      speakers=['Delal Osman', 'Mr Shawa'],
      what='Delal telling a customer, four times in four ways, that the '
           'decision he wants is not hers to make',
      point='Saying that a decision is not yours is not refusing, and it '
            'works better if you say whose it is and by when.',
      conv_lines=[['L', 'You have known me eleven years. Just agree it.'],
                  ['R', 'It is for the credit committee to agree it.'],
                  ['L', 'You can telephone them now.'],
                  ['R', 'I can write to them today. They sit on Monday.'],
                  ['L', 'And if they say no?'],
                  ['R', 'Then I telephone you on Monday and tell you why.']],
      conv_note='Four refusals and not one of them says no. Each one names '
                'somebody else and a day.',
      conv_cap='A customer pushing, and an officer who keeps naming the '
               'committee and the Monday.',
      fig=F.contrast('TWO WAYS TO SAY THE SAME THING',
          'as a refusal', ['I cannot do that.',
                           'That is not allowed.',
                           'I am not able to help you.',
                           'You will have to wait.'],
          'as an obligation and a route',
          ['It is for the credit committee to agree it.',
           'I may not agree it until the limit has been raised.',
           'I will write to them today and they sit on Monday.',
           'I will telephone you on Monday, whatever they say.'],
          'Four sentences that sound like a closed door.',
          'Four sentences with a person and a day in them.'),
      fig_cap='The same answer twice. The right-hand column takes nine '
              'words longer and keeps the customer.',
      script=[['Shawa', 'Delal, I need the limit raised by tomorrow.'],
              ['Delal', 'I understand. May I tell you where it goes?'],
              ['Shawa', 'I know where it goes. You decide it.'],
              ['Delal', 'I do not. It is for the credit committee.'],
              ['Shawa', 'You have known me for eleven years.'],
              ['Delal', 'Eleven years, and every one of them in the file.'],
              ['Shawa', 'Then tell them that and sign it yourself.'],
              ['Delal', 'I may not agree it. I have no authority to.'],
              ['Shawa', 'Nobody will know.'],
              ['Delal', 'The file will know, and so will I.'],
              ['Shawa', 'That is a hard answer.'],
              ['Delal', 'It is the only one I have. Here is what I can '
                        'do.'],
              ['Shawa', 'Go on, then.'],
              ['Delal', 'I write the assessment today, with four years on '
                        'one page.'],
              ['Shawa', 'And the committee reads it when?'],
              ['Delal', 'They sit on Monday morning. Your file is on it.'],
              ['Shawa', 'Monday is four days away.'],
              ['Delal', 'It is. And nobody can make Monday into tomorrow.'],
              ['Shawa', 'What if I come in and speak to the manager?'],
              ['Delal', 'You may. He will tell you the same thing.'],
              ['Shawa', 'Because he has no authority either.'],
              ['Delal', 'Not above the threshold. It is written down.'],
              ['Shawa', 'And if they say no on Monday?'],
              ['Delal', 'I telephone you on Monday and tell you why.'],
              ['Shawa', 'You will tell me the reason, not just the no?'],
              ['Delal', 'The reason, as far as I am allowed to give it.'],
              ['Shawa', 'That is something, at least.'],
              ['Delal', 'And if they say yes, you hear it the same '
                        'morning.'],
              ['Shawa', 'Write it down so I know what you promised.'],
              ['Delal', 'I will write it and read it back to you now.'],
              ['Shawa', 'Read it.'],
              ['Delal', 'Assessment today. Committee Monday. My call '
                        'Monday.'],
              ['Shawa', 'Three things with days on them.'],
              ['Delal', 'Three things with days on them. That is what I '
                        'can give you.']],
      pre=dict(rubric='Before you listen, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs.',
          items=['What do you say first when a customer asks you to '
                 'decide?',
                 'Is naming the committee a refusal?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say which frame it '
                 'belongs to.',
          example='It is ____________ the credit committee.  →  for',
          pairs=[['It is ____________ the credit committee.', 'for'],
                 ['I may not agree it. I have no ____________ to.',
                  'authority'],
                 ['The ____________ will know, and so will I.', 'file'],
                 ['They sit on ____________ morning. Your file is on it.',
                  'Monday'],
                 ['Not above the ____________ . It is written down.',
                  'threshold'],
                 ['Three things with ____________ on them.', 'days']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why it kept the customer '
                 'in the room.',
          example='Whose decision is the limit?  (the credit committee)',
          pairs=[['Whose decision is the limit above the threshold?',
                  'the credit committee'],
                 ['What three things did Delal promise?',
                  'assessment today, committee Monday, a call Monday'],
                 ['Why will the manager say the same?',
                  'he has no authority above the threshold either'],
                 ['What did Delal do at the end?',
                  'read the three promises back']])}),

 dict(title='Nobody has answered yet', genre='problem exchange',
      speakers=['Araxi Boghossian', 'Bassel Ayoub'],
      what='Araxi and Bassel working out what to do on the day after a '
           'deadline that nobody met',
      point='A deadline that passes is not the end of a concern; it is the '
            'start of the second escalation, and that one is yours.',
      conv_lines=[['L', 'I raised it on Tuesday. Nothing has come back.'],
                  ['R', 'What deadline did you put on it?'],
                  ['L', 'Two working days. So Thursday.'],
                  ['R', 'It is Friday. So what must you do today?'],
                  ['L', 'Raise it again, higher, and say it is the second '
                        'time.'],
                  ['R', 'And keep the first note attached to the second.']],
      conv_note='Six turns and no complaint about anybody. The second note '
                'carries the first one with it.',
      conv_cap='A deadline has passed and the officer is not waiting any '
               'longer. Nobody is being blamed for it.',
      fig=F.form_annotated('THE SECOND NOTE, LINE BY LINE',
          'what goes on it, and nothing else',
          [['first', 'Raised with the operations officer on Tuesday 4 '
                     'November at 11:20.'],
           ['deadline', 'Deadline given: two working days, Thursday 6 '
                        'November.'],
           ['now', 'No answer received by Friday 7 November, 09:00.'],
           ['action', 'Raised with the head of compliance today, Friday 7 '
                      'November.']],
          callouts=[(1, 'A deadline you wrote down is a deadline you can '
                        'point to.'),
                    (3, 'Second time of asking, and one step higher.')],
          note='Four lines. Not one of them says anybody was slow, and the '
               'reader can see it anyway.'),
      fig_cap='Four lines of a second note. The dates do the complaining so '
              'that the officer does not have to.',
      script=[['Bassel', 'Araxi, I raised something on Tuesday morning.'],
              ['Araxi', 'With whom, and at what time?'],
              ['Bassel', 'With the operations officer, twenty past eleven.'],
              ['Araxi', 'And what deadline did you write on it?'],
              ['Bassel', 'Two working days. That makes Thursday.'],
              ['Araxi', 'Today is Friday. Has anything come back?'],
              ['Bassel', 'Nothing. Not a word.'],
              ['Araxi', 'Then the deadline has passed. What must you do?'],
              ['Bassel', 'Wait until Monday, I thought. She is busy.'],
              ['Araxi', 'She is busy. Is that in the rule anywhere?'],
              ['Bassel', 'No. The rule says two working days.'],
              ['Araxi', 'So what must you do today?'],
              ['Bassel', 'Raise it again, one step higher.'],
              ['Araxi', 'To whom, by name?'],
              ['Bassel', 'The head of compliance. Nour Tannous.'],
              ['Araxi', 'And what do you say about the first note?'],
              ['Bassel', 'That I sent it, and when, and to whom.'],
              ['Araxi', 'Attach it. Do not retype it.'],
              ['Bassel', 'Attach the first note to the second one.'],
              ['Araxi', 'What do you not write in the second note?'],
              ['Bassel', 'That nobody answered me. That sounds like a '
                         'complaint.'],
              ['Araxi', 'It is not a complaint. But write the dates '
                        'instead.'],
              ['Bassel', 'No answer received by Friday at nine.'],
              ['Araxi', 'That is the sentence. It says everything.'],
              ['Bassel', 'And it does not say she was slow.'],
              ['Araxi', 'A reader can work that out without your help.'],
              ['Bassel', 'Do I tell the operations officer I have done '
                         'this?'],
              ['Araxi', 'You do. Today, and in one line.'],
              ['Bassel', 'She will think I went over her head.'],
              ['Araxi', 'You went over the deadline. That is different.'],
              ['Bassel', 'May I say that to her in those words?'],
              ['Araxi', 'Say it in those words. It is the whole answer.'],
              ['Bassel', 'And if the second deadline passes as well?'],
              ['Araxi', 'Then it goes higher again, and you write that '
                        'too.']],
      pre=dict(rubric='Before you listen, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs.',
          items=['What would you do the day after a deadline passed?',
                 'Is raising something higher going over somebody head?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say what it does on '
                 'the second note.',
          example='Two working ____________ . That makes Thursday.  →  '
                  'days',
          pairs=[['Two working ____________ . That makes Thursday.',
                  'days'],
                 ['She is busy. Is that in the ____________ anywhere?',
                  'rule'],
                 ['Raise it again, one step ____________ .', 'higher'],
                 ['Attach it. Do not ____________ it.', 'retype'],
                 ['No answer ____________ by Friday at nine.', 'received'],
                 ['You went over the ____________ . That is different.',
                  'deadline']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why the dates are enough.',
          example='What must he do on Friday?  (raise it again, higher)',
          pairs=[['What must he do on the Friday?',
                  'raise it again, one step higher'],
                 ['What goes in the second note about the first?',
                  'the date, the time and who it went to'],
                 ['What does he not write in the second note?',
                  'that nobody answered him'],
                 ['What does he say to the operations officer?',
                  'that he went over the deadline, not her head']])}),
],
read_intro='Three texts. The first is why a bank writes down who may decide '
           'what. The second is four sentences that carry almost every '
           'duty. The third is a branch that counted its own escalations '
           'and found the ones that had stopped halfway.',
reading=[
 dict(title='Why a bank writes down who decides', genre='procedure note',
      source='Barada Bank, compliance manual, part 1',
      source_tier='internal',
      point='Authority is written down so that nobody has to guess, and so '
            'that saying no is never personal.',
      fig=F.mini_table('WHO MAY DECIDE WHAT',
          ['The decision', 'Who may take it'],
          [['whether to write a concern down', 'the officer who noticed it'],
           ['whether it is a breach', 'the head of compliance'],
           ['whether a limit moves above the threshold',
            'the credit committee'],
           ['whether to raise it a second time',
            'the officer who raised it first']],
          highlight=[2]),
      fig_cap='Four decisions. The two at the top and the bottom belong to '
              'the officer, and both of them are about writing.',
      text=['Every bank writes down who may decide what. The list is boring '
            'and it is read twice a year. It is also the thing that makes a '
            'branch possible, because it means nobody has to guess.',
            'Think about what guessing costs. A customer asks for something '
            'above the limit. If nobody knows whose decision it is, three '
            'things can happen. Somebody agrees it who should not have. '
            'Somebody refuses it who had no need to. Or the customer is '
            'sent away with no answer and no day.',
            'Written authority removes all three. The officer can say that '
            'it is for the credit committee to decide, which is not a '
            'refusal, and name the Monday they sit. Nobody is pretending to '
            'have power he has not got. Nobody has to be brave.',
            'The same list protects the officer in the other direction. If '
            'a customer, a colleague or a manager asks you to agree '
            'something above your authority, the answer is not about '
            'being brave. It is about a line in a document. You may not agree '
            'it, and that sentence is the same for everybody who asks.',
            'Notice that two decisions on the list belong to the officer '
            'and nobody else. The first is whether to write a concern down '
            'at all. Nobody can take that one from you, and it does not '
            'need proof. The last is whether to raise it a second time when '
            'the deadline has passed. That one is yours as well.',
            'One more thing about the list is worth knowing. It names '
            'people, not departments. A concern raised with operations '
            'stops at whoever happens to open the post; a concern raised '
            'with a named officer has somebody whose name is against it. '
            'That is why the list is read twice a year and why it is '
            'reprinted whenever anybody moves desk.',
            'Those two are the only decisions in an escalation that cannot '
            'be made by anybody else. Everything in between is a question '
            'handed to the person who is paid to answer it. An officer who '
            'understands that goes home on time more often than one who '
            'does not.'],
      pre=dict(rubric='Before you read, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What goes wrong when nobody knows whose decision it is?',
                 'Which decisions about a concern cannot be taken by '
                 'anybody else?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='Written authority means nobody has to ____________ .  '
                  '→  guess',
          pairs=[['Written authority means nobody has to ____________ .',
                  'guess'],
                 ['The officer can say that it is for the credit '
                  '____________ to decide.', 'committee'],
                 ['Nobody has to be ____________ .', 'brave'],
                 ['The answer is not about being ____________ .', 'brave'],
                 ['The first decision is whether to write a concern '
                  '____________ .', 'down'],
                 ['It does not need ____________ .', 'proof']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why the rule is written '
                 'that way.',
          example='Whose decision is a limit above the threshold?  (the '
                  'committee)',
          pairs=[['What are the three things guessing can cause?',
                  'agreed wrongly, refused needlessly, or no answer'],
                 ['Why is naming the committee not a refusal?',
                  'it names a decider and a day'],
                 ['Which two decisions are the officer own?',
                  'writing it down, and raising it again'],
                 ['Why is saying you may not agree it easier?',
                  'it is the same sentence for everybody']])}),

 dict(title='Four sentences that carry a duty',
      genre='argued explanation',
      source='Barada Bank, compliance manual, part 2',
      source_tier='internal',
      point='Must, may not, it is for, and required to carry almost every '
            'duty in a bank, and none of them has the word I in it.',
      fig=F.phrase_box('THE FOUR FRAMES, AND WHAT EACH ONE SETTLES',
          [('the duty on you',
            ['You must raise it the same day.',
             'You have to write the time down as well.']),
           ('what you may not do yet',
            ['You may not agree it until the limit has been raised.',
             'Nobody may change the record afterwards.']),
           ('whose decision it is',
            ['It is for the credit committee to decide.',
             'It is for the head of compliance to say whether it is a '
             'breach.']),
           ('the condition that starts a duty',
            ['Where the amount is above the threshold, you are required to '
             'escalate it.',
             'If the deadline passes, you must raise it again.'])],
          note='Four frames. Learn them as whole sentences, because that is '
               'how they will be needed.'),
      fig_cap='Four frames with what each one settles. Say them as whole '
              'sentences, not as grammar.',
      text=['A bank runs on four sentences. They are not beautiful and they '
            'are not meant to be. Each of them settles a different question '
            'and all four leave the speaker out of it.',
            'The first is must, or have to. You must raise it the same day. '
            'You have to write the time down. This is a duty on you, and '
            'the useful thing about must is that it does not change when '
            'the person in front of you is pleasant. It did not come from '
            'you and it cannot be given back.',
            'The second is may not, or cannot. You may not agree it until '
            'the limit has been raised. Nobody may change the record '
            'afterwards. This is the frame for a thing you may not do until '
            'something else has happened. Notice the until: it tells the '
            'customer that the door is shut now and not shut for ever.',
            'The third is it is for. It is for the credit committee to '
            'decide. It is for the head of compliance to say whether it is '
            'a breach. This frame ends more arguments than the other three '
            'together, because it moves the question instead of refusing '
            'it. Follow it with a day and the argument is usually over.',
            'The fourth is where, or if, with required to. Where the amount '
            'is above the threshold, you are required to escalate it. If '
            'the deadline passes, you must raise it again. This is a '
            'condition that starts a duty, and it is the frame to use when '
            'somebody wants to know why you are doing something to his '
            'ordinary account.',
            'Two habits finish the job. Keep must for the rule and I will '
            'for your own promise, because mixing them makes a promise '
            'sound like a rule and a rule sound like an offer. And never put a '
            'frame in the first person. I cannot do that invites an '
            'argument. I may not agree it until the limit has been raised '
            'does not.'],
      pre=dict(rubric='Before you read, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Why would a rule be written without the word I in it?',
                 'What does until add to a sentence about something '
                 'may not do yet?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say which frame it '
                 'belongs to.',
          example='You ____________ raise it the same day.  →  must',
          pairs=[['You ____________ raise it the same day.', 'must'],
                 ['You may not agree it ____________ the limit has been '
                  'raised.', 'until'],
                 ['It is ____________ the credit committee to decide.',
                  'for'],
                 ['____________ the amount is above the threshold, you '
                  'must escalate.', 'Where'],
                 ['Keep must for the rule and I will for your own '
                  '____________ .', 'promise'],
                 ['I cannot do that invites an ____________ .',
                  'argument']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which frame you would use.',
          example='Which frame moves the question?  (it is for)',
          pairs=[['Which frame carries a duty on you?', 'must, or have to'],
                 ['What does until tell the customer?',
                  'the door is shut now, not for ever'],
                 ['Why does it is for end arguments?',
                  'it moves the question instead of refusing it'],
                 ['Why keep must and I will apart?',
                  'otherwise a rule sounds like an offer']])}),

 dict(title='The branch that counted its own escalations',
      genre='case report',
      source='Barada Bank, compliance review, second half',
      source_tier='internal',
      point='Most escalations that failed did not fail at the start; they '
            'stopped halfway, when nobody raised them a second time.',
      fig=F.mini_table('FORTY-ONE CONCERNS, FOLLOWED THROUGH',
          ['What was counted', 'Number'],
          [['concerns raised in writing', '41'],
           ['answered inside the deadline', '24'],
           ['deadline passed, raised again', '6'],
           ['deadline passed, never raised again', '11'],
           ['of those eleven, still open at the review', '9']],
          highlight=[3]),
      fig_cap='Five lines. The fourth is the one the review was about, and '
              'the fifth is why.',
      text=['A compliance office looked at forty-one concerns raised in '
            'writing in one half year. It was not looking for people who '
            'had failed to raise things. It was looking for what happened '
            'to the ones that were raised.',
            'Twenty-four were answered inside the deadline the officer had '
            'written on them. That is not a bad number and nobody in the '
            'review spent long on it. Seventeen were not answered in time, '
            'which is the interesting half.',
            'Of those seventeen, six were raised again by the officer who '
            'had raised them first. All six were then answered, four of '
            'them within a day, because a second note with two dates on it '
            'is hard to put at the bottom of a pile.',
            'Eleven were never raised again. Nine of those eleven were '
            'still open when the review was done, some of them for four '
            'months. Not one of the eleven officers had done anything '
            'wrong at the start: every one of them had written the concern '
            'down, named a reader and set a deadline. They had all stopped '
            'at the same place, which is the day after the deadline.',
            'The office asked eight of the eleven why. The answers were '
            'almost the same sentence every time. She was busy. He had just '
            'come back from leave. It did not seem important enough to '
            'ask again. I did not want to look as though I was going over '
            'somebody head.',
            'The office also looked at how long the six second notes took '
            'to write. The longest was eleven minutes and the shortest was '
            'four. Every one of them was four lines of dates and names, '
            'and not one of them said that anybody had been slow.',
            'Two things came out of the review. The first was a line in the '
            'manual: the day after a deadline, raising it again is the '
            'officer own decision and nobody else has to agree to it. The '
            'second was a sentence to say out loud, which is that you went '
            'over the deadline and not over anybody head.'],
      pre=dict(rubric='Before you read, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Where do you think an escalation is most likely to stop?',
                 'What would stop you raising something a second time?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing number or word, and say what '
                 'it shows.',
          example='____________ concerns were raised in writing.  →  '
                  'Forty-one',
          pairs=[['____________ concerns were raised in writing.',
                  'Forty-one'],
                 ['Twenty-four were answered inside the ____________ .',
                  'deadline'],
                 ['Six were raised ____________ by the same officer.',
                  'again'],
                 ['____________ were never raised again.', 'Eleven'],
                 ['They had all stopped at the same ____________ .',
                  'place'],
                 ['You went over the deadline and not over anybody '
                  '____________ .', 'head']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say what it would cost in your '
                 'own branch.',
          example='Where did the eleven stop?  (the day after the '
                  'deadline)',
          pairs=[['Where did the eleven escalations stop?',
                  'the day after the deadline'],
                 ['What happened to the six that were raised again?',
                  'all six were answered, four within a day'],
                 ['What reasons did the officers give?',
                  'she was busy; it did not seem important enough'],
                 ['What two things came out of the review?',
                  'a line in the manual and a sentence to say']])}),
],
speaking=[
 dict(title='Whose decision is each step?', genre='desk role-play',
      point='Walk a concern up the list and name, out loud, whose decision '
            'each step is before you take it.',
      rubric='In threes. One describes a concern. One names whose decision '
             'each step is. One holds the authority table and says when a '
             'step has been given to the wrong person.',
      how='Change roles after every concern. The holder of the table may '
          'stop either of the others in the middle of a sentence.',
      ask='Which decision in your own branch is most often taken by the '
          'wrong person?',
      icons=['balance', 'signcard', 'escalladder', 'tick'],
      conv=['Nour Tannous', 'Delal Osman'],
      conv_lines=[['L', 'Whose decision is the first one?'],
                  ['R', 'Mine. Whether to write it down at all.'],
                  ['L', 'And whether it is a breach?'],
                  ['R', 'Not mine. It is for compliance to say.'],
                  ['L', 'What may you not do in the meantime?'],
                  ['R', 'I may not tell the customer what I have noticed.']],
      conv_note='Each step named before it is taken. The officer says it is '
                'for twice and mine twice.',
      model=[['Nour', 'Give me the concern in one sentence.'],
             ['Delal', 'Three transfers in a week, all just under the '
                       'threshold.'],
             ['Nour', 'First decision?'],
             ['Delal', 'Mine: I write it down, whether or not I am '
                       'right.'],
             ['Nour', 'Second?'],
             ['Delal', 'It is for the head of compliance to say whether it '
                       'is a breach.'],
             ['Nour', 'And the last one?'],
             ['Delal', 'Mine again: if nothing comes back by Thursday, I '
                       'raise it on Friday.']],
      frame=[['Change this', 'to this'],
             ['the concern', 'one sentence, with a figure in it'],
             ['the first decision', 'mine: whether to write it down'],
             ['the middle decisions', 'it is for, and a named person'],
             ['the last decision', 'mine: whether to raise it again']],
      fig=F.icon_cards('FOUR THINGS TO SAY, IN THIS ORDER',
          [('the concern, in one sentence', 'flash'),
           ('mine: I write it down', 'balance'),
           ('it is for: a named person', 'signcard'),
           ('mine: the second time of asking', 'escalladder')],
          cols=4,
          note='Say all four. An officer who says only the middle two is '
               'waiting for somebody to rescue him.'),
      fig_cap='Four cards. The first and the last are yours and nobody can '
              'take them from you.',
      checklist=['I gave the concern in one sentence, with a figure.',
                 'I said which decisions were mine, and why.',
                 'I used it is for with a named person, not a department.',
                 'I said what I may not do while it is with them.',
                 'I named the deadline and what I do the day after it.']),

 dict(title='It is not mine to agree', genre='customer telephone call',
      point='Saying a decision is not yours works when you name whose it '
            'is, name a day, and promise one telephone call.',
      rubric='In pairs. One is a customer pushing for a decision today. One '
             'answers four times without once saying no.',
      how='Never say I cannot. Use it is for, may not until, and then give '
          'three things with days on them. Swap and push harder.',
      ask='What do you say in your own words to a customer who says nobody '
          'will know?',
      icons=['phone', 'signcard', 'calendar', 'tick'],
      conv=['Delal Osman', 'Mazen Dib'],
      conv_lines=[['L', 'You have known me eleven years. Just agree it.'],
                  ['R', 'It is for the credit committee to agree it.'],
                  ['L', 'Nobody will know.'],
                  ['R', 'The file will know, and so will I.'],
                  ['L', 'So what can you actually do?'],
                  ['R', 'Three things, and all three have days on them.']],
      conv_note='Four pushes and four answers. Not one answer begins with '
                'the word no.',
      model=[['Mazen', 'I need this agreed by tomorrow morning.'],
             ['Delal', 'It is for the credit committee to agree it.'],
             ['Mazen', 'Then sign it yourself and tell them after.'],
             ['Delal', 'I may not agree it until the limit has been '
                       'raised.'],
             ['Mazen', 'Nobody would ever know.'],
             ['Delal', 'The file would know. Here is what I can do.'],
             ['Delal', 'The assessment goes in today. They sit on Monday. '
                       'I telephone you Monday.'],
             ['Mazen', 'Read those three back to me before I go.']],
      frame=[['Change this', 'to this'],
             ['the first answer', 'it is for, and a named body'],
             ['the second answer', 'may not, with until in it'],
             ['the third answer', 'the file, not your own feelings'],
             ['the three things', 'each with a day against it']],
      fig=F.phrase_box('FOUR ANSWERS, NONE OF THEM NO',
          [('whose decision it is',
            ['It is for the credit committee to agree it.']),
           ('what you may not do yet',
            ['I may not agree it until the limit has been raised.']),
           ('why, without a feeling in it',
            ['The file will know, and so will I.']),
           ('what you can do, with days',
            ['The assessment goes in today.',
             'They sit on Monday. I telephone you on Monday.'])],
          note='Four answers and three days. The three days are what the '
               'customer takes away with him.'),
      fig_cap='Four answers and not one no. The last group is the one he '
              'will repeat to his own people.',
      checklist=['I never said I cannot or I am not allowed.',
                 'I used it is for with a named body.',
                 'I used may not with until in the same sentence.',
                 'I gave three things with a day against each.',
                 'I read the three back before the call ended.']),

 dict(title='The second time of asking', genre='escalation briefing',
      point='The day after a deadline, raising it again is your own '
            'decision, and the dates do the complaining for you.',
      rubric='In pairs. One has raised a concern that was not answered. One '
             'listens and says whether the second note contains a '
             'complaint.',
      how='Four lines only: when you raised it, the deadline, what has '
          'happened since, and what you are doing today. Then swap.',
      ask='What would stop you raising something a second time in your own '
          'branch?',
      icons=['escalladder', 'calendar', 'clock', 'pen'],
      conv=['Araxi Boghossian', 'Bassel Ayoub'],
      conv_lines=[['L', 'Read me your second note.'],
                  ['R', 'Raised Tuesday 11:20 with the operations '
                        'officer.'],
                  ['L', 'And the deadline you wrote?'],
                  ['R', 'Two working days. Thursday.'],
                  ['L', 'Now the line about today.'],
                  ['R', 'No answer received by Friday at nine.']],
      conv_note='Four lines and no complaint. The reader works out the rest '
                'without help.',
      model=[['Araxi', 'Give me the second note in four lines.'],
             ['Bassel', 'Raised with the operations officer on Tuesday 4 '
                        'November at 11:20.'],
             ['Bassel', 'Deadline given: two working days, Thursday 6 '
                        'November.'],
             ['Bassel', 'No answer received by Friday 7 November at '
                        '09:00.'],
             ['Bassel', 'Raised with the head of compliance today, with '
                        'the first note attached.'],
             ['Araxi', 'Is there a complaint anywhere in those four?'],
             ['Bassel', 'No. Only dates.'],
             ['Araxi', 'Then tell her today, in one line, that you have '
                       'done it.']],
      frame=[['Change this', 'to this'],
             ['line one', 'when you raised it, to whom, at what time'],
             ['line two', 'the deadline you wrote, as a date'],
             ['line three', 'what has happened since: nothing, and when'],
             ['line four', 'who it has gone to today, with the first note '
              'attached']],
      fig=F.step_sequence('FOUR LINES AND ONE TELEPHONE CALL',
          ['when you raised it, to whom, at what time',
           'the deadline you wrote on it',
           'no answer received by, with the day and hour',
           'who it has gone to today, first note attached',
           'one line to the first reader, saying you have done it'],
          stop_points=[5],
          note='The stop point is the call to the first reader. It takes '
               'one line and it is the difference between a route and a '
               'quarrel.'),
      fig_cap='Five moves. The fifth is the one that keeps you working with '
              'the person you went past.',
      checklist=['four lines, all of them dates and names',
                 'no sentence saying anybody was slow',
                 'the first note attached, not retyped',
                 'one line to the first reader, the same day',
                 'the words over the deadline, not over your head']),
],
writing=[
 dict(title='A concern, raised in writing', genre='escalation note',
      point='What you saw, what you have not decided, who it is for, and '
            'the deadline. Four parts, and no conclusion.',
      rubric='Write the note raising the three transfers just under the '
             'threshold.',
      how='Describe what you saw with figures and dates. Say what you are '
          'not deciding. Name the reader and the deadline.',
      prompts=['what you saw, with figures and dates',
               'what you have not decided, said plainly',
               'who the decision is for, by name',
               'the deadline you are giving, as a date',
               'what you will do if no answer comes'],
      scaffold=['Concern raised by ____________ on ____________ at '
                '____________ .',
                'I noticed ____________ on ____________ , ____________ and '
                '____________ .',
                'Each was ____________ , against a threshold of '
                '____________ .',
                'I have not decided whether ____________ ; it is for '
                '____________ to decide.',
                'Deadline: ____________ working days, that is '
                '____________ .',
                'If no answer is received, I will raise it again on '
                '____________ .'],
      model=['Concern raised by D. Osman on Tuesday 4 November at 11:20.',
             'I noticed three transfers from the same account on 28 '
             'October, 31 October and 3 November.',
             'Each was 9,800, against a threshold of 10,000.',
             'I have not decided whether this means anything; it is for '
             'the head of compliance to decide.',
             'Deadline: two working days, that is Thursday 6 November.',
             'If no answer is received, I will raise it again on Friday 7 '
             'November.'],
      fig=F.form_annotated('AN ESCALATION NOTE, MARKED UP',
          'four parts, and what each is for',
          [['what I saw', 'three transfers of 9,800 on three dates'],
           ['what I have not decided', 'whether this means anything'],
           ['whose decision', 'the head of compliance'],
           ['the deadline', 'two working days, Thursday 6 November']],
          callouts=[(1, 'This line is what makes it a concern and not an '
                        'accusation.'),
                    (3, 'A date, so that Friday is not a judgement call.')],
          note='Four parts. The second is the one that protects both the '
               'officer and the customer.'),
      fig_cap='Four parts of a note. The second is the sentence new '
              'officers are most afraid to write and the one that matters '
              'most.',
      checklist=['figures and dates for everything I saw',
                 'one sentence saying what I have not decided',
                 'a named reader, not a department',
                 'a deadline written as a date',
                 'one line saying what I do if no answer comes']),

 dict(title='A second note, four lines', genre='follow-up note',
      point='The second note carries the first one with it and complains '
            'about nobody.',
      rubric='Write the second note for a concern raised on Tuesday with a '
             'Thursday deadline, still unanswered on Friday morning.',
      how='Four lines of dates and names. Attach the first note. Do not '
          'write that nobody answered you.',
      prompts=['when you raised it, to whom, at what time',
               'the deadline you wrote on it',
               'no answer received by, with the day and the hour',
               'who it goes to today',
               'that the first note is attached'],
      scaffold=['Raised with ____________ on ____________ at ____________ .',
                'Deadline given: ____________ , that is ____________ .',
                'No answer received by ____________ at ____________ .',
                'Raised today with ____________ .',
                'First note attached, not retyped.'],
      model=['Raised with the operations officer on Tuesday 4 November at '
             '11:20.',
             'Deadline given: two working days, that is Thursday 6 '
             'November.',
             'No answer received by Friday 7 November at 09:00.',
             'Raised today with the head of compliance.',
             'First note attached, not retyped.'],
      fig=F.contrast('TWO SECOND NOTES',
          'dates only', ['raised Tuesday at 11:20',
                         'deadline Thursday 6 November',
                         'no answer received by Friday 09:00',
                         'raised today with compliance'],
          'with a complaint in it', ['I raised this three days ago',
                                     'nobody has bothered to reply',
                                     'this is the second time I have had '
                                     'to ask again',
                                     'I am escalating it as a result'],
          'A reader can see what happened and nothing is claimed.',
          'A reader now has two problems to read about.'),
      fig_cap='Two versions of the same second note. The left-hand one is '
              'shorter and harder to argue with.',
      checklist=['four lines, dates and names only',
                 'the first note attached rather than retyped',
                 'no sentence about anybody being slow',
                 'the day and the hour of the no answer line',
                 'one line sent to the first reader the same day']),

 dict(title='A letter that names somebody else decision',
      genre='customer letter',
      point='A letter about a decision that is not yours names whose it is, '
            'names the day, and promises one telephone call.',
      rubric='Write the letter to the customer who asked for a limit above '
             'the threshold by tomorrow.',
      how='One opening line, then the three things with days on them. Use '
          'it is for and may not until. Do not use the word no.',
      prompts=['the request and the day he made it',
               'whose decision it is, by name',
               'what you may not do, and until when',
               'the three things you will do, with days',
               'the telephone call you promise'],
      scaffold=['Further to your request of ____________ for a limit of '
                '____________ .',
                'It is for ____________ to decide a limit above '
                '____________ .',
                'I may not agree it until ____________ .',
                'Your assessment will be with them on ____________ ; they '
                'sit on ____________ .',
                'I will telephone you on ____________ , whatever they '
                'decide.'],
      model=['Further to your request of 4 December for a limit of '
             '15,000,000.',
             'It is for the credit committee to decide a limit above the '
             'branch threshold.',
             'I may not agree it until that decision has been taken.',
             'Your assessment will be with them on Friday 5 December; they '
             'sit on Monday 8 December.',
             'I will telephone you on Monday 8 December, whatever they '
             'decide.'],
      fig=F.mini_table('WHAT EACH LINE OF THE LETTER DOES',
          ['The line', 'The question it answers'],
          [['further to your request of 4 December',
            'which conversation is this about?'],
           ['it is for the credit committee',
            'who is actually deciding this?'],
           ['I may not agree it until that decision',
            'is the door shut for ever?'],
           ['I will telephone you on Monday',
            'when do I stop wondering?']],
          highlight=[3]),
      fig_cap='Four lines, four questions. The last one is the question he '
              'would otherwise telephone about on Sunday.',
      checklist=['the request and the day he made it',
                 'it is for, with a named body',
                 'may not, with until in the same sentence',
                 'three things with a day against each',
                 'one telephone call promised, whatever the answer']),
],
cases_intro='Three situations from one half year. Work in threes: two argue '
            'it out and one holds the authority table and says, whenever '
            'either of them decides something, whether it was theirs to '
            'decide. Ten minutes each for the first two, fifteen for the '
            'third.',
cases=[
 dict(title='The concern you cannot prove', tier='B',
      who=['Delal Osman'],
      point='A concern does not have to be proved before it is written '
            'down, and writing it down is the officer own decision.',
      situation=['A customer you like has paid three suppliers this month '
                 'with transfers of 9,800. The threshold at which a '
                 'different rule starts is 10,000. Each transfer has a '
                 'purpose written on it and each purpose is ordinary. '
                 'Nothing is over the threshold and nothing is wrong on '
                 'the face of it.',
                 'You have a feeling about the three figures and you cannot '
                 'prove anything. If you write it down and it is nothing, '
                 'you will feel foolish. If you say nothing and it is '
                 'something, the record will show that you were the officer '
                 'on the account and that nobody ever wrote a line.'],
      facts=['Three transfers of 9,800 in one month.',
             'The threshold is 10,000.',
             'Every purpose written on them is ordinary.',
             'You can prove nothing at all.'],
      question='Do you write it down, what exactly do you write, and who '
               'does it go to?',
      questions=['Write the two sentences that describe what you saw, with '
                 'the figures in.',
                 'Write the one sentence that says what you have not '
                 'decided.',
                 'A colleague says you will look foolish. Answer him in '
                 'your own words.'],
      how='In threes. Ten minutes. One is the officer, one the colleague, '
          'one holds the authority table and names whose decision each '
          'step is.',
      ask='Say the sentence about what you have not decided, out loud.',
      words=['the concern', 'to raise', 'the threshold', 'the record'],
      language=[['What you saw',
                 ['Three transfers of 9,800 went out on 28, 31 October and '
                  '3 November.',
                  'The threshold is 10,000 and none of them reached it.']],
                ['What you have not decided',
                 ['I have not decided whether this means anything.',
                  'It is for the head of compliance to decide whether it '
                  'does.']],
                ['Answering the colleague',
                 ['A concern does not have to be proved before it is '
                  'written.',
                  'The only decision that is mine is whether to write '
                  'it.']]]),

 dict(title='The signature that is one short', tier='B',
      who=['Bassel Ayoub', 'Araxi Boghossian'],
      point='When a rule is clear and somebody above you asks you to work '
            'round it, the answer is the rule in its own words, and then a '
            'route.',
      situation=['A payment of 12,000,000 needs two signatures above the '
                 'branch threshold. It has one. The second person who must '
                 'sign is away for a family matter until Monday. The payment '
                 'is for a hospital and the customer has telephoned twice.',
                 'The branch manager suggests, in front of two other '
                 'people, that you release it on one signature and get the '
                 'second on Monday. He is not angry and he is not '
                 'threatening anybody. He says, truthfully, that the '
                 'payment is obviously genuine and the hospital needs it '
                 'today.'],
      facts=['12,000,000 needs two signatures; it has one.',
             'The second person who must sign is away until Monday.',
             'The payment is for a hospital and is plainly genuine.',
             'The manager has suggested releasing it on one signature.'],
      question='What do you say, in what words, and what do you do next?',
      questions=['Write the sentence that states the rule without the word '
                 'I in it.',
                 'What routes are there that do not break the rule, and who '
                 'would you ring first?',
                 'He asks you again in front of the same two people. Say in '
                 'your own words what you do, and what you would want '
                 'written down afterwards.'],
      how='In threes. Ten minutes. One is the manager, one the officer, one '
          'reads back every sentence and says whether it contains a rule or '
          'a feeling.',
      ask='Say the rule out loud, with no I in it.',
      words=['the authority', 'the obligation', 'the threshold',
             'the record'],
      language=[['Stating the rule',
                 ['Payments above the threshold require two signatures.',
                  'Nobody in this branch may release it on one.']],
                ['Offering a route instead',
                 ['Another person who may sign can be reached by telephone '
                  'today.',
                  'It is for the head of operations to name another person '
                  'who may sign.']],
                ['Keeping the record',
                 ['I will write down what was asked and what was done.',
                  'Whatever is decided, it will be decided by somebody '
                  'with the authority.']]]),

 dict(title='When the concern is about the decision itself',
      tier='C',
      who=['Delal Osman', 'Nour Tannous'],
      point='When the usual route is the subject of the concern, the '
            'written policy names another route, and the officer uses it '
            'rather than arguing with anybody.',
      situation=['You have noticed that four exceptions were granted this '
                 'quarter to companies with the same two family names, all '
                 'four signed off by the same person, and that none of the '
                 'four has an exception form on the file. The person who '
                 'signed them off is the person you would normally raise a '
                 'concern with.',
                 'You can prove the four signatures and the four missing '
                 'forms. You cannot prove anything about why. The written '
                 'policy has a second route for exactly this situation, and '
                 'you have never used it and have never seen anybody use '
                 'it. Your own name is on two of the four files as the '
                 'relationship officer.'],
      facts=['Four exceptions this quarter, same two family names.',
             'All four signed off by the same person; no forms on file.',
             'That person is the usual route for a concern.',
             'The policy has a second route for this situation.'],
      question='What do you write, who does it go to, and what do you not '
               'do?',
      questions=['Write the three lines that say only what you can prove.',
                 'What do you not write, and why does leaving it out make '
                 'the note stronger?',
                 'Somebody suggests you ask him about it quietly first. Say '
                 'in your own words why that is not the route, and what you '
                 'would want written down.'],
      how='In threes. Fifteen minutes. One is the officer, one a colleague '
          'who wants a quiet word instead, one keeps the clock and reads '
          'back any sentence that says more than can be proved.',
      ask='Say the first of your three lines, word for word.',
      words=['the concern', 'the escalation', 'the authority',
             'the record'],
      language=[['Only what can be proved',
                 ['Four exceptions were granted this quarter to companies '
                  'with two family names in common.',
                  'All four were signed by the same person and no '
                  'exception form is on any of the four files.']],
                ['What is left out on purpose',
                 ['I have not decided what this means and I am not saying '
                  'what it means.',
                  'It is for the people named in the policy to decide '
                  'that.']],
                ['Why the second route',
                 ['The policy names a second route where the concern '
                  'touches the usual reader.',
                  'Using the route that is written down is not an '
                  'accusation against anybody.']]]),
],
review_intro='Six items. Four are drills and two are the work itself. The '
             'escalation note and the second note are what this unit is '
             'for, so give them the time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say why the other term was only a '
             'near miss.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='The point where a different rule starts.  →  threshold',
      bank=['the concern', 'to raise', 'the obligation',
            'the escalation', 'the authority', 'the threshold',
            'the second note', 'the record'],
      bank_head='The eight terms',
      pics=['flash', 'balance', 'escalladder', 'signcard'],
      pairs=[['Something you have seen and cannot settle on your own is a '
              '____________ .', 'concern'],
             ['To put it in front of a named reader on a named day is to '
              '____________ it.', 'raise'],
             ['A thing you must do however pleasant the customer is, is an '
              '____________ .', 'obligation'],
             ['Going one step up because of what the thing is, is an '
              '____________ .', 'escalation'],
             ['A written right to decide, held by a named person, is the '
              '____________ .', 'authority'],
             ['Ten thousand, above which a different rule starts, is the '
              '____________ .', 'threshold'],
             ['Four lines of dates, sent on the Friday, are the '
              '____________ .', 'second note'],
             ['What an examiner reads in three years is the ____________ .',
              'record']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the concern', 'flash'), ('to raise', 'pen'),
           ('the obligation', 'balance'),
           ('the escalation', 'escalladder'),
           ('the authority', 'signcard'), ('the threshold', 'counttriangle'),
           ('the second note', 'envelope'), ('the record', 'book')],
          cols=4,
          note='Cover the words and say them from the pictures.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase, with its '
              'article.'),

 dict(title='Four sentences, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the one '
             'that will not be argued with, and say what the other one '
             'invites.',
      how='Your teacher reads each pair twice, at normal speed. Do not look '
          'at the page while you listen.',
      example='a) I cannot do that.   b) It is for the committee to '
              'decide.  →  b',
      bank=['an argument about you', 'a door with no until in it',
            'a feeling instead of a rule', 'a deadline with no name'],
      bank_head='What the other one invites',
      pics=['speech', 'cross', 'balance', 'calendar'],
      pairs=[['a) I cannot do that.   b) It is for the committee to '
              'decide.', 'b'],
             ['a) That is not allowed.   b) I may not agree it until the '
              'limit has been raised.', 'b'],
             ['a) I think somebody should look at this.   b) This must be '
              'raised with compliance today.', 'b'],
             ['a) Somebody will answer soon.   b) The head of compliance '
              'will answer by Thursday.', 'b']],
      fig=F.phrase_box('FOUR PAIRS, FOUR INVITATIONS',
          [('an argument about you', ['I cannot do that.']),
           ('a door with no until in it', ['That is not allowed.']),
           ('a feeling instead of a rule',
            ['I think somebody should look at this.']),
           ('a deadline with no name',
            ['Somebody will answer soon.'])],
          note='Name what the weaker sentence invites before you choose '
               'the better one.'),
      fig_cap='Four faults. Each of the four weak sentences sounds more '
              'polite and does more damage.'),

 dict(title='Four lines from real notes, cold', skill='reading',
      kind='short',
      rubric='Read each line as it stands, then say what is missing from it '
             'and why a reader needs that.',
      how='One sentence each. Name what is missing, then give the line '
          'again as you would write it.',
      example='Raised with operations.  →  no date and no time',
      bank=['no date and no time', 'no named reader', 'no deadline',
            'a conclusion that is not the writer to draw'],
      bank_head='What is missing',
      pics=['calendar', 'signcard', 'clock', 'balance'],
      pairs=[['Raised with operations.', 'no date and no time'],
             ['Escalated to the department concerned.', 'no named reader'],
             ['Please look at this when you can.', 'no deadline'],
             ['This is clearly deliberate structuring.',
              'a conclusion that is not the writer to draw']],
      fig=F.form_annotated('FOUR WEAK LINES, AND THE SAME FOUR MENDED',
          'as found, then as written',
          [['as found', 'Raised with operations.'],
           ['as written', 'Raised with the operations officer on Tuesday 4 '
                          'November at 11:20.'],
           ['as found', 'This is clearly deliberate structuring.'],
           ['as written', 'I have not decided what this means; it is for '
                          'compliance to decide.']],
          callouts=[(1, 'A name, a day and a time. Now it can be '
                        'followed.'),
                    (3, 'The writer has stopped at the edge of his own '
                        'authority.')],
          note='The second mended line is shorter in meaning and much '
               'stronger in use.'),
      fig_cap='Four lines, two of them mended. The fourth shows what '
              'happens when an officer writes a verdict.'),

 dict(title='Obligation, under pressure', skill='grammar', kind='short',
      rubric='Rewrite each sentence as an obligation or an authority, and '
             'say why that frame.',
      how='Say the correction aloud, then name the frame. Take the word I '
          'out where you can.',
      example='I would rather not sign this.  →  Payments above the '
              'threshold require two signatures.',
      bank=['must', 'may not until', 'it is for', 'where, required to'],
      bank_head='Four frames',
      pics=['balance', 'cross', 'signcard', 'escalladder'],
      pairs=[['I would rather not sign this.',
              'Payments above the threshold require two signatures'],
             ['I am not really able to agree it yet.',
              'I may not agree it until the limit has been raised'],
             ['It is above my level, I think.',
              'It is for the credit committee to decide'],
             ['We ought to tell compliance about amounts like this.',
              'Where the amount is above the threshold we are required to '
              'tell compliance']],
      fig=F.mini_table('THE FOUR FRAMES AND WHAT EACH ONE STOPS',
          ['The frame', 'The argument it stops'],
          [['must', 'but you could if you wanted to'],
           ['may not until', 'so the answer is never, then'],
           ['it is for', 'but you are the officer on the account'],
           ['where, required to', 'why are you doing this to me?']],
          highlight=[3]),
      fig_cap='Four frames, four arguments stopped. The last one is the one '
              'customers ask most often and most fairly.'),

 dict(title='Four answers, none of them no', skill='speaking',
      rubric='In pairs: answer a customer four times without using the word '
             'no, and finish with three things that have days on them.',
      how='Four minutes. Your partner pushes harder each time and counts '
             'any no, cannot or not allowed.',
      model=['It is for the credit committee to decide a limit above the '
             'branch threshold.',
             'I may not agree it until that decision has been taken.',
             'The file would know, and so would I.',
             'Your assessment goes in today; they sit on Monday; I '
             'telephone you on Monday.',
             'Shall I read those three back to you before you go?'],
      checklist=['no no, cannot or not allowed anywhere',
                 'it is for, with a named body',
                 'may not, with until in the same sentence',
                 'three things, each with a day against it',
                 'the three read back at the end'],
      fig=F.step_sequence('FOUR ANSWERS AND A READ-BACK',
          ['it is for, and name the body',
           'may not, with until',
           'why, without a feeling in it',
           'three things, each with a day',
           'read the three back and let him correct you'],
          stop_points=[5],
          note='The stop point is the read-back. It is also where you find '
               'out which of the three days he actually heard.'),
      fig_cap='Five moves, four minutes. The read-back is the only part '
              'that proves he is leaving with something.'),

 dict(title='The sentence you are most afraid to write', skill='writing',
      rubric='Write the one sentence in an escalation note that says what '
             'you have not decided, for a concern you know.',
      how='One sentence, in two halves: what you have not decided, and '
          'whose decision it is. No conclusion of your own anywhere in it.',
      model=['I have not decided whether this means anything; it is for '
             'the head of compliance to decide.',
             'I am not saying that the rule was broken; it is for '
             'compliance to say whether it was.',
             'I have drawn no conclusion about why the forms are missing; '
             'that is for the people named in the policy.'],
      checklist=['two halves: not decided, and whose decision',
                 'no verdict of my own anywhere in the sentence',
                 'a named reader in the second half',
                 'nothing about anybody private reasons',
                 'the sentence readable by the person it concerns'],
      fig=F.contrast('TWO WAYS TO END AN ESCALATION NOTE',
          'inside your authority', ['I have not decided what this means',
                                    'it is for compliance to decide',
                                    'the figures are above, with dates',
                                    'I have drawn no conclusion'],
          'outside it', ['this is clearly deliberate',
                         'the customer is hiding something',
                         'somebody has been careless here',
                         'I think the rule was broken'],
          'A reader can act on this, and so can the person it concerns.',
          'A reader now has to decide whether to believe you.'),
      fig_cap='The same note, two endings. The right-hand one is the '
              'reason some concerns are never acted on.'),
],

phrase_note='Four groups. The first two are the unit; the last two are what '
            'you say to a customer who wants you to decide and to a '
            'colleague who would rather you waited.',
phrases=[['Saying what the rule is',
          ['You must raise it the same day, and write the time down.',
           'Payments above the threshold require two signatures.',
           'Where the amount is above the threshold, we are required to '
           'escalate it.']],
         ['Saying whose decision it is',
          ['It is for the credit committee to decide.',
           'I may not agree it until the limit has been raised.',
           'Nobody in this branch has the authority to agree it today.']],
         ['To a customer who wants it today',
          ['The assessment goes in today and they sit on Monday.',
           'I will telephone you on Monday, whatever they decide.',
           'The file would know, and so would I.']],
         ['To a colleague who would rather you waited',
          ['The deadline I wrote was Thursday and it is Friday.',
           'I went over the deadline, not over anybody head.',
           'I have not decided what it means; that is for somebody '
           'else.']]],
phrase_fig_title='TWELVE SENTENCES',
phrase_fig_cap='Twelve sentences. The fourth group is the one to learn by '
               'heart, because you will need it on a day when you would '
               'rather say nothing at all.',

fluency=dict(title='A concern in sixty seconds',
    rubric='Raise a whole concern aloud, four parts and a deadline, in '
           'sixty seconds.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All four parts every time.',
    point='You can raise a concern at the speed of a real Tuesday morning.',
    content=['I noticed three transfers of 9,800 on 28 and 31 October and '
             '3 November.',
             'The threshold is 10,000 and none of them reached it.',
             'I have not decided whether this means anything.',
             'It is for the head of compliance to decide whether it does.',
             'Deadline: two working days, that is Thursday the sixth.',
             'If nothing comes back, I raise it again on Friday.'],
    words=['the concern', 'to raise', 'the threshold', 'the authority',
           'the second note', 'the record'],
    icons=['flash', 'balance', 'signcard', 'calendar'],
    ask='Which of the four parts fell out first when you had only sixty '
        'seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='A CONCERN, AND WHO HOLDS IT, ON ONE PAGE',
end_fig_steps=['A concern does not have to be proved before it is written '
               'down. Writing it down is your own decision.',
               'Must and have to carry a duty. May not with until carries '
               'what you may not do yet.',
               'It is for moves a question instead of refusing it, and it '
               'ends more arguments than anything else you can say.',
               'Where the amount is above the threshold, you are required '
               'to escalate. The threshold is not a target.',
               'Name the reader, not the department, and write a deadline '
               'as a date and not as soon as possible.',
               'Say what you have not decided. That sentence is what makes '
               'it a concern and not an accusation.',
               'The day after the deadline, raise it again, higher. You '
               'went over the deadline, not over anybody head.'],
end_fig_cap='The whole of Unit 9 on one page.',
end_fig_note='Seven lines. The sixth is the hardest to write and the '
             'seventh is the one that eleven officers in one review never '
             'got to.',
p10_ask='Which of the seven lines would change the next concern you raise?',
p10_recap=['You can say what you must do, what you may not do, and whose '
           'decision a thing is, in sentences with no I in them.',
           'You can raise a concern in writing with a named reader, a '
           'deadline and a sentence saying what you have not decided.',
           'You can tell a customer that a decision is not yours and leave '
           'him with three things that have days on them.'],
)
