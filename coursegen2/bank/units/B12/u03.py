# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=3,
level='B1.2',
allow=['beneficiary', 'correspondent', 'credited', 'currency', 'debited',
       'intermediary', 'routed'],
title='The Transfer That Left',
strap='CEFR B1.2  ·  Grammar: the passive with by and through  '
      '·  Three banks, one payment, and the words that say where it is',
threads={'domain': ['the beneficiary', 'the correspondent bank',
                    'the value date'],
         'function': ['naming the three banks', 'saying where a payment is',
                      'explaining a figure that arrived short']},
can_do=['name the three banks a payment passes through',
        'say what was done to a payment without saying who did it',
        'explain to a customer why the money has not arrived yet',
        'explain why the beneficiary received less than was sent',
        'give a customer the one number that will find the payment again'],
recycles='Unit 2, where you recorded where the money came from. The file is '
         'built. Now the money leaves, and the file has to explain it.',
prepares='Unit 4, where the payment stops somewhere abroad and a question '
         'comes back to you.',

warm=['A customer sends money abroad. How many banks touch it? Name them.',
      'He sent one hundred dollars and his brother received eighty. What '
      'happened, and whose fault is it?',
      'He asks where his money is now. What is the one thing you can give '
      'him that will find it?'],
warm_fig=F.step_sequence('ONE PAYMENT, THREE BANKS',
    ['the ordering customer asks us to send it',
     'we debit his account and send the message',
     'our correspondent abroad holds our money and passes it on',
     'an intermediary bank may stand between them',
     'the beneficiary’s bank credits the beneficiary'],
    stop_points=[2, 3],
    note='Two stop points. Both are banks you have no customer at, and both '
         'can take a charge.'),
warm_fig_cap='Five steps and three banks. The two in the middle are the ones '
             'customers have never heard of.',
warm_fig_alt='The money does not travel. A set of messages travels, and each '
             'bank moves a figure on its own books.',
warm_fig2=F.icon_cards('FIVE WORDS OF A TRANSFER',
    [('the beneficiary', 'person'), ('the correspondent bank', 'bank'),
     ('the intermediary bank', 'escalladder'),
     ('the value date', 'calendar'),
     ('the payment reference', 'statement')], cols=5,
    note='Five words. By the end of this unit you can say where a payment is '
         'and why it is there.'),
warm_fig2_cap='The words of a payment on its way.',

preview_intro='Eight terms carry this unit. Read each one aloud and then the '
              'example. Two of them are banks you will never speak to, and '
              'they are the two that take money.',
set=[
 dict(term='the beneficiary', pos='noun', thread='domain',
      definition='the person the money is being sent to',
      example='The beneficiary is the name on the far end of the payment, and it has to match exactly.',
      collocation='the beneficiary’s account  ·  the beneficiary bank',
      recycle=[4, 5, 10]),
 dict(term='the ordering customer', pos='noun', thread='domain',
      definition='the customer who asks the bank to send the money',
      example='The ordering customer is the one standing in front of you, and the only one you can ask anything.',
      collocation='the ordering customer’s instruction', recycle=[5]),
 dict(term='the correspondent bank', pos='noun', thread='domain',
      definition='a bank abroad that holds an account for your bank',
      example='We hold no dollars in New York ourselves; they sit with our correspondent bank.',
      collocation='our correspondent bank  ·  a correspondent relationship',
      recycle=[4, 6, 9]),
 dict(term='the intermediary bank', pos='noun', thread='domain',
      definition='a third bank that stands between two banks that have no account with each other',
      example='An intermediary bank is paid for standing in the middle, and it takes its charge on the way through.',
      collocation='an intermediary bank  ·  through an intermediary',
      recycle=[4]),
 dict(term='the value date', pos='noun', thread='domain',
      definition='the date on which the money counts as having moved',
      example='The value date is not the date you pressed send; it can be two working days later.',
      collocation='the value date  ·  value tomorrow', recycle=[5, 7]),
 dict(term='the payment reference', pos='noun', thread='domain',
      definition='the number by which one payment can be found again anywhere',
      example='Give the customer the payment reference. It is the only thing that will find his money.',
      collocation='the payment reference  ·  to quote the reference',
      recycle=[4, 10]),
 dict(term='to credit', pos='verb', thread='function',
      definition='to put money into an account',
      example='The account was credited on Thursday, two days after the money left here.',
      collocation='to credit an account  ·  credited with', recycle=[6, 7]),
 dict(term='to debit', pos='verb', thread='function',
      definition='to take money out of an account',
      example='His account was debited on Tuesday morning, before the message went out.',
      collocation='to debit an account  ·  debited with', recycle=[6, 9]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A TRANSFER',
    [('the beneficiary', 'the name at the far end'),
     ('the ordering customer', 'the person in front of you'),
     ('the correspondent bank', 'where our foreign money sits'),
     ('the intermediary bank', 'the bank in the middle'),
     ('the value date', 'when it counts as moved'),
     ('the payment reference', 'how it is found again'),
     ('to credit', 'money in'),
     ('to debit', 'money out')]),
set_fig_title='THE EIGHT WORDS OF A TRANSFER',
set_fig_cap='Four people and places, one date, one number, two actions. The '
            'two actions are the only verbs a payment really has.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud.',
    pairs=[['the beneficiary', 'the person the money is sent to'],
           ['the ordering customer', 'the person who asks us to send it'],
           ['the correspondent bank', 'where our foreign money is held'],
           ['the intermediary bank', 'a bank standing in the middle'],
           ['the value date', 'the day it counts as having moved'],
           ['the payment reference', 'the number that finds it again']]),
p1_ask='Which two of the eight are banks your customer has no relationship '
       'with at all?',
p1_icons=['person', 'bank', 'calendar', 'statement'],
p1_recap=['Four names on a payment: the ordering customer, the correspondent '
          'bank, the intermediary bank and the beneficiary.',
          'One date, one number and two verbs: the value date, the payment '
          'reference, credit and debit.'],

receptive=[
 dict(term='a remittance', definition='money sent home by somebody working abroad',
      example='Most of the payments at this window are remittances, and they are small and frequent.'),
 dict(term='a payment message', definition='the electronic instruction one bank sends another',
      example='The money does not move. A payment message moves, and each bank adjusts its own books.'),
 dict(term='an account number', definition='the figures that identify one account',
      example='One wrong figure in the account number and the payment comes back a week later.'),
 dict(term='a nostro account', definition='our own account held at a bank abroad',
      example='A nostro account is our money, in their building, in their currency.'),
 dict(term='the cut-off time', definition='the time of day after which a payment goes the next working day',
      example='After the cut-off time nothing is wrong and nothing is lost; it simply goes tomorrow.'),
 dict(term='the exchange rate', definition='how much of one currency another one buys',
      example='The exchange rate used is the one at the moment of the debit, not the one he saw yesterday.'),
 dict(term='a settlement', definition='the moment two banks are square with each other',
      example='Settlement is between the banks, and the customer never sees it.'),
 dict(term='to route', definition='to send a payment by one way rather than another',
      example='The payment was routed through Frankfurt because there is no direct account.'),
 dict(term='a charge', definition='money a bank takes for doing something — in Book 1 this was the charge on an account',
      example='A charge taken abroad is still a charge, and it is not ours.'),
 dict(term='a return', definition='a payment sent back because something did not match',
      example='A return is not a loss. It is a week.'),
],
p2_ask='Which three of these ten are about time or money, and which three '
       'are about where the payment went?',
p2_recap=['Eight terms you can now use, from the beneficiary to the debit.',
          'Ten more you can recognise, from a remittance to a return.'],

g_point='the passive with by and through',
g_source='Barada Bank, international payments manual, section 2',
g_rule=['A payment is described by what was done to it, not by who did it: '
        'the account was debited on Tuesday.',
        'Use by for the bank or person that did it: the account was credited '
        'by the beneficiary’s bank.',
        'Use through for the route it took: the payment was routed through '
        'Frankfurt.',
        'Leave the agent out when it does not matter or you do not know it: '
        'twenty dollars was taken on the way.',
        'Say was debited, not is debited, when the date has passed. The date '
        'decides the tense.'],
g_fig=('BY, THROUGH, AND NOBODY AT ALL', 'BY: WHO DID IT',
       ['The account was debited by us on Tuesday.',
        'The payment was credited by their bank.',
        'The charge was taken by an intermediary.',
        'The message was sent by the branch.'],
       'THROUGH: WHICH WAY IT WENT',
       ['The payment was routed through Frankfurt.',
        'It was sent through our correspondent.',
        'It went through two banks, not one.',
        'Nothing was paid through us after two o’clock.'],
       'by names the bank',
       'through names the road'),
g_fig_cap='Both columns are passive. The left one says who, the right one '
          'says which way, and most sentences need only one of them.',
g_mnemonic_title='DONE TO IT, BY WHOM, WHICH WAY',
g_mnemonic=[('was debited', 'done to it',
             'His account was debited on Tuesday.', 'statement'),
            ('by their bank', 'who did it',
             'It was credited by the beneficiary’s bank.', 'bank'),
            ('through Frankfurt', 'which way it went',
             'The payment was routed through Frankfurt.', 'escalladder'),
            ('was taken', 'nobody named',
             'Twenty dollars was taken on the way.', 'cashbag')],
g_mnemonic_cap='Four frames. The fourth is the honest one: often you do not '
               'know who took it.',
g_mnemonic_note='Done to it, by whom, which way. A payment sentence almost '
                'never begins with a person.',
g_tasks=[
 dict(kind='gap', rubric='Write the passive form, and say why the passive and '
                         'not the active.',
      example='His account ____________ on Tuesday.  (debit)  →  was debited',
      how='Ask yourself whether the customer needs to know who did it. '
          'Usually he does not.',
      pairs=[['His account ____________ on Tuesday.  (debit)', 'was debited'],
             ['The payment ____________ through Frankfurt.  (route)',
              'was routed'],
             ['Twenty dollars ____________ on the way.  (take)',
              'was taken'],
             ['The beneficiary’s account ____________ on Thursday.  '
              '(credit)', 'was credited'],
             ['The message ____________ before the cut-off.  (send)',
              'was sent'],
             ['Nothing ____________ after two o’clock.  (pay)',
              'was paid']]),
 dict(kind='gap', rubric='Write by or through, and say which one the sentence '
                         'needs.',
      example='routed ____________ Frankfurt  →  through',
      pairs=[['The payment was routed ____________ Frankfurt.', 'through'],
             ['The account was credited ____________ their bank.', 'by'],
             ['The charge was taken ____________ an intermediary.', 'by'],
             ['It was sent ____________ our correspondent in Paris.',
              'through'],
             ['The file was checked ____________ a second officer.', 'by'],
             ['It went ____________ two banks before it arrived.',
              'through']]),
 dict(kind='short', rubric='Turn each active sentence into a passive one, and '
                           'say what the passive hides.',
      example='We debited his account.  →  His account was debited.',
      how='Keep the date where it is. Drop the agent if the customer does not '
          'need it.',
      pairs=[['We debited his account on Tuesday.',
              'His account was debited on Tuesday'],
             ['An intermediary bank took twenty dollars.',
              'Twenty dollars was taken by an intermediary bank'],
             ['Their bank credited the beneficiary on Thursday.',
              'The beneficiary was credited on Thursday'],
             ['We routed the payment through Frankfurt.',
              'The payment was routed through Frankfurt']]),
 dict(kind='choice', rubric='Choose the sentence you would say to a customer, '
                            'and say why the other one is worse.',
      example='a) We took twenty dollars.  b) Twenty dollars was taken on the '
              'way.  →  b',
      pairs=[['a) We took twenty dollars.   b) Twenty dollars was taken on '
              'the way.', 'b'],
             ['a) Your account was debited on Tuesday.   b) I debited you '
              'Tuesday.', 'a'],
             ['a) Somebody somewhere lost it.   b) It was routed through two '
              'banks.', 'b'],
             ['a) The money will arrive when it arrives.   b) The value date '
              'is Thursday.', 'b']]),
],
p3_ask='Which of the four passive frames would you use most often at your '
       'own desk?',
p3_icons=['statement', 'bank', 'escalladder', 'cashbag'],
p3_recap=['You can say what was done to a payment without saying who did '
          'it.',
          'You can use by for the bank that acted and through for the road '
          'the payment took.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='Give him the ____________ .  →  payment reference',
      how='The eight terms are on the preview page.',
      pairs=[['The name at the far end is the ____________ .', 'beneficiary'],
             ['The person in front of you is the ____________ .',
              'ordering customer'],
             ['Our dollars sit with our ____________ .',
              'correspondent bank'],
             ['A bank with no account at either end is an ____________ .',
              'intermediary bank'],
             ['It left on Tuesday and the ____________ is Thursday.',
              'value date'],
             ['Give him the ____________ and he can ask anywhere.',
              'payment reference'],
             ['Money in is to ____________ .', 'credit'],
             ['Money out is to ____________ .', 'debit']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='beneficiary / ordering customer / intermediary / Thursday  '
              '—  Thursday is not a party',
      pairs=[['beneficiary / ordering customer / intermediary bank / value '
              'date', 'value date'],
             ['the cut-off time / the value date / Thursday / the account '
              'number', 'the account number'],
             ['to credit / to debit / to route / a remittance',
              'a remittance'],
             ['a nostro account / a correspondent bank / a settlement / a '
              'return', 'a return']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to quote the ____________  →  reference',
      pairs=[['to quote the payment ____________ ', 'reference'],
             ['our ____________ bank', 'correspondent'],
             ['the ____________ date', 'value'],
             ['to ____________ an account', 'credit'],
             ['the ____________ time', 'cut-off'],
             ['the beneficiary’s ____________ ', 'account']]),
 dict(kind='short', rubric='Answer about your own branch, in a few words, and '
                           'say what you would change.',
      example='What is the cut-off time for a dollar payment where you work?  '
              '(your own answer)',
      how='Answer about the payments you actually send. Nobody marks this '
          'one.',
      pairs=[['What is the cut-off time for a dollar payment where you work?',
              'your own answer'],
             ['Which correspondent do your dollar payments go through?',
              'your own answer'],
             ['What do you give a customer who asks where his money is?',
              'the payment reference'],
             ['Who at your branch can ask the correspondent a question?',
              'your own answer']]),
 dict(kind='match', rubric='Match what the customer asks with the term that '
                           'answers it.',
      how='Say the whole sentence, not only the word.',
      example='Where is my money now?  —  the payment reference',
      pairs=[['Where is my money now?', 'the payment reference'],
             ['When will it count as arrived?', 'the value date'],
             ['Who took the twenty dollars?', 'an intermediary bank'],
             ['Why did it go to Frankfurt first?', 'the correspondent bank'],
             ['Who is it going to?', 'the beneficiary'],
             ['When did it leave my account?', 'the debit']]),
],
p4_ask='Which of the customer questions in part 4 do you hear most often?',
p4_recap=['Five drills on the eight terms, including the six questions a '
          'customer actually asks.',
          'The answer to where is my money is a number, not a promise.'],

listen_intro='Three recordings. The first names the three banks. The second '
             'is the figure that arrived short. The third is a payment that '
             'has not arrived and is not lost.',
listening=[
 dict(title='Three banks and one payment', genre='colleague exchange',
      speakers=['Bassel Ayoub', 'Delal Osman'],
      what='Bassel Ayoub drawing the chain of banks on one payment, and '
           'Delal asking the questions a customer would ask about it',
      point='A payment is a chain of banks, and the customer only has an '
            'account at the first one.',
      conv_lines=[['L', 'Draw me a dollar payment from here to Beirut.'],
                  ['R', 'His account here, then their account there.'],
                  ['L', 'Now put our dollars in one of them.'],
                  ['R', 'We do not hold dollars. They are in New York.'],
                  ['L', 'With our correspondent bank. Draw a third box.'],
                  ['R', 'And sometimes a fourth, in the middle.']],
      conv_note='Bassel draws the chain. Delal asks the question a customer '
                'would ask.',
      conv_cap='The three banks, named in order.',
      fig=F.step_sequence('WHERE A DOLLAR PAYMENT ACTUALLY GOES',
          ['his account here is debited',
           'a message leaves for our correspondent in New York',
           'our correspondent debits our own account with them',
           'an intermediary bank may be used, if there is no direct account',
           'the beneficiary’s bank is credited',
           'the beneficiary’s account is credited'],
          stop_points=[3],
          note='The stop point is where the charge usually comes from, and it '
               'is the one bank nobody chose.'),
      fig_cap='Six steps. Only the first and the last are visible to '
              'anybody.',
      script=[['Bassel', 'Draw me a dollar payment from here to Beirut.'],
              ['Delal', 'His account here, then their account there.'],
              ['Bassel', 'Two boxes. Now put our dollars in one of them.'],
              ['Delal', 'We do not hold dollars. They are in New York.'],
              ['Bassel', 'With whom?'],
              ['Delal', 'With our correspondent bank.'],
              ['Bassel', 'So that is a third box. Draw it in the middle.'],
              ['Delal', 'And the bank in Beirut has its own correspondent.'],
              ['Bassel', 'It does. Sometimes the same one, sometimes not.'],
              ['Delal', 'And if it is not the same one?'],
              ['Bassel', 'Then a fourth bank is used. An intermediary bank.'],
              ['Delal', 'Which nobody chose and nobody can be asked.'],
              ['Bassel', 'You can ask. You will wait four days for an '
                         'answer.'],
              ['Delal', 'So the money passes through four sets of books.'],
              ['Bassel', 'The money passes through nothing. Messages do.'],
              ['Delal', 'Say that again, more slowly.'],
              ['Bassel', 'Each bank moves a figure on its own books.'],
              ['Delal', 'And the figure that leaves here is the debit.'],
              ['Bassel', 'Yes. And the figure that arrives there is the '
                         'credit.'],
              ['Delal', 'Then what does the customer actually own in the '
                        'middle?'],
              ['Bassel', 'A payment reference. That is all, and it is '
                         'enough.'],
              ['Delal', 'Because any bank in the chain can look it up.'],
              ['Bassel', 'Any bank in the chain. That is what it is for.'],
              ['Delal', 'I have been giving customers the date instead.'],
              ['Bassel', 'The date tells them nothing. Give both.'],
              ['Delal', 'Both, from today.'],
              ['Bassel', 'And tell them the cut-off time before they sign.'],
              ['Delal', 'Two o’clock for dollars.'],
              ['Bassel', 'Two for dollars. After that it goes tomorrow.'],
              ['Delal', 'And nothing is wrong, and nothing is lost.'],
              ['Bassel', 'Nothing is wrong. It is a date, not a mistake.'],
              ['Delal', 'That is three things on the slip, then.'],
              ['Bassel', 'Reference, debit date, value date. In that '
                         'order.'],
              ['Delal', 'I will write the order on a card at my window.'],
              ['Bassel', 'Do. You will know it by heart within a week.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs.',
          items=['How many banks does a dollar payment to Beirut touch?',
                 'Where are a Syrian bank’s dollars actually held?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that '
                 'word.',
          example='We do not hold dollars. They are in ____________ .  '
                  '→  New York',
          pairs=[['We do not hold dollars. They are in ____________ .',
                  'New York'],
                 ['Then a fourth bank is used. An ____________ bank.',
                  'intermediary'],
                 ['The money passes through nothing. ____________ do.',
                  'Messages'],
                 ['Each bank moves a ____________ on its own books.',
                  'figure'],
                 ['A payment ____________ . That is all, and it is enough.',
                  'reference'],
                 ['Any bank in the ____________ can look it up.',
                  'chain']]),
       'post': dict(kind='choice',
          rubric='Choose, and say which line of the recording told you.',
          example='The money travels.   a) yes   b) no  →  b',
          bank=['messages, not money', 'four banks', 'the reference',
                'any bank in the chain'],
          bank_head='Four things Bassel said',
          pics=['bank', 'escalladder', 'statement', 'tick'],
          pairs=[['The money itself travels to Beirut.   a) yes   b) no',
                  'b'],
                 ['An intermediary is used when   a) there is no direct '
                  'account   b) the payment is large', 'a'],
                 ['The reference can be looked up by   a) our branch only   '
                  'b) any bank in the chain', 'b']])}),

 dict(title='Who took the twenty dollars', genre='desk exchange',
      speakers=['Delal Osman', 'Mr Haddad'],
      what='Delal Osman explaining to a customer where twenty of his hundred '
           'dollars was taken, and by which banks',
      point='A charge taken by a bank in the middle is explained, not '
            'defended and not denied.',
      conv_lines=[['L', 'I sent one hundred. My brother received eighty.'],
                  ['R', 'Then twenty was taken on the way. Let me find it.'],
                  ['L', 'You took it.'],
                  ['R', 'We took nothing after the hundred. I can show you.'],
                  ['L', 'Show me.'],
                  ['R', 'Your account was debited with one hundred exactly.']],
      conv_note='The customer is right about the figure. Delal agrees with '
                'the figure and explains where it went.',
      conv_cap='Eighty arrived out of one hundred, and nobody at this branch '
               'took anything.',
      fig=F.mini_table('WHERE ONE HUNDRED DOLLARS WENT',
          ['What happened', 'Who did it'],
          [['100 debited here', 'us, and we said so'],
           ['10 taken on the way', 'an intermediary bank'],
           ['10 taken at the far end', 'the beneficiary’s bank'],
           ['80 credited', 'the beneficiary’s bank']],
          highlight=[1]),
      fig_cap='Four rows. Only the first one is ours, and the second is the '
              'one nobody can name in advance.',
      script=[['Mr Haddad', 'I sent one hundred. My brother received '
                            'eighty.'],
              ['Delal', 'Then twenty was taken on the way. Let me find it.'],
              ['Mr Haddad', 'You took it.'],
              ['Delal', 'We took nothing after the hundred. I can show you.'],
              ['Mr Haddad', 'Show me.'],
              ['Delal', 'Your account was debited with one hundred exactly.'],
              ['Mr Haddad', 'And then?'],
              ['Delal', 'The payment was routed through a bank in Frankfurt.'],
              ['Mr Haddad', 'Why Frankfurt? He is in Beirut.'],
              ['Delal', 'Because there is no direct account between the two '
                        'banks.'],
              ['Mr Haddad', 'So a bank I never chose took my money.'],
              ['Delal', 'A bank you never chose took a charge. Ten dollars.'],
              ['Mr Haddad', 'And the other ten?'],
              ['Delal', 'Taken at the far end, by his own bank.'],
              ['Mr Haddad', 'Nobody told me any of this.'],
              ['Delal', 'No. And that is a fair thing to be annoyed about.'],
              ['Mr Haddad', 'Can it be avoided?'],
              ['Delal', 'Partly. You can pay all charges here, in advance.'],
              ['Mr Haddad', 'Then he receives one hundred?'],
              ['Delal', 'He receives one hundred, and you pay more than '
                        'one hundred.'],
              ['Mr Haddad', 'How much more?'],
              ['Delal', 'I will write the figure down before you decide.'],
              ['Mr Haddad', 'Write it. And write what happened this time.'],
              ['Delal', 'Both, and you can take the paper with you.'],
              ['Mr Haddad', 'Next time I will ask first.'],
              ['Delal', 'Next time I will tell you first. That is the '
                        'change.'],
              ['Mr Haddad', 'And this reference you mentioned?'],
              ['Delal', 'It is on the slip. Keep it with your papers.'],
              ['Mr Haddad', 'What does it do for me?'],
              ['Delal', 'Any bank in the chain can find the payment with '
                        'it.'],
              ['Mr Haddad', 'Even the one in Frankfurt?'],
              ['Delal', 'Even that one, if we ask them with it.'],
              ['Mr Haddad', 'Then I will keep it. Write it large.'],
              ['Delal', 'Large, and the two dates under it.'],
              ['Mr Haddad', 'My brother will want to see all of this.'],
              ['Delal', 'Show him the slip. It says the same thing I '
                        'did.']],
      pre=dict(rubric='Before you listen, decide what you would say.',
          how='Two sentences each, in pairs.',
          items=['A customer says you took twenty dollars. What is your '
                 'first sentence?',
                 'Can you promise a beneficiary will receive the full '
                 'amount?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that '
                 'word.',
          example='Your account was ____________ with one hundred exactly.  '
                  '→  debited',
          pairs=[['Your account was ____________ with one hundred exactly.',
                  'debited'],
                 ['The payment was ____________ through a bank in Frankfurt.',
                  'routed'],
                 ['Because there is no ____________ account between the two '
                  'banks.', 'direct'],
                 ['A bank you never chose took a ____________ . Ten dollars.',
                  'charge'],
                 ['You can pay all charges here, in ____________ .',
                  'advance'],
                 ['Next time I will ____________ you first.', 'tell']]),
       'post': dict(kind='choice',
          rubric='Choose, and say which line of the recording told you.',
          example='The branch took twenty.   a) yes   b) no  →  b',
          bank=['ten in the middle', 'ten at the far end',
                'charges paid in advance', 'nothing taken here'],
          bank_head='Four facts about the twenty',
          pics=['cashbag', 'bank', 'statement', 'tick'],
          pairs=[['The branch took the twenty dollars.   a) yes   b) no',
                  'b'],
                 ['The ten in the middle was taken by   a) Frankfurt   '
                  'b) Beirut', 'a'],
                 ['Paying all charges here means the customer pays   '
                  'a) less   b) more', 'b']])}),

 dict(title='Why it has not arrived yet', genre='counter enquiry',
      speakers=['Delal Osman', 'Mrs Zein'],
      what='Delal Osman answering a customer whose payment has not arrived, '
           'using the cut-off time and the value date rather than a promise',
      point='A payment that has not arrived is usually a date, not a '
            'mistake, and the date can be named.',
      conv_lines=[['L', 'I sent it on Tuesday. It is Thursday. Nothing.'],
                  ['R', 'Your account was debited Tuesday at ten past two.'],
                  ['L', 'Ten past two. So it went on Tuesday.'],
                  ['R', 'The cut-off time is two. It went out Wednesday.'],
                  ['L', 'Ten minutes cost a day.'],
                  ['R', 'The value date is Thursday. Today.']],
      conv_note='No apology for a fault that does not exist, and a date the '
                'customer can hold the bank to.',
      conv_cap='A payment on its way, explained in dates rather than in '
               'promises.',
      fig=F.contrast('TWO WAYS TO ANSWER WHERE IS MY MONEY',
          'WHAT NOT TO SAY', ['It should be there by now.',
                              'These things take time.',
                              'I am sure it will arrive.',
                              'Nothing I can do from here.'],
          'WHAT TO SAY', ['It was debited on Tuesday at ten past two.',
                          'The cut-off was two, so it went on Wednesday.',
                          'The value date is Thursday.',
                          'Here is the reference. Ask them to look it up.'],
          'four sentences with no date in them',
          'four sentences she can act on'),
      fig_cap='The right-hand column is longer and every line of it has a '
              'date or a number in it.',
      script=[['Mrs Zein', 'I sent it on Tuesday. It is Thursday. Nothing.'],
              ['Delal', 'Let me look. Do you have the reference?'],
              ['Mrs Zein', 'I was not given one.'],
              ['Delal', 'Then that is our fault, and I will give you it '
                        'now.'],
              ['Mrs Zein', 'Where is the money?'],
              ['Delal', 'Your account was debited on Tuesday at ten past '
                        'two.'],
              ['Mrs Zein', 'Ten past two. So it went on Tuesday.'],
              ['Delal', 'The cut-off time is two. It went out on Wednesday.'],
              ['Mrs Zein', 'Ten minutes cost a day.'],
              ['Delal', 'Ten minutes cost a day. I should have told you '
                        'that.'],
              ['Mrs Zein', 'And now?'],
              ['Delal', 'The value date is Thursday. Today.'],
              ['Mrs Zein', 'So it may already be there.'],
              ['Delal', 'It may. Her bank credits in the afternoon.'],
              ['Mrs Zein', 'You are not just telling me to be patient.'],
              ['Delal', 'No. I am telling you a date, and it is today.'],
              ['Mrs Zein', 'And if it is not there tonight?'],
              ['Delal', 'Then come in tomorrow and we ask with the '
                        'reference.'],
              ['Mrs Zein', 'Ask whom?'],
              ['Delal', 'Our correspondent. They can see where it stopped.'],
              ['Mrs Zein', 'How long does that take?'],
              ['Delal', 'Two working days, usually. Sometimes one.'],
              ['Mrs Zein', 'Write the reference large. My eyes are not '
                           'good.'],
              ['Delal', 'Large, and I will write the two dates under it.'],
              ['Mrs Zein', 'Nobody has ever explained it like that.'],
              ['Delal', 'It is only dates. Dates are easier than promises.'],
              ['Mrs Zein', 'And if it was never sent at all?'],
              ['Delal', 'Then the debit would not be on your statement.'],
              ['Mrs Zein', 'It is on my statement. I looked this morning.'],
              ['Delal', 'Then it was sent. That part is certain.'],
              ['Mrs Zein', 'That is something, at least.'],
              ['Delal', 'It is most of it. The money is in the chain.'],
              ['Mrs Zein', 'In the chain. I will tell my daughter that.'],
              ['Delal', 'Tell her the value date as well. Today.'],
              ['Mrs Zein', 'Today. And tomorrow I come to you.'],
              ['Delal', 'To me, with the slip, and we ask together.']],
      pre=dict(rubric='Before you listen, answer from your own desk.',
          how='Two sentences each, in pairs.',
          items=['What do you say now to a customer whose payment has not '
                 'arrived?',
                 'Which is more use to her: an apology or a date?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that '
                 'word.',
          example='The ____________ time is two.  →  cut-off',
          pairs=[['The ____________ time is two. It went out on Wednesday.',
                  'cut-off'],
                 ['Ten minutes cost a ____________ .', 'day'],
                 ['The ____________ date is Thursday. Today.', 'value'],
                 ['Her bank ____________ in the afternoon.', 'credits'],
                 ['Two working ____________ , usually. Sometimes one.',
                  'days'],
                 ['Dates are easier than ____________ .', 'promises']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='Why did it go on Wednesday?  (ten minutes after the '
                  'cut-off)',
          bank=['after the cut-off', 'the value date', 'the reference',
                'two working days'],
          bank_head='Four answers Delal gave',
          pics=['clock', 'calendar', 'statement', 'tick'],
          pairs=[['Why did the payment go out on Wednesday?',
                  'ten minutes after the cut-off'],
                 ['What did Delal give her instead of an apology?',
                  'a date'],
                 ['What does she need before anybody can look it up?',
                  'the reference'],
                 ['Who can see where a payment stopped?',
                  'our correspondent']])}),
],

read_intro='Three texts. The first is what happens after you press send. '
           'The second is why the beneficiary gets less. The third is a '
           'reference that saved three days.',
reading=[
 dict(title='What happens after you press send', genre='procedure note',
      source='Barada Bank, international payments manual, section 2',
      source_tier='internal',
      point='Nothing travels except messages, and each bank in the chain '
            'moves a figure on its own books.',
      fig=F.form_annotated('ONE PAYMENT, FOUR SETS OF BOOKS',
          'the same hundred dollars, four times',
          [['here', 'his account debited 100'],
           ['New York', 'our account there debited 100'],
           ['Frankfurt', '100 in, 90 out, 10 kept'],
           ['Beirut', 'her account credited 80']],
          callouts=[(2, 'This is the bank nobody chose and nobody warned '
                        'him about.'),
                    (3, 'Ten more was taken here, by her own bank.')],
          note='Four entries in four countries, and not one dollar moved '
               'anywhere.'),
      fig_cap='The hundred exists four times and arrives once, as eighty.',
      text=['A customer thinks his money is carried abroad. It is not. What '
            'leaves the country is a message, and each bank that receives it '
            'moves a figure on its own books.',
            'His account here is debited first. The figure leaves his '
            'balance before anything is sent, and the date of that debit is '
            'the date he will remember. It is not the date the money '
            'arrives.',
            'A message is then sent to our correspondent bank. That is the '
            'bank abroad that holds our own money in a foreign currency. We '
            'have no dollars in Damascus; our dollars are an entry on '
            'somebody else’s books in New York, and when we pay a '
            'dollar out it is that entry that falls.',
            'If the correspondent has no account with the far bank, a third '
            'bank is used. That is the intermediary bank. It is chosen by '
            'the banks and not by the customer, and it is entitled to a '
            'charge for standing in the middle. The customer never sees its '
            'name until the money arrives short.',
            'At the far end the beneficiary’s bank is credited, and then '
            'the beneficiary’s own account is credited. There are two '
            'steps here and customers hear one. A bank can hold the money '
            'for an afternoon between them, and that afternoon is the one '
            'they telephone about.',
            'There is also a time of day that matters, and customers are '
            'never told about it until it has cost them something. Every '
            'currency has a cut-off time, after which a payment is treated '
            'as belonging to the next working day. A payment accepted at ten '
            'minutes past two, when the cut-off is two, is not late and is '
            'not lost. It simply leaves tomorrow, and ten minutes have cost '
            'the customer a day. Say the cut-off time out loud when he '
            'arrives, not after he has signed.',
            'Two dates matter and they are different. The debit date is when '
            'the money left him. The value date is when it counts as having '
            'arrived. Give both, and give the payment reference, because the '
            'reference is the only thing that any bank in the chain can look '
            'up. Everything else a customer is given at a counter is a '
            'story.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What actually leaves the country when money is sent?',
                 'Why does a Syrian bank have no dollars in Damascus?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='What crosses the border is a ____________ .  →  message',
          pairs=[['What leaves the country is a ____________ .', 'message'],
                 ['His account here is ____________ first.', 'debited'],
                 ['Our dollars are an ____________ on somebody else’s '
                  'books.', 'entry'],
                 ['It is chosen by the ____________ and not by the '
                  'customer.', 'banks'],
                 ['There are two steps here and customers hear '
                  '____________ .', 'one'],
                 ['Two dates matter and they are ____________ .',
                  'different']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='Which date does the customer remember?  (the debit date)',
          pairs=[['Which of the two dates does the customer remember?',
                  'the debit date'],
                 ['Who chooses the intermediary bank?', 'the banks'],
                 ['What are the two steps at the far end?',
                  'the bank, then the account'],
                 ['Why does the reference matter more than the date?',
                  'any bank can look it up']])}),

 dict(title='Why the beneficiary got less', genre='argued explanation',
      source='Barada Bank, training note for new officers',
      source_tier='internal',
      point='Charges on a payment are taken in up to three places, and only '
            'one of them is yours to explain away.',
      fig=F.contrast('TWO WAYS TO SEND ONE HUNDRED',
          'CHARGES SHARED', ['He pays 100 plus our own fee.',
                             '10 taken in the middle.',
                             '10 taken at the far end.',
                             'She receives 80.'],
          'ALL CHARGES HERE', ['He pays 100 plus every fee in the chain.',
                               'Nothing taken in the middle.',
                               'Nothing taken at the far end.',
                               'She receives 100.'],
          'cheaper for him, short for her',
          'dearer for him, exact for her'),
      fig_cap='The same hundred dollars, sent two ways. The choice is his '
              'and he can only make it if somebody tells him.',
      text=['The commonest complaint on a payment sent abroad is not that '
            'the money is late. It is that it arrived short, and that nobody '
            'warned the customer it would.',
            'There are three places where money can be taken. Our own fee is '
            'taken here, and we tell the customer about that one before he '
            'signs. A charge can be taken in the middle, by a bank that was '
            'used because no direct account exists. And a charge can be '
            'taken at the far end, by the beneficiary’s own bank, which '
            'is not our customer and does not answer to us.',
            'Only the first of those three is ours. The other two are real, '
            'they are lawful, and the officer who pretends they do not exist '
            'is the officer the customer shouts at a week later.',
            'The honest sentence is short. One hundred was debited here and '
            'nothing further was taken by this bank. Twenty was taken on the '
            'way, ten in the middle and ten at the far end. Note the '
            'passive: taken, not we took. It is not an excuse. It is '
            'accurate, because you do not know which bank took which half '
            'until somebody looks.',
            'There is a choice, and it has a name on the form. Charges can '
            'be shared, which is cheaper for him and short for her, or all '
            'charges can be paid here, which costs him more and delivers the '
            'exact figure. Most customers sending money to a family member '
            'want the second one, and most are never offered it.',
            'There is one thing you must not do, and it is tempting. Do not '
            'guess the split. Suppose all you can really see is that twenty '
            'went somewhere. If you tell him ten was taken in Frankfurt and '
            'ten in Beirut, you have invented a fact. A week later somebody '
            'with the real figures will tell him something else, in front of '
            'you. Say that twenty was taken on the way, in two places, and '
            'say you will find out which if he wants to know.',
            'So the rule at this desk is one sentence, said before he signs: '
            'if you want her to receive exactly one hundred, you will pay '
            'more than one hundred, and I will write the figure down now. A '
            'customer who was told is not a customer who complains.'],
      pre=dict(rubric='Before you read, decide where you stand.',
          how='Two sentences each, in pairs.',
          items=['Is a charge taken by a foreign bank your problem to '
                 'explain?',
                 'Should a customer be offered the dearer option every '
                 'time?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='It is that it arrived ____________ .  →  short',
          pairs=[['It is that it arrived ____________ .', 'short'],
                 ['There are ____________ places where money can be taken.',
                  'three'],
                 ['Only the ____________ of those three is ours.', 'first'],
                 ['Note the ____________ : taken, not we took.', 'passive'],
                 ['Charges can be ____________ , which is cheaper for him.',
                  'shared'],
                 ['A customer who was ____________ is not a customer who '
                  'complains.', 'told']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='Which charge is yours?  (our own fee, taken here)',
          pairs=[['Which of the three charges is yours to explain?',
                  'our own fee'],
                 ['Why is taken more accurate than we took?',
                  'you do not know which bank took which'],
                 ['What does the dearer option deliver?',
                  'the exact figure at the far end'],
                 ['What is the one sentence to say before he signs?',
                  'he will pay more than one hundred']])}),

 dict(title='The reference that saved three days', genre='case account',
      source='Barada Bank, branch operations review, one week',
      source_tier='internal',
      point='A payment reference given at the counter turned a three-day '
            'search into a telephone call.',
      fig=F.mini_table('TWO PAYMENTS THAT STOPPED IN THE SAME WEEK',
          ['What the customer had', 'What it took to find it'],
          [['a date and an amount', 'three days and nine telephone calls'],
           ['a payment reference', 'one call, answered the same morning'],
           ['no reference, no date', 'the file was rebuilt from the ledger'],
           ['a reference written large', 'she read it out herself']],
          highlight=[1]),
      fig_cap='The difference is one number, written on a slip of paper that '
              'costs nothing.',
      text=['In one week in October two payments stopped somewhere between '
            'Damascus and Beirut. Both were small, both were family money, '
            'and both customers came back to the branch on the same '
            'morning.',
            'The first customer had a date and an amount. He had been given '
            'nothing else. To find his payment the branch had to search the '
            'day’s messages by amount, and three payments that day were '
            'for the same figure. Our correspondent was asked about all '
            'three. Nine telephone calls and three days later the payment '
            'was found: it had been held at an intermediary bank because the '
            'beneficiary’s address was incomplete.',
            'The second customer had a slip of paper with a payment '
            'reference on it, written large because the officer had noticed '
            'she could not read small figures. One call was made, quoting '
            'the reference. It was answered the same morning. The payment '
            'had been held for the same reason, and once the address was '
            'sent it was released that afternoon.',
            'The two payments were held by the same bank for the same cause. '
            'The only difference between three days and three hours was a '
            'number on a slip of paper.',
            'The branch changed one thing in November. Every outgoing '
            'payment now leaves the counter with a printed slip: the '
            'reference, the debit date and the value date, in that order. '
            'The slip is printed before the customer leaves, not posted '
            'afterwards.',
            'One officer was against it, and her reason was a fair one. '
            'Printing a slip takes twenty seconds, and on a busy morning '
            'twenty seconds a customer is forty minutes. So the branch '
            'counted it properly before deciding. Forty minutes of printing '
            'stood against nine telephone calls over one missing reference, '
            'and against three customers a week who came back to the counter '
            'to ask a question the slip would have answered.',
            'In the two months that followed, the average time to answer '
            'where is my money fell from two days to under an hour, and the '
            'number of customers who came back to the branch at all fell by '
            'a third. Nothing was bought and no system was changed. One slip '
            'of paper was handed over at the right moment.'],
      pre=dict(rubric='Before you read, predict the difference.',
          how='Two sentences each, in pairs.',
          items=['Why is an amount a bad way to search for a payment?',
                 'What would you print on a slip for an outgoing payment?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='Nine telephone calls and ____________ days later.  '
                  '→  three',
          pairs=[['Three payments that day were for the same ____________ .',
                  'figure'],
                 ['Nine telephone calls and ____________ days later.',
                  'three'],
                 ['It had been held because the address was ____________ .',
                  'incomplete'],
                 ['One call was made, ____________ the reference.',
                  'quoting'],
                 ['The slip is printed before the customer ____________ .',
                  'leaves'],
                 ['The average time fell from two days to under an '
                  '____________ .', 'hour']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='Why were both payments held?  (an incomplete address)',
          pairs=[['Why were both payments held?', 'an incomplete address'],
                 ['Why did searching by amount fail?',
                  'three payments had the same figure'],
                 ['What three things are on the new slip?',
                  'reference, debit date, value date'],
                 ['What did the change cost the branch?', 'nothing']])}),
],

speaking=[
 dict(title='Naming the three banks',
      rubric='Explain to a customer where his payment will go, before he '
             'signs.',
      how='In pairs. A is the officer, B is the customer. Name the banks in '
          'order and say which one can take a charge. Swap.',
      point='A customer who was told where it goes does not come back '
            'angry.',
      genre='desk role-play',
      icons=['bank', 'escalladder', 'cashbag', 'tick'],
      frame=[['Change this', 'to this'],
             ['Beirut', 'Amman, Cairo, Istanbul'],
             ['New York', 'Frankfurt, London, Paris'],
             ['one hundred dollars', 'any amount you like'],
             ['ten dollars', 'any charge you have actually seen']],
      conv=['Delal Osman', 'Rana Khoury'],
      conv_lines=[['L', 'It is debited here and sent to our bank in New '
                        'York.'],
                  ['R', 'Why New York? It is going to Beirut.'],
                  ['L', 'Because that is where our dollars are held.'],
                  ['R', 'And then straight to Beirut?'],
                  ['L', 'Usually. Sometimes through one more bank.'],
                  ['R', 'And that one takes something.']],
      model=[['You', 'Before you sign, may I tell you where this goes?'],
             ['Customer', 'Go on.'],
             ['You', 'Your account is debited here, today.'],
             ['Customer', 'Yes.'],
             ['You', 'Then it is sent through our correspondent bank in New '
                     'York.'],
             ['Customer', 'Why New York?'],
             ['You', 'Because that is where our dollars are held.'],
             ['Customer', 'And then?'],
             ['You', 'Her bank is credited, and then her account. Sometimes '
                     'one more bank is used on the way, and it takes a '
                     'charge.']],
      checklist=['the three banks named in order',
                 'the debit date given',
                 'the charge in the middle mentioned before he signs',
                 'no promise about the hour it arrives']),

 dict(title='The figure that arrived short',
      rubric='Explain a charge your bank did not take, without blaming '
             'anybody and without denying it.',
      how='In pairs. A is the officer, B is the customer, who is annoyed and '
             'right about the figure. Swap.',
      point='You agree with the figure first, then say where it went.',
      genre='difficult conversation',
      icons=['cashbag', 'speech', 'bank', 'statement'],
      frame=[['Change this', 'to this'],
             ['one hundred', 'any amount'],
             ['eighty', 'any amount that arrived short'],
             ['Frankfurt', 'any city you have seen on a message'],
             ['ten and ten', 'any split you can defend']],
      conv=['Delal Osman', 'Bassel Ayoub'],
      conv_lines=[['L', 'He sent one hundred and eighty arrived.'],
                  ['R', 'Then say so first. Do not explain yet.'],
                  ['L', 'And then where the twenty went.'],
                  ['R', 'Ten in the middle, ten at the far end.'],
                  ['L', 'And that we took nothing after the hundred.'],
                  ['R', 'In that order. The figure first.']],
      model=[['You', 'You sent one hundred and she received eighty. That is '
                     'right.'],
             ['Customer', 'So you took twenty.'],
             ['You', 'We took nothing after the hundred. Let me show you '
                     'where it went.'],
             ['Customer', 'Show me.'],
             ['You', 'Ten was taken in the middle, by a bank used because '
                     'there is no direct account.'],
             ['Customer', 'And the other ten?'],
             ['You', 'Taken at the far end, by her own bank.'],
             ['Customer', 'Nobody told me.'],
             ['You', 'No, and that is fair. Next time I will tell you '
                     'first, and you can choose to pay all the charges '
                     'here.']],
      checklist=['the figure agreed with first',
                 'the passive used: was taken, not we took',
                 'both charges located',
                 'the choice offered for next time']),

 dict(title='Where is my money',
      rubric='Answer a customer whose payment has not arrived, in dates '
             'rather than promises.',
      how='In threes. A is the officer, B is the customer, C marks every '
          'sentence that has no date or number in it. Rotate.',
      point='Every sentence carries a date, a number or a next step.',
      genre='counter enquiry',
      icons=['clock', 'calendar', 'statement', 'tick'],
      frame=[['Change this', 'to this'],
             ['Tuesday at ten past two', 'any time near your cut-off'],
             ['Thursday', 'any value date two days later'],
             ['the afternoon', 'morning, or the next working day'],
             ['two working days', 'whatever your correspondent takes']],
      conv=['Delal Osman', 'Mazen Dib'],
      conv_lines=[['L', 'She sent it Tuesday. It is Thursday.'],
                  ['R', 'What time on Tuesday?'],
                  ['L', 'Ten past two. The cut-off is two.'],
                  ['R', 'Then it went Wednesday and today is the value '
                        'date.'],
                  ['L', 'That is what I told her.'],
                  ['R', 'Good. Dates, not promises.']],
      model=[['You', 'Let me give you two dates and a number.'],
             ['Customer', 'Please.'],
             ['You', 'Your account was debited on Tuesday at ten past two.'],
             ['Customer', 'So it went on Tuesday.'],
             ['You', 'The cut-off time is two, so it went out on Wednesday.'],
             ['Customer', 'And when does it count as arrived?'],
             ['You', 'The value date is Thursday, which is today.'],
             ['Customer', 'And if it is not there tonight?'],
             ['You', 'Come in tomorrow with this reference and we will ask '
                     'our correspondent. Two working days for an answer.']],
      checklist=['a date in every sentence',
                 'the cut-off time explained, not apologised for',
                 'the reference handed over in writing',
                 'a named next step with a day on it']),
],
writing=[
 dict(title='The slip the customer takes away',
      rubric='Write the slip for an outgoing payment. Five lines.',
      how='Alone, six minutes. Then swap and check that a stranger could '
          'read every figure.',
      point='Five lines: reference, amount, debit date, value date, who to '
            'ask.',
      genre='counter slip',
      icons=['statement', 'calendar', 'cashbag', 'tick'],
      scaffold=['The payment reference, written large',
                'The amount debited, in figures and currency',
                'The debit date',
                'The value date',
                'The branch telephone number and your name'],
      model=['Payment reference: BRD-2411-00871',
             'Debited: USD 100.00',
             'Debit date: 4 November, 14.10',
             'Value date: 6 November',
             'Questions: Barada Bank, Shaalan branch, 2231 118 — '
             'D. Osman'],
      checklist=['the reference large enough to read aloud',
                 'the currency named, not only the figure',
                 'both dates, labelled',
                 'a name and a number to come back to']),

 dict(title='The answer in writing',
      rubric='Write to a customer whose payment arrived short. Sixty words.',
      how='Alone, ten minutes. Then read a partner’s and underline '
          'every active verb that should be passive.',
      point='Agree the figure, locate both charges, offer the choice.',
      genre='customer letter',
      icons=['envelope', 'cashbag', 'bank', 'pen'],
      scaffold=['Thank him and give the reference',
                'Agree the two figures: sent and received',
                'Say what was taken in the middle, in the passive',
                'Say what was taken at the far end',
                'Offer the all-charges-here option, with its cost'],
      model=['Dear Mr Haddad,',
             'Payment reference BRD-2411-00871.',
             'You sent USD 100.00 on 4 November and your brother received '
             'USD 80.00.',
             'USD 10.00 was taken by an intermediary bank used on the way, '
             'and USD 10.00 was taken by his own bank at the far end.',
             'Nothing further was taken by this bank.',
             'If you wish him to receive the full amount, all charges can be '
             'paid here. I will give you the figure before you sign.',
             'Yours sincerely,',
             'Delal Osman, Relationship Officer'],
      checklist=['the two figures agreed in the first sentence',
                 'both charges located, in the passive',
                 'no blame, and nothing denied',
                 'the choice offered, with a cost']),

 dict(title='Asking the correspondent',
      rubric='Write the enquiry to your correspondent bank. Forty words.',
      how='Alone, eight minutes. Then count the facts: there should be five '
          'and no sentences of explanation.',
      point='A reference, two dates, two amounts and one question.',
      genre='internal enquiry',
      icons=['bank', 'statement', 'calendar', 'escalladder'],
      scaffold=['The payment reference',
                'The amount and currency sent',
                'The debit date and the value date',
                'What the beneficiary received, if anything',
                'One question: where is it now?'],
      model=['Reference BRD-2411-00871.',
             'USD 100.00, value 6 November, debited 4 November.',
             'Beneficiary: R. Haddad, account 4471-33, Beirut.',
             'Beneficiary reports no credit as at 8 November.',
             'Please advise where the payment is currently held.'],
      checklist=['the reference in the first line',
                 'both dates given',
                 'the beneficiary named with an account number',
                 'one question, and no theory about the cause']),
],

cases_intro='Three situations from the payments desk in one November. Work '
            'in threes: two play it out and one holds the slip and reads '
            'back what the customer would be able to repeat afterwards. Ten '
            'minutes each for the first two, fifteen for the third.',
cases=[
 dict(title='The transfer that arrived short', tier='B',
      who=['Delal Osman'],
      point='You agree the figure, locate both charges, and offer the choice '
            'that nobody offered him last time.',
      situation=['A customer sent one hundred dollars to his brother three '
                 'weeks ago. His brother received eighty. He has come back '
                 'with the message on his telephone and he is not shouting, '
                 'but he is certain the branch took the difference.',
                 'You can see that one hundred was debited and nothing '
                 'further was taken here. You can also see that the payment '
                 'went through a bank in Frankfurt. You cannot see, from '
                 'your screen, how the twenty was split between that bank '
                 'and his brother’s bank.'],
      facts=['One hundred was debited here and nothing more was taken.',
             'The payment was routed through Frankfurt.',
             'The split of the twenty is not visible to you.',
             'Nobody warned him before he signed.'],
      question='What do you say first, and what do you write down?',
      questions=['Why do you agree the figure before you explain anything?',
                 'What exactly can you say about the twenty, and what can '
                 'you not?',
                 'He asks you to put the twenty back. Answer him in your '
                 'own words.'],
      how='In threes. Ten minutes. One is the customer, one the officer, one '
          'counts every sentence that begins with we.',
      ask='Say your first sentence out loud, with the figure in it.',
      words=['the intermediary bank', 'the beneficiary', 'to debit',
             'the payment reference'],
      language=[['Agreeing the figure',
                 ['You sent one hundred and eighty arrived. That is right.',
                  'The figure is not in doubt.']],
                ['Locating what you can',
                 ['One hundred was debited here and nothing further.',
                  'Twenty was taken on the way, in two places.']],
                ['Offering the choice',
                 ['Next time all charges can be paid here.',
                  'I will write the figure before you sign.']]]),

 dict(title='The payment nobody could find', tier='B',
      who=['Delal Osman', 'Bassel Ayoub'],
      point='A payment that cannot be found quickly is a counter habit, not '
            'a bad week.',
      situation=['Three customers this week have come back asking where '
                 'their money is. None of the three was given a payment '
                 'reference. Two of the three payments were for the same '
                 'amount on the same day, so the branch had to ask the '
                 'correspondent about both.',
                 'Your colleague says the system prints the reference on a '
                 'report at the end of the day, which is true, and that '
                 'customers never ask for it, which is also true. The slip '
                 'the customer takes away has the amount and the date on it '
                 'and no reference.'],
      facts=['Three customers in one week, no reference given to any.',
             'Two payments shared an amount and a date.',
             'The reference exists, on a report nobody hands over.',
             'The counter slip has no line for it.'],
      question='What changes this week, and who has to agree to it?',
      questions=['Why is searching by amount worse than searching by '
                 'reference?',
                 'What exactly do you want added to the slip, and in what '
                 'order?',
                 'Your colleague says customers never ask. Say why that is '
                 'not an argument.'],
      how='In threes. Ten minutes. One argues for the counter, one for '
          'operations, one reads the slip aloud as it is now.',
      ask='Say the sentence you would use to ask for the change.',
      words=['the payment reference', 'the value date',
             'the correspondent bank', 'to debit'],
      language=[['Naming the cost',
                 ['Three days of searching for one missing number.',
                  'Two payments, one amount, one day.']],
                ['Keeping people out of it',
                 ['The slip has no line for it, so nobody writes it.',
                  'Nobody at the counter did anything wrong.']],
                ['Asking for the change',
                 ['Could the reference be printed on the slip?',
                  'Reference first, then the two dates.']]]),

 dict(title='The name that did not match', tier='C',
      who=['Delal Osman', 'Nour Tannous'],
      point='A payment returned for a name that does not match is a week '
            'lost, and the week is bought back at the counter, not abroad.',
      situation=['A payment of four thousand dollars has come back after '
                 'nine days. The beneficiary name on the message was Rami '
                 'Haddad. The account at the far end is in the name of Rami '
                 'Mohammad Haddad. The money has been returned, less two '
                 'charges taken on the way out and one on the way back.',
                 'The customer is a small trader who was paying a supplier, '
                 'and the supplier has stopped the shipment. The officer who '
                 'sent it copied the name from the bill, which is what '
                 'the counter has always done. Nothing in the branch tells '
                 'anybody to copy the name from the beneficiary’s own '
                 'bank details instead.'],
      facts=['Nine days lost and three charges taken.',
             'The name on the bill and the name on the account differ.',
             'The officer followed the usual practice exactly.',
             'No instruction anywhere says which name to copy.'],
      question='What do you tell the customer today, what do you write, and '
               'what do you want changed?',
      questions=['Why is the officer right and also why does the branch need '
                 'a rule?',
                 'Which of the three charges can be argued about, and with '
                 'whom?',
                 'The customer says the bank lost his shipment. Answer him '
                 'in your own words.'],
      how='In threes. Fifteen minutes. One is the customer, one the officer, '
          'one reads the two names aloud whenever anybody claims they are '
          'the same.',
      ask='Say what you would tell the customer today, in three sentences.',
      words=['the beneficiary', 'the intermediary bank',
             'the payment reference', 'to credit'],
      language=[['Telling the customer',
                 ['The name on the account is longer than the name on the '
                  'bill.',
                  'The payment was returned, and three charges were taken.',
                  'It can be sent again today, with the account name.']],
                ['Supporting the officer',
                 ['He copied the name he was given, as everybody does.',
                  'Nothing told him to use a different name.']],
                ['Naming the change',
                 ['The name should be copied from the bank details, not the '
                  'bill.',
                  'The counter needs one line on the form that says so.']]]),
],

review_intro='Six items. Four are drills and two are the work itself. The '
             'slip and the letter are what this unit is for, so give them '
             'the time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say which other term was the near '
             'miss.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='Our dollars sit with our ____________ .  →  correspondent '
              'bank',
      bank=['the beneficiary', 'the ordering customer',
            'the correspondent bank', 'the intermediary bank',
            'the value date', 'the payment reference', 'to credit',
            'to debit'],
      bank_head='The eight terms',
      pics=['person', 'bank', 'calendar', 'statement'],
      pairs=[['The name at the far end of the message is the ____________ .',
              'beneficiary'],
             ['Only the ____________ can be asked why the payment was sent.',
              'ordering customer'],
             ['Our foreign currency is held by our ____________ .',
              'correspondent bank'],
             ['The bank that was used because no direct account exists is '
              'the ____________ .', 'intermediary bank'],
             ['It left on Tuesday, but the ____________ was Thursday.',
              'value date'],
             ['Quote the ____________ and any bank in the chain can find '
              'it.', 'payment reference'],
             ['To put money into an account is to ____________ it.',
              'credit'],
             ['To take money out of an account is to ____________ it.',
              'debit']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the beneficiary', 'person'),
           ('the ordering customer', 'speech'),
           ('the correspondent bank', 'bank'),
           ('the intermediary bank', 'escalladder'),
           ('the value date', 'calendar'),
           ('the payment reference', 'statement'),
           ('to credit', 'cashbag'),
           ('to debit', 'balance')], cols=4,
          note='Cover the words and say them from the pictures.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase, with its '
              'article.'),

 dict(title='Four sentences, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each sentence, then choose the '
             'word that fits, and say why the other one is wrong.',
      how='Your teacher reads each sentence twice, at normal speed. Do not '
          'look at the page while you listen.',
      example='It was routed   a) by   b) through   Frankfurt.  →  b',
      bank=['through names the road', 'by names the bank',
            'the passive hides nobody', 'the date decides the tense'],
      bank_head='Why the other one is wrong',
      pics=['speech', 'bank', 'escalladder', 'tick'],
      pairs=[['It was routed   a) by   b) through   Frankfurt.', 'b'],
             ['The account was credited   a) by   b) through   their bank.',
              'a'],
             ['His account   a) was debited   b) is debited   on Tuesday.',
              'a'],
             ['Twenty dollars   a) was taken   b) took   on the way.', 'a']],
      fig=F.contrast('BY AND THROUGH, SIDE BY SIDE',
          'BY: THE BANK THAT ACTED', ['credited by their bank',
                                      'taken by an intermediary',
                                      'debited by us on Tuesday',
                                      'checked by a second officer'],
          'THROUGH: THE ROAD IT TOOK', ['routed through Frankfurt',
                                        'sent through our correspondent',
                                        'paid through two banks',
                                        'held through the weekend'],
          'who did it', 'which way it went'),
      fig_cap='Eight phrases. Choosing the wrong one of the two is the '
              'commonest error in a payment sentence.'),

 dict(title='Four answers, cold', skill='reading', kind='short',
      rubric='Read each answer as it stands, then say what is wrong with it '
             'and what you would say instead.',
      how='One sentence each. Name the fault, then give the repair.',
      example='It should be there by now.  →  no date: give the value '
              'date',
      bank=['no date in it', 'a promise you cannot keep',
            'blame with no evidence', 'no next step'],
      bank_head='What goes wrong in an answer',
      pics=['clock', 'speech', 'statement', 'tick'],
      pairs=[['It should be there by now.', 'no date in it'],
             ['I am sure it will arrive today.',
              'a promise you cannot keep'],
             ['Their bank is always slow.', 'blame with no evidence'],
             ['There is nothing I can do from here.', 'no next step']],
      fig=F.form_annotated('ONE GOOD ANSWER, AND THREE BAD ONES',
          'the same enquiry, four times',
          [['complete', 'Debited Tuesday 14.10. Cut-off two, so it went '
                        'Wednesday. Value date Thursday.'],
           ['no date', 'It should be there by now.'],
           ['a promise', 'I am sure it will arrive today.'],
           ['no next step', 'There is nothing I can do from here.']],
          callouts=[(0, 'Three dates and a reason, and she can repeat all '
                        'of it.'),
                    (3, 'There is always a next step: the reference and a '
                        'day.')],
          note='Three of these four will bring her back to the counter '
               'tomorrow.'),
      fig_cap='Four answers to where is my money. Only the first one lets '
              'her stop asking.'),

 dict(title='The passive, under pressure', skill='grammar', kind='short',
      rubric='Correct each sentence, and say in three words why the original '
             'was wrong.',
      how='Say the correction aloud, then name the fault.',
      example='It was routed by Frankfurt.  →  through Frankfurt '
              '— through names the road',
      bank=['through names the road', 'by names the bank',
            'the date wants was', 'the passive needs was'],
      bank_head='Four faults',
      pics=['openform', 'bank', 'calendar', 'tick'],
      pairs=[['It was routed by Frankfurt.', 'routed through Frankfurt'],
             ['The account was credited through their bank.',
              'credited by their bank'],
             ['His account is debited on Tuesday.',
              'was debited on Tuesday'],
             ['Twenty dollars took on the way.',
              'was taken on the way']],
      fig=F.mini_table('THE FOUR FAULTS AND THE ONE TEST',
          ['What went wrong', 'The test that catches it'],
          [['by with a city', 'is it a bank or a road? a city is a road'],
           ['through with a bank', 'did it act? then by'],
           ['is with a past date', 'has the date passed? then was'],
           ['an active verb with no actor', 'who did it? nobody. then was']],
          highlight=[0]),
      fig_cap='Four faults, one test each. The first is the one that makes a '
              'sentence sound wrong to a correspondent.'),

 dict(title='Tell him before he signs', skill='speaking',
      rubric='In pairs: your partner is sending one hundred dollars abroad. '
             'Tell him where it goes and what may be taken, before he '
             'signs.',
      how='Three minutes. Your partner marks the three banks and counts your '
          'promises. The target is zero promises.',
      model=['Before you sign, may I tell you where this goes?',
             'Your account is debited here, today.',
             'It is sent through our correspondent bank, where our dollars '
             'are held.',
             'Sometimes one more bank is used on the way, and it takes a '
             'charge.',
             'If you want her to receive exactly one hundred, you pay more '
             'than one hundred, and I will write the figure now.'],
      checklist=['The three banks named in order',
                 'The debit date given',
                 'The charge in the middle mentioned before signing',
                 'The all-charges-here choice offered',
                 'No promise about the hour it arrives'],
      fig=F.step_sequence('WHAT TO SAY BEFORE HE SIGNS',
          ['debited here, today, this figure',
           'sent through our correspondent abroad',
           'one more bank may be used, and it may take a charge',
           'credited to her bank, then to her account',
           'the choice: shared charges, or all charges here'],
          stop_points=[2],
          note='The stop point is the third line. It is the one nobody says, '
               'and the only one he will remember.'),
      fig_cap='Five lines, thirty seconds. They prevent most of the '
              'complaints in part 9.'),

 dict(title='The slip and the two dates', skill='writing',
      rubric='Write the slip you would hand a customer who has just sent '
             'four hundred dollars to Amman.',
      how='Five lines. Invent the reference. Write every figure so a '
          'stranger could read it aloud.',
      model=['Payment reference: BRD-2411-01244',
             'Amount debited: USD 400.00 (four hundred US dollars)',
             'Left your account: 19 November at 11.05',
             'Counts as arrived: 21 November',
             'If it has not arrived by then, bring this slip to the branch.',
             'Barada Bank, Maysaloun branch — 2231 204 — '
             'B. Ayoub'],
      checklist=['The reference first, and large',
                 'The currency named as well as the figure',
                 'Both dates, each labelled',
                 'A name and a telephone number',
                 'Nothing on the slip that is a promise'],
      fig=F.mini_table('WHAT EACH LINE OF THE SLIP IS FOR',
          ['The line', 'The question it answers'],
          [['the reference', 'how can anybody find it?'],
           ['the amount and currency', 'how much left my account?'],
           ['the debit date', 'when did it leave me?'],
           ['the value date', 'when does it count as arrived?']],
          highlight=[0]),
      fig_cap='Four lines, four questions. Without the first, the other '
              'three are only a story.'),
],

phrase_note='Four groups. The first two are the unit; the last two are what '
            'you say when money arrives short and when it has not arrived at '
            'all.',
phrases=[['Saying where a payment is',
          ['Your account was debited on Tuesday at ten past two.',
           'It was routed through our correspondent.',
           'The value date is Thursday.']],
         ['Naming the banks',
          ['Our dollars are held by our correspondent bank.',
           'One more bank may be used on the way.',
           'Her own bank credits in the afternoon.']],
         ['Explaining a figure that arrived short',
          ['Nothing further was taken by this bank.',
           'Ten was taken in the middle and ten at the far end.',
           'All charges can be paid here instead.']],
         ['Giving a next step',
          ['Here is the reference. Keep it.',
           'Come in tomorrow and we will ask with it.',
           'Two working days for an answer, usually.']]],
phrase_fig_title='TWELVE SENTENCES',
phrase_fig_cap='Twelve sentences. The third group is the one to learn by '
               'heart, because you will be saying it to somebody who is '
               'already annoyed.',

fluency=dict(title='A payment in sixty seconds',
    rubric='Name the three banks, the two dates and the reference, out loud, '
           'in sixty seconds.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All three banks every time.',
    point='You can describe a whole payment at the speed of a real counter.',
    content=['Your account is debited here, today.',
             'It is sent through our correspondent bank.',
             'One more bank may be used on the way.',
             'Her bank is credited, and then her account.',
             'The value date is Thursday.',
             'Here is the reference. Any bank in the chain can find it.'],
    words=['the beneficiary', 'the correspondent bank',
           'the intermediary bank', 'the value date',
           'the payment reference', 'to debit'],
    icons=['bank', 'escalladder', 'calendar', 'statement'],
    ask='Which of the three banks fell out first when you had only sixty '
        'seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='THE TRANSFER THAT LEFT, ON ONE PAGE',
end_fig_steps=['Nothing crosses the border but messages; each bank moves a '
               'figure on its own books.',
               'Three banks at least: ours, our correspondent, and hers. '
               'Often a fourth in the middle.',
               'Say what was done to the payment: was debited, was routed, '
               'was credited.',
               'By names the bank that acted. Through names the road the '
               'payment took.',
               'Two dates, and they are different: the debit date and the '
               'value date.',
               'Money can be taken in three places and only the first one is '
               'ours.',
               'The reference is the only thing any bank in the chain can '
               'look up. Hand it over before he leaves.'],
end_fig_cap='The whole of Unit 3 on one page.',
end_fig_note='Seven lines. The sixth is what customers come back about, and '
             'the last is what stops them coming back at all.',
p10_ask='Which of the seven lines would change something at your own counter '
        'tomorrow morning?',
p10_recap=['You can name the three banks a payment passes through and say '
           'what each one does to it.',
           'You can use the passive with by and through to say where a '
           'payment is without blaming anybody.',
           'You can answer where is my money with two dates and a number '
           'instead of a promise.'],
)
