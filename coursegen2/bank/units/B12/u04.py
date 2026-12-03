# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=4,
level='B1.2',
allow=['amendment', 'clarify', 'discrepancy', 'recall'],
title='The Transfer That Stopped',
strap='CEFR B1.2  ·  Grammar: reported speech  '
      '·  A question arrives from another bank, and somebody has to carry it '
      'to the customer',
threads={'domain': ['the query', 'the amendment', 'the recall'],
         'function': ['carrying a question to a customer',
                      'reporting an answer back', 'naming a deadline']},
can_do=['read a query from another bank and say what it is actually asking',
        'put that question to a customer in words he can answer',
        'report what the customer said, without adding to it',
        'tell a customer what will happen if he does not answer by a date',
        'explain the difference between changing a payment and getting it '
        'back'],
recycles='Unit 3, where the payment left and you gave the customer a '
         'reference. This is the week after, when the payment stops '
         'somewhere and a question comes back along the chain.',
prepares='Unit 5, where you write the reply, in one screen, completely '
         'enough that nobody has to ask again.',

warm=['A bank abroad asks: please clarify the purpose of payment. What do '
      'you actually ask the customer?',
      'The customer answers in four words. What do you send back, and what '
      'do you leave out?',
      'He wants the money back instead. Is that the same as changing the '
      'payment? Say why not.'],
warm_fig=F.step_sequence('A QUESTION TRAVELLING BACKWARDS',
    ['the payment stops at a bank in the chain',
     'that bank sends a query to the bank before it',
     'the query reaches us, in their words',
     'we put the question to the customer, in his words',
     'his answer is reported back, unchanged',
     'the payment moves, or it is returned'],
    stop_points=[3, 4],
    note='Two stop points. Both are translations, and neither of them is '
         'allowed to add anything.'),
warm_fig_cap='Six steps. The money is still where it stopped for all six of '
             'them.',
warm_fig_alt='The query goes back along exactly the chain the payment came '
             'down.',
warm_fig2=F.icon_cards('FIVE WORDS OF A STOPPED PAYMENT',
    [('the query', 'speech'), ('the amendment', 'pen'),
     ('the recall', 'escalladder'), ('the return', 'balance'),
     ('the deadline', 'calendar')], cols=5,
    note='Five words. By the end of this unit you can carry a question in '
         'both directions without changing it.'),
warm_fig2_cap='The words of a payment that has stopped.',

preview_intro='Eight terms carry this unit. Read each one aloud and then the '
              'example. Three of them look like the same thing to a '
              'customer and they cost different amounts of money.',
set=[
 dict(term='the query', pos='noun', thread='domain',
      definition='a question another bank sends about a payment it is '
                 'holding',
      example='A query is not a refusal. It is a question, and it has a date '
              'on it.',
      collocation='to raise a query  ·  to answer a query',
      recycle=[5, 9, 10]),
 dict(term='the amendment', pos='noun', thread='domain',
      definition='a change made to a payment that has already been sent',
      example='An amendment changes one field on a payment that is still on '
              'its way.',
      collocation='to request an amendment  ·  an amendment fee',
      recycle=[6]),
 dict(term='the recall', pos='noun', thread='domain',
      definition='a request to get a payment back that has already been sent',
      example='A recall is a request, not an instruction; the bank at the far '
              'end does not have to agree.',
      collocation='to request a recall  ·  a recall request', recycle=[9]),
 dict(term='the return', pos='noun', thread='domain',
      definition='a payment sent back because something did not match',
      example='A return takes about a week and three charges, and nobody has '
              'done anything wrong.',
      collocation='to be returned  ·  a returned payment', recycle=[10]),
 dict(term='the deadline', pos='noun', thread='domain',
      definition='the day by which an answer has to reach the bank that is '
                 'waiting',
      example='The deadline on this query is Thursday, and after Thursday the '
              'payment is returned.',
      collocation='to meet a deadline  ·  by the deadline', recycle=[5, 7]),
 dict(term='to confirm', pos='verb', thread='function',
      definition='to say in writing that something is correct',
      example='They have asked us to confirm the account number, so somebody '
              'has to read it back to him.',
      collocation='to confirm in writing  ·  please confirm', recycle=[5, 6]),
 dict(term='to pass on', pos='verb', thread='function',
      definition='to give a question to the person who can actually answer it',
      example='You pass the question on. You do not answer it for him.',
      collocation='to pass a question on  ·  passed on unchanged',
      recycle=[9]),
 dict(term='the original instruction', pos='noun', thread='domain',
      definition='what the customer first asked the bank to do, as he signed '
                 'it',
      example='Go back to the original instruction before you agree that '
              'anything was wrong.',
      collocation='the original instruction  ·  as originally instructed',
      recycle=[7, 10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A STOPPED PAYMENT',
    [('the query', 'a question with a date on it'),
     ('the amendment', 'change one field'),
     ('the recall', 'ask for it back'),
     ('the return', 'it comes back by itself'),
     ('the deadline', 'the day after which it returns'),
     ('to confirm', 'say so in writing'),
     ('to pass on', 'give the question to him'),
     ('the original instruction', 'what he signed')]),
set_fig_title='THE EIGHT WORDS OF A STOPPED PAYMENT',
set_fig_cap='Three things that can happen to the money, one date, and two '
            'things that are yours to do.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud.',
    pairs=[['the query', 'a question from another bank'],
           ['the amendment', 'a change to a payment on its way'],
           ['the recall', 'a request to have it back'],
           ['the return', 'it comes back because something did not match'],
           ['the deadline', 'the day the answer has to arrive by'],
           ['to pass on', 'give the question to the person who knows']]),
p1_ask='Which three of the eight would a customer think were the same thing?',
p1_icons=['speech', 'pen', 'escalladder', 'calendar'],
p1_recap=['Three things that can happen to a stopped payment: an amendment, '
          'a recall, or a return.',
          'Two things that are yours: passing the question on, and confirming '
          'the answer in writing.'],

receptive=[
 dict(term='a discrepancy', definition='a difference between two things that '
                                       'should match',
      example='A discrepancy between the name and the account is the '
              'commonest reason a payment stops.'),
 dict(term='the purpose of payment', definition='what the money is for, in '
                                                'one short phrase',
      example='Purpose of payment is a field, not an essay: school fees, '
              'medical costs, goods.'),
 dict(term='to clarify', definition='to make something clearer because '
                                    'somebody could not understand it',
      example='Please clarify means we could not act on what you sent.'),
 dict(term='a field', definition='one box on a payment message',
      example='A query almost always names one field and asks about that '
              'field only.'),
 dict(term='an instruction', definition='what one bank tells another to do',
      example='An instruction is followed. A request may be refused.'),
 dict(term='a charge-back', definition='a charge taken for undoing something',
      example='A recall carries a charge-back even when the money comes back '
              'in full.'),
 dict(term='compliance', definition='the part of a bank that decides what may '
                                    'and may not be done',
      example='Some queries are not ours to answer at all; compliance '
              'answers those.'),
 dict(term='to release', definition='to let a held payment continue',
      example='Once the address was confirmed the payment was released the '
              'same afternoon.'),
 dict(term='to hold', definition='to stop a payment where it is, without '
                                 'returning it',
      example='A held payment is still there. A returned payment has gone '
              'home.'),
 dict(term='a working day', definition='a day the banks in both countries are '
                                       'open',
      example='Four working days can be eight real days if a holiday falls in '
              'the middle.'),
],
p2_ask='Which two of these ten are about time, and which two are about a '
       'part of a message?',
p2_recap=['Eight terms you can now use, from the query to the original '
          'instruction.',
          'Ten more you can recognise, from a discrepancy to a working day.'],

g_point='reported speech',
g_source='Barada Bank, international payments manual, section 6',
g_rule=['Reporting a question: they ask whether the address is complete. Not '
        'they ask is the address complete.',
        'Reporting an instruction or a request: they have asked us to confirm '
        'the account number.',
        'Reporting a statement from the past, the tense usually steps back: '
        'he said he had sold the shop in March.',
        'Keep what still stands in the present: he says the address is '
        'correct.',
        'Report, do not improve. If he said I do not know, write he said he '
        'did not know.'],
g_fig=('WHAT ARRIVED, AND WHAT YOU WRITE', 'WHAT THE OTHER BANK WROTE',
       ['Please clarify purpose of payment.',
        'Beneficiary address incomplete.',
        'Please confirm account number.',
        'Unable to apply; please advise.'],
       'WHAT YOU REPORT TO THE CUSTOMER',
       ['They are asking what the money is for.',
        'They say the address is not complete.',
        'They have asked us to confirm the number.',
        'They cannot pay it in and they want an answer.'],
       'four lines of bank English',
       'four sentences a customer can answer'),
g_fig_cap='The left column is what you receive. The right column is the same '
          'four questions, carried across without being changed.',
g_mnemonic_title='ASK WHETHER, ASK TO, SAID THAT',
g_mnemonic=[('they ask whether', 'a yes-or-no question',
             'They ask whether the address is complete.', 'speech'),
            ('they ask what', 'an open question',
             'They ask what the payment is for.', 'openform'),
            ('they have asked us to', 'a request',
             'They have asked us to confirm the number.', 'pen'),
            ('he said that', 'a statement, stepped back',
             'He said that he had sold the shop in March.', 'book')],
g_mnemonic_cap='Four frames. The first two carry a question, the third '
               'carries a request, the fourth carries an answer.',
g_mnemonic_note='Ask whether, ask what, ask to, said that. Four frames cover '
                'almost every query you will ever carry.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing word, and say which of the four '
                         'frames the sentence is using.',
      example='They ask ____________ the address is complete.  →  whether',
      how='A yes-or-no question takes whether. An open question keeps its own '
          'question word.',
      pairs=[['They ask ____________ the address is complete.', 'whether'],
             ['They ask ____________ the payment is for.', 'what'],
             ['They have asked us ____________ confirm the number.', 'to'],
             ['He said ____________ he had sold the shop in March.', 'that'],
             ['They ask ____________ the customer is a company or a person.',
              'whether'],
             ['He says the address ____________ correct.', 'is']]),
 dict(kind='short', rubric='Report each line of bank English as a sentence '
                           'you could say to a customer.',
      example='Please clarify purpose of payment.  →  They are asking '
              'what the money is for.',
      how='Keep the question. Change nothing else.',
      pairs=[['Please clarify purpose of payment.',
              'They are asking what the money is for'],
             ['Beneficiary address incomplete.',
              'They say the address is not complete'],
             ['Please confirm account number.',
              'They have asked us to confirm the number'],
             ['Unable to apply; please advise.',
              'They cannot pay it in and want an answer']]),
 dict(kind='short', rubric='Report what the customer said, and say what you '
                           'left out.',
      example='I sold my shop in March.  →  He said he had sold his shop '
              'in March.',
      how='Step the tense back. Do not tidy the words and do not add a view.',
      pairs=[['I sold my shop in March.',
              'He said he had sold his shop in March'],
             ['I do not know the full address.',
              'He said he did not know the full address'],
             ['My brother will send it tomorrow.',
              'He said his brother would send it tomorrow'],
             ['The number is correct. I checked it.',
              'He said the number was correct and he had checked it']]),
 dict(kind='choice', rubric='Choose the sentence you would put in the reply, '
                            'and say why the other one is worse.',
      example='a) He says it is fine.  b) He confirms the number as 4471-33.  '
              '→  b',
      pairs=[['a) He says it is fine.   b) He confirms the number as '
              '4471-33.', 'b'],
             ['a) The customer is being difficult.   b) The customer has not '
              'replied since 4 November.', 'b'],
             ['a) Probably school fees.   b) He states the purpose as school '
              'fees.', 'b'],
             ['a) He said he did not know.   b) He could not remember, I '
              'think.', 'a']]),
],
p3_ask='Which of the four frames would you use most often at your own desk?',
p3_icons=['speech', 'openform', 'pen', 'book'],
p3_recap=['You can report a question with whether, an open question with its '
          'own question word, and a request with asked us to.',
          'You can report what a customer said without tidying it and without '
          'adding to it.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='A ____________ is a question with a date on it.  →  query',
      how='The eight terms are on the preview page.',
      pairs=[['A ____________ is a question with a date on it.', 'query'],
             ['Changing one field on a payment still on its way is an '
              '____________ .', 'amendment'],
             ['Asking for the money back is a ____________ .', 'recall'],
             ['When it comes back by itself, that is a ____________ .',
              'return'],
             ['After Thursday it goes back, so Thursday is the '
              '____________ .', 'deadline'],
             ['They want it in writing, so we have to ____________ it.',
              'confirm'],
             ['The question is his to answer, so you ____________ it on.',
              'pass'],
             ['Before you agree anything was wrong, read the ____________ .',
              'original instruction']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='query / amendment / recall / Thursday  —  Thursday is a '
              'day',
      pairs=[['the query / the amendment / the recall / the deadline',
              'the deadline'],
             ['to hold / to release / to return / a working day',
              'a working day'],
             ['a discrepancy / a field / an instruction / compliance',
              'compliance'],
             ['the amendment / the recall / the return / to confirm',
              'to confirm']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to ____________ a query  →  raise',
      pairs=[['to ____________ a query', 'raise'],
             ['to request an ____________ ', 'amendment'],
             ['a ____________ request', 'recall'],
             ['to ____________ a deadline', 'meet'],
             ['to ____________ in writing', 'confirm'],
             ['the ____________ instruction', 'original']]),
 dict(kind='short', rubric='Answer about your own branch, in a few words, and '
                           'say what you would change.',
      example='Who reads the queries that arrive where you work?  (your own '
              'answer)',
      how='Answer about the queries you actually see. Nobody marks this one.',
      pairs=[['Who reads the queries that arrive where you work?',
              'your own answer'],
             ['How long does a customer usually take to answer one?',
              'your own answer'],
             ['What happens at your branch when nobody answers by the '
              'deadline?', 'your own answer'],
             ['Which query do you see most often?', 'your own answer']]),
 dict(kind='match', rubric='Match what the customer wants with the thing it '
                           'is actually called.',
      how='Say the whole sentence, not only the word.',
      example='Change the account number.  —  an amendment',
      pairs=[['Change the account number on the payment.', 'an amendment'],
             ['Get my money back, I have changed my mind.', 'a recall'],
             ['It came back by itself last week.', 'a return'],
             ['Tell them the address in full.', 'answering the query'],
             ['Put in writing that the number is right.', 'to confirm'],
             ['Show me what I actually signed.',
              'the original instruction']]),
],
p4_ask='Which of the three things that can happen to the money costs the '
       'customer most?',
p4_recap=['Five drills on the eight terms, including the three things a '
          'customer confuses.',
          'An amendment changes a field; a recall asks for the money; a '
          'return has already happened.'],

listen_intro='Three recordings. The first is a query read out and turned '
             'into a question. The second is the customer answering it. The '
             'third is a customer who wants his money back, which is a '
             'different thing.',
listening=[
 dict(title='Four words from Frankfurt', genre='colleague exchange',
      speakers=['Bassel Ayoub', 'Delal Osman'],
      what='Bassel Ayoub reading a correspondent’s query aloud and '
           'making Delal turn each line of it into a question a customer '
           'could answer',
      point='A query names one field, and your job is to carry that one '
            'question across without adding to it.',
      conv_lines=[['L', 'Read me the query as it came.'],
                  ['R', 'Please clarify purpose of payment.'],
                  ['L', 'Now say it to the customer.'],
                  ['R', 'They are asking what the money is for.'],
                  ['L', 'Good. What did you not say?'],
                  ['R', 'That they are holding it. He will ask that '
                        'himself.']],
      conv_note='Four lines of bank English, carried across one at a time.',
      conv_cap='The query, and the four sentences a customer can actually '
               'answer.',
      fig=F.contrast('THE SAME QUERY, TWICE',
          'AS IT ARRIVED', ['Please clarify purpose of payment.',
                            'Beneficiary address incomplete.',
                            'Please confirm account number.',
                            'Reply required by 14 November.'],
          'AS YOU SAY IT', ['They are asking what the money is for.',
                            'They say the address is not complete.',
                            'They have asked us to confirm the number.',
                            'They need an answer by Thursday.'],
          'four fields and a date',
          'four questions he can answer at the counter'),
      fig_cap='Nothing is added on the right. The same four things are said '
              'in words a customer can use.',
      script=[['Bassel', 'A query came back on the Nassar payment. Read '
                         'it.'],
              ['Delal', 'Please clarify purpose of payment.'],
              ['Bassel', 'Four words. What are they actually asking?'],
              ['Delal', 'What the money is for.'],
              ['Bassel', 'Then say that, and nothing else.'],
              ['Delal', 'There is a second line. Beneficiary address '
                        'incomplete.'],
              ['Bassel', 'Which is not a question at all.'],
              ['Delal', 'No. It is a fact, and it means they want the rest '
                        'of it.'],
              ['Bassel', 'So you report the fact and ask for the address.'],
              ['Delal', 'They say the address is not complete.'],
              ['Bassel', 'Good. Third line.'],
              ['Delal', 'Please confirm account number.'],
              ['Bassel', 'Careful. That one is a request, not a question.'],
              ['Delal', 'They have asked us to confirm the number.'],
              ['Bassel', 'And what does confirm mean here?'],
              ['Delal', 'That he reads it back and I write that he did.'],
              ['Bassel', 'Exactly. Not that you looked at your screen.'],
              ['Delal', 'There is a date at the end. Fourteen November.'],
              ['Bassel', 'That is the deadline. Say it as a weekday.'],
              ['Delal', 'They need an answer by Thursday.'],
              ['Bassel', 'And what happens on Friday?'],
              ['Delal', 'It is returned.'],
              ['Bassel', 'Tell him that part too. Not as a threat.'],
              ['Delal', 'As a date. If we answer by Thursday it goes on.'],
              ['Bassel', 'That is the whole query in four sentences.'],
              ['Delal', 'And none of them are mine.'],
              ['Bassel', 'None of them are yours. That is the skill.'],
              ['Delal', 'One more thing. Who should he ask about the '
                         'delay?'],
              ['Bassel', 'You. The officer who sent it, not the post desk.'],
              ['Delal', 'Even when I am on the counter all morning?'],
              ['Bassel', 'Even then. You know what was typed and why.'],
              ['Delal', 'And if it is a question I should not answer?'],
              ['Bassel', 'Then it goes to compliance the same morning.'],
              ['Delal', 'Which questions are those?'],
              ['Bassel', 'Anything about who the beneficiary is.'],
              ['Delal', 'And I tell the customer it has gone there.'],
              ['Bassel', 'You tell him that. Never leave him guessing.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs.',
          items=['What does please clarify purpose of payment ask for?',
                 'Is beneficiary address incomplete a question?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that '
                 'word.',
          example='They are asking what the money is ____________ .  '
                  '→  for',
          pairs=[['They are asking what the money is ____________ .', 'for'],
                 ['It is a fact, and it means they want the ____________ of '
                  'it.', 'rest'],
                 ['That one is a ____________ , not a question.', 'request'],
                 ['That he reads it back and I ____________ that he did.',
                  'write'],
                 ['They need an answer by ____________ .', 'Thursday'],
                 ['None of them are ____________ . That is the skill.',
                  'yours']]),
       'post': dict(kind='choice',
          rubric='Choose, and say which line of the recording told you.',
          example='The query is a refusal.   a) yes   b) no  →  b',
          bank=['a question', 'a fact', 'a request', 'a deadline'],
          bank_head='Four kinds of line in one query',
          pics=['speech', 'openform', 'pen', 'calendar'],
          pairs=[['The query refuses the payment.   a) yes   b) no', 'b'],
                 ['Beneficiary address incomplete is   a) a question   b) a '
                  'fact', 'b'],
                 ['To confirm means   a) look at your screen   b) have him '
                  'read it back', 'b']])}),

 dict(title='The customer answers', genre='desk exchange',
      speakers=['Delal Osman', 'Mr Nassar'],
      what='Delal Osman putting a correspondent’s query to the customer '
           'and writing down his answer in the words he gives her',
      point='You ask the question, you write the answer, and you tell him '
            'what happens on Friday.',
      conv_lines=[['L', 'They are asking what the money is for.'],
                  ['R', 'My son’s university fees. Second year.'],
                  ['L', 'University fees. I will write exactly that.'],
                  ['R', 'Why do they want to know?'],
                  ['L', 'It is a field on the message, and it was left '
                        'short.'],
                  ['R', 'Then write it and let them have it.']],
      conv_note='The question is carried, the answer is read back, and the '
                'deadline is named as a weekday.',
      conv_cap='A query answered at the counter in one visit.',
      fig=F.mini_table('WHAT HE SAID, AND WHAT GOES IN THE REPLY',
          ['His words', 'The reply'],
          [['My son’s university fees.',
            'Purpose: university fees.'],
           ['Second year, in Beirut.',
            'He states the fees are for a second year in Beirut.'],
           ['I do not know the street number.',
            'He states he does not know the street number.'],
           ['My son will send it tonight.',
            'He states his son will send it this evening.']],
          highlight=[2]),
      fig_cap='Four answers, four lines. The third is the one officers are '
              'tempted to leave out, and it is the one that saves a week.',
      script=[['Delal', 'Mr Nassar, there is a question on your payment.'],
              ['Mr Nassar', 'A problem?'],
              ['Delal', 'A question. They are asking what the money is for.'],
              ['Mr Nassar', 'My son’s university fees. Second year.'],
              ['Delal', 'University fees. I will write exactly that.'],
              ['Mr Nassar', 'Why do they want to know?'],
              ['Delal', 'It is a field on the message, and it was left '
                        'short.'],
              ['Mr Nassar', 'Left short by whom?'],
              ['Delal', 'By us. I will not pretend otherwise.'],
              ['Mr Nassar', 'Fine. What else?'],
              ['Delal', 'They say the address is not complete.'],
              ['Mr Nassar', 'The university address? I have the city.'],
              ['Delal', 'Do you have a street?'],
              ['Mr Nassar', 'I do not know the street number.'],
              ['Delal', 'Then I will write that you do not know it.'],
              ['Mr Nassar', 'You can write that?'],
              ['Delal', 'I must write that. Not knowing is an answer.'],
              ['Mr Nassar', 'My son will send it tonight.'],
              ['Delal', 'Then I will write that too, with tonight in it.'],
              ['Mr Nassar', 'And the account number they asked about?'],
              ['Delal', 'Read it to me from your paper, and I will write '
                        'that you did.'],
              ['Mr Nassar', 'Four four seven one, three three.'],
              ['Delal', 'Four four seven one, three three. Confirmed by '
                        'you.'],
              ['Mr Nassar', 'When must all this be with them?'],
              ['Delal', 'By Thursday. On Friday the payment is returned.'],
              ['Mr Nassar', 'Then I will telephone my son now.'],
              ['Delal', 'Telephone him now. I will send what I have '
                        'today.'],
              ['Mr Nassar', 'You are sending it before you have everything?'],
              ['Delal', 'Yes. They can see somebody is working on it.'],
              ['Mr Nassar', 'And the street follows tomorrow.'],
              ['Delal', 'The street follows tomorrow, in a second message.'],
              ['Mr Nassar', 'Nobody has done it this way before.'],
              ['Delal', 'It is new here. Silence used to cost us a week.'],
              ['Mr Nassar', 'A week of my son waiting.'],
              ['Delal', 'A week of your son waiting. That is why it '
                        'changed.'],
              ['Mr Nassar', 'Then send it, and telephone me on Thursday.'],
              ['Delal', 'On Thursday, either way. It is in my book.']],
      pre=dict(rubric='Before you listen, decide what you would do.',
          how='Two sentences each, in pairs.',
          items=['The customer does not know part of the address. What do '
                 'you write?',
                 'Should you tell him what happens if he misses the '
                 'deadline?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that '
                 'word.',
          example='It is a field on the message, and it was left '
                  '____________ .  →  short',
          pairs=[['It is a field on the message, and it was left '
                  '____________ .', 'short'],
                 ['Left short by whom? By ____________ .', 'us'],
                 ['Then I will write that you do not ____________ it.',
                  'know'],
                 ['I must write that. Not knowing is an ____________ .',
                  'answer'],
                 ['Read it to me from your ____________ .', 'paper'],
                 ['By Thursday. On ____________ the payment is returned.',
                  'Friday']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='Who left the field short?  (the bank, and she said so)',
          bank=['the bank did', 'not knowing is an answer',
                'he read it back', 'Friday it returns'],
          bank_head='Four things Delal established',
          pics=['openform', 'pen', 'speech', 'calendar'],
          pairs=[['Who left the purpose of payment short?',
                  'the bank, and she said so'],
                 ['What does she write when he does not know the street?',
                  'that he does not know it'],
                 ['How did she confirm the account number?',
                  'he read it back to her'],
                 ['What happens on Friday?', 'the payment is returned']])}),

 dict(title='He wants it back instead', genre='counter enquiry',
      speakers=['Delal Osman', 'Mrs Tarabishi'],
      what='Delal Osman explaining the difference between changing a payment '
           'and asking for it back, and what each one costs',
      point='A recall is a request that may be refused, and it costs money '
            'even when it works.',
      conv_lines=[['L', 'I have changed my mind. Bring it back.'],
                  ['R', 'I can ask. I cannot promise.'],
                  ['L', 'Why not? It is my money.'],
                  ['R', 'It is sitting with a bank that is not ours.'],
                  ['L', 'And if they say no?'],
                  ['R', 'Then it stays, and the charge is still taken.']],
      conv_note='The honest answer is a request, a cost and a time, in that '
                'order.',
      conv_cap='A recall explained without a promise anywhere in it.',
      fig=F.contrast('TWO THINGS CUSTOMERS CALL THE SAME THING',
          'AN AMENDMENT', ['one field is changed',
                           'the payment keeps going',
                           'a small fee, usually',
                           'two or three working days'],
          'A RECALL', ['the whole payment is asked for back',
                       'the far bank may refuse',
                       'a charge even if it fails',
                       'a week or more'],
          'change something and carry on',
          'ask for it back and wait'),
      fig_cap='Both start with a message from this branch. Only one of them '
              'is likely to end the way the customer expects.',
      script=[['Mrs Tarabishi', 'That payment yesterday. I want it back.'],
              ['Delal', 'May I ask what has changed?'],
              ['Mrs Tarabishi', 'The man is not sending the goods.'],
              ['Delal', 'I am sorry. That is a hard morning.'],
              ['Mrs Tarabishi', 'So bring it back.'],
              ['Delal', 'I can ask for it back. I cannot promise it.'],
              ['Mrs Tarabishi', 'Why not? It is my money.'],
              ['Delal', 'It is sitting with a bank that is not ours.'],
              ['Mrs Tarabishi', 'And they can keep it?'],
              ['Delal', 'They can refuse the request. His account has been '
                        'credited.'],
              ['Mrs Tarabishi', 'So he has it already.'],
              ['Delal', 'He has it already. We would be asking him to give '
                        'it back.'],
              ['Mrs Tarabishi', 'Then ask. Today.'],
              ['Delal', 'Today. There is a charge, and it is taken whether '
                        'it works or not.'],
              ['Mrs Tarabishi', 'How much?'],
              ['Delal', 'I will write the figure down before you agree.'],
              ['Mrs Tarabishi', 'And how long?'],
              ['Delal', 'A week, often more. Sometimes there is no answer at '
                        'all.'],
              ['Mrs Tarabishi', 'This is not what I was expecting.'],
              ['Delal', 'No. Most people expect it to work like a wallet.'],
              ['Mrs Tarabishi', 'Is there anything better?'],
              ['Delal', 'If it had stopped on the way, we could change a '
                        'field or send it back.'],
              ['Mrs Tarabishi', 'But it did not stop.'],
              ['Delal', 'It did not stop. It arrived, which is what you '
                        'asked for.'],
              ['Mrs Tarabishi', 'Then send the request and write the '
                                'figure.'],
              ['Delal', 'Both today, and I will telephone you either way.'],
              ['Mrs Tarabishi', 'What do I do about the goods?'],
              ['Delal', 'That part is not banking. It is between you and '
                        'him.'],
              ['Mrs Tarabishi', 'And the bank will not help with that.'],
              ['Delal', 'The bank cannot. I can give you the record.'],
              ['Mrs Tarabishi', 'What record?'],
              ['Delal', 'The dates, the amount, and his refusal in '
                        'writing.'],
              ['Mrs Tarabishi', 'That is something I could use.'],
              ['Delal', 'It is. People ask for it months later.'],
              ['Mrs Tarabishi', 'Then write it now, while I am here.'],
              ['Delal', 'Now, and you take a copy with you today.']],
      pre=dict(rubric='Before you listen, answer from your own desk.',
          how='Two sentences each, in pairs.',
          items=['Can a bank promise to get a sent payment back?',
                 'What would you say to a customer who thinks it can?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that '
                 'word.',
          example='I can ask for it back. I cannot ____________ it.  '
                  '→  promise',
          pairs=[['I can ask for it back. I cannot ____________ it.',
                  'promise'],
                 ['It is sitting with a bank that is not ____________ .',
                  'ours'],
                 ['They can ____________ the request.', 'refuse'],
                 ['There is a charge, and it is taken whether it '
                  '____________ or not.', 'works'],
                 ['A week, often ____________ .', 'more'],
                 ['It arrived, which is what you ____________ for.',
                  'asked']]),
       'post': dict(kind='choice',
          rubric='Choose, and say which line of the recording told you.',
          example='A recall is certain.   a) yes   b) no  →  b',
          bank=['a request, not an order', 'a charge either way',
                'a week or more', 'it already arrived'],
          bank_head='Four facts about a recall',
          pics=['escalladder', 'cashbag', 'clock', 'tick'],
          pairs=[['The bank can promise to get the money back.   a) yes   '
                  'b) no', 'b'],
                 ['The charge is taken   a) only if it works   b) either '
                  'way', 'b'],
                 ['An amendment would have been possible if the payment   '
                  'a) had stopped   b) had arrived', 'a']])}),
],

read_intro='Three texts. The first is what a query is and is not. The '
           'second is why a payment stops for a name. The third is a branch '
           'that stopped losing a week at a time.',
reading=[
 dict(title='What a query is, and is not', genre='procedure note',
      source='Barada Bank, international payments manual, section 6',
      source_tier='internal',
      point='A query is a question with a date on it, and the branch is only '
            'the road the question travels along.',
      fig=F.step_sequence('WHAT HAPPENS WHEN A QUERY ARRIVES',
          ['read it and find the one field it is about',
           'read the original instruction before anything else',
           'put the question to the customer in his own language',
           'write his answer in his words, including I do not know',
           'send it back the same day, even if it is incomplete',
           'tell the customer the date and what happens after it'],
          stop_points=[1, 4],
          note='Two stop points. The first stops you apologising for '
               'something the customer did. The second stops you waiting for '
               'a perfect answer.'),
      fig_cap='Six steps, and four of them take less than five minutes if '
              'the customer is in front of you.',
      text=['A query is a question from a bank in the chain about a payment '
            'it is holding. It is not a refusal, it is not a complaint, and '
            'it is almost never about the branch. It names one field and '
            'asks about that field.',
            'Read the original instruction first. Half the queries that '
            'arrive are about something the customer wrote on the form '
            'himself. Apologise before you look and you will spend the rest '
            'of the conversation defending a mistake nobody made. The other '
            'half are about something the branch typed short, and then you '
            'say so plainly and move on.',
            'Carry the question across, do not answer it. Please clarify '
            'purpose of payment is four words of bank English, and what it '
            'asks the customer is what is the money for. You know what the '
            'answer probably is. Guessing it is how a file acquires a fact '
            'nobody said.',
            'Write what he gives you, including the gaps. He said he did not '
            'know the street number is a complete answer to a query. It is '
            'better than a street number you invented, and it is better than '
            'silence, because the bank at the far end can then decide '
            'whether it needs one.',
            'Send the same day. A query answered in part on Tuesday is worth '
            'more than a perfect answer on Friday, because the bank holding '
            'the payment can see that somebody is working on it. Silence '
            'reads as nobody is.',
            'One query in five is not yours to answer at all. If the '
            'question is about who the beneficiary is, or why money is '
            'moving between two countries at all, it goes to compliance the '
            'same morning and the customer is told that it has. A counter '
            'that answers such a query itself, with a sentence that sounds '
            'reasonable at the time, is how a branch ends up having said '
            'something the bank cannot stand behind.',
            'Finally, give the customer the date and what follows it. They '
            'need an answer by Thursday, and on Friday the payment is '
            'returned. That is not a threat and it is not your opinion. It '
            'is the fact that lets him decide whether to telephone his son '
            'tonight.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Is a query a refusal?',
                 'Why read the original instruction before you speak to the '
                 'customer?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='It names one ____________ .  →  field',
          pairs=[['It names one ____________ and asks about that field.',
                  'field'],
                 ['Read the ____________ instruction first.', 'original'],
                 ['Carry the question across, do not ____________ it.',
                  'answer'],
                 ['Write what he gives you, including the ____________ .',
                  'gaps'],
                 ['Send the same ____________ .', 'day'],
                 ['Silence reads as ____________ is.', 'nobody']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='What is a query about?  (one field)',
          pairs=[['Why look at the original instruction first?',
                  'half the queries are about what he wrote'],
                 ['Why is I do not know a complete answer?',
                  'the far bank can decide if it needs one'],
                 ['Why send an incomplete answer the same day?',
                  'they can see somebody is working on it'],
                 ['Why tell him what happens on Friday?',
                  'so he can decide whether to telephone tonight']])}),

 dict(title='Why a payment stops for a name', genre='argued explanation',
      source='Barada Bank, training note for new officers',
      source_tier='internal',
      point='Most stopped payments are a name or an address that does not '
            'match, and the match is decided by a machine before any person '
            'reads it.',
      fig=F.mini_table('FOUR REASONS PAYMENTS STOPPED IN ONE MONTH',
          ['The reason', 'How many'],
          [['the name did not match the account', '31'],
           ['the address was short or missing', '22'],
           ['the purpose of payment was blank', '14'],
           ['the account number was wrong', '4']],
          highlight=[0]),
      fig_cap='Seventy-one payments in one month, and sixty-seven of them '
              'stopped for something written on a form at a counter.',
      text=['A payment is checked at the far end by a machine before any '
            'person sees it. The machine compares the name on the message '
            'with the name on the account, and it is not generous. Rami '
            'Haddad and Rami Mohammad Haddad are two different names to a '
            'machine, and the payment stops.',
            'This is why the name has to be copied from the '
            'beneficiary’s bank details and not from a bill, a letter '
            'or a telephone message. A bill carries the name the supplier '
            'trades under. The account carries the name the bank opened it '
            'in. They are often not the same, and only one of them will '
            'pass.',
            'The second commonest cause is an address that was typed short. '
            'A branch that writes Beirut in the address field has filled it '
            'in and has not completed it. Some banks will pay anyway. Others '
            'hold the payment and send a query, and the week that follows '
            'costs the customer more than the three minutes it would have '
            'taken to ask for a street.',
            'The third cause is a blank purpose of payment. Nobody at a '
            'counter enjoys asking a customer what his money is for, and the '
            'field looks optional because the system lets you leave it. It '
            'is not optional at the far end.',
            'None of this is a reason to blame the officer who sent it. Each '
            'of these four causes is a line on a form that nobody was told '
            'how to fill in. Three of the four can be fixed at the counter, '
            'in the time it takes to say one more sentence to the '
            'customer.',
            'So the practical rule is this. Before a payment leaves, read '
            'the beneficiary name back to the customer exactly as it will be '
            'sent. Ask for a street as well as a city. Write the purpose of '
            'payment in three or four words. A payment that does not stop '
            'needs no query, no reply and no week.'],
      pre=dict(rubric='Before you read, decide where you stand.',
          how='Two sentences each, in pairs.',
          items=['Should the beneficiary name come from the bill or from the '
                 'bank details?',
                 'Is a city on its own an address?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='A payment is checked by a ____________ first.  '
                  '→  machine',
          pairs=[['A payment is checked at the far end by a ____________ .',
                  'machine'],
                 ['Two different names to a machine, and the payment '
                  '____________ .', 'stops'],
                 ['A bill carries the name the supplier ____________ '
                  'under.', 'trades'],
                 ['A branch that writes Beirut has not ____________ it.',
                  'completed'],
                 ['The field looks ____________ because the system lets you '
                  'leave it.', 'optional'],
                 ['Read back the beneficiary name exactly as it will be '
                  '____________ .', 'sent']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='Why do the two names fail?  (a machine compares them)',
          pairs=[['Why is Rami Haddad not the same as Rami Mohammad Haddad?',
                  'a machine compares them exactly'],
                 ['Where should the beneficiary name be copied from?',
                  'the bank details'],
                 ['What is wrong with Beirut as an address?',
                  'it is filled in and not completed'],
                 ['How many of the four causes are fixable at the counter?',
                  'three']])}),

 dict(title='The branch that stopped losing weeks', genre='case account',
      source='Barada Bank, branch operations review, one quarter',
      source_tier='internal',
      point='Three lines read back at the counter cut one branch’s '
            'stopped payments by two thirds.',
      fig=F.contrast('ONE BRANCH, TWO QUARTERS',
          'BEFORE THE THREE LINES', ['71 payments stopped',
                                     '12 returned after the deadline',
                                     'average query answered in 4 days',
                                     '9 customers came back twice'],
          'AFTER THE THREE LINES', ['24 payments stopped',
                                    '1 returned after the deadline',
                                    'average query answered the same day',
                                    '1 customer came back twice'],
          'the form was filled in',
          'the form was read back'),
      fig_cap='The difference is not a system. It is three sentences said '
              'out loud before the customer leaves the counter.',
      text=['One branch had seventy-one payments stopped in a single quarter. '
            'Twelve of them were returned because nobody answered the query '
            'before the deadline, and each return cost the customer three '
            'charges and about ten days.',
            'The branch manager did something unusual before changing '
            'anything: he read the seventy-one queries himself and sorted '
            'them by cause. Sixty-seven of the seventy-one were a name, an '
            'address or a blank purpose of payment. Four were real problems '
            'at the far end and nothing could have prevented them.',
            'He wrote three lines on a card and taped one card to each '
            'window. Read the beneficiary name back exactly as it will be '
            'sent. Ask for a street as well as a city. Write the purpose of '
            'payment in three or four words, in the customer’s own '
            'words. Nothing was added to the form and no system was touched.',
            'Some officers were against it, and they had a point. Reading a '
            'name back takes fifteen seconds, and on a busy Thursday fifteen '
            'seconds a payment is a real cost. The manager counted that too, '
            'and put both figures on the card: fifteen seconds at the window '
            'against ten days for the customer.',
            'In the following quarter twenty-four payments stopped, and one '
            'was returned. The average query was answered the same day, '
            'because the branch had also agreed that queries went to the '
            'officer who sent the payment, not to whoever opened the post.',
            'One number in the review is worth more than the others. Of the '
            'twenty-four payments that still stopped, nineteen were answered '
            'and released within two working days, and the customers of '
            'those nineteen never knew anything had happened. A payment that '
            'stops and is answered the same day costs a customer nothing at '
            'all. It is the week of silence that costs him.',
            'The review made one further point. Nobody at that branch had '
            'been doing anything wrong. They had been filling in a form '
            'correctly and quickly, in a system that lets a city count as an '
            'address and a blank field count as an answer. The three lines '
            'did not correct the staff. They corrected the form.'],
      pre=dict(rubric='Before you read, predict the three lines.',
          how='Two sentences each, in pairs.',
          items=['If you had to write three lines on a card, what would they '
                 'be?',
                 'Who should a query go to when it arrives at a branch?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='____________ payments stopped in a single quarter.  '
                  '→  Seventy-one',
          pairs=[['____________ payments stopped in a single quarter.',
                  'Seventy-one'],
                 ['He read the seventy-one queries himself and sorted them '
                  'by ____________ .', 'cause'],
                 ['He wrote three lines on a ____________ .', 'card'],
                 ['Reading a name back takes ____________ seconds.',
                  'fifteen'],
                 ['In the following quarter ____________ payments stopped.',
                  'twenty-four'],
                 ['The three lines did not correct the staff. They corrected '
                  'the ____________ .', 'form']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='What did he do before changing anything?  (read all the '
                  'queries)',
          pairs=[['What did the manager do before changing anything?',
                  'read all seventy-one queries himself'],
                 ['How many of the seventy-one could not have been '
                  'prevented?', 'four'],
                 ['What second change made queries answered the same day?',
                  'they went to the officer who sent it'],
                 ['What was actually wrong, according to the review?',
                  'the form, not the staff']])}),
],

speaking=[
 dict(title='Carrying the question across',
      rubric='Put a correspondent’s query to a customer in words he can '
             'answer.',
      how='In pairs. A is the officer with the query in front of them, B is '
          'the customer. Carry each line across and write the answer. Swap.',
      point='Four lines of bank English become four questions and nothing '
            'else.',
      genre='desk role-play',
      icons=['speech', 'openform', 'pen', 'calendar'],
      frame=[['Change this', 'to this'],
             ['purpose of payment', 'address, account number, name'],
             ['university fees', 'medical costs, goods, rent'],
             ['Thursday', 'any weekday two or three days ahead'],
             ['his son', 'any relative who has the missing detail']],
      conv=['Delal Osman', 'Rana Khoury'],
      conv_lines=[['L', 'There is a question on your payment.'],
                  ['R', 'A problem?'],
                  ['L', 'A question. What is the money for?'],
                  ['R', 'My son’s university fees.'],
                  ['L', 'I will write exactly that.'],
                  ['R', 'And when do they need it?']],
      model=[['You', 'Mr Nassar, there is a question on your payment.'],
             ['Customer', 'A problem?'],
             ['You', 'A question. They are asking what the money is for.'],
             ['Customer', 'My son’s university fees. Second year.'],
             ['You', 'University fees. I will write exactly that.'],
             ['Customer', 'Why do they want to know?'],
             ['You', 'It is a field on the message, and it was left short by '
                     'us.'],
             ['Customer', 'And when do they need it?'],
             ['You', 'By Thursday. On Friday the payment is returned.']],
      checklist=['the word question used, not problem',
                 'the query carried across without being answered for him',
                 'the answer read back in his own words',
                 'the deadline given as a weekday, with what follows it']),

 dict(title='I do not know is an answer',
      rubric='Take an answer from a customer who cannot supply part of what '
             'is asked.',
      how='In pairs. B is the customer and must not know one of the two '
          'things asked for. A writes the answer anyway. Swap.',
      point='A gap written down is an answer; a gap left blank is silence.',
      genre='difficult conversation',
      icons=['pen', 'speech', 'openform', 'tick'],
      frame=[['Change this', 'to this'],
             ['the street number', 'the postal code, the company name'],
             ['tonight', 'tomorrow, by Wednesday'],
             ['his son', 'his brother, his supplier'],
             ['Thursday', 'any weekday before the deadline']],
      conv=['Delal Osman', 'Araxi Boghossian'],
      conv_lines=[['L', 'Do you have a street as well as the city?'],
                  ['R', 'I do not know the street number.'],
                  ['L', 'Then I will write that you do not know it.'],
                  ['R', 'You can write that?'],
                  ['L', 'I must. Not knowing is an answer.'],
                  ['R', 'My son will send it tonight.']],
      model=[['You', 'They say the address is not complete. Do you have a '
                     'street?'],
             ['Customer', 'I have the city. I do not know the street '
                          'number.'],
             ['You', 'Then I will write that you do not know it.'],
             ['Customer', 'You can write that?'],
             ['You', 'I must write it. Not knowing is an answer, and silence '
                     'is not.'],
             ['Customer', 'My son will send it tonight.'],
             ['You', 'Then I will write that as well, with tonight in it.'],
             ['Customer', 'And you send it today either way?'],
             ['You', 'Today either way, so they can see we are working on '
                     'it.']],
      checklist=['the gap recorded in his words',
                 'nothing invented to fill it',
                 'what will arrive later, with a time on it',
                 'the reply sent the same day, incomplete']),

 dict(title='Asking for it back',
      rubric='Explain a recall to a customer who thinks the bank can simply '
             'take the money back.',
      how='In threes. A is the officer, B is the customer, C marks every '
          'promise and every missing cost. Rotate.',
      point='A request, a cost and a time, in that order, and no promise '
            'anywhere.',
      genre='counter enquiry',
      icons=['escalladder', 'cashbag', 'clock', 'tick'],
      frame=[['Change this', 'to this'],
             ['the goods are not coming', 'the wrong account, a change of '
              'mind'],
             ['a week, often more', 'any honest length of time'],
             ['the charge', 'any figure your branch actually takes'],
             ['telephone you either way', 'write to you either way']],
      conv=['Delal Osman', 'Mazen Dib'],
      conv_lines=[['L', 'She wants yesterday’s payment back.'],
                  ['R', 'Has it been credited at the far end?'],
                  ['L', 'It has. Yesterday afternoon.'],
                  ['R', 'Then it is a request, and tell her so.'],
                  ['L', 'And the charge is taken either way.'],
                  ['R', 'Say the charge before she agrees to anything.']],
      model=[['You', 'I can ask for it back. I cannot promise it.'],
             ['Customer', 'Why not? It is my money.'],
             ['You', 'It has been credited to his account at a bank that is '
                     'not ours.'],
             ['Customer', 'So he has it already.'],
             ['You', 'He has it already. We would be asking him to return '
                     'it.'],
             ['Customer', 'Then ask today.'],
             ['You', 'Today. There is a charge, and it is taken whether it '
                     'works or not.'],
             ['Customer', 'How long?'],
             ['You', 'A week, often more, and sometimes there is no answer. '
                     'I will telephone you either way.']],
      checklist=['the word request used, not recall or cancel',
                 'no promise at any point',
                 'the charge named before he agrees',
                 'a time and a commitment to come back either way']),
],
writing=[
 dict(title='The reply to the query',
      rubric='Write the reply to the correspondent. Fifty words.',
      how='Alone, eight minutes. Then swap and cross out anything that is '
          'not the customer’s answer or a fact.',
      point='Their reference, their question, his answer, and what is still '
            'to come.',
      genre='internal reply',
      icons=['envelope', 'statement', 'pen', 'calendar'],
      scaffold=['Their query reference and ours',
                'The field they asked about',
                'The customer’s answer, in his words',
                'Any part he could not supply, said plainly',
                'What is still to come, with a date'],
      model=['Your query QRY-889 on our payment BRD-2411-00934.',
             'Purpose of payment: university fees, second year, Beirut.',
             'Beneficiary address: customer states he does not know the '
             'street number.',
             'Account number 4471-33 read back and confirmed by the '
             'customer on 12 November.',
             'The street will follow by 14 November.'],
      checklist=['both references in the first line',
                 'the customer’s answer, not your summary of it',
                 'the gap stated, not left out',
                 'a date for what is still to come']),

 dict(title='Telling the customer in writing',
      rubric='Write to the customer after the counter conversation. Fifty '
             'words.',
      how='Alone, eight minutes. Then read it as the customer and mark any '
          'line that sounds like blame.',
      point='What was asked, what you sent, what is still needed, by when.',
      genre='customer letter',
      icons=['envelope', 'openform', 'calendar', 'phone'],
      scaffold=['Thank him for coming in, with the date',
                'Say what the other bank asked about',
                'Say what you have already sent them',
                'Name the one thing still needed',
                'Give the deadline and what happens after it'],
      model=['Dear Mr Nassar,',
             'Thank you for coming in on 12 November.',
             'The bank holding your payment asked what the money is for and '
             'for a complete address.',
             'I have sent them your answer: university fees, second year, '
             'Beirut.',
             'The street number is still needed.',
             'If it reaches us by 14 November the payment will continue. '
             'After that date it will be returned.',
             'You can telephone me on 2231 118.',
             'Yours sincerely, Delal Osman'],
      checklist=['the date of the conversation',
                 'what was asked and what was sent',
                 'one outstanding item, named exactly',
                 'the deadline, and what follows it, as a fact']),

 dict(title='The recall request',
      rubric='Write the recall request to your correspondent. Forty words.',
      how='Alone, eight minutes. Then count: five facts, one request, no '
          'reasons of your own.',
      point='Reference, amount, date, the customer’s reason, the '
            'request.',
      genre='internal request',
      icons=['escalladder', 'statement', 'cashbag', 'pen'],
      scaffold=['The payment reference and the amount',
                'The date it was sent',
                'The beneficiary and the account credited',
                'The reason, as the ordering customer gave it',
                'The request itself'],
      model=['Recall request on our payment BRD-2411-00951.',
             'USD 2,400.00, sent 18 November, credited 19 November.',
             'Beneficiary: K. Shami, account 7730-18.',
             'The ordering customer states the goods have not been sent and '
             'asks for the money to be returned.',
             'Please request the return of this payment and advise.'],
      checklist=['the reference and the amount in the first two lines',
                 'both dates given',
                 'the reason given as his, and not as yours',
                 'a request, not an instruction']),
],

cases_intro='Three situations from one week on the payments desk. Work in '
            'threes: two play it out and one holds the query and reads back '
            'what the reply would actually say. Ten minutes each for the '
            'first two, fifteen for the third.',
cases=[
 dict(title='The customer who cannot answer', tier='B',
      who=['Delal Osman'],
      point='An answer with a gap in it, sent today, beats a complete answer '
            'sent on Friday.',
      situation=['A query arrived yesterday on a payment for school fees. It '
                 'asks for a complete beneficiary address and gives a '
                 'deadline of Thursday. The customer has come in and he has '
                 'the city and the name of the school and nothing else.',
                 'He is embarrassed about it. He says his daughter will know '
                 'the street and that she is asleep in Beirut and he will '
                 'telephone her this evening. It is Tuesday. He asks you to '
                 'wait until tomorrow so that the answer is complete.'],
      facts=['The deadline is Thursday and today is Tuesday.',
             'He has the city and the school name.',
             'His daughter may have the street tonight.',
             'Nothing in the file is in doubt.'],
      question='What do you send today, and what do you tell him?',
      questions=['Why not wait until tomorrow for a complete answer?',
                 'What exactly do you write about the part he cannot give?',
                 'He is embarrassed. Say something true that helps, in your '
                 'own words.'],
      how='In threes. Ten minutes. One is the customer, one the officer, one '
          'reads the query aloud whenever anybody guesses at the address.',
      ask='Say the sentence you would write about the missing street.',
      words=['the query', 'the deadline', 'to confirm', 'to pass on'],
      language=[['Sending what you have',
                 ['I will send what you have given me today.',
                  'They can see somebody is working on it.']],
                ['Recording the gap',
                 ['He states he does not know the street number.',
                  'The street will follow by Thursday.']],
                ['Saying something true',
                 ['Most people do not know a foreign street number.',
                  'The city and the school name are more than most files '
                  'have.']]]),

 dict(title='The name that stops everything', tier='B',
      who=['Delal Osman', 'Araxi Boghossian'],
      point='A name copied from the right place prevents the query that '
            'costs the week.',
      situation=['Three payments this week have come back with the same '
                 'query: beneficiary name does not match account. In all '
                 'three the officer copied the name from the bill the '
                 'customer brought in.',
                 'Your colleague in operations says the counter should use '
                 'the bank details, which is true and is written nowhere. '
                 'The form has one box marked beneficiary name and no note '
                 'under it. The officers who sent all three payments have '
                 'been at the counter for years and have never been told '
                 'anything different.'],
      facts=['Three payments, one query, one cause.',
             'The name was copied from the bill each time.',
             'Nothing on the form says where to copy it from.',
             'All three officers followed the usual practice.'],
      question='What happens to the three payments, and what do you ask for?',
      questions=['Why is the bill the wrong place to copy a name from?',
                 'What exactly do you want added, and where on the form?',
                 'An officer says nobody ever told her. Say why that is the '
                 'point and not an excuse, in your own words.'],
      how='In threes. Ten minutes. One argues for the counter, one for '
          'operations, one reads the form aloud as it is now.',
      ask='Say the one line you would add under the box.',
      words=['the query', 'the amendment', 'the original instruction',
             'to confirm'],
      language=[['Naming the cause',
                 ['Three payments, three bills, one query.',
                  'The account name and the trading name are different.']],
                ['Keeping people out of it',
                 ['Nothing on the form says where to copy it from.',
                  'All three did what the counter has always done.']],
                ['Asking for the change',
                 ['Could one line be added under the name box?',
                  'Copy from the bank details, not from the bill.']]]),

 dict(title='The recall that was refused', tier='C',
      who=['Delal Osman', 'Nour Tannous'],
      point='When a recall fails, what is left is a written record of what '
            'everybody actually said and did, and that record is worth '
            'having.',
      situation=['Eleven days ago a customer sent two thousand four hundred '
                 'dollars to a supplier. The goods were never sent. She '
                 'asked for a recall on the second day, you sent the request '
                 'the same morning, and the answer came back last night: the '
                 'beneficiary will not agree to send the money back.',
                 'The charge for the request has been taken. She is in front '
                 'of you and she believes the bank has lost her money. She '
                 'also says, which is true, that nobody at the counter told '
                 'her a recall could be refused before she sent the '
                 'payment.'],
      facts=['The request went the same morning she asked for it.',
             'The beneficiary has refused to send the money back.',
             'The charge was taken and will not come back.',
             'Nobody warned her about this before she sent the payment.'],
      question='What do you tell her today, what do you put in writing, and '
               'what do you ask the branch to change?',
      questions=['What has the bank actually done well here, and how do you '
                 'say it without sounding like an excuse?',
                 'What goes in the written record, and who is it for?',
                 'She says the bank lost her money. Answer her in your own '
                 'words.'],
      how='In threes. Fifteen minutes. One is the customer, one the officer, '
          'one reads the dates aloud whenever anybody says the bank was '
          'slow.',
      ask='Say what you would tell her today, in three sentences.',
      words=['the recall', 'the return', 'to confirm',
             'the original instruction'],
      language=[['Telling her what happened',
                 ['The request went the same morning you asked.',
                  'He has refused to return it. That is his decision, not '
                  'ours.']],
                ['Saying what the bank can still do',
                 ['I will put the whole record in writing today.',
                  'The dates and the refusal are in it, and it is yours.']],
                ['Naming the change',
                 ['A recall may be refused should be said before a payment '
                  'goes.',
                  'One line at the counter, and the charge named with it.']]]),
],

review_intro='Six items. Four are drills and two are the work itself. The '
             'reply and the letter are what this unit is for, so give them '
             'the time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say which other term was the near '
             'miss.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='A ____________ may be refused.  →  recall',
      bank=['the query', 'the amendment', 'the recall', 'the return',
            'the deadline', 'to confirm', 'to pass on',
            'the original instruction'],
      bank_head='The eight terms',
      pics=['speech', 'pen', 'escalladder', 'calendar'],
      pairs=[['It names one field and gives a date, so it is a '
              '____________ .', 'query'],
             ['One field changed and the payment carries on: an '
              '____________ .', 'amendment'],
             ['A request the far bank may refuse is a ____________ .',
              'recall'],
             ['It came back by itself with three charges taken: a '
              '____________ .', 'return'],
             ['Answer by Wednesday, because Wednesday is the '
              '____________ .', 'deadline'],
             ['Have him read the number back, and then you can '
              '____________ it.', 'confirm'],
             ['The question is his to answer, so your job is to '
              '____________ it on.', 'pass'],
             ['Read what he signed before you agree anything went wrong: '
              'the ____________ .', 'original instruction']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the query', 'speech'), ('the amendment', 'pen'),
           ('the recall', 'escalladder'), ('the return', 'balance'),
           ('the deadline', 'calendar'), ('to confirm', 'tick'),
           ('to pass on', 'envelope'),
           ('the original instruction', 'openform')], cols=4,
          note='Cover the words and say them from the pictures.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase, with its '
              'article.'),

 dict(title='Four queries, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each line of bank English, then '
             'choose the sentence you would say, and say why the other one '
             'is wrong.',
      how='Your teacher reads each line twice, at normal speed. Do not look '
          'at the page while you listen.',
      example='Please clarify purpose of payment.   a) They ask what it is '
              'for.   b) They refuse it.  →  a',
      bank=['a question, not a refusal', 'a fact, so report it',
            'a request, so asked us to', 'a date, so a weekday'],
      bank_head='Why the other one is wrong',
      pics=['speech', 'openform', 'pen', 'calendar'],
      pairs=[['Please clarify purpose of payment.   a) They ask what it is '
              'for.   b) They refuse it.', 'a'],
             ['Beneficiary address incomplete.   a) They say it is not '
              'complete.   b) They ask whether it is complete.', 'a'],
             ['Please confirm account number.   a) They have asked us to '
              'confirm it.   b) They ask what it is.', 'a'],
             ['Reply required by 14 November.   a) They need it by Thursday.  '
              ' b) They may need it soon.', 'a']],
      fig=F.phrase_box('FOUR LINES, FOUR FRAMES',
          [('a question', ['They are asking what the money is for.']),
           ('a fact', ['They say the address is not complete.']),
           ('a request', ['They have asked us to confirm the number.']),
           ('a deadline', ['They need an answer by Thursday.'])],
          note='Name the kind of line before you choose the frame.'),
      fig_cap='Four kinds of line arrive in every query, and each one has '
              'its own frame.'),

 dict(title='Four answers, cold', skill='reading', kind='short',
      rubric='Read each line as it stands, then say what is wrong with it '
             'and what you would write instead.',
      how='One sentence each. Name the fault, then give the repair.',
      example='He says it is fine.  →  no fact: write the number he '
              'confirmed',
      bank=['no fact in it', 'a view, not an answer',
            'invented detail', 'the gap left out'],
      bank_head='What goes wrong in a reply',
      pics=['openform', 'speech', 'pen', 'tick'],
      pairs=[['He says it is fine.', 'no fact in it'],
             ['The customer is being difficult.', 'a view, not an answer'],
             ['Beneficiary address: 14 Hamra Street.',
              'invented detail'],
             ['Purpose: university fees.  (address not mentioned)',
              'the gap left out']],
      fig=F.form_annotated('ONE GOOD REPLY, AND THREE BAD ONES',
          'the same query, four times',
          [['complete', 'Purpose: university fees. Customer states he does '
                        'not know the street number. To follow by 14 Nov.'],
           ['no fact', 'He says it is fine.'],
           ['a view', 'The customer is being difficult.'],
           ['invented', 'Beneficiary address: 14 Hamra Street.']],
          callouts=[(0, 'An answer, a gap and a date, and all three are '
                        'his.'),
                    (3, 'A street nobody gave you is worse than no street '
                        'at all.')],
          note='Three of these four bring the query back, and one of them '
               'sends the money to the wrong place.'),
      fig_cap='Four replies to one query. Only the first one closes '
              'anything.'),

 dict(title='Reported speech, under pressure', skill='grammar', kind='short',
      rubric='Correct each sentence, and say in three words why the original '
             'was wrong.',
      how='Say the correction aloud, then name the fault.',
      example='They ask is the address complete.  →  whether the address '
              'is complete — whether, not is',
      bank=['whether, not is', 'asked us to, not asked us',
            'step the tense back', 'keep what still stands'],
      bank_head='Four faults',
      pics=['speech', 'pen', 'book', 'tick'],
      pairs=[['They ask is the address complete.',
              'whether the address is complete'],
             ['They have asked us confirm the number.',
              'asked us to confirm the number'],
             ['He said he sells the shop in March.',
              'he had sold the shop in March'],
             ['He said the address was correct, and it still is.',
              'he says the address is correct']],
      fig=F.mini_table('THE FOUR FAULTS AND THE ONE TEST',
          ['What went wrong', 'The test that catches it'],
          [['is inside a reported question', 'is it yes or no? then whether'],
           ['asked us with no to', 'is it a request? then asked us to'],
           ['present tense in a past report', 'did he say it last week? step '
            'it back'],
           ['past tense for what still stands', 'is it true now? keep the '
            'present']],
          highlight=[2]),
      fig_cap='Four faults, one test each. The third is the one that makes a '
              'reply read as if you were there this morning.'),

 dict(title='Carry a query out loud', skill='speaking',
      rubric='In pairs: your partner is the customer. Carry a four-line '
             'query across, take the answer, and give the deadline.',
      how='Four minutes. Your partner marks the four lines and counts how '
          'many answers you supplied for him. The target is zero.',
      model=['There is a question on your payment.',
             'They are asking what the money is for.',
             'They say the address is not complete. Do you have a street?',
             'They have asked us to confirm the account number — could '
             'you read it to me?',
             'They need an answer by Thursday. On Friday it is returned.'],
      checklist=['All four lines carried across',
                 'Nothing answered on his behalf',
                 'Every answer read back before it was written',
                 'The deadline given as a weekday',
                 'What happens after the deadline, said as a fact'],
      fig=F.step_sequence('FOUR LINES, IN THE ORDER THAT WORKS',
          ['say there is a question, not a problem',
           'the open question first: what is the money for',
           'the fact next: the address is not complete',
           'the request after that: read the number back to me',
           'the deadline last, with what follows it'],
          stop_points=[3],
          note='The stop point is the request. It is the one customers think '
               'you can do from your screen, and you cannot.'),
      fig_cap='Five moves, ninety seconds, and the query is answered in one '
              'visit.'),

 dict(title='One line for the reply', skill='writing',
      rubric='Write the single line of a reply that records something the '
             'customer could not supply.',
      how='Twelve words or fewer. His words. A date for what will follow.',
      model=['Customer states he does not know the street number; to follow '
             'by 14 November.'],
      checklist=['customer states, not we think',
                 'his own words for the gap',
                 'a date for what is still coming',
                 'twelve words or fewer',
                 'nothing invented'],
      fig=F.mini_table('THE LINE, AND WHAT EACH PART ANSWERS',
          ['Part', 'The question it answers'],
          [['customer states', 'whose answer is this?'],
           ['he does not know the street number', 'what exactly is '
            'missing?'],
           ['to follow', 'is anybody still working on it?'],
           ['by 14 November', 'when should you ask again?']],
          highlight=[3]),
      fig_cap='Four parts, twelve words. The fourth is the one that stops '
              'the query coming back.'),
],

phrase_note='Four groups. The first two are the unit; the last two are what '
            'you say when a customer cannot answer and when he wants the '
            'money back.',
phrases=[['Carrying a question across',
          ['There is a question on your payment.',
           'They are asking what the money is for.',
           'They have asked us to confirm the account number.']],
         ['Reporting an answer back',
          ['He states the purpose as university fees.',
           'He confirms the number as 4471-33.',
           'He says he does not know the street number.']],
         ['When he cannot answer',
          ['Not knowing is an answer. Silence is not.',
           'I will send what you have given me today.',
           'The rest can follow by Thursday.']],
         ['When he wants it back',
          ['I can ask for it back. I cannot promise it.',
           'There is a charge, and it is taken either way.',
           'A week, often more, and sometimes no answer at all.']]],
phrase_fig_title='TWELVE SENTENCES',
phrase_fig_cap='Twelve sentences. The fourth group is the one to learn by '
               'heart, because every word of it will be repeated back to you '
               'later.',

fluency=dict(title='A query in sixty seconds',
    rubric='Carry four lines of a query across, take the answers and give '
           'the deadline, out loud, in sixty seconds.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All four lines every time.',
    point='You can carry a whole query at the speed of a real counter.',
    content=['There is a question on your payment.',
             'They are asking what the money is for.',
             'They say the address is not complete.',
             'They have asked us to confirm the account number.',
             'They need an answer by Thursday.',
             'I will send what you have given me today.'],
    words=['the query', 'the deadline', 'to confirm', 'to pass on',
           'the original instruction', 'the return'],
    icons=['speech', 'openform', 'calendar', 'envelope'],
    ask='Which of the four lines fell out first when you had only sixty '
        'seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='THE TRANSFER THAT STOPPED, ON ONE PAGE',
end_fig_steps=['A query is a question with a date on it. It is not a refusal '
               'and it is almost never about the branch.',
               'Read the original instruction before you apologise for '
               'anything.',
               'Carry the question across; do not answer it for him.',
               'Ask whether for a yes-or-no question, asked us to for a '
               'request, said that for an answer.',
               'Write the gaps as well as the answers: not knowing is an '
               'answer, silence is not.',
               'Send the same day, even incomplete, so they can see somebody '
               'is working on it.',
               'An amendment changes a field; a recall is a request that may '
               'be refused and costs money either way.'],
end_fig_cap='The whole of Unit 4 on one page.',
end_fig_note='Seven lines. The fifth is the one that saves a week, and the '
             'last is the one customers are never told before they need it.',
p10_ask='Which of the seven lines would change something at your own desk '
        'tomorrow morning?',
p10_recap=['You can read a query, say which field it is about, and carry it '
           'to the customer in words he can answer.',
           'You can report what he said, gaps included, without adding '
           'anything of your own.',
           'You can explain an amendment, a recall and a return, and what '
           'each one costs.'],
)
