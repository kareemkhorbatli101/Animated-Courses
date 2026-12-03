# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=6,
level='B1.2',
allow=['advising', 'applicant', 'discrepancy', 'documentary', 'issuing',
       'presentation'],
title='The Credit, Step by Step',
strap='CEFR B1.2  ·  Grammar: sequence words with the passive  '
      '·  A documentary credit walked from both ends, and the one check '
      'that decides everything',
threads={'domain': ['the documentary credit', 'the issuing bank',
                    'the shipping documents'],
         'function': ['putting steps in order', 'saying what is checked',
                      'naming a difference in a document']},
can_do=['name the four parties to a documentary credit and what each one '
        'does',
        'walk the credit from the buyer’s end and from the '
        'seller’s end',
        'use sequence words with the passive to describe a process',
        'explain what the bank is actually checking, and what it is not',
        'tell a customer why a difference of one word stopped the payment'],
recycles='Unit 5, where you wrote a reply that answered every question. A '
         'credit is the same discipline applied to documents instead of '
         'questions.',
prepares='Unit 7, where you read a loan file and describe a figure moving '
         'over time.',

warm=['A buyer and a seller have never met and do not trust each other. '
      'What does a bank actually add?',
      'A bank pays against documents. What is it not checking, and why '
      'does that matter?',
      'One document says cotton shirts and the credit says cotton shirt. '
      'What happens, and is that reasonable?'],
warm_fig=F.step_sequence('A CREDIT, FROM BOTH ENDS',
    ['the buyer asks his bank to issue a credit',
     'the credit is issued and sent to the seller’s bank',
     'the seller is advised that the credit exists',
     'the goods are shipped and the documents are prepared',
     'the documents are presented to the bank',
     'the documents are checked against the credit, word by word',
     'if they comply, the credit is honoured and the seller is paid'],
    stop_points=[5],
    note='The stop point is the check. Everything before it is arrangement '
         'and everything after it is money.'),
warm_fig_cap='Seven steps. Six of them are ordinary business and the sixth '
             'is where every argument happens.',
warm_fig_alt='The buyer trusts his bank. The seller trusts his. Neither has '
             'to trust the other.',
warm_fig2=F.icon_cards('FIVE WORDS OF A CREDIT',
    [('the documentary credit', 'openform'), ('the applicant', 'person'),
     ('the issuing bank', 'vaultdoor'), ('the presentation', 'attachment'),
     ('the discrepancy', 'balance')], cols=5,
    note='Five words. By the end of this unit you can walk a credit in '
         'either direction and say what stops it.'),
warm_fig2_cap='The words of a documentary credit.',

preview_intro='Eight terms carry this unit. Read each one aloud and then the '
              'example. Two of them are banks, and knowing which is which '
              'is half the unit.',
set=[
 dict(term='the documentary credit', pos='noun', thread='domain',
      definition='a bank’s promise to pay a seller against documents '
                 'that match exactly what the credit says',
      example='A documentary credit replaces trust between two strangers '
              'with a bank’s promise and a list of papers.',
      collocation='to open a credit  ·  under the credit', recycle=[7, 10]),
 dict(term='the applicant', pos='noun', thread='domain',
      definition='the buyer, who asks his bank to issue the credit',
      example='The applicant is our customer; the seller at the other end is '
              'not.',
      collocation='the applicant  ·  at the applicant’s request',
      recycle=[9]),
 dict(term='the issuing bank', pos='noun', thread='domain',
      definition='the buyer’s bank, which makes the promise to pay',
      example='The issuing bank is the one whose name is on the promise, and '
              'that is why it checks so carefully.',
      collocation='the issuing bank  ·  issued by', recycle=[7, 9]),
 dict(term='the advising bank', pos='noun', thread='domain',
      definition='the seller’s bank, which tells the seller that the '
                 'credit has arrived and is genuine',
      example='The advising bank promises nothing; it says this credit is '
              'real and here are its terms.',
      collocation='the advising bank  ·  advised through', recycle=[8]),
 dict(term='the shipping documents', pos='noun', thread='domain',
      definition='the papers that show the goods were sent as the credit '
                 'required',
      example='The shipping documents are what the bank pays against, and '
              'they are all it ever sees.',
      collocation='the shipping documents  ·  to prepare the documents',
      recycle=[8, 10]),
 dict(term='the presentation', pos='noun', thread='domain',
      definition='the moment the seller hands the documents in to a bank',
      example='The presentation starts a clock: the bank has five banking '
              'days to check them.',
      collocation='to make a presentation  ·  on presentation',
      recycle=[9]),
 dict(term='to honour', pos='verb', thread='function',
      definition='to pay against documents that match the credit',
      example='When the documents comply the credit is honoured, and nobody '
              'asks whether the buyer still wants the goods.',
      collocation='to honour a credit  ·  honoured on presentation',
      recycle=[9, 10]),
 dict(term='the discrepancy', pos='noun', thread='domain',
      definition='a difference between a document and what the credit asked '
                 'for',
      example='A discrepancy of one word is still a discrepancy, and the '
              'bank may not pay until it is dealt with.',
      collocation='a discrepancy  ·  to raise a discrepancy', recycle=[8, 9]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A CREDIT',
    [('the documentary credit', 'a promise against papers'),
     ('the applicant', 'the buyer, our customer'),
     ('the issuing bank', 'the buyer’s bank, which promises'),
     ('the advising bank', 'the seller’s bank, which tells him'),
     ('the shipping documents', 'all the bank ever sees'),
     ('the presentation', 'the clock starts'),
     ('to honour', 'to pay, because they match'),
     ('the discrepancy', 'one word is enough')]),
set_fig_title='THE EIGHT WORDS OF A CREDIT',
set_fig_cap='Two people, two banks, one bundle of papers, one moment and '
            'two outcomes.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud.',
    pairs=[['the documentary credit', 'a promise to pay against papers'],
           ['the applicant', 'the buyer, who asks for the credit'],
           ['the issuing bank', 'the bank that makes the promise'],
           ['the advising bank', 'the bank that tells the seller'],
           ['the presentation', 'handing the documents in'],
           ['the discrepancy', 'a difference from what was asked for']]),
p1_ask='Which of the two banks promises to pay, and which only passes the '
       'credit on?',
p1_icons=['openform', 'person', 'vaultdoor', 'attachment'],
p1_recap=['Four parties: the applicant, the issuing bank, the advising bank '
          'and the beneficiary.',
          'One moment and two outcomes: the presentation, and then honoured '
          'or a discrepancy.'],

receptive=[
 dict(term='the bill of lading', definition='the shipping document that '
                                            'shows goods were loaded',
      example='A bill of lading is the one document that stands for the '
              'goods themselves.'),
 dict(term='the invoice', definition='the seller’s bill for the goods',
      example='The invoice must describe the goods in the words the credit '
              'used, not in better words.'),
 dict(term='the insurance certificate',
      definition='the paper showing the goods are insured',
      example='If the credit asks for insurance, no insurance certificate '
              'means no payment.'),
 dict(term='to comply', definition='to match exactly what was asked for',
      example='Documents either comply or they do not; there is nothing in '
              'between.'),
 dict(term='to amend a credit', definition='to change a credit after it has '
                                           'been issued',
      example='A credit can be amended, and everybody has to agree to the '
              'change.'),
 dict(term='the latest shipment date',
      definition='the last day the goods may be sent',
      example='Goods shipped one day after the latest shipment date are a '
              'discrepancy nobody can repair.'),
 dict(term='five banking days', definition='the time a bank has to check a '
                                           'presentation',
      example='Five banking days is a maximum, not a target.'),
 dict(term='a waiver', definition='the buyer agreeing to accept documents '
                                  'that do not match',
      example='A waiver turns a discrepancy into a payment, and only the '
              'buyer can give one.'),
 dict(term='to negotiate documents',
      definition='for a bank to pay the seller before the issuing bank does',
      example='A bank that negotiates documents is lending against them.'),
 dict(term='the terms of the credit', definition='everything the credit '
                                                 'requires, word for word',
      example='The terms of the credit are the only standard the documents '
              'are measured against.'),
],
p2_ask='Which three of these ten are documents, and which two are about '
       'time?',
p2_recap=['Eight terms you can now use, from the documentary credit to the '
          'discrepancy.',
          'Ten more you can recognise, from the bill of lading to the terms '
          'of the credit.'],

g_point='sequence words with the passive',
g_source='Barada Bank, trade finance manual, section 1',
g_rule=['Describe a process with the passive and a sequence word: first the '
        'credit is issued, then it is advised to the seller.',
        'Once and as soon as take a present tense for a future step: once '
        'the documents have been presented, they are checked.',
        'Only when puts the verb before the subject: only when they comply '
        'is the credit honoured.',
        'Use after and before with a noun or an -ing form: after '
        'presentation; before being checked.',
        'Keep the agent out unless it matters, and name the bank when it '
        'does: the credit is issued by the buyer’s bank.'],
g_fig=('TWO WAYS TO SAY THE SAME STEP', 'WITH A PERSON IN FRONT',
       ['We issue the credit first.',
        'Then we send it to their bank.',
        'They check the documents next.',
        'We pay them if everything matches.'],
       'WITH THE STEP IN FRONT',
       ['First the credit is issued.',
        'It is then advised to the seller’s bank.',
        'Once presented, the documents are checked.',
        'Only when they comply is the credit honoured.'],
       'four sentences about us',
       'four sentences about the process'),
g_fig_cap='The right column is how a procedure is written anywhere in the '
          'world, and it is shorter.',
g_mnemonic_title='FIRST, THEN, ONCE, ONLY WHEN',
g_mnemonic=[('First … is issued', 'the opening step',
             'First the credit is issued.', 'openform'),
            ('It is then …', 'the next step',
             'It is then advised to the seller.', 'envelope'),
            ('Once … have been …', 'a step that waits for '
                                             'another',
             'Once the documents have been presented, they are checked.',
             'attachment'),
            ('Only when … is …', 'the step with a condition',
             'Only when they comply is the credit honoured.', 'tick')],
g_mnemonic_cap='Four frames in the order a credit happens. The fourth is '
               'the one that inverts.',
g_mnemonic_note='First, then, once, only when. The fourth frame puts is '
                'before the credit, and that is not a mistake.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing sequence word, and say which '
                         'step it marks.',
      example='____________ the credit is issued.  →  First',
      how='Ask whether the step is first, next, waiting for another, or '
          'a condition.',
      pairs=[['____________ the credit is issued.', 'First'],
             ['It is ____________ advised to the seller’s bank.',
              'then'],
             ['____________ the documents have been presented, they are '
              'checked.', 'Once'],
             ['____________ when they comply is the credit honoured.',
              'Only'],
             ['____________ presentation, the bank has five banking days.',
              'After'],
             ['The goods are shipped ____________ the documents are '
              'prepared.', 'before']]),
 dict(kind='short', rubric='Turn each sentence round so that the step comes '
                           'first, and say what you left out.',
      example='We issue the credit first.  →  First the credit is '
              'issued.',
      how='Put the step in front and the person out, unless the person '
          'matters.',
      pairs=[['We issue the credit first.', 'First the credit is issued'],
             ['Then we send it to their bank.',
              'It is then advised to their bank'],
             ['They check the documents against the credit.',
              'The documents are checked against the credit'],
             ['We pay the seller when everything matches.',
              'Only when they comply is the credit honoured']]),
 dict(kind='choice', rubric='Choose the sentence that belongs in a '
                            'procedure, and say why the other one does not.',
      example='a) Once presented, they are checked.  b) Once they will be '
              'presented, they are checked.  →  a',
      pairs=[['a) Once presented, they are checked.   b) Once they will be '
              'presented, they are checked.', 'a'],
             ['a) Only when they comply the credit is honoured.   b) Only '
              'when they comply is the credit honoured.', 'b'],
             ['a) After presentation the clock starts.   b) After to present '
              'the clock starts.', 'a'],
             ['a) The credit is issued by the buyer’s bank.   b) The '
              'credit is issued through the buyer’s bank.', 'a']]),
 dict(kind='gap', rubric='Write the passive form, and say why the agent is '
                         'named or left out.',
      example='The credit ____________ on 3 March.  (issue)  →  was '
              'issued',
      pairs=[['The credit ____________ on 3 March.  (issue)', 'was issued'],
             ['The documents ____________ against the credit.  (check)',
              'are checked'],
             ['The seller ____________ that the credit had arrived.  '
              '(advise)', 'was advised'],
             ['Two discrepancies ____________ on Tuesday.  (raise)',
              'were raised'],
             ['The credit ____________ as soon as the waiver arrived.  '
              '(honour)', 'was honoured'],
             ['The goods ____________ on 11 March.  (ship)',
              'were shipped']]),
],
p3_ask='Which of the four frames would you use to describe the work of your '
       'own desk?',
p3_icons=['openform', 'envelope', 'attachment', 'tick'],
p3_recap=['You can describe a process with the step in front and the person '
          'out of it.',
          'First, then, once and only when put seven steps in order in four '
          'sentences.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='One word is enough to make a ____________ .  →  '
              'discrepancy',
      how='The eight terms are on the preview page.',
      pairs=[['A promise to pay against papers is a ____________ .',
              'documentary credit'],
             ['The buyer who asks for it is the ____________ .',
              'applicant'],
             ['The bank whose name is on the promise is the '
              '____________ .', 'issuing bank'],
             ['The bank that tells the seller it is genuine is the '
              '____________ .', 'advising bank'],
             ['The papers that show the goods were sent are the '
              '____________ .', 'shipping documents'],
             ['Handing them in is the ____________ .', 'presentation'],
             ['To pay against papers that match is to ____________ the '
              'credit.', 'honour'],
             ['One word out of place is a ____________ .', 'discrepancy']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='invoice / bill of lading / insurance certificate / waiver  '
              '—  a waiver is not a document of the goods',
      pairs=[['the invoice / the bill of lading / the insurance certificate '
              '/ a waiver', 'a waiver'],
             ['the applicant / the issuing bank / the advising bank / the '
              'presentation', 'the presentation'],
             ['to comply / to honour / to amend / the terms of the credit',
              'the terms of the credit'],
             ['five banking days / the latest shipment date / the '
              'presentation / the invoice', 'the invoice']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to ____________ a credit  →  honour',
      pairs=[['to ____________ a credit', 'honour'],
             ['the ____________ bank, which promises to pay', 'issuing'],
             ['the ____________ bank, which tells the seller', 'advising'],
             ['to make a ____________ ', 'presentation'],
             ['to raise a ____________ ', 'discrepancy'],
             ['the ____________ of the credit', 'terms']]),
 dict(kind='short', rubric='Answer about your own branch, in a few words, '
                           'and say what you would change.',
      example='Does your branch issue credits or only advise them?  (your '
              'own answer)',
      how='Answer about the trade business you actually see. Nobody marks '
          'this one.',
      pairs=[['Does your branch issue credits, advise them, or neither?',
              'your own answer'],
             ['Who checks documents where you work, and where do they sit?',
              'your own answer'],
             ['What is the commonest discrepancy you have seen?',
              'your own answer'],
             ['Who telephones the buyer when a waiver is needed?',
              'your own answer']]),
 dict(kind='match', rubric='Match each party with the one thing it is '
                           'waiting for.',
      how='Say the whole sentence, not only the word.',
      example='the applicant  —  his goods, and a bill he can check',
      pairs=[['the applicant', 'his goods, and a bill he can check'],
             ['the issuing bank', 'documents that match the credit'],
             ['the advising bank', 'a credit it can tell the seller is real'],
             ['the beneficiary', 'payment, as soon as he has presented'],
             ['the presentation', 'five banking days of checking'],
             ['the discrepancy', 'a waiver, or a corrected document']]),
],
p4_ask='Which of the four parties has the least power once the documents '
       'are in?',
p4_recap=['Five drills on the eight terms, including what each party is '
          'waiting for.',
          'Only the buyer can waive a discrepancy, and that is the one piece '
          'of power he keeps.'],
listen_intro='Three recordings. The first is the four stages said out loud '
             'in the order they happen. The second is a buyer who thinks '
             'the clock started on the ship. The third is one letter wrong '
             'in a name, and who is allowed to answer it.',
listening=[
 dict(title='Four stages, in order', genre='colleague exchange',
      speakers=['Araxi Boghossian', 'Delal Osman'],
      what='Araxi Boghossian walking Delal through the four stages of a '
           'documentary credit, in the order they actually happen',
      point='A credit is four stages in a fixed order, and knowing which '
            'stage you are in tells you who to telephone.',
      conv_lines=[['L', 'Say the four stages back to me, in order.'],
                  ['R', 'First the credit is issued. Then it is advised.'],
                  ['L', 'Good. And after that?'],
                  ['R', 'Once the goods have been sent, the papers come in.'],
                  ['L', 'And the last one? Say it with only when.'],
                  ['R', 'Only when they match the credit is it honoured.']],
      conv_note='Four stages, four sentences, and each one names the party '
                'who acts at that stage.',
      conv_cap='The four stages said out loud. Nobody can skip a stage, and '
               'nobody can change the order.',
      fig=F.step_sequence('THE FOUR STAGES, AND WHO ACTS',
          ['the applicant asks, and the issuing bank issues the credit',
           'the advising bank tells the seller the credit is real',
           'the goods are sent and the shipping documents are made',
           'the documents are presented, and the checking starts',
           'only when they match the credit is it honoured'],
          stop_points=[2, 4],
          note='The two stop points are where a branch loses weeks: a '
               'credit nobody advised, and documents nobody checked.'),
      fig_cap='Five lines, two stop points. Ask yourself at every telephone '
              'call which line you are standing on.',
      script=[['Araxi', 'You have the file in front of you. Open it.'],
              ['Delal', 'It is thick. Where does a credit start?'],
              ['Araxi', 'It starts with the buyer. We call him the '
                        'applicant.'],
              ['Araxi', 'He asks his own bank for the credit.'],
              ['Delal', 'And his own bank is the issuing bank.'],
              ['Araxi', 'Yes. First the credit is issued. Say that.'],
              ['Delal', 'First the credit is issued by the issuing bank.'],
              ['Araxi', 'Good. Now who tells the seller about it?'],
              ['Delal', 'A bank near the seller, I think.'],
              ['Araxi', 'The advising bank. It is then advised to him.'],
              ['Delal', 'Why does he need a second bank to tell him?'],
              ['Araxi', 'So that he hears it from a bank he knows.'],
              ['Delal', 'Then he believes the promise is real.'],
              ['Araxi', 'That is the whole job of the advising bank.'],
              ['Delal', 'Stage three. The goods go on the ship.'],
              ['Araxi', 'And papers are made for them. Name two.'],
              ['Delal', 'The bill of lading. And the bill for the goods.'],
              ['Araxi', 'Those two, and the one about insurance.'],
              ['Delal', 'And then he brings them to a bank.'],
              ['Araxi', 'He presents them. That is the presentation.'],
              ['Delal', 'Once the goods have been sent, the papers come in.'],
              ['Araxi', 'Say it again with once, and keep it short.'],
              ['Delal', 'Once the documents have been presented, they are '
                        'checked.'],
              ['Araxi', 'Five banking days for the checking. Not five '
                        'weeks.'],
              ['Delal', 'Who is waiting in those five days?'],
              ['Araxi', 'Everybody. That is why they are counted.'],
              ['Delal', 'And stage four is the money.'],
              ['Araxi', 'Stage four is only when. Say the whole thing.'],
              ['Delal', 'Only when they match the credit is it honoured.'],
              ['Araxi', 'That is the sentence I wanted. Why only when?'],
              ['Delal', 'Because the bank promised the papers, not the '
                        'goods.'],
              ['Araxi', 'A bank never saw the goods. It saw paper.'],
              ['Delal', 'So the papers are the whole promise.'],
              ['Araxi', 'Now the useful part. Why learn the order?'],
              ['Delal', 'To know which bank to telephone, I suppose.'],
              ['Araxi', 'Exactly that. Stage two, you ring the seller.'],
              ['Delal', 'Stage three, I ring the shipping office.'],
              ['Araxi', 'Stage four, you ring the applicant and nobody '
                        'else.'],
              ['Delal', 'Because only he can answer at stage four.'],
              ['Araxi', 'You have it. Read the file again and name each '
                        'stage.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs.',
          items=['Who asks for a credit, and who issues it?',
                 'Why does a seller want a second bank to tell him?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why that word '
                 'and not another.',
          example='First the credit is ____________ .  →  issued',
          pairs=[['First the credit is ____________ .', 'issued'],
                 ['It is then ____________ to the seller.', 'advised'],
                 ['Once the goods have been sent, the ____________ come '
                  'in.', 'papers'],
                 ['He ____________ them to a bank.', 'presents'],
                 ['Five banking ____________ for the checking.', 'days'],
                 ['Only when they match the credit is it ____________ .',
                  'honoured']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, say which stage you are on, and '
                 'why.',
          example='Who tells the seller the credit is real?  (the advising '
                  'bank)',
          pairs=[['Who asks for the credit?', 'the applicant, his own bank '
                  'issues it'],
                 ['What does the advising bank actually do?',
                  'tells the seller it is real'],
                 ['How long is the checking?', 'five banking days'],
                 ['Why ring the applicant at stage four?',
                  'only he can answer at stage four']])}),

 dict(title='The clock did not start on the ship',
      genre='customer explanation',
      speakers=['Delal Osman', 'Mr Shawa'],
      what='Delal explaining to a buyer that the five days of checking '
           'start at the presentation, not on the day the goods were sent',
      point='The five days are counted from the presentation, and a buyer '
            'who counts from the shipment will always think the bank is '
            'late.',
      conv_lines=[['L', 'The goods left on the second. It is the tenth.'],
                  ['R', 'The goods left on the second, yes.'],
                  ['L', 'So you have had eight days.'],
                  ['R', 'We have had two. The papers came on the eighth.'],
                  ['L', 'The clock starts on the paper, not the ship.'],
                  ['R', 'On the presentation. I will write the two dates '
                        'down.']],
      conv_note='Two dates, eight days apart, and every argument in the '
                'room comes from which one you count from.',
      conv_cap='A buyer counting from the ship and a bank counting from the '
               'desk. The dates settle it, not the voices.',
      fig=F.contrast('TWO WAYS TO COUNT THE SAME WEEK',
          'what the buyer counts', ['the goods left on the second',
                                    'today is the tenth',
                                    'that is eight days',
                                    'the bank is slow'],
          'what the credit counts', ['the papers came in on the eighth',
                                     'today is the tenth',
                                     'that is two banking days',
                                     'three days are left'],
          'Counting from the ship makes everybody angry.',
          'Counting from the presentation is what the credit says.'),
      fig_cap='The same week, counted twice. Write both dates on the file '
              'and the conversation becomes short.',
      script=[['Shawa', 'My goods left Mersin on the second. It is the '
                        'tenth.'],
              ['Delal', 'That is right, Mr Shawa. I have the file open.'],
              ['Shawa', 'Eight days, and nobody has paid anybody.'],
              ['Delal', 'May I give you two dates before you go on?'],
              ['Shawa', 'Give me the dates.'],
              ['Delal', 'The goods left on the second. That is yours.'],
              ['Shawa', 'And the second date?'],
              ['Delal', 'The documents were presented on the eighth.'],
              ['Shawa', 'Six days on a ship, and that is my problem?'],
              ['Delal', 'It is nobody fault. It is how the credit counts.'],
              ['Shawa', 'Then explain to me how the credit counts.'],
              ['Delal', 'The checking starts when the papers reach a bank.'],
              ['Shawa', 'Not when the goods go on the water.'],
              ['Delal', 'Not then. The bank never promised the water.'],
              ['Shawa', 'What did my bank promise, then?'],
              ['Delal', 'It promised to pay against papers that match.'],
              ['Shawa', 'So the papers are the thing.'],
              ['Delal', 'The papers are the whole thing. Five banking '
                        'days.'],
              ['Shawa', 'Five from the eighth. That is the thirteenth.'],
              ['Delal', 'Two of the five have gone. Three are left.'],
              ['Shawa', 'Three days. Say that again slowly.'],
              ['Delal', 'Three banking days are left, from today.'],
              ['Shawa', 'And if they find something wrong on day three?'],
              ['Delal', 'Then I telephone you the same morning.'],
              ['Shawa', 'Me? Not the seller?'],
              ['Delal', 'You. Only the buyer can answer that question.'],
              ['Shawa', 'That is new to me. Nobody said that before.'],
              ['Delal', 'It is in the credit, and I will show you where.'],
              ['Shawa', 'Then write the two dates in big letters for me.'],
              ['Delal', 'Presented the eighth. Answer due by the '
                        'thirteenth.'],
              ['Shawa', 'And you ring me before the thirteenth.'],
              ['Delal', 'Before, or on it. Not after it.'],
              ['Shawa', 'I have been angry at the wrong week.'],
              ['Delal', 'Most people are, the first time. It is the dates.'],
              ['Shawa', 'Keep the dates on top of the file.'],
              ['Delal', 'On top, in the same two lines. Every file.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs.',
          items=['From which day do you think the five days are counted?',
                 'Who should the bank telephone if a paper is wrong?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, and say why it matters on '
                 'a file.',
          example='The documents were ____________ on the eighth.  →  '
                  'presented',
          pairs=[['The documents were ____________ on the eighth.',
                  'presented'],
                 ['The checking starts when the papers reach a bank, not '
                  'a ____________ .', 'ship'],
                 ['It promised to pay against papers that ____________ .',
                  'match'],
                 ['Three banking ____________ are left, from today.',
                  'days'],
                 ['Only the ____________ can answer that question.',
                  'buyer'],
                 ['Answer due by the ____________ .', 'thirteenth']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why the two dates settle '
                 'it.',
          example='From which day are the five counted?  (the '
                  'presentation)',
          pairs=[['From which day are the five days counted?',
                  'from the presentation'],
                 ['Why not from the day of shipment?',
                  'the bank promised papers, not the ship'],
                 ['How many days were left on the tenth?', 'three'],
                 ['Who does Delal ring if a paper is wrong?',
                  'the buyer, and nobody else']])}),

 dict(title='One letter wrong in a name', genre='problem exchange',
      speakers=['Bassel Ayoub', 'Delal Osman'],
      what='Bassel and Delal working out what to do about a name written one '
           'letter differently on the bill of lading',
      point='A discrepancy is not a refusal and not an accusation; it is a '
            'question that only the buyer is allowed to answer.',
      conv_lines=[['L', 'The name on the bill has one letter wrong.'],
                  ['R', 'Then it does not match the credit.'],
                  ['L', 'Do we refuse the papers?'],
                  ['R', 'We write the difference down, exactly as it is.'],
                  ['L', 'And then we ask the buyer.'],
                  ['R', 'Only he can say that he will take it anyway.']],
      conv_note='Four steps and no opinions: find it, write it, ask the '
                'buyer, record the answer.',
      conv_cap='One letter, four steps. The officer never decides and never '
               'accuses anybody of anything.',
      fig=F.step_sequence('WHAT TO DO WITH A DIFFERENCE YOU HAVE FOUND',
          ['write down what the credit says, word for word',
           'write down what the document says, word for word',
           'telephone the buyer and read him both lines',
           'write his answer on the file, in his own words',
           'pass the file on, with the two lines and his answer'],
          stop_points=[3],
          note='The stop point is the telephone call. Nothing moves until '
               'the buyer has answered in his own words.'),
      fig_cap='Five steps. Not one of them asks the officer whether the '
              'difference matters.',
      script=[['Bassel', 'Delal, look at the name on this bill of lading.'],
              ['Delal', 'Shawa Trading. And the credit says?'],
              ['Bassel', 'Shaawa Trading. Two a letters in the middle.'],
              ['Delal', 'One letter. Is that really a difference?'],
              ['Bassel', 'Ask the other question. Does it match?'],
              ['Delal', 'It does not match. Letter for letter, no.'],
              ['Bassel', 'Then it is a difference, and we write it down.'],
              ['Delal', 'My first thought was to telephone the seller.'],
              ['Bassel', 'Your first thought is wrong. Who is the buyer?'],
              ['Delal', 'Mr Shawa. The applicant on the credit.'],
              ['Bassel', 'He asked for the credit. He can take it anyway.'],
              ['Delal', 'And the seller cannot say that for him.'],
              ['Bassel', 'The seller cannot say anything for him.'],
              ['Delal', 'So I write the two lines out first.'],
              ['Bassel', 'Word for word. What the credit says, then the '
                         'bill.'],
              ['Delal', 'Not a summary. The words as they are.'],
              ['Bassel', 'A summary of a spelling is no use to anybody.'],
              ['Delal', 'Then I ring Mr Shawa and read him both lines.'],
              ['Bassel', 'Both lines, slowly, and nothing after them.'],
              ['Delal', 'May I not say that it is only one letter?'],
              ['Bassel', 'No. That is your opinion, not his decision.'],
              ['Delal', 'And if he says take it, it is his own company?'],
              ['Bassel', 'Then you write that answer in his words.'],
              ['Delal', 'In his words, on the file, with the date.'],
              ['Bassel', 'With the date and the time of the call.'],
              ['Delal', 'And if he says no, do not take it?'],
              ['Bassel', 'You write that too, and the file goes back.'],
              ['Delal', 'The seller sends a corrected bill.'],
              ['Bassel', 'If he can get one in time. That is his problem.'],
              ['Delal', 'It still feels hard on the seller.'],
              ['Bassel', 'It is hard. And it is not your decision.'],
              ['Delal', 'What is my decision, then?'],
              ['Bassel', 'To find it, write it, ask, and record the '
                         'answer.'],
              ['Delal', 'Four things, and no opinion in any of them.'],
              ['Bassel', 'Four things. Say them to me tomorrow morning.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs.',
          items=['Is one letter in a name a difference, or not?',
                 'Who decides whether a difference can be passed over?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why the step '
                 'needs it.',
          example='Then it is a difference, and we write it ____________ .  '
                  '→  down',
          pairs=[['Then it is a difference, and we write it ____________ .',
                  'down'],
                 ['He asked for the credit. He can ____________ it anyway.',
                  'take'],
                 ['The seller cannot say anything ____________ him.',
                  'for'],
                 ['Word for ____________ . What the credit says.', 'word'],
                 ['That is your ____________ , not his decision.',
                  'opinion'],
                 ['Then you write that answer in his ____________ .',
                  'words']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why you would write it '
                 'that way.',
          example='Who may pass over a difference?  (only the buyer)',
          pairs=[['Who may pass over a difference?',
                  'only the buyer, in his own words'],
                 ['Why not telephone the seller first?',
                  'he cannot answer for the buyer'],
                 ['Why write the two lines word for word?',
                  'a summary of a spelling is no use'],
                 ['What are the officer four jobs?',
                  'find, write, ask, record']])}),
],
read_intro='Three texts. The first is why a bank pays against paper and '
           'never against goods. The second is the four stages with the '
           'waiting written in. The third is a branch that cut its '
           'differences by half in one quarter.',
reading=[
 dict(title='Why a bank pays against paper', genre='procedure note',
      source='Barada Bank, trade services manual, part 1',
      source_tier='internal',
      point='A bank that has never seen the goods can still promise to pay, '
            'because what it checks is the paper and nothing else.',
      fig=F.mini_table('WHAT EACH PARTY ACTUALLY HOLDS',
          ['The party', 'What it is holding'],
          [['the applicant', 'a promise, and no goods yet'],
           ['the issuing bank', 'a promise it has made in writing'],
           ['the advising bank', 'a message it can tell the seller is real'],
           ['the seller', 'papers that are worth money if they match']],
          highlight=[3]),
      fig_cap='Nobody in this table is holding the goods. That is the whole '
              'reason the paper is checked so hard.',
      text=['Two companies in two countries want to trade and neither of '
            'them trusts the other. The seller will not send the goods '
            'until he is sure of the money. The buyer will not send the '
            'money until he is sure of the goods. A documentary credit '
            'stands between the two of them and breaks the circle.',
            'The buyer, who is called the applicant, asks his own bank for '
            'the credit. That bank, the issuing bank, writes a promise: if '
            'papers of a named kind reach us by a named day, we will pay. A '
            'second bank near the seller, the advising bank, tells the '
            'seller that the promise is real and came from a bank it knows. '
            'The seller now has something better than trust. He has a bank '
            'promise he can read.',
            'Notice what the promise is about. It is not about the goods. No '
            'officer in either bank has seen the goods, and no officer ever '
            'will. The promise is about paper: a bill of lading, a bill for '
            'the goods, a certificate that they are insured, and whatever '
            'else the credit names. If those papers reach a bank and match '
            'the credit, the money is paid. If one of them does not match, '
            'the promise does not work yet.',
            'This sounds hard on the seller, and sometimes it is. It is '
            'also the only reason the trade happens at all. A bank can '
            'check a line of writing against another line of writing in a '
            'few minutes. It cannot check a container in a port two '
            'thousand kilometres away, and it would never promise money '
            'against something it cannot check.',
            'So the officer job is narrow and exact. Read the credit. Read '
            'the document. Say whether the two lines are the same. That is '
            'the job, and it is not a small one. A bank that checks loosely '
            'pays for goods that never arrived, and a bank that checks '
            'rudely loses the customer who brought it the business.',
            'One last thing, and it is the thing new officers forget. The '
            'credit is a promise from the bank, not from the buyer. Once it '
            'is issued, the bank is in it. That is why the wording is '
            'fought over before it goes out, and why nobody changes a word '
            'of it afterwards without the buyer in writing.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Why would a seller not simply send the goods and wait?',
                 'Has anybody at the bank seen the goods?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='A documentary credit stands between the two of them and '
                  'breaks the ____________ .  →  circle',
          pairs=[['A documentary credit breaks the ____________ .',
                  'circle'],
                 ['The buyer is called the ____________ .', 'applicant'],
                 ['The ____________ bank writes a promise.', 'issuing'],
                 ['The promise is about ____________ , not goods.',
                  'paper'],
                 ['A bank cannot check a ____________ in a far port.',
                  'container'],
                 ['A bank that checks loosely pays for goods that never '
                  '____________ .', 'arrived']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the text '
                 'settles it.',
          example='What does a credit break?  (the circle of no trust)',
          pairs=[['What problem does a credit solve?',
                  'neither side trusts the other'],
                 ['What exactly does the bank promise about?',
                  'paper, not goods'],
                 ['Why can a bank not promise against goods?',
                  'it cannot check a far port'],
                 ['Who is in the promise once it is issued?',
                  'the bank itself']])}),

 dict(title='The four stages, and who is waiting',
      genre='argued explanation',
      source='Barada Bank, trade services manual, part 2',
      source_tier='internal',
      point='Every stage of a credit has somebody waiting at it, and an '
            'officer who knows who is waiting knows which call to make '
            'first.',
      fig=F.step_sequence('THE FOUR STAGES, WITH THE WAITING WRITTEN IN',
          ['first the credit is issued: the seller is waiting for news',
           'it is then advised: the seller can load, and the buyer waits',
           'once the goods have been sent, the papers are made',
           'the documents are presented: five banking days of checking',
           'only when they match the credit is it honoured'],
          stop_points=[2, 5],
          note='The first stop point costs the seller a sailing. The second '
               'costs the buyer his goods.'),
      fig_cap='The same four stages, with a person waiting at each. The two '
              'stop points are where weeks disappear.',
      text=['The four stages of a credit are always said in the same order, '
            'and they are easy to learn as four short sentences. First the '
            'credit is issued. It is then advised to the seller. Once the '
            'goods have been sent, the shipping documents are presented. '
            'Only when they match the credit is it honoured.',
            'Said like that, it is a list. It becomes useful when you write '
            'in who is waiting at each stage, because the person waiting is '
            'the person who telephones you.',
            'At stage one the seller is waiting for news that a credit '
            'exists at all. He has a ship to book and he will not book it '
            'on a telephone call from the buyer. If the issuing bank is '
            'slow here, the seller misses a sailing, and a missed sailing '
            'is two weeks in some ports and a month in others.',
            'At stage two the seller has been told the credit is real, so '
            'he loads. Now it is the buyer who waits, and he waits without '
            'news, because nothing in the credit asks anybody to tell him '
            'the goods have left. Good officers ring him anyway.',
            'At stage three the papers are made, and they are made by '
            'people who are not bankers: a shipping office, an office that '
            'writes bills, an insurance office. This is where most '
            'differences are born. Nobody in that chain has the credit in '
            'front of them unless the seller has sent it to them.',
            'At stage four the five banking days start, and they start at '
            'the presentation. Everybody is waiting at stage four, which is '
            'why it is counted in days and written down. If something does '
            'not match, the buyer is telephoned, because he is the only party who '
            'can say he will take it anyway.',
            'Learn the four sentences first. Then learn the four people. An '
            'officer who can say which stage a file is standing on, and who '
            'is waiting on that stage, has already done the hard half of '
            'the work.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Who is waiting at the very first stage, and for what?',
                 'Who makes the shipping papers: bankers, or other '
                 'people?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say which stage it '
                 'belongs to.',
          example='A missed ____________ is two weeks in some ports.  →  '
                  'sailing',
          pairs=[['A missed ____________ is two weeks in some ports.',
                  'sailing'],
                 ['At stage two the seller has been told it is '
                  '____________ .', 'real'],
                 ['This is where most ____________ are born.',
                  'differences'],
                 ['The five banking days start at the ____________ .',
                  'presentation'],
                 ['The buyer is telephoned, because he is the only '
                  '____________ .', 'party'],
                 ['Learn the four ____________ first.', 'sentences']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and name the stage.',
          example='Who waits at stage one?  (the seller, for news)',
          pairs=[['Who waits at stage one, and why?',
                  'the seller, he must book a ship'],
                 ['Who waits at stage two?', 'the buyer, with no news'],
                 ['Why are most differences born at stage three?',
                  'the papers are made by people with no credit'],
                 ['Why is the buyer rung at stage four?',
                  'only he can take it anyway']])}),

 dict(title='The branch that cut its differences by half',
      genre='case report',
      source='Barada Bank, trade services review, first quarter',
      source_tier='internal',
      point='A branch cut its differences by half by sending the credit to '
            'the people who write the papers, before the goods were sent.',
      fig=F.mini_table('ONE QUARTER, BEFORE AND AFTER',
          ['What was counted', 'Before', 'After'],
          [['credits handled', '64', '61'],
           ['files with a difference', '38', '17'],
           ['files needing a buyer answer', '31', '12'],
           ['average days from presentation to payment', '11', '6']],
          highlight=[1]),
      fig_cap='Three numbers moved and one did not. The branch did not '
              'handle more credits; it handled them earlier.',
      text=['In the first quarter the trade desk of one branch looked at '
            'its own files and did not like them. Of 64 credits, 38 had a '
            'difference in the papers. In 31 of those the buyer had to be '
            'telephoned and asked whether he would take the documents '
            'anyway. The time from presentation to payment was eleven days, '
            'which is six days longer than the credit allowed for checking.',
            'The desk read the 38 files and sorted the differences. '
            'Fourteen were a name or an address written differently from the '
            'credit. Nine were a date later than the last day the credit '
            'allowed for sending the goods. Seven were a paper the credit '
            'asked for and nobody had made. Five were an amount that did '
            'not agree with the bill. Three were something else.',
            'Then somebody asked the question that changed the quarter. Who '
            'writes these papers? Not the bank, and not the seller office '
            'that signs the contract. A shipping office writes the bill of '
            'lading. An insurance office writes the certificate. None of '
            'them had ever read the credit, because nobody had ever sent it '
            'to them.',
            'The desk changed one thing. As soon as a credit was advised, '
            'the officer sent the seller a single page. On it were the '
            'exact name, the exact address and the last day for sending '
            'the goods, and then the list of papers, each one named as the '
            'credit named it. One '
            'page, before the goods moved, to the people who hold the pen.',
            'In the next quarter the desk handled 61 credits and 17 of them '
            'had a difference, down from 38. Only 12 needed a telephone '
            'call to the buyer. The time from presentation to payment fell '
            'from eleven days to six. Nobody worked longer hours and nobody '
            'bought anything.',
            'Two things in that result are worth keeping. The first is that '
            'a difference is cheapest to prevent at stage two, before the '
            'goods are sent, and most expensive at stage four, when '
            'everybody is waiting. The second is that the one page cost the '
            'officer four minutes, and the telephone calls it saved were '
            'twenty minutes each.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Where do you think most differences come from?',
                 'Who writes a bill of lading in your experience?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing number or word, and say what '
                 'it shows.',
          example='Of 64 credits, ____________ had a difference.  →  38',
          pairs=[['Of 64 credits, ____________ had a difference.', '38'],
                 ['____________ were a name or an address written '
                  'differently.', 'Fourteen'],
                 ['None of them had ever read the documentary '
                  '____________ .', 'credit'],
                 ['The officer sent the seller a single ____________ .',
                  'page'],
                 ['Differences fell from 38 to ____________ .', '17'],
                 ['The one page cost the officer four ____________ .',
                  'minutes']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say what it would cost in your '
                 'own branch.',
          example='What was the one change?  (send the credit details '
                  'early)',
          pairs=[['What was the one change the desk made?',
                  'one page to the seller at stage two'],
                 ['Which difference was commonest?',
                  'a name or address written differently'],
                 ['What happened to the eleven days?', 'they became six'],
                 ['Why is stage two the cheapest place to fix it?',
                  'the goods have not been sent yet']])}),
],
speaking=[
 dict(title='Name the stage, name the person waiting',
      genre='desk role-play',
      point='Before you say anything about a credit file, say which stage '
            'it is standing on and who is waiting on that stage.',
      rubric='In threes. One reads a file line aloud. One names the stage '
             'with a passive sentence. One names the person waiting and '
             'says why.',
      how='Use first, it is then, once, and only when. Change roles after '
          'every two lines, so that each of you says all three parts.',
      ask='Which stage in your own branch has the longest silence on it?',
      icons=['speech', 'form', 'clock'],
      conv=['Araxi Boghossian', 'Delal Osman'],
      conv_lines=[['L', 'The file says: advised to the seller on the '
                        'fourth.'],
                  ['R', 'It is then advised. That is stage two.'],
                  ['L', 'And who is waiting on stage two?'],
                  ['R', 'The buyer, with no news that the goods have '
                        'left.'],
                  ['L', 'So what do you do before you put it down?'],
                  ['R', 'Ring the buyer. Nothing in the credit asks me to.']],
      conv_note='Three moves every time: the stage, the person, the call '
                'that nobody asked for.',
      model=[['Araxi', 'Read me the next line in the file.'],
             ['Delal', 'Documents presented on the eighth.'],
             ['Araxi', 'Stage?'],
             ['Delal', 'Stage four. Once they have been presented, they '
                       'are checked.'],
             ['Araxi', 'Who is waiting?'],
             ['Delal', 'Everybody. Five banking days, and three are left.'],
             ['Araxi', 'And if something does not match?'],
             ['Delal', 'Only the buyer can say he will take it anyway.']],
      frame=[['Change this', 'to this'],
             ['the file line', 'any line from any credit file'],
             ['the stage', 'one of the four, said as a passive sentence'],
             ['the person waiting', 'the seller, the buyer, or everybody'],
             ['the call', 'the one telephone call that stage needs']],
      fig=F.icon_cards('THREE THINGS TO SAY, IN THIS ORDER',
          [('the stage, as a passive sentence', 'form'),
           ('the person waiting on it', 'person'),
           ('the one call that stage needs', 'phone')],
          cols=3,
          note='Say all three before you put the file down. Two of them is '
               'not enough.'),
      fig_cap='Three cards, one order. The third card is the one new '
              'officers leave out.',
      checklist=['I said the stage as a passive sentence.',
                 'I used first, it is then, once, or only when.',
                 'I named the person waiting on that stage.',
                 'I named one telephone call, and said who it goes to.',
                 'I did not give an opinion about whether a difference '
                 'matters.']),

 dict(title='Two dates, on the telephone',
      genre='customer telephone call',
      point='A buyer who is counting from the wrong day is not being '
            'difficult, and two dates said slowly end the argument.',
      rubric='In pairs, on the telephone. One is a buyer who is counting '
             'from the day the goods were sent. One gives the two dates and '
             'the day the answer is due.',
      how='Give the dates before the explanation, not after it. Then say '
          'what you will do and by which day. Swap, and change the dates.',
      ask='What do you say in your own words when a customer is angry at '
          'the wrong week?',
      icons=['phone', 'calendar', 'clock'],
      conv=['Delal Osman', 'Mazen Dib'],
      conv_lines=[['L', 'The goods left on the second. Why no money?'],
                  ['R', 'Two dates first. Left on the second, yes.'],
                  ['L', 'And the second date?'],
                  ['R', 'The papers were presented on the eighth.'],
                  ['L', 'So the five days run from the eighth.'],
                  ['R', 'From the eighth. Three are left, from today.']],
      conv_note='The dates come first and the reason second. In the other '
                'order the customer hears an excuse.',
      model=[['Mazen', 'It is the tenth and nobody has paid my seller.'],
             ['Delal', 'May I give you two dates before I explain?'],
             ['Mazen', 'Go on.'],
             ['Delal', 'The goods left on the second. The papers came in '
                       'on the eighth.'],
             ['Mazen', 'Six days on the water.'],
             ['Delal', 'The checking is counted from the eighth, not the '
                       'second.'],
             ['Mazen', 'Then how long is left?'],
             ['Delal', 'Three banking days. I will ring you by the '
                       'thirteenth.']],
      frame=[['Change this', 'to this'],
             ['the first date', 'the day the goods were sent'],
             ['the second date', 'the day the papers were presented'],
             ['the day due', 'five banking days from the second date'],
             ['the promise', 'one call, to one person, by one day']],
      fig=F.form_annotated('THE TWO LINES TO KEEP ON TOP OF THE FILE',
          'written once, read out many times',
          [['sent', 'goods sent: 2 November'],
           ['presented', 'documents presented: 8 November'],
           ['due', 'answer due by: 13 November'],
           ['called', 'buyer called: 10 November, 09:40']],
          callouts=[(1, 'This is the day the five start.'),
                    (2, 'This is the day you promised.')],
          note='Four lines at the top of the file, and no telephone call '
               'lasts more than three minutes.'),
      fig_cap='Four lines. Write them when the file opens, not when the '
              'customer rings.',
      checklist=['I gave the two dates before I explained anything.',
                 'I said which date the five days are counted from.',
                 'I said how many banking days were left.',
                 'I promised one call, to one person, by one named day.',
                 'I did not blame the seller, the ship, or another bank.']),

 dict(title='Handing over a file at four o clock',
      genre='handover briefing',
      point='A credit file handed over without its stage and its due day is '
            'handed over twice.',
      rubric='In pairs. One hands over three credit files in two minutes. '
             'One listens, writes the three due days, and reads them back.',
      how='One sentence a file: the stage, the due day, and the one thing '
          'outstanding. Then swap and do three different files.',
      ask='How are files handed over in your own branch at the end of the '
          'day?',
      icons=['clock', 'kycfolder', 'speech'],
      conv=['Delal Osman', 'Bassel Ayoub'],
      conv_lines=[['L', 'Three files. The first is at stage four.'],
                  ['R', 'Due day?'],
                  ['L', 'The thirteenth. One name written differently.'],
                  ['R', 'Who has been asked about the name?'],
                  ['L', 'The buyer. He rings back tomorrow morning.'],
                  ['R', 'Thirteenth, buyer rings back. Next file.']],
      conv_note='Three sentences, three due days, and the listener reads '
                'all three back before anybody goes home.',
      model=[['Delal', 'File one: presented on the eighth, due the '
                       'thirteenth.'],
             ['Bassel', 'Outstanding?'],
             ['Delal', 'One name written differently. The buyer has been '
                       'asked.'],
             ['Bassel', 'File two?'],
             ['Delal', 'Advised on the fourth. The seller has the one '
                       'page.'],
             ['Bassel', 'Nothing due on that one, then.'],
             ['Delal', 'Nothing until the papers come. File three is '
                       'waiting to be issued.'],
             ['Bassel', 'Thirteenth, one page sent, one to issue. Read '
                        'back.']],
      frame=[['Change this', 'to this'],
             ['the stage', 'one of the four, in a passive sentence'],
             ['the due day', 'a date, never soon or shortly'],
             ['the outstanding thing', 'one thing only, in six words'],
             ['the read-back', 'the listener own words, not yours']],
      fig=F.step_sequence('A FILE HANDED OVER ONCE',
          ['name the stage it is standing on',
           'name the day something is due',
           'name the one thing outstanding',
           'stop, and let the listener read it back'],
          stop_points=[4],
          note='The stop point is the read-back. Without it you will hand '
               'the same file over again in the morning.'),
      fig_cap='Four steps and a stop. The stop is the only part that proves '
              'the handover worked.',
      checklist=['I named the stage of every file.',
                 'I gave a date, not soon or shortly.',
                 'I named one outstanding thing a file, not three.',
                 'I stopped and let my partner read the due days back.',
                 'I corrected a read-back that was wrong, there and '
                 'then.']),
],
writing=[
 dict(title='The one page that goes out at stage two',
      genre='advice sheet',
      point='One page to the seller, as soon as the credit is advised, '
            'prevents most of the differences that stop a payment later.',
      rubric='Write the one page the branch in the third reading started '
             'sending: the exact name, the exact address, the last day for '
             'sending the goods, and the list of papers.',
      how='Copy the credit words exactly. Do not shorten a name, do not '
          'tidy an address, and name each paper as the credit names it.',
      prompts=['the exact name of the buyer, letter for letter',
               'the exact address, line for line',
               'the last day the goods may be sent',
               'every paper the credit asks for, named as it is named',
               'one line saying why the page is being sent'],
      scaffold=['Credit number: ____________   advised on: ____________',
                'Buyer name, exactly as the credit has it: ____________',
                'Buyer address, exactly as the credit has it: ____________',
                'Last day for sending the goods: ____________',
                'Papers asked for: ____________ , ____________ , '
                '____________',
                'Please have every paper made with these words on it.'],
      model=['Credit number DC-4471, advised to you on 4 November.',
             'Buyer name, exactly as the credit has it: Shaawa Trading '
             'Company.',
             'Buyer address, exactly as the credit has it: 14 Baron '
             'Street, Aleppo.',
             'Last day for sending the goods: 28 November.',
             'Papers asked for: bill of lading, bill for the goods, '
             'insurance certificate.',
             'Please have every paper made with these words on it. One '
             'letter different will stop the payment.'],
      fig=F.mini_table('WHAT THE PAGE STOPS, AND WHERE',
          ['Without the page', 'With the page'],
          [['a name written differently', 'the office copies the credit name'],
           ['goods sent after the last day', 'the office has the last day'],
           ['a paper nobody made', 'the list is in front of him'],
           ['a telephone call to the buyer', 'no call is needed at all']],
          highlight=[3]),
      fig_cap='Four differences, four prevented. The page costs four '
              'minutes and saves four calls.',
      checklist=['I copied the name letter for letter.',
                 'I copied the address line for line.',
                 'I wrote the last day as a date.',
                 'I named every paper as the credit names it.',
                 'I said in one line why the page was being sent.']),

 dict(title='A file note about a difference',
      genre='file note',
      point='A note about a difference records two lines of writing and one '
            'answer, and contains no opinion from the officer.',
      rubric='Write the file note for the name that was written differently: '
             'what the credit says, what the document says, who was asked, '
             'and what he answered.',
      how='Write the two lines word for word. Write the answer in the buyer '
          'own words, with the day and the time of the call.',
      prompts=['what the credit says, word for word',
               'what the document says, word for word',
               'who was telephoned, and when',
               'what he answered, in his words',
               'what happens next, and by which day'],
      scaffold=['The credit says: ____________',
                'The bill of lading says: ____________',
                'Telephoned: ____________ on ____________ at ____________',
                'He said: ____________',
                'Next: ____________ by ____________'],
      model=['The credit says: Shaawa Trading Company.',
             'The bill of lading says: Shawa Trading Company.',
             'Telephoned: Mr Shawa, the applicant, on 10 November at '
             '09:40.',
             'He said: that is my company, take the documents as they '
             'are.',
             'Next: documents passed for payment by 13 November.'],
      fig=F.contrast('TWO WAYS TO WRITE THE SAME NOTE',
          'a note that works', ['the credit words, exactly',
                                'the document words, exactly',
                                'who was asked, with the time',
                                'his answer in his own words'],
          'a note that does not', ['a small spelling difference',
                                   'nothing serious in my view',
                                   'the customer was happy',
                                   'passed for payment'],
          'Somebody reading this in a year can still check it.',
          'Nobody reading this in a year knows what was wrong.'),
      fig_cap='The same difference, written twice. Only one of these notes '
              'can be checked by a stranger.',
      checklist=['I wrote both lines word for word.',
                 'I did not shorten or tidy either of them.',
                 'I named who was asked, with the day and the time.',
                 'I wrote his answer in his own words.',
                 'I gave no opinion about whether it mattered.']),

 dict(title='A letter to the buyer, before the five days end',
      genre='customer letter',
      point='A letter that goes out before the due day gives the buyer a '
            'decision to make; one that goes out after it gives him '
            'nothing.',
      rubric='Write the letter to the buyer: the credit number, the two '
             'lines, the decision that is his to make, and the day you need '
             'the answer by.',
      how='One opening line, then facts. Ask for a decision, not an '
          'opinion, and name the day you need it by.',
      prompts=['the credit number and the day the papers came in',
               'what the credit says and what the document says',
               'the decision that is his, in one sentence',
               'the day you need the answer by',
               'what you will do with either answer'],
      scaffold=['Further to the documents presented under credit '
                '____________ on ____________ .',
                'The credit asks for: ____________',
                'The document presented says: ____________',
                'Only you can decide whether ____________ .',
                'We need your answer by ____________ .',
                'If you ____________ , we will ____________ .'],
      model=['Further to the documents presented under credit DC-4471 on '
             '8 November.',
             'The credit asks for: Shaawa Trading Company.',
             'The document presented says: Shawa Trading Company.',
             'Only you can decide whether to take the documents with that '
             'spelling.',
             'We need your answer by 13 November.',
             'If you take them, we will pass them for payment the same '
             'day. If you do not, we will return them and tell the '
             'seller.'],
      fig=F.phrase_box('A LETTER THAT ASKS FOR A DECISION',
          [('opening, with the number and the day',
            ['Further to the documents presented under credit DC-4471 on '
             '8 November.']),
           ('the two lines, with no comment',
            ['The credit asks for: …', 'The document presented says: …']),
           ('the decision, named as his',
            ['Only you can decide whether to take the documents.']),
           ('the day, and both answers',
            ['We need your answer by 13 November.',
             'If you take them, we will pass them the same day.'])],
          note='Four parts. A letter with three of them comes back as a '
               'question instead of an answer.'),
      fig_cap='Four parts of a letter that asks for a decision. The fourth '
              'part is the one that saves a week.',
      checklist=['I gave the credit number and the day the papers came in.',
                 'I wrote both lines with no comment between them.',
                 'I said the decision was his, not mine.',
                 'I named the day I need the answer by.',
                 'I said what I would do with either answer.']),
],
cases_intro='Three situations from one quarter on a trade desk. Work in '
            'threes: two argue it out and one holds the credit and reads '
            'back, word for word, what it actually says. Ten minutes each '
            'for the first two, fifteen for the third.',
cases=[
 dict(title='The page that was never sent', tier='B',
      who=['Delal Osman'],
      point='A difference that could have been prevented at stage two costs '
            'four times as much at stage four.',
      situation=['A credit was advised to a seller in Mersin five weeks '
                 'ago. Nobody sent him the one page with the exact name, '
                 'the exact address and the last day for sending the goods. '
                 'The officer who usually sends it was on leave, and nobody '
                 'else knew it was a habit rather than a rule.',
                 'The documents were presented yesterday. The buyer name is '
                 'written two ways in three papers. One of the papers the '
                 'credit asked for was never made at all. The bill for the '
                 'goods is for an amount that does not agree with the bill '
                 'of lading. Three differences, and the buyer has to be '
                 'telephoned about all three.'],
      facts=['The credit was advised five weeks ago.',
             'The one page was never sent to the seller.',
             'Three differences were found at the presentation.',
             'The officer who sends the page was on leave.'],
      question='What do you do today, and what do you change so that it '
               'does not happen in the next quarter?',
      questions=['What has to happen today, in which order, and who makes '
                 'each telephone call?',
                 'Which of the three differences would the one page have '
                 'prevented?',
                 'The habit lived in one officer head. Say in your own '
                 'words how you would make it a step instead.'],
      how='In threes. Ten minutes. One is the officer, one the desk head, '
          'one holds the credit and reads out exactly what it asks for.',
      ask='Say the first telephone call out loud, in one sentence.',
      words=['the applicant', 'the advising bank', 'the presentation',
             'the discrepancy'],
      language=[['Naming what happened without blaming',
                 ['The page was not sent, and three differences came from '
                  'that.',
                  'It was a habit and not a step, so it went on leave with '
                  'her.']],
                ['Doing today first',
                 ['I write the three differences out, word for word.',
                  'Then I telephone the applicant and read him all three.']],
                ['Making it a step',
                 ['The page goes out on the day the credit is advised.',
                  'The file is not closed at stage two until it has gone.']]]),

 dict(title='The last day that had already passed', tier='B',
      who=['Delal Osman', 'Araxi Boghossian'],
      point='Some differences can be answered by the buyer and some cannot '
            'be mended at all, and knowing which is which is the officer '
            'first job.',
      situation=['The credit says the goods must be sent by 28 November. '
                 'The bill of lading says they were sent on 2 December. The '
                 'seller has telephoned twice to say that the ship was late '
                 'leaving and that this is not his fault, which may well be '
                 'true and does not change the paper.',
                 'The buyer wants the goods badly; they are for a '
                 'contract of his own that starts in January. He has asked '
                 'you on the telephone whether you can simply pass the '
                 'documents, since everybody knows what happened and the '
                 'goods are on the water.'],
      facts=['The credit says sent by 28 November.',
             'The bill of lading says 2 December.',
             'The seller says the ship left late.',
             'The buyer wants the goods for a January contract.'],
      question='What can the buyer decide here, what can he not decide, and '
               'what do you say to him on the telephone?',
      questions=['Write the two lines you would put on the file, word for '
                 'word.',
                 'What exactly is the buyer being asked to decide, and what '
                 'is not his to decide?',
                 'He asks you to pass them because everybody knows what '
                 'happened. Answer him in your own words.'],
      how='In threes. Ten minutes. One is the buyer on the telephone, one '
          'the officer, one reads the credit line aloud whenever either of '
          'them guesses at it.',
      ask='Say the sentence that tells him what is his to decide.',
      words=['the documentary credit', 'the shipping documents',
             'to honour', 'the discrepancy'],
      language=[['Putting the two lines side by side',
                 ['The credit says sent by 28 November.',
                  'The bill of lading says 2 December.']],
                ['Naming the decision that is his',
                 ['You can tell us to take the documents as they are.',
                  'Nobody else can tell us that for you.']],
                ['Naming what is not his',
                 ['I cannot write that the date is different from what it '
                  'says.',
                  'What everybody knows is not on the paper, so I cannot '
                  'use it.']]]),

 dict(title='The buyer who cannot be reached', tier='C',
      who=['Delal Osman', 'Mazen Dib'],
      point='When a due day is coming and the only person who can answer is '
            'not answering, the officer job is to record, to try again in a '
            'named way, and to tell the people who are waiting.',
      situation=['Documents were presented on the eighth. Two differences '
                 'were found on the ninth and both are the buyer to answer. '
                 'It is now the twelfth. The five banking days end '
                 'tomorrow, the thirteenth. The buyer mobile telephone is '
                 'switched off, his office says he is travelling, and the '
                 'second number on the file belongs to somebody who left '
                 'the company last year.',
                 'The seller bank has written twice, politely and then less '
                 'politely, asking what is happening. The branch manager '
                 'knows the buyer family and has offered to telephone a '
                 'cousin who may know where he is. Your desk head is on '
                 'leave and you have been on this desk longer than anybody '
                 'else here today.'],
      facts=['Presented the eighth; five days end the thirteenth.',
             'Two differences, both for the buyer to answer.',
             'The buyer telephone is off and his office says travelling.',
             'The second number on the file is out of date.'],
      question='What do you do before the end of tomorrow, in what order, '
               'and what goes on the file?',
      questions=['Write the three things you do today, with a time against '
                 'each.',
                 'What do you write to the seller bank today, and what do '
                 'you not write?',
                 'The manager offers to ring a cousin. Say what you think '
                 'about that in your own words, and what you would want '
                 'written down afterwards.'],
      how='In threes. Fifteen minutes. One is the officer, one the manager, '
          'one keeps the clock and says the time aloud every three minutes.',
      ask='Say the line you would write to the seller bank this morning.',
      words=['the presentation', 'the discrepancy', 'to honour',
             'the issuing bank'],
      language=[['Recording what you tried',
                 ['Telephoned the mobile at 09:10 and at 11:40, switched '
                  'off.',
                  'His office says he is travelling and gave no date.']],
                ['Writing to the other bank without promising',
                 ['Two differences were found on the ninth and the '
                  'applicant has been asked.',
                  'We will write again tomorrow, the thirteenth, whatever '
                  'the answer is.']],
                ['Keeping a private route out of the file',
                 ['A cousin is not the applicant, and a cousin answer is '
                  'not an answer.',
                  'Whatever anybody is told by telephone, the answer we use '
                  'is the one he gives us.']]]),
],
review_intro='Six items. Four are drills and two are the work itself. The '
             'two readings of a credit, side by side, are what this unit is '
             'for, so give them the time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say why the other term was only '
             'a near miss.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='The bank that writes the promise.  →  issuing bank',
      bank=['the documentary credit', 'the applicant', 'the issuing bank',
            'the advising bank', 'the shipping documents',
            'the presentation', 'to honour', 'the discrepancy'],
      bank_head='The eight terms',
      pics=['openform', 'person', 'vaultdoor', 'attachment'],
      pairs=[['A bank promise that breaks a circle of no trust is a '
              '____________ .', 'documentary credit'],
             ['The buyer who asks for it is the ____________ .',
              'applicant'],
             ['The bank that writes the promise is the ____________ .',
              'issuing bank'],
             ['The bank that tells the seller it is real is the '
              '____________ .', 'advising bank'],
             ['The bill of lading and the insurance paper are the '
              '____________ .', 'shipping documents'],
             ['The moment the papers reach a bank is the ____________ .',
              'presentation'],
             ['When the papers match, the bank is ready to ____________ .',
              'honour'],
             ['A line that does not match the credit is a ____________ .',
              'discrepancy']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the documentary credit', 'openform'),
           ('the applicant', 'person'),
           ('the issuing bank', 'vaultdoor'),
           ('the advising bank', 'counterdesk'),
           ('the shipping documents', 'parcel'),
           ('the presentation', 'attachment'),
           ('to honour', 'banknote'),
           ('the discrepancy', 'balance')], cols=4,
          note='Cover the words and say them from the pictures.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase, with its '
              'article.'),

 dict(title='Four stages, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the '
             'sentence that belongs to a credit, and say which stage it is.',
      how='Your teacher reads each pair twice, at normal speed. Do not look '
          'at the page while you listen.',
      example='a) The credit is issued first.   b) The goods are issued '
              'first.  →  a',
      bank=['stage one', 'stage two', 'stage three', 'stage four'],
      bank_head='Which stage',
      pics=['openform', 'counterdesk', 'parcel', 'banknote'],
      pairs=[['a) The credit is issued by the buyer bank.   b) The credit '
              'is issued by the seller bank.', 'a'],
             ['a) It is then advised to the buyer.   b) It is then advised '
              'to the seller.', 'b'],
             ['a) Once the goods have been sent, the papers are made.   b) '
              'Once the papers are made, the goods are sent.', 'a'],
             ['a) Only when they match the credit is it honoured.   b) '
              'Only when it is honoured do they match the credit.', 'a']],
      fig=F.contrast('TWO SENTENCES, ONE OF THEM BACKWARDS',
          'what a credit does', ['the buyer bank issues it',
                                 'the seller is told it is real',
                                 'goods first, then papers',
                                 'match first, then money'],
          'what nothing does', ['the seller bank issues it',
                                'the buyer is told it is real',
                                'papers first, then goods',
                                'money first, then match'],
          'Every line on this side can be said as a passive sentence.',
          'Every line on this side sounds right and is the wrong way '
          'round.'),
      fig_cap='Eight sentences, four of them backwards. The backwards ones '
              'are the ones that sound easier.'),

 dict(title='Four credit lines, cold', skill='reading', kind='short',
      rubric='Read each line from a credit as it stands, then say which '
             'stage it belongs to, who is waiting on it, and why.',
      how='One sentence each. Name the stage, then name the person '
          'waiting.',
      example='Advised to the seller on 4 November.  →  stage two, the '
              'buyer is waiting',
      bank=['stage one, the seller waits', 'stage two, the buyer waits',
            'stage three, the papers are made',
            'stage four, everybody waits'],
      bank_head='Stage and person',
      pics=['openform', 'counterdesk', 'parcel', 'banknote'],
      pairs=[['Issued this day, in favour of the seller named below.',
              'stage one, the seller waits'],
             ['Advised to the seller on 4 November.',
              'stage two, the buyer waits'],
             ['Bill of lading dated 2 December, three sets.',
              'stage three, the papers are made'],
             ['Documents presented 8 December; checking in hand.',
              'stage four, everybody waits']],
      fig=F.form_annotated('ONE CREDIT, FOUR LINES, FOUR STAGES',
          'the same file, read down the page',
          [['stage one', 'Issued this day, in favour of the seller named '
                         'below'],
           ['stage two', 'Advised to the seller on 4 November'],
           ['stage three', 'Bill of lading dated 2 December, three sets'],
           ['stage four', 'Documents presented 8 December; checking in '
                          'hand']],
          callouts=[(1, 'From here the seller can load.'),
                    (3, 'From here the five banking days are counted.')],
          note='Four lines, and the file tells you where it is standing '
               'without anybody explaining it.'),
      fig_cap='A credit file read down the page. The two callouts are the '
              'two days worth writing on the cover.'),

 dict(title='Sequence and the passive, under pressure', skill='grammar',
      kind='short',
      rubric='Rewrite each sentence with the sequence word given, and say '
             'which stage you have just named.',
      how='Say the correction aloud, then name the stage. Keep the passive.',
      example='The bank issues the credit. (first)  →  First the credit is '
              'issued.',
      bank=['first', 'it is then', 'once', 'only when'],
      bank_head='Four frames',
      pics=['openform', 'counterdesk', 'parcel', 'banknote'],
      pairs=[['The bank issues the credit. (first)',
              'First the credit is issued'],
             ['A second bank advises the seller. (it is then)',
              'It is then advised to the seller'],
             ['They send the goods, and then the papers come in. (once)',
              'Once the goods have been sent, the papers come in'],
             ['They match the credit, so the bank pays. (only when)',
              'Only when they match the credit is it honoured']],
      fig=F.mini_table('THE FOUR FRAMES AND WHAT EACH ONE DOES',
          ['The frame', 'What it tells the reader'],
          [['first', 'this is the beginning, and nothing came before it'],
           ['it is then', 'this follows, and it follows that one thing'],
           ['once', 'this cannot start until that has finished'],
           ['only when', 'this is a condition, and the words turn round']],
          highlight=[3]),
      fig_cap='Four frames, four jobs. The fourth is the one that turns the '
              'words round, and it is the one examiners listen for.'),

 dict(title='Walk a credit in both directions', skill='speaking',
      rubric='In pairs: walk a credit forwards in four sentences, then '
             'backwards from the money to the buyer, naming the stage each '
             'time.',
      how='Four minutes. Forwards first, then backwards. Your partner stops '
          'you whenever a stage is missed or said out of order.',
      model=['First the credit is issued, at the buyer request.',
             'It is then advised to the seller by a bank near him.',
             'Once the goods have been sent, the documents are presented.',
             'Only when they match the credit is it honoured.',
             'Backwards: it was honoured because they matched; they were '
             'presented because the goods had gone; the goods went because '
             'the credit had been advised; it was advised because the buyer '
             'asked for it.'],
      checklist=['all four stages, in order, forwards',
                 'all four stages backwards, with because',
                 'the passive kept in every sentence',
                 'only when said with the words turned round',
                 'the person waiting named at least twice'],
      fig=F.step_sequence('WALKING A CREDIT BOTH WAYS',
          ['forwards: first, it is then, once, only when',
           'name the person waiting at each stage',
           'turn round and start from the money',
           'say because at every step on the way back',
           'stop if you have skipped a stage, and start again'],
          stop_points=[3],
          note='The stop point is the turn. Going backwards is what proves '
               'you know the order rather than the song.'),
      fig_cap='Five moves, four minutes. Backwards is harder and worth '
              'twice as much.'),

 dict(title='The one page, from memory', skill='writing',
      rubric='Write the stage two page for a credit you have in front of '
             'you, from memory, in five lines.',
      how='Five lines and no sentences about attention. Copy the name and '
          'the address letter for letter from the credit.',
      model=['Credit DC-5120, advised to you on 2 December.',
             'Buyer name, exactly as the credit has it: Haddad and Sons '
             'Trading.',
             'Buyer address, exactly as the credit has it: 9 Tilal Street, '
             'Homs.',
             'Last day for sending the goods: 20 December.',
             'Papers asked for: bill of lading, bill for the goods, '
             'insurance certificate, certificate of origin.'],
      checklist=['the credit number and the day it was advised',
                 'the name copied letter for letter',
                 'the address copied line for line',
                 'the last day written as a date',
                 'every paper named as the credit names it'],
      fig=F.mini_table('WHAT EACH LINE OF THE PAGE PREVENTS',
          ['The line', 'The difference it prevents'],
          [['the name, letter for letter', 'a name written two ways'],
           ['the address, line for line', 'an address that does not match'],
           ['the last day, as a date', 'goods sent one day too late'],
           ['the list of papers', 'a paper nobody made at all']],
          highlight=[2]),
      fig_cap='Four lines, four differences prevented. The third one is the '
              'difference nobody can mend afterwards.'),
],

phrase_note='Four groups. The first two are the unit; the last two are what '
            'you say when a paper does not match and when somebody wants '
            'you to decide something that is not yours to decide.',
phrases=[['The four stages',
          ['First the credit is issued, at the buyer request.',
           'It is then advised to the seller.',
           'Once the goods have been sent, the documents are presented.',
           'Only when they match the credit is it honoured.']],
         ['Saying where a file is standing',
          ['The file is at stage two; the seller can load.',
           'Presented on the eighth; three banking days are left.',
           'Nothing is due on this one until the papers come.']],
         ['When a paper does not match',
          ['The credit says one thing and the document says another.',
           'I will read you both lines, word for word.',
           'Only you can tell us to take the documents as they are.']],
         ['When it is not yours to decide',
          ['I cannot write that the date is different from what it says.',
           'I will put your answer on the file in your own words.',
           'Whatever you decide, I will write to the other bank tomorrow.']]],
phrase_fig_title='THIRTEEN SENTENCES',
phrase_fig_cap='Thirteen sentences. The last group is the one to learn by '
               'heart, because it is the one you will need with somebody '
               'who is in a hurry and not unreasonable.',

fluency=dict(title='A credit in sixty seconds',
    rubric='Say a whole credit aloud, all four stages and the person '
           'waiting at each, in sixty seconds.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All four stages every time.',
    point='You can walk a credit at the speed of a real handover.',
    content=['First the credit is issued, at the buyer request; the seller '
             'is waiting for news.',
             'It is then advised to him by a bank near him; now the buyer '
             'waits.',
             'Once the goods have been sent, the papers are made by people '
             'who are not bankers.',
             'The documents are presented, and five banking days of '
             'checking start that day.',
             'Only when they match the credit is it honoured.',
             'If one line does not match, the buyer is telephoned, because '
             'only he can answer.'],
    words=['the documentary credit', 'the applicant', 'the issuing bank',
           'the presentation', 'to honour', 'the discrepancy'],
    icons=['openform', 'counterdesk', 'parcel', 'banknote'],
    ask='Which stage fell out first when you had only sixty seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='THE CREDIT, STEP BY STEP, ON ONE PAGE',
end_fig_steps=['A credit is a bank promise that lets two companies trade '
               'without trusting each other.',
               'The promise is about paper. Nobody at either bank has seen '
               'the goods, or ever will.',
               'First the credit is issued. It is then advised. Once the '
               'goods have gone, the papers are presented.',
               'Only when they match the credit is it honoured. The words '
               'turn round, and so does the money.',
               'Five banking days of checking, counted from the '
               'presentation and not from the ship.',
               'A difference is not a refusal. It is a question, and only '
               'the buyer may answer it.',
               'Most differences are born at stage three and prevented at '
               'stage two, by one page and four minutes.'],
end_fig_cap='The whole of Unit 6 on one page.',
end_fig_note='Seven lines. The fifth settles most arguments with customers, '
             'and the last is the one that empties your afternoon.',
p10_ask='Which of the seven lines would change the next credit file you '
        'open?',
p10_recap=['You can walk a documentary credit in either direction and name '
           'the stage, in the passive, with first, then, once and only '
           'when.',
           'You can say who is waiting at every stage, and make the one '
           'telephone call that stage needs.',
           'You can record a difference word for word and ask the one '
           'person who is allowed to answer it.'],
)
