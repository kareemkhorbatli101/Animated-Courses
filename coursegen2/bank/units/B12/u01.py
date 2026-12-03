# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=1,
level='B1.2',
allow=['certified', 'declaration', 'expiry', 'indirect', 'signatory'],
title='Taking the File',
strap='CEFR B1.2  ·  Grammar: indirect questions  '
      '·  The questions you must ask, asked so that nobody minds answering',
threads={'domain': ['the file', 'the checklist', 'the identity document',
                    'the proof of address'],
         'function': ['asking a required question', 'explaining why you ask',
                      'checking a document']},
can_do=['ask a required question without sounding as if I suspect anybody',
        'explain in one sentence why the bank has to ask',
        'check a document against the checklist and name what is missing',
        'find out who is entitled to sign, before the account is used',
        'see a file as something the next officer has to be able to read'],
recycles='Book 1, Unit 7, where a customer brought the papers to the window. '
         'Now you are the officer who takes them and builds the file.',
prepares='Unit 2, where the hardest question in the file gets asked: where '
         'the money came from.',

warm=['You have to ask a customer for a document he has already brought '
      'twice. How do you ask?',
      'A customer says: why do you need all this? You have one sentence. '
      'What is in it?',
      'A file has every document in it and the bank still cannot act on an '
      'instruction. What could be missing?'],
warm_fig=F.mini_table('FOUR QUESTIONS EVERY FILE ANSWERS',
    ['The question', 'What answers it'],
    [['Who is this person?', 'the identity document'],
     ['Where can we reach them?', 'the proof of address'],
     ['Who may give us instructions?', 'the authorised signatory'],
     ['What have they told us themselves?', 'the declaration']],
    highlight=[2]),
warm_fig_cap='Four questions. The third is the one most files answer badly, '
             'and it is the one that stops a payment two years later.',
warm_fig_alt='A file is not a pile of paper. It is four answers, each with a '
             'document behind it.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE OFFICER’S DESK',
    [('the file', 'kycfolder'), ('the checklist', 'openform'),
     ('the identity document', 'civilextract'),
     ('the proof of address', 'house'),
     ('the declaration', 'signature')], cols=5,
    note='Five words. By the end of this unit you will take a whole file '
         'with them.'),
warm_fig2_cap='The words of the desk, before the money.',

preview_intro='Eight terms carry this unit. Read each one aloud, then read '
              'the example. The example is the sentence you will say to a '
              'customer, so say it as you would say it to them.',
set=[
 dict(term='the file', pos='noun', thread='domain',
      definition='everything the bank holds about one customer, in one place',
      example='The file is what the next officer reads when you are not there.',
      collocation='to open a file  ·  to complete a file', recycle=[2, 7, 10]),
 dict(term='the checklist', pos='noun', thread='domain',
      definition='the list of what a complete file must contain',
      example='Work down the checklist in front of the customer, not afterwards.',
      collocation='on the checklist  ·  to work through a checklist', recycle=[5, 10]),
 dict(term='the identity document', pos='noun', thread='domain',
      definition='an official paper that shows who somebody is',
      example='An identity document with an expiry date in the past is not an identity document.',
      collocation='a valid identity document  ·  to sight a document', recycle=[4]),
 dict(term='the proof of address', pos='noun', thread='domain',
      definition='a paper showing where the customer can actually be reached',
      example='A proof of address is not where he was born. It is where a letter arrives.',
      collocation='to provide proof of address', recycle=[9]),
 dict(term='the authorised signatory', pos='noun', thread='domain',
      definition='the person entitled to give the bank instructions on an account',
      example='The person in front of you and the authorised signatory are not always the same person.',
      collocation='the sole signatory  ·  to add a signatory', recycle=[3, 6, 10]),
 dict(term='the declaration', pos='noun', thread='domain',
      definition='a statement the customer signs, in their own words',
      example='A declaration is the customer speaking, so do not write it for them.',
      collocation='to sign a declaration  ·  a signed declaration', recycle=[2, 8]),
 dict(term='the certified copy', pos='noun', thread='domain',
      definition='a copy that somebody official has confirmed matches the original',
      example='A certified copy carries a stamp and a date. A photocopy carries neither.',
      collocation='a certified copy of  ·  to certify a copy', recycle=[4]),
 dict(term='the expiry date', pos='noun', thread='domain',
      definition='the date after which a document no longer proves anything',
      example='Write the expiry date on the checklist, because in a year somebody will need it.',
      collocation='the expiry date  ·  to expire', recycle=[7]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF THE FILE',
    [('the file', 'everything, in one place'),
     ('the checklist', 'what complete means'),
     ('the identity document', 'who this person is'),
     ('the proof of address', 'where a letter arrives'),
     ('the authorised signatory', 'who may instruct us'),
     ('the declaration', 'the customer, in their words'),
     ('the certified copy', 'a stamp and a date'),
     ('the expiry date', 'when it stops proving')]),
set_fig_title='THE EIGHT WORDS OF THE FILE',
set_fig_cap='Six documents and two ideas. The two ideas are what make the '
            'documents worth holding.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud.',
    pairs=[['the file', 'everything about one customer, in one place'],
           ['the checklist', 'the list of what complete means'],
           ['the proof of address', 'where a letter would arrive'],
           ['the authorised signatory', 'who may instruct the bank'],
           ['the certified copy', 'a copy with a stamp and a date'],
           ['the expiry date', 'when a document stops proving anything']]),
p1_ask='Which of the eight is a document, and which is a fact about a document?',
p1_icons=['kycfolder', 'openform', 'signature', 'calendar'],
p1_recap=['Six documents: the file, the checklist, the identity document, the '
          'proof of address, the declaration, the certified copy.',
          'Two ideas that decide whether the documents are any use: who may '
          'sign, and when a paper stops proving anything.'],

receptive=[
 dict(term='to sight a document', definition='to see the original with your own eyes',
      example='Sight the original, then take the copy. In that order.'),
 dict(term='a photocopy', definition='a copy with nothing official on it',
      example='A photocopy is a picture of a document, not a document.'),
 dict(term='the original', definition='the document itself, not a copy of it',
      example='Ask for the original once, look at it, and give it straight back.'),
 dict(term='a reference', definition='a written statement from somebody who knows the customer',
      example='A reference is useful and it is not proof of anything on the checklist.'),
 dict(term='the mandate', definition='the written instruction saying who may act on an account',
      example='The mandate is where the signatory is recorded, and it is the page nobody reads.'),
 dict(term='the mukhtar', definition='the local official who confirms residence in Syria',
      example='Many proofs of address in Syria carry a mukhtar stamp, and the stamp is the proof.'),
 dict(term='to verify', definition='to check something against a source, not against a memory',
      example='Verify the address against the paper, not against what the customer said.'),
 dict(term='an outstanding item', definition='something still missing from a file',
      example='Write the outstanding items on the checklist and give the customer a copy.'),
 dict(term='to complete a file', definition='to get every item on the checklist in and recorded',
      example='A file is complete when the checklist is, not when the customer has gone.'),
 dict(term='a tax number', definition='the number the tax authority knows a business by',
      example='A company file needs a tax number; a personal file usually does not.'),
],
p2_ask='Which three of these ten words are about a copy rather than an original?',
p2_recap=['Eight terms you can now use, from the file to the expiry date.',
          'Ten more you can recognise, from sighting an original to listing an '
          'outstanding item.'],

g_point='indirect questions, for the questions you have to ask',
g_source='Barada Bank, account opening procedure, section 2',
g_rule=['A direct question is short and it can sound like an accusation: '
        'Where do you live?',
        'An indirect question wraps it in an opener: Could you tell me where '
        'you live?',
        'After the opener, the word order is a statement. Not where do you '
        'live, but where you live.',
        'There is no do or does inside: Could you tell me where he works? '
        'Not where does he work.',
        'Yes or no questions take if or whether: Could you tell me if the '
        'account is in one name?'],
g_fig=('THE SAME QUESTION, TWO WAYS', 'DIRECT, AND IT SOUNDS LIKE A CHECK',
       ['Where do you live?',
        'Who signs on this account?',
        'Why do you want the account?',
        'Is this your only address?'],
       'INDIRECT, AND IT SOUNDS LIKE A PROCEDURE',
       ['Could you tell me where you live?',
        'May I ask who signs on the account?',
        'Could you tell me what the account is for?',
        'Can I just check whether this is your only address?'],
       'the question is required either way',
       'and this is the column people answer'),
g_fig_cap='The right-hand column is longer by three words and it gets the '
          'answer first time. The question itself has not changed.',
g_mnemonic_title='OPEN, THEN STATE',
g_mnemonic=[('Could you tell me …', 'the everyday opener',
             'Could you tell me where the company is registered?', 'openform'),
            ('Would you mind telling me …', 'the careful opener',
             'Would you mind telling me who else signs?', 'person'),
            ('May I ask …', 'the opener for a required question',
             'May I ask what the account will be used for?', 'speech'),
            ('Can I just check …', 'the opener for something in the file',
             'Can I just check whether this address is current?', 'tick')],
g_mnemonic_cap='Four openers. The third is the one to use when the answer is '
               'not optional, because it says so without saying so.',
g_mnemonic_note='Open, then state. The opener is a question; everything after '
                'it is a statement. Learners who keep the question inside get '
                'Could you tell me where do you live, which nobody says.',
g_tasks=[
 dict(kind='order', rubric='Put the words in order to make the indirect question.',
      example='live / where / tell / you / me / could / you  →  Could you tell me where you live?',
      how='The opener is a question. What follows it is a statement.',
      pairs=[['live / where / tell / you / me / could / you',
              'Could you tell me where you live?'],
             ['signs / ask / who / may / I',
              'May I ask who signs?'],
             ['the / for / is / account / what / me / tell / you / could',
              'Could you tell me what the account is for?'],
             ['check / the / if / I / is / can / current / address / just',
              'Can I just check if the address is current?'],
             ['telling / mind / me / would / your / you / is / number / what / tax',
              'Would you mind telling me what your tax number is?'],
             ['card / ask / about / the / may / I / date / on / the',
              'May I ask about the date on the card?']]),
 dict(kind='gap', rubric='Write the missing word. Each sentence is an indirect question.',
      example='Could you tell me where he ____________ ?  (work)  →  works',
      how='No do and no does inside. The verb carries the ending itself.',
      pairs=[['Could you tell me where he ____________ ?  (work)', 'works'],
             ['May I ask who ____________ on the account?  (sign)', 'signs'],
             ['Can I just check ____________ this is your only address?', 'whether'],
             ['Would you mind telling me what the account ____________ for?  (be)',
              'is'],
             ['Could you tell me ____________ the copy was certified?  (when)',
              'when'],
             ['May I ask ____________ the company is registered?  (where)',
              'where']]),
 dict(kind='choice', rubric='Choose the sentence a customer will answer, and say why.',
      example='a) Where do you live?   b) Could you tell me where you live?  →  b',
      pairs=[['a) Where do you live?   b) Could you tell me where you live?', 'b'],
             ['a) Could you tell me who signs?   b) Could you tell me who does sign?',
              'a'],
             ['a) Why do you want this?   b) May I ask what the account is for?',
              'b'],
             ['a) Can I just check whether the address is current?   '
              'b) Can I just check is the address current?', 'a'],
             ['a) Give me the original.   b) Could I see the original, just for a moment?',
              'b'],
             ['a) Would you mind telling me what your tax number is?   '
              'b) Would you mind telling me what is your tax number?', 'a']]),
 dict(kind='gap', rubric='Make the direct question indirect. Write the opener given.',
      example='Where is the company registered?  (Could you tell me)  →  Could you tell me where the company is registered?',
      pairs=[['Where is the company registered?  (Could you tell me)',
              'Could you tell me where the company is registered?'],
             ['Who else signs?  (May I ask)', 'May I ask who else signs?'],
             ['Is this address current?  (Can I just check)',
              'Can I just check whether this address is current?'],
             ['What does the company do?  (Would you mind telling me)',
              'Would you mind telling me what the company does?'],
             ['When did the card stop being valid?  (Could you tell me)',
              'Could you tell me when the card stopped being valid?'],
             ['Does your son live here too?  (May I ask)',
              'May I ask whether your son lives here too?']]),
],
p3_ask='Why does the opener make the question easier to answer, when the '
       'question itself has not changed?',
p3_icons=['openform', 'speech', 'person', 'tick'],
p3_recap=['An indirect question keeps the requirement and drops the edge.',
          'After the opener, statement order, no do and no does, and if or '
          'whether for a yes-or-no question.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The ____________ is what the next officer reads.  →  file',
      how='The eight terms are on the preview page.',
      pairs=[['The ____________ is what the next officer reads when you are away.',
              'file'],
             ['Work down the ____________ in front of the customer.', 'checklist'],
             ['An ____________ with a date in the past proves nothing.',
              'identity document'],
             ['A ____________ is where a letter arrives, not where he was born.',
              'proof of address'],
             ['The person in front of you may not be the ____________ .',
              'authorised signatory'],
             ['A ____________ is the customer speaking, so do not write it for them.',
              'declaration'],
             ['A ____________ carries a stamp and a date.', 'certified copy'],
             ['Write the ____________ on the checklist while you have the card.',
              'expiry date']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='file / checklist / declaration / warmly  —  warmly describes how, not a thing',
      pairs=[['identity document / proof of address / declaration / expiry date',
              'expiry date'],
             ['certified copy / photocopy / original / mukhtar', 'mukhtar'],
             ['to sight / to verify / to complete / outstanding', 'outstanding'],
             ['signatory / mandate / reference / tax number', 'reference']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to ____________ a file  →  open',
      pairs=[['to ____________ a file (to start one)', 'open'],
             ['to work through a ____________', 'checklist'],
             ['a ____________ identity document (not expired)', 'valid'],
             ['to provide proof of ____________', 'address'],
             ['the ____________ signatory (the only one)', 'sole'],
             ['to ____________ a declaration', 'sign']]),
 dict(kind='short', rubric='Answer about your own desk, in a few words.',
      example='Which item on your checklist is missing most often?  (the proof of address)',
      how='Answer about the files you actually take, in your own branch. '
          'Nobody marks this one.',
      pairs=[['Which item on your own checklist goes missing most often?',
              'your own answer'],
             ['Where is the signatory recorded in your bank?', 'on the mandate'],
             ['Who certifies a copy, where you work?', 'your own answer'],
             ['What do you do today with an expiry date?', 'your own answer']]),
 dict(kind='match', rubric='Match the document with the question it answers.',
      how='Say the whole sentence, not only the word.',
      example='who this person is  —  the identity document',
      pairs=[['who this person is', 'the identity document'],
             ['where a letter would arrive', 'the proof of address'],
             ['who may instruct the bank', 'the authorised signatory'],
             ['what the customer has told us', 'the declaration'],
             ['whether the copy can be relied on', 'the certified copy'],
             ['whether the paper still proves anything', 'the expiry date']]),
],
p4_ask='Which two items on the checklist would stop an instruction two years '
       'from now if you got them wrong today?',
p4_recap=['Five drills on the eight terms: the gap, the odd one out, the '
          'collocation, your own desk and the question each document answers.',
          'Say the whole sentence every time. A term on its own is not yet '
          'language you can use with a customer.'],

listen_intro='Three recordings. The first is a file taken well. The second '
             'is a copy that proved nothing. The third is a question nobody '
             'had asked.',
listening=[
 dict(title='Three questions that sound like four', genre='desk exchange',
      what='Delal taking a first file from Mrs Amin, and asking three '
           'required questions without once sounding like a check',
      speakers=['Delal Osman', 'Mrs Zahra Amin'],
      conv_lines=[['L', 'Could you tell me where you are living now?'],
                  ['R', 'In Mezzeh. I moved in March.'],
                  ['L', 'May I ask who else will sign on the account?'],
                  ['R', 'Only me. Is that a problem?'],
                  ['L', 'Not at all. I have to write down who may instruct us.'],
                  ['R', 'Then write only me.']],
      conv_note='Six turns. Two required questions, one explanation, and no '
                'moment where the customer feels doubted.',
      conv_cap='Two of the four file questions, asked and answered in half a minute.',
      fig=F.exchange('THE SAME TWO QUESTIONS, TURN BY TURN',
          'Delal', ['Could you tell me where you are living now?',
                    'May I ask who else will sign?',
                    'I have to write down who may instruct us.',
                    'Then I will record you as the sole signatory.'],
          'Mrs Amin', ['In Mezzeh. I moved in March.',
                       'Only me. Is that a problem?',
                       'Then write only me.',
                       'That is right.'],
          note='The explanation comes after the question, not before it. '
               'Before it, it sounds like an apology.'),
      fig_cap='Four turns each. The officer explains once, and only when asked.',
      script=[['Delal', 'Good morning, Mrs Amin. Please sit down.'],
              ['Mrs Amin', 'Good morning. I have brought the papers.'],
              ['Delal', 'Thank you. May I see your identity card first?'],
              ['Mrs Amin', 'Here. It is the new one.'],
              ['Delal', 'Thank you. I will take a copy and give it straight back.'],
              ['Mrs Amin', 'Of course.'],
              ['Delal', 'Could you tell me where you are living now?'],
              ['Mrs Amin', 'In Mezzeh, since March. The old address is on the card.'],
              ['Delal', 'That is why I asked. Do you have anything with the new one?'],
              ['Mrs Amin', 'I have an electricity bill. Is a bill enough?'],
              ['Delal', 'A bill in your name is enough. May I take a copy?'],
              ['Mrs Amin', 'Yes. Take whatever you need.'],
              ['Delal', 'May I ask who else will sign on the account?'],
              ['Mrs Amin', 'Only me. Is that a problem?'],
              ['Delal', 'Not at all. I have to write down who may instruct us.'],
              ['Mrs Amin', 'Then write only me.'],
              ['Delal', 'I will record you as the sole signatory.'],
              ['Mrs Amin', 'My son helps me with the bank sometimes.'],
              ['Delal', 'Then we should talk about that now, not in a year.'],
              ['Mrs Amin', 'Why now?'],
              ['Delal', 'Because if he is not recorded, we cannot take his word.'],
              ['Mrs Amin', 'He only carries the papers.'],
              ['Delal', 'That is fine. Carrying papers needs nothing.'],
              ['Mrs Amin', 'And if he wants to withdraw for me?'],
              ['Delal', 'Then he has to be added, and you both have to sign.'],
              ['Mrs Amin', 'I understand. Leave it as only me for now.'],
              ['Delal', 'I will. You can add him any morning.'],
              ['Mrs Amin', 'Good. What else do you need today?'],
              ['Delal', 'One declaration, in your own words, about the account.'],
              ['Mrs Amin', 'What do I write?'],
              ['Delal', 'What you will use it for. Your words, not mine.'],
              ['Mrs Amin', 'My pension, and money from my daughter.'],
              ['Delal', 'Then write exactly that. Short is better than long.'],
              ['Mrs Amin', 'And then the file is finished?'],
              ['Delal', 'Then the file is complete. I will give you the list.']],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the officer asks for first.',
          how='Think about the four questions in the warm-up. Decide, then listen.',
          example='She asks first for   a) the money   b) the card  →  b',
          bank=['the identity card', 'the address', 'the signatory',
                'the declaration'],
          bank_head='The order of a first file',
          pics=['civilextract', 'house', 'signature', 'openform'],
          pairs=[['Delal asks first for the   a) bill   b) card', 'b'],
                 ['Mrs Amin moved house in   a) March   b) May', 'a'],
                 ['The son will be added   a) today   b) not today', 'b']]),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that word.',
          example='Could you tell me ____________ you are living now?  →  where',
          pairs=[['Could you tell me ____________ you are living now?', 'where'],
                 ['I have an electricity ____________ .', 'bill'],
                 ['May I ask who else will ____________ on the account?', 'sign'],
                 ['I will record you as the sole authorised ____________ .',
                  'signatory'],
                 ['One ____________ , in your own words.', 'declaration'],
                 ['Then the file is ____________ .', 'complete']]),
       'post': dict(kind='short',
          rubric='Think, then answer in a few words.',
          example='Why does she ask about the address?  (the card is old)',
          pairs=[['Why did Delal ask where Mrs Amin lives, when it is on the card?',
                  'the card is out of date'],
                 ['Why raise the son now rather than in a year?',
                  'his word cannot be taken later'],
                 ['What does carrying the papers need?', 'nothing'],
                 ['Who writes the declaration?', 'the customer']])},
      point='A required question asked indirectly gets answered the first '
            'time, and the explanation comes after it, not before.'),

 dict(title='The copy that proved nothing', genre='operations exchange',
      what='Bassel sending a file back to Delal, and the difference between '
           'a certified copy and a photocopy',
      speakers=['Bassel Ayoub', 'Delal Osman'],
      conv_lines=[['L', 'The address copy has no stamp on it.'],
                  ['R', 'She brought the original. I saw it myself.'],
                  ['L', 'I believe you. The file cannot say that you did.'],
                  ['R', 'So I write that I sighted it?'],
                  ['L', 'You write it, you date it, and you sign it.'],
                  ['R', 'Then the copy is worth something.']],
      conv_note='Six turns. Nobody is accused of anything, and one line has '
                'to be added before the file can move.',
      conv_cap='A file sent back for one missing line.',
      fig=F.form_annotated('THE SAME COPY, TWICE',
          'what makes a copy worth holding',
          [['document', 'electricity bill, in the customer’s name'],
           ['copy', 'taken at the desk'],
           ['stamp or line', 'MISSING'],
           ['date', 'MISSING'],
           ['officer', 'MISSING']],
          callouts=[(2, 'Without this, the copy says nobody looked at '
                        'anything.'),
                    (4, 'A name here is how the file answers a question in '
                        'two years.')],
          note='Original sighted by D. Osman, 14 March. Nine words, and the '
               'copy becomes evidence.'),
      fig_cap='The copy is the same piece of paper either way. The three '
              'missing lines are what make it useful.',
      script=[['Bassel', 'Delal, I am sending the Amin file back.'],
              ['Delal', 'What is wrong with it?'],
              ['Bassel', 'The address copy has no stamp and no line on it.'],
              ['Delal', 'She brought the original. I saw it myself.'],
              ['Bassel', 'I believe you. The file cannot say that you did.'],
              ['Delal', 'So I write that I sighted the original?'],
              ['Bassel', 'You write it, you date it, and you sign it.'],
              ['Delal', 'That is nine words.'],
              ['Bassel', 'It is. And without them the copy proves nothing.'],
              ['Delal', 'Nobody is questioning her bill.'],
              ['Bassel', 'Not today. In two years nobody will remember today.'],
              ['Delal', 'Who would ask?'],
              ['Bassel', 'A check from head office, or a colleague next year.'],
              ['Delal', 'And a photocopy on its own?'],
              ['Bassel', 'A photocopy is a picture. It is not a document.'],
              ['Delal', 'Then why do we keep so many of them?'],
              ['Bassel', 'Because somebody took them and nobody wrote the line.'],
              ['Delal', 'How many files are like that?'],
              ['Bassel', 'I found eleven last month, all from the same desk.'],
              ['Delal', 'The same officer?'],
              ['Bassel', 'The same desk, three officers. So it is not a person.'],
              ['Delal', 'It is the checklist.'],
              ['Bassel', 'It is. The checklist has a box for the copy.'],
              ['Delal', 'And no box for who sighted the original.'],
              ['Bassel', 'Exactly. Write that in your note, not the eleven files.'],
              ['Delal', 'I will. Who changes the checklist?'],
              ['Bassel', 'Operations, with compliance. Send it to Mrs Tannous.'],
              ['Delal', 'And the Amin file today?'],
              ['Bassel', 'Add the line and date it today, not March.'],
              ['Delal', 'Why today?'],
              ['Bassel', 'Because today is when you are writing it.'],
              ['Delal', 'That is the whole rule, really.'],
              ['Bassel', 'It is. Write what happened, when it happened.'],
              ['Delal', 'And if I cannot remember the exact day?'],
              ['Bassel', 'Then write the day you are writing, and say so.'],
              ['Delal', 'That feels weaker than a date in March.'],
              ['Bassel', 'It is honest, and honest is what a reader needs.'],
              ['Delal', 'I will send the note to Mrs Tannous this morning.'],
              ['Bassel', 'Send me a copy, and I will add the seven I found.']],
      pre=dict(kind='choice',
          rubric='Listen for what is missing, not for who is at fault.',
          how='Count the lines that are missing from the copy.',
          example='The copy is missing   a) the stamp   b) the money  →  a',
          bank=['a stamp or a line', 'a date', 'an officer’s name',
                'a box on the checklist'],
          bank_head='Four things missing',
          pics=['signature', 'calendar', 'person', 'openform'],
          pairs=[['Bassel accuses Delal of something.   a) yes   b) no', 'b'],
                 ['The eleven files came from one officer.   a) yes   b) no', 'b'],
                 ['The note should name the checklist.   a) yes   b) no', 'a']]),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that word.',
          example='A photocopy is a ____________ .  →  picture',
          pairs=[['The address copy has no ____________ on it.', 'stamp'],
                 ['You write it, you date it, and you ____________ it.', 'sign'],
                 ['A photocopy is a ____________ .', 'picture'],
                 ['I found ____________ last month.', 'eleven'],
                 ['The same desk, three ____________ .', 'officers'],
                 ['Write what happened, ____________ it happened.', 'when']]),
       'post': dict(kind='short',
          rubric='Think, then answer in a few words.',
          example='What is the cause here?  (the checklist)',
          pairs=[['Why is the cause the checklist and not an officer?',
                  'three officers, one desk'],
                 ['Why must the line be dated today?',
                  'today is when it is written'],
                 ['What does a photocopy prove on its own?', 'nothing'],
                 ['Who should the note go to?', 'Mrs Tannous']])},
      point='A copy becomes evidence when somebody records that they saw the '
            'original, and dates it on the day they write it.'),

 dict(title='Who may actually instruct us', genre='compliance exchange',
      what='Nour Tannous and Delal on the question that is left out of most '
           'files, and what it costs a customer later',
      speakers=['Nour Tannous', 'Delal Osman'],
      conv_lines=[['L', 'Could you tell me who signs on the Haddad account?'],
                  ['R', 'The father. He opened it in 2019.'],
                  ['L', 'And the son who comes in every week?'],
                  ['R', 'He is not on the mandate.'],
                  ['L', 'Then we have been taking instructions from nobody.'],
                  ['R', 'We have. For fourteen months.']],
      conv_note='Six turns. The answer takes four seconds and the problem is '
                'fourteen months old.',
      conv_cap='One question nobody had asked, asked at last.',
      fig=F.mini_table('WHO MAY INSTRUCT US, AND WHO MAY NOT',
          ['The person', 'What they may do'],
          [['the authorised signatory', 'give instructions the bank acts on'],
           ['a person carrying papers', 'deliver and collect, nothing more'],
           ['a relative who is not recorded', 'nothing, however often they come'],
           ['a person added to the mandate', 'instruct, from the day both sign']],
          highlight=[2]),
      fig_cap='The third row is the one that fills a complaints register. '
              'The fourth row is the fix, and it takes one morning.',
      script=[['Nour', 'Delal, could you tell me who signs on the Haddad account?'],
              ['Delal', 'The father. He opened it in 2019.'],
              ['Nour', 'And the son who comes in every week?'],
              ['Delal', 'He is not on the mandate.'],
              ['Nour', 'Then we have been taking instructions from nobody.'],
              ['Delal', 'We have. For fourteen months, I think.'],
              ['Nour', 'How did that happen?'],
              ['Delal', 'He is known here. Everybody knows he is the son.'],
              ['Nour', 'Being known is not the same as being recorded.'],
              ['Delal', 'I see that now. What do we do?'],
              ['Nour', 'Today, nothing moves on that account without the father.'],
              ['Delal', 'He is eighty-one and he does not come in.'],
              ['Nour', 'Then we go to him, with the form, this week.'],
              ['Delal', 'And the instructions we have already acted on?'],
              ['Nour', 'They are recorded and we cannot unrecord them.'],
              ['Delal', 'So what goes in the note?'],
              ['Nour', 'What happened, how long, and what you are doing now.'],
              ['Delal', 'Do I name the son?'],
              ['Nour', 'You name the account and the gap. He did nothing wrong.'],
              ['Delal', 'Nor did I, really. The file was complete.'],
              ['Nour', 'The file was complete and it answered three questions.'],
              ['Delal', 'And not the fourth.'],
              ['Nour', 'Not the fourth. Which is the one that matters in a year.'],
              ['Delal', 'How many other files are like this?'],
              ['Nour', 'I would like you to tell me by Thursday.'],
              ['Delal', 'I can pull every account with one signatory.'],
              ['Nour', 'Start there. And every account where a relative calls.'],
              ['Delal', 'That is harder. Nobody records who telephoned.'],
              ['Nour', 'Then that is the second finding, and a bigger one.'],
              ['Delal', 'I will write both.'],
              ['Nour', 'Write both, and write what you want changed.'],
              ['Delal', 'Will the checklist actually be changed?'],
              ['Nour', 'If your note names the form, yes. If it names people, no.'],
              ['Delal', 'Then I will name the form.'],
              ['Nour', 'Good. Bring me the number of accounts on Thursday.'],
              ['Delal', 'And what do I tell the new officer today?'],
              ['Nour', 'That she was right, and that I have said so in writing.']],
      pre=dict(kind='choice',
          rubric='Before you listen, decide what being known in a branch is worth.',
          how='Answer from the warm-up, then listen and check.',
          example='Being known means   a) he may instruct   b) nothing  →  b',
          bank=['the mandate', 'the signatory', 'being known',
                'a recorded telephone call'],
          bank_head='What counts, and what does not',
          pics=['openform', 'signature', 'person', 'phone'],
          pairs=[['The son is on the mandate.   a) yes   b) no', 'b'],
                 ['The gap is fourteen months old.   a) yes   b) no', 'a'],
                 ['Delal names the son in her note.   a) yes   b) no', 'b']]),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that word.',
          example='He is not on the ____________ .  →  mandate',
          pairs=[['He is not on the ____________ .', 'mandate'],
                 ['Being known is not the same as being ____________ .',
                  'recorded'],
                 ['He is ____________ and he does not come in.', 'eighty-one'],
                 ['You name the account and the ____________ .', 'gap'],
                 ['The file was complete and it answered ____________ questions.',
                  'three'],
                 ['Nobody records who ____________ .', 'telephoned']]),
       'post': dict(kind='short',
          rubric='Think, then answer in a few words.',
          example='What is the first finding?  (one signatory, relatives instructing)',
          pairs=[['Why is the son not at fault?', 'he was never recorded'],
                 ['What must happen this week?', 'the father signs the form'],
                 ['Which finding is the bigger one?',
                  'nobody records who telephoned'],
                 ['What does a complete file not guarantee?',
                  'that the fourth question was asked']])},
      point='A file can hold every document on the checklist and still not '
            'say who the bank may take an instruction from.'),
],

read_intro='Three texts. The first is what a file is for. The second is why '
           'the manner of asking is not a courtesy. The third is a file that '
           'was complete and still failed.',
reading=[
 dict(title='What a file is for', genre='procedure note',
      source='Barada Bank, account opening procedure, section 2',
      source_tier='internal',
      point='A file exists so that somebody who was not there can act on it.',
      fig=F.step_sequence('FROM A CUSTOMER TO A COMPLETE FILE',
          ['the customer arrives, with some of the papers',
           'you sight the originals and record that you did',
           'you ask the four questions, in order',
           'the customer signs a declaration in their own words',
           'you list what is outstanding and give the customer a copy',
           'the file is checked by somebody else and released'],
          stop_points=[1, 4],
          note='Two stop points. The first is where evidence is created. '
               'The second is where the customer learns what is missing.'),
      fig_cap='Six steps. The file is complete at step six, not at step one.',
      text=['A file is not a drawer. It is a set of answers, and each answer '
            'has a document behind it. The bank asks four questions of every '
            'customer. Who is this person? Where can we reach them? Who may '
            'give us instructions? And what has the customer told us '
            'themselves? Every item on the checklist exists to answer one of '
            'those four.',
            'The first question is answered by an identity document. The '
            'document has to be valid on the day you look at it. An expiry '
            'date in the past does not prove who somebody is; it proves who '
            'they were. Write the expiry date on the checklist while the card '
            'is in your hand. In a year somebody will need it, and the card '
            'will not be there.',
            'The second question is answered by a proof of address. An '
            'address is where a letter arrives, not where the customer was '
            'born and not where the family house stands. In Syria a mukhtar '
            'stamp or a bill in the customer’s own name will usually do '
            'it. The point is not the paper. The point is that the bank can '
            'reach the customer when it has to.',
            'The third question is the one files answer worst. The person in '
            'front of you is not always the person entitled to instruct the '
            'bank. A son may carry the papers for his mother for years '
            'without ever being recorded. Carrying papers needs nothing. '
            'Giving an instruction needs a mandate, and the mandate is signed '
            'by both of them.',
            'The fourth question is answered by the customer, in the '
            'customer’s own words. A declaration written by the officer '
            'is not a declaration; it is the officer’s guess with a '
            'signature on it. Ask what the account is for and write down what '
            'you are told. Short is better than long, and exact is better '
            'than both.',
            'Then there is the part that is not a document at all. When you '
            'sight an original, write that you sighted it, date the line, and '
            'sign it. Nine words turn a photocopy into evidence. Without '
            'them, the file says that somebody took a picture of something.',
            'The test of a file is simple. Could a colleague who has never '
            'met this customer act on it? If the answer is no, the file is '
            'not complete, however many papers are in it.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Which of the four questions does your own checklist answer '
                 'worst?',
                 'What does a photocopy prove, with nothing written on it?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text needs it.',
          example='A file is not a ____________ .  →  drawer',
          pairs=[['A file is not a ____________ .', 'drawer'],
                 ['The bank asks ____________ questions of every customer.',
                  'four'],
                 ['An expiry date in the past proves who they ____________ .',
                  'were'],
                 ['An address is where a ____________ arrives.', 'letter'],
                 ['Carrying papers needs ____________ .', 'nothing'],
                 ['____________ words turn a photocopy into evidence.', 'Nine']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='What is the test of a file?  (a colleague could act on it)',
          pairs=[['What is the test of a complete file?',
                  'a colleague could act on it'],
                 ['Why write the expiry date while the card is in your hand?',
                  'the card will not be there later'],
                 ['Who writes the declaration?', 'the customer'],
                 ['What does a mandate need?', 'both signatures']])}),

 dict(title='The question is required. The manner is yours.', genre='argued explanation',
      source='Barada Bank, training note for new officers',
      source_tier='internal',
      point='An indirect question keeps the requirement and removes the '
            'accusation, and it is the only version most customers answer '
            'first time.',
      fig=F.contrast('TWO WAYS TO ASK THE SAME REQUIRED QUESTION',
          'DIRECT', ['Where do you live?',
                     'Who signs on this?',
                     'Why do you want it?',
                     'Is this your only address?'],
          'INDIRECT', ['Could you tell me where you are living now?',
                       'May I ask who signs on the account?',
                       'Could you tell me what the account is for?',
                       'Can I just check whether this address is current?'],
          'answered second time, after an explanation',
          'answered first time, and the explanation is not needed'),
      fig_cap='Nobody is being polite for its own sake here. The right-hand '
              'column is faster.',
      text=['New officers are often told to be polite with customers, and the '
            'advice is useless because it does not tell them what to do. Here is '
            'something you can act on. When a question is required, ask it '
            'indirectly. When an answer is optional, ask however you like.',
            'The reason is not manners. A direct question at a desk carries '
            'an edge the officer cannot hear and the customer can. Where do '
            'you live? sounds like a check on something the customer said. '
            'Could you tell me where you are living now? sounds like a box '
            'that has to be filled in. The second one is the truth, and it is '
            'also the version that gets an answer.',
            'There is a second reason, and it is about you rather than the '
            'customer. An indirect question gives you three or four words of '
            'warning before the question lands. In those words the customer '
            'understands that a procedure is running, and you have time to '
            'choose how the question ends. Officers who ask directly often '
            'find themselves apologising halfway through.',
            'Do not apologise before the question. An apology before a '
            'required question tells the customer that the question should '
            'not have been asked, and then the customer argues. Ask, wait, '
            'and explain only if you are asked why. One sentence is enough: '
            'I have to record who may instruct us.',
            'The grammar is small and it has to be exact. The opener is the '
            'question, so everything after it is a statement. Could you tell '
            'me where you live, not where do you live. May I ask who signs, '
            'not who does sign. For a yes or no question, use if or whether: '
            'can I just check whether the address is current.',
            'A warning about length. An opener can grow until nobody can '
            'hear the question inside it. I was wondering '
            'whether it might be possible for you to tell me is not polite; '
            'it is hiding. Two or three words of opener, then the question. '
            'Any more and the customer stops listening before you reach it.',
            'None of this makes a hard question easy. It makes a required '
            'question answerable, which is a smaller claim and a more useful '
            'one.'],
      pre=dict(rubric='Before you read, decide where you stand.',
          how='Two sentences each, in pairs.',
          items=['Is asking indirectly about manners, or about something else?',
                 'When would you apologise for asking a required question?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text needs it.',
          example='When a question is required, ask it ____________ .  →  indirectly',
          pairs=[['When a question is required, ask it ____________ .',
                  'indirectly'],
                 ['A direct question at a desk carries an ____________ .',
                  'edge'],
                 ['Do not ____________ before the question.', 'apologise'],
                 ['Everything after the opener is a ____________ .', 'statement'],
                 ['For a yes or no question, use if or ____________ .',
                  'whether'],
                 ['Any more and the customer stops ____________ .',
                  'listening']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='Why not apologise first?  (the customer then argues)',
          pairs=[['Why is the advice to be polite useless?',
                  'too vague to act on'],
                 ['What does an apology before the question tell a customer?',
                  'it should not have been asked'],
                 ['What is wrong with a very long opener?', 'it is hiding'],
                 ['What smaller claim does the text end on?',
                  'required questions become answerable']])}),

 dict(title='Complete, and still not enough', genre='case account',
      source='Barada Bank, compliance review, one account',
      source_tier='internal',
      point='Three questions answered and one left out cost a customer '
            'fourteen months and a complaint nobody could answer.',
      fig=F.mini_table('ONE ACCOUNT, FOUR QUESTIONS',
          ['The question', 'Answered?'],
          [['Who is this person?', 'yes, valid card, expiry recorded'],
           ['Where can we reach them?', 'yes, mukhtar stamp, 2019'],
           ['What has the customer told us?', 'yes, signed declaration'],
           ['Who may give us instructions?', 'nobody ever asked']],
          highlight=[3]),
      fig_cap='A file that passed every check it was given, because nothing '
              'checked the fourth row.',
      text=['The account was opened in 2019 by a man of seventy-six. The file '
            'was a good one. His identity card was valid and the expiry date '
            'was written on the checklist. His proof of address carried a '
            'mukhtar stamp. He signed a declaration in four words of his own: '
            'pension, and help from my daughter.',
            'He did not come in again. His son came instead, every week or '
            'two, for fourteen months. The son carried the pass book and gave '
            'instructions at the counter, and the counter acted on them. '
            'Everybody in the branch knew who he was. Nobody had ever asked '
            'whether he was recorded on the mandate, because the file looked '
            'complete and nothing on the checklist asked the question.',
            'It came out when the son asked for a transfer. A new officer '
            'opened the mandate, found one name on it, and stopped. That was '
            'correct and it was also the first time in fourteen months that '
            'the rule had been applied. The son had done nothing wrong. He '
            'had been told, by every officer he had dealt with, that his word '
            'was enough.',
            'The repair took one morning. An officer went to the father with '
            'the form, both of them signed, and the son was added. What could '
            'not be repaired was the fourteen months of instructions already '
            'acted on. Those are recorded and they stay recorded.',
            'The review named two findings. The first was the checklist: it '
            'had a box for the mandate and no box asking whether the person '
            'who actually comes in is on it. The second was larger. Nobody '
            'recorded who telephoned the branch about an account, so the bank '
            'could not say how often this had happened elsewhere.',
            'The review did not name an officer, and this is worth noticing. '
            'Five officers had served the son, and all five did the same '
            'thing, which means it was not five mistakes. One checklist was '
            'missing one line.',
            'The line was added in March. It reads: is the person presenting '
            'the instruction recorded on the mandate? In the first month after '
            'it was added, thirty-one files were corrected.'],
      pre=dict(rubric='Before you read, predict what went wrong.',
          how='Two sentences each, in pairs.',
          items=['A file holds every document and still fails. What is '
                 'missing?',
                 'Five officers do the same thing. Is that five mistakes?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text needs it.',
          example='The account was opened in ____________ .  →  2019',
          pairs=[['The account was opened in ____________ .', '2019'],
                 ['His son came instead for ____________ months.', 'fourteen'],
                 ['A new officer opened the ____________ .', 'mandate'],
                 ['The repair took one ____________ .', 'morning'],
                 ['Nobody recorded who ____________ the branch.', 'telephoned'],
                 ['____________ files were corrected in the first month.',
                  'Thirty-one']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='Why does the review name no officer?  (five did the same thing)',
          pairs=[['Why is this not five mistakes?',
                  'one checklist missing a line'],
                 ['What could not be repaired?',
                  'fourteen months of instructions'],
                 ['Which finding is the larger one?',
                  'no record of who telephoned'],
                 ['What does the thirty-one tell you?',
                  'the gap was not one account']])}),
],

speaking=[
 dict(title='Four questions, asked indirectly', genre='desk role-play',
      point='You can ask all four file questions without once sounding as if '
            'you suspect anybody.',
      rubric='Take a first file from your partner. Ask the four questions, '
             'each one indirectly, and explain only if you are asked why.',
      how='Your partner is a new customer. Use a different opener for each '
          'question. Do not apologise before any of them.',
      model=[['You', 'Could you tell me where you are living now?'],
             ['Customer', 'In Mezzeh, since March.'],
             ['You', 'Thank you. And may I ask who else will sign?'],
             ['Customer', 'Only me. Why do you ask?'],
             ['You', 'I have to record who may instruct us.'],
             ['Customer', 'Then write only me.'],
             ['You', 'I will record you as the sole signatory.'],
             ['You', 'Could you tell me what you will use it for?']],
      conv=['Delal Osman', 'Mrs Zahra Amin'],
      conv_lines=[['L', 'Could you tell me where you are living now?'],
                  ['R', 'In Mezzeh, since March.'],
                  ['L', 'May I ask who else will sign?'],
                  ['R', 'Only me. Why do you ask?'],
                  ['L', 'I have to write down who may instruct us.'],
                  ['R', 'Then only me.']],
      frame=[['Change this', 'to this'],
             ['the opener', 'any of the four, by weight'],
             ['the address', 'the signatory, the purpose, the tax number'],
             ['your own name', 'the name you actually use at the desk'],
             ['the explanation', 'one sentence only, and only if asked']],
      fig=F.phrase_box('FOUR OPENERS, FOUR QUESTIONS',
          [('for the address', ['Could you tell me where you are living now?',
                                'Can I just check whether this address is current?']),
           ('for the signatory', ['May I ask who else will sign on the account?',
                                  'Could you tell me who may give us instructions?']),
           ('for the purpose', ['Could you tell me what the account will be used for?',
                                'May I ask what you will mainly use it for?']),
           ('for the explanation', ['I have to record who may instruct us.',
                                    'This goes on the file, so I have to ask it.'])],
          note='One sentence of explanation, and only after the question.'),
      fig_cap='Eight sentences. Four of them ask, and the last two are for '
              'when somebody asks you why.',
      checklist=['All four questions asked',
                 'A different opener for at least three of them',
                 'Statement order after the opener',
                 'No apology before any question',
                 'Explanation given once, and only if asked']),

 dict(title='Sending a file back', genre='colleague exchange',
      point='You can send a colleague’s file back for a missing line '
            'without suggesting that they did anything wrong.',
      rubric='Your partner has sent you a file with a copy that has no '
             'sighting line. Send it back in four sentences.',
      how='Name what is missing, say what it costs, say what to write, and '
          'name the cause as the checklist and not the colleague.',
      model=[['You', 'The address copy has no sighting line on it.'],
             ['Colleague', 'I saw the original myself, at the desk.'],
             ['You', 'I believe you. The file cannot say so.'],
             ['Colleague', 'So what do I write?'],
             ['You', 'Original sighted, the date today, and your name.'],
             ['Colleague', 'And why does this keep happening?'],
             ['You', 'The checklist has a box for the copy and none for this.']],
      conv=['Bassel Ayoub', 'Delal Osman'],
      conv_lines=[['L', 'The address copy has no sighting line.'],
                  ['R', 'I saw the original myself.'],
                  ['L', 'I believe you. The file cannot say so.'],
                  ['R', 'So what do I write?'],
                  ['L', 'Original sighted, today’s date, your signature.'],
                  ['R', 'And why does this keep happening?']],
      frame=[['Change this', 'to this'],
             ['the sighting line', 'the date, the name, the stamp'],
             ['four files', 'any number you have actually seen'],
             ['the checklist', 'the form, the system, the screen'],
             ['before the April files', 'any date you can defend']],
      fig=F.phrase_box('SENDING WORK BACK WITHOUT AN ACCUSATION',
          [('name the gap', ['The copy has no sighting line.',
                             'There is no date against the signature.']),
           ('keep the person out of it', ['I believe you saw the original.',
                                          'Nobody is questioning the document.']),
           ('say what to write', ['Write original sighted, with today’s date.',
                                  'Sign it and send it back to me.']),
           ('name the cause', ['The checklist has no box for this.',
                               'Three officers, one desk — so it is the form.'])],
          note='Four moves. The fourth is the one that stops it happening '
               'again.'),
      fig_cap='The same four moves work for any piece of work sent back.',
      checklist=['The gap named exactly',
                 'The colleague kept out of it by name',
                 'The words to write given, not described',
                 'Today’s date, not the original date',
                 'A cause named that is a form or a process']),

 dict(title='Explaining why the bank has to ask', genre='counter explanation',
      point='One sentence is enough, and it is better than three.',
      rubric='Your partner asks why you need all this. Answer in one '
             'sentence, then stop.',
      how='Run it three times, with a hurried customer, an offended one and a '
          'colleague’s relative. The sentence does not change.',
      model=[['Customer', 'Why do you need all this?'],
             ['You', 'I have to record who may give us instructions.'],
             ['Customer', 'You know who I am.'],
             ['You', 'I do. The file has to say it without me.'],
             ['Customer', 'And if I say no?'],
             ['You', 'Then the account opens with one signatory.']],
      conv=['Delal Osman', 'Hanna Daoud'],
      conv_lines=[['R', 'Why do you need all this?'],
                  ['L', 'I have to record who may instruct us.'],
                  ['R', 'You know who I am.'],
                  ['L', 'I do. The file has to say it without me.'],
                  ['R', 'And if I say no?'],
                  ['L', 'Then the account opens with one signatory.']],
      frame=[['Change this', 'to this'],
             ['who may instruct us', 'the address, the purpose, the signature'],
             ['in a year', 'in two years, after you have left'],
             ['somebody will act on this', 'somebody will be asked about it'],
             ['the account opens with', 'the file closes with']],
      fig=F.icon_cards('ONE SENTENCE, THREE CUSTOMERS',
          [('the hurried one', 'clock'), ('the offended one', 'speech'),
           ('the relative', 'person'), ('the same sentence', 'tick')], cols=4,
          note='The customer changes. The sentence does not.'),
      fig_cap='Three customers, one sentence. Changing it for each of them is '
              'what gets you into an argument.',
      checklist=['One sentence, not three',
                 'No apology in it',
                 'A reason the customer can see the sense of',
                 'Stopped after it',
                 'The same sentence with all three partners']),
],

writing=[
 dict(title='Four sighting lines, written properly', genre='file note',
      point='Nine words, four times, and four copies become evidence.',
      rubric='Write the sighting line you would add to each of these four '
             'copies.',
      how='Each line names what you saw, the date you are writing, and you. '
          'Write today’s date, not the date on the document.',
      model=['Original identity card sighted at the desk. 14 March. D. Osman.',
             'Original electricity bill sighted at the desk. 14 March. D. Osman.',
             'Original civil register extract sighted. 14 March. D. Osman.',
             'Original company papers sighted. 14 March. D. Osman.'],
      scaffold=['Original ____________ sighted ____________ .',
                '____________ (today’s date).',
                '____________ (your initial and family name).',
                'One line, three parts, nine words.'],
      fig=F.form_annotated('THE SIGHTING LINE, PART BY PART',
          'what each part is for',
          [['what you saw', 'original identity card'],
           ['where', 'at the desk'],
           ['when', '14 March'],
           ['who', 'D. Osman']],
          callouts=[(2, 'The date you write it, not the date on the card.'),
                    (3, 'An initial and a surname. A squiggle is not a name.')],
          note='Nine words. This is the shortest piece of writing in the book '
               'and the one most often left out.'),
      fig_cap='Four parts. Leave out the third or the fourth and the line '
              'proves nothing.',
      checklist=['What was seen, named exactly',
                 'Today’s date, not the document’s',
                 'A readable name, not a signature only',
                 'Four lines, one per copy']),

 dict(title='The note to compliance', genre='internal note',
      point='A note that names a process gets a form changed; a note that '
            'names a person gets an argument.',
      rubric='Write a note of about seventy words to Mrs Tannous about the '
             'eleven files with uncertified copies.',
      how='Name what you found, how many, the cause, and what you want '
          'changed. Do not name an officer.',
      model=['Eleven files opened at desk two between January and March '
             'hold address copies with no sighting line.',
             'The originals were seen in each case, and the files do not '
             'record it.',
             'Three officers are involved, so the cause is the checklist '
             'rather than any one of them.',
             'It has a box for the copy and none for the sighting.',
             'I have added the line to all eleven, dated today.',
             'Could the checklist be changed before the April files?'],
      scaffold=['____________ files opened at ____________ hold ____________ .',
                'The cause is ____________ rather than ____________ .',
                'I have ____________ , dated today.',
                'Could ____________ be changed before ____________ ?'],
      fig=F.step_sequence('FOUR MOVES IN A NOTE THAT GETS SOMETHING CHANGED',
          ['what you found, with a number',
           'what was actually done, so nobody is under suspicion',
           'the cause, named as a process',
           'what you have already repaired',
           'the one thing you are asking for'],
          stop_points=[2],
          note='The stop point is where most notes fail: they name a desk or '
               'a person instead of a form.'),
      fig_cap='Five moves. The third decides whether anybody acts on the '
              'note.',
      checklist=['A number in the first sentence',
                 'The originals confirmed as seen',
                 'A cause that is a form or a process',
                 'No officer named',
                 'One clear request at the end',
                 'About seventy words']),

 dict(title='The file paragraph', genre='examination paragraph',
      point='You can say what a file is for, and what makes one useless, in a '
            'hundred words.',
      rubric='Write about a hundred words on what makes a file usable, using '
             'at least four of the eight terms.',
      how='Answer the question a colleague would ask: could somebody else act '
          'on this?',
      model=['A file is usable when somebody who has never met the customer '
             'can act on it.',
             'That means four answers, each with a document behind it: who '
             'the person is, where a letter would reach them, who may '
             'instruct us, and what they have told us themselves.',
             'The identity document has to be valid on the day it is '
             'sighted, and the expiry date belongs on the checklist while '
             'the card is still in your hand.',
             'A certified copy proves something and a photocopy proves '
             'nothing.',
             'The commonest useless file is the complete one that never '
             'asked who signs.'],
      scaffold=['A file is usable when ____________ .',
                'That means four answers: ____________ .',
                'The identity document has to ____________ .',
                'The commonest useless file is ____________ .'],
      fig=F.mini_table('FOUR SENTENCES, FOUR JOBS',
          ['Sentence', 'What it does'],
          [['the first', 'gives the test: could somebody else act on it'],
           ['the second', 'lists the four answers'],
           ['the third', 'names the trap in a document'],
           ['the fourth', 'names the commonest failure']],
          highlight=[0]),
      fig_cap='Four sentences. The first one is the only one a reader will '
              'remember, so put the test there.',
      checklist=['At least four of the eight terms',
                 'The test stated in the first sentence',
                 'One document trap named',
                 'The commonest failure named',
                 'About a hundred words']),
],

cases_intro='Three situations from one week at one desk. Work in threes: two '
            'play it out, one holds the checklist and reads back what the '
            'file would actually say. Ten minutes each for the first two, '
            'fifteen for the third.',
cases=[
 dict(title='The customer who asks why', tier='B',
      who=['Delal Osman'],
      point='You can hold a required question with one sentence and no '
            'apology.',
      situation=['A woman of about sixty is opening her first account. She has '
                 'brought her identity card, a bill and her son. She has '
                 'answered two of your questions without hesitating.',
                 'When you ask who may give the bank instructions, she stops. '
                 'She says that her son does everything, that he is standing '
                 'there, and that she does not understand why a bank needs to '
                  'write this down. She is not angry. She simply cannot see '
                  'the reason, and she is waiting.'],
      facts=['She has answered the first two questions easily.',
             'The son is present and has said nothing.',
             'Nothing in the file is in doubt.',
             'The question is required and cannot be left blank.'],
      question='What do you say, and how long is it?',
      questions=['Why is one sentence better here than three?',
                 'What exactly changes for her if the son is not recorded?',
                 'She says the bank should trust her. Answer her in your own '
                 'words.'],
      how='In threes. Ten minutes. One is the customer, one the officer, one '
          'counts the sentences the officer uses.',
      ask='Say the one sentence you would use, out loud, with no apology in '
          'it.',
      words=['the authorised signatory', 'the file', 'the declaration',
             'the checklist'],
      language=[['Asking it again, indirectly',
                 ['May I ask who may give us instructions?',
                  'Can I just check whether he should be added?']],
                ['The one sentence of explanation',
                 ['I have to record who may instruct us.',
                  'The file has to say it without me in the room.']],
                ['Leaving the choice with her',
                 ['It can stay in your name only.',
                  'He can be added any morning, and you both sign.']]]),

 dict(title='The copy without a stamp', tier='B',
      who=['Delal Osman', 'Bassel Ayoub'],
      point='A file sent back for a missing line is about the form, not about '
            'the officer.',
      situation=['Operations has returned four of your files in one morning. '
                 'In each of them the proof of address is a copy with nothing '
                 'written on it. You sighted every original yourself, at the '
                 'desk, in front of the customer.',
                 'Your colleague at the next desk has had three returned for '
                 'the same reason. Neither of you has ever been told to write '
                 'a sighting line, and the checklist has a box for the copy '
                 'and no box for the sighting.'],
      facts=['Seven files between two officers in one morning.',
             'Every original was actually seen.',
             'The checklist has no box for the sighting line.',
             'Nobody has told either officer to write one.'],
      question='What goes in the files today, and what goes in the note?',
      questions=['Why is the cause the checklist rather than two officers?',
                 'What exactly do you write in each file, and with which '
                 'date?',
                 'Your colleague wants to answer that it has never been '
                 'required. Say why that does not help.'],
      how='In threes. Ten minutes. One argues for the officers, one for '
          'operations, one reads the checklist aloud.',
      ask='Say the sentence you would put in the note about the cause.',
      words=['the certified copy', 'the checklist', 'the file',
             'the proof of address'],
      language=[['Naming the gap',
                 ['The copy has no sighting line.',
                  'There is nothing recorded against the copy.']],
                ['Keeping people out of it',
                 ['Seven files, two officers — so it is the form.',
                  'Nobody is questioning the documents.']],
                ['Asking for the change',
                 ['Could a sighting box be added to the checklist?',
                  'I would like the line added before the April files.']]]),

 dict(title='The file that was complete and useless', tier='C',
      who=['Delal Osman', 'Nour Tannous'],
      point='The expensive gap in a file is usually the question nobody was '
            'asked to ask.',
      situation=['A new officer has stopped a transfer. The man asking for it '
                 'is the son of the account holder, he comes in every week, '
                 'and he is not on the mandate. He has been instructing the '
                 'branch for fourteen months and five officers have acted on '
                 'his word.',
                 'The father is eighty-one and does not come in. The file is '
                 'otherwise excellent: a valid card with its expiry recorded, '
                 'a stamped proof of address, a signed declaration in the '
                 'father’s own words. The son is upset, and so is the '
                 'new officer, who has been told she is being difficult.'],
      facts=['Fourteen months of instructions, five officers.',
             'The new officer applied the rule correctly.',
             'The son has done nothing wrong and was never told.',
             'The checklist has no line asking who presents instructions.'],
      question='What happens today, what goes in writing, and what gets '
               'changed?',
      questions=['Why is the new officer right and also why does she need '
                 'support?',
                 'What can and cannot be repaired about the fourteen months?',
                 'The son says the bank let him do this. Answer him in your '
                 'own words.'],
      how='In threes. Fifteen minutes. One is the son, one the officer, one '
          'reads the mandate aloud whenever somebody claims anything.',
      ask='Say what you would tell the son today, in three sentences.',
      words=['the authorised signatory', 'the file', 'the checklist',
             'the declaration', 'the identity document'],
      language=[['Telling the son',
                 ['Your father is the only recorded signatory.',
                  'You were never added, and you were never told.',
                  'We can add you this week, and you both sign.']],
                ['Supporting the new officer',
                 ['She applied the rule, and she was the first to.',
                  'The difficulty is fourteen months old, not hers.']],
                ['Naming the two findings',
                 ['The checklist does not ask who presents the instruction.',
                  'Nobody records who telephones about an account.']]]),
],

review_intro='Six items. Four are drills and two are the work itself. Do '
             'the drills quickly and give the last two the time they need, '
             'because they are the unit.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term. Each is used once.',
      how='None of these sentences appeared earlier in the unit.',
      example='A ____________ carries a stamp and a date.  →  certified copy',
      bank=['the file', 'the checklist', 'the identity document',
            'the proof of address', 'the authorised signatory',
            'the declaration', 'the certified copy', 'the expiry date'],
      bank_head='The eight terms',
      pics=['kycfolder', 'openform', 'civilextract', 'house'],
      pairs=[['Thirty-one ____________ were corrected in one month.', 'files'],
             ['A box was added to the ____________ in March.', 'checklist'],
             ['The card was valid, and the ____________ was on the list.',
              'expiry date'],
             ['The bill was in her name, so it served as ____________ .',
              'proof of address'],
             ['Five officers took his word, and he was not the ____________ .',
              'authorised signatory'],
             ['He wrote four words of his own, and signed the ____________ .',
              'declaration'],
             ['The stamp is what makes it a ____________ .', 'certified copy'],
             ['An expired card tells you who somebody was, so it is no longer '
              'a valid ____________ .', 'identity document']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the file', 'kycfolder'), ('the checklist', 'openform'),
           ('the identity document', 'civilextract'),
           ('the proof of address', 'house'),
           ('the authorised signatory', 'signature'),
           ('the declaration', 'pen'),
           ('the certified copy', 'attachment'),
           ('the expiry date', 'calendar')], cols=4,
          note='Cover the words and say them from the pictures.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase, with its '
              'article.'),

 dict(title='Four sentences, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each sentence, then choose which '
             'word fits, and say why the other one is wrong.',
      how='Your teacher reads each sentence twice, at normal speed. Do not '
          'look at the page while you listen.',
      example='Could you tell me where you   a) live   b) do live  \u2192  a',
      bank=['statement order', 'no do or does', 'whether, not is',
            'the opener carries it'],
      bank_head='Why the other one is wrong',
      pics=['speech', 'tick', 'openform', 'person'],
      pairs=[['Could you tell me where you   a) live   b) do live', 'a'],
             ['May I ask who   a) signs   b) does sign', 'a'],
             ['Can I just check   a) whether   b) is   the address is current',
              'a'],
             ['Would you mind telling me what your tax number   a) is   '
              'b) is it', 'a']],
      fig=F.phrase_box('FOUR OPENERS, IN ORDER OF WEIGHT',
          [('everyday', ['Could you tell me \u2026']),
           ('careful', ['Would you mind telling me \u2026']),
           ('required', ['May I ask \u2026']),
           ('already in the file', ['Can I just check whether \u2026'])],
          note='Pick by the weight of the question, not by habit.'),
      fig_cap='Four openers. Using one of them for everything is how an '
              'officer starts to sound like a form.'),
 dict(title='Four copies, cold', skill='reading', kind='short',
      rubric='Read each copy as it is described, then say what is missing '
             'and what you would write.',
      how='One sentence each. Name the missing part, then give the words.',
      example='A photocopy of a bill, nothing written on it.  →  no '
              'sighting line: write original sighted, today’s date, your '
              'name',
      bank=['the sighting line', 'the date', 'the officer’s name',
            'the expiry date'],
      bank_head='What goes missing',
      pics=['attachment', 'calendar', 'person', 'openform'],
      pairs=[['A photocopy of a bill, nothing written on it.',
              'no sighting line'],
             ['Original sighted. D. Osman.  (no date)', 'no date'],
             ['Original sighted at the desk, 14 March.  (no name)',
              'no name'],
             ['A copy of a card, sighted and dated, card expired in January.',
              'the card is not valid']],
      fig=F.form_annotated('ONE GOOD LINE, AND THREE BAD ONES',
          'the same copy, four times',
          [['complete', 'Original sighted at the desk. 14 March. D. Osman.'],
           ['no line', '(nothing written)'],
           ['no date', 'Original sighted. D. Osman.'],
           ['no name', 'Original sighted at the desk. 14 March.']],
          callouts=[(0, 'Nine words, and the copy is evidence.'),
                    (2, 'Without a date, nobody can say when anybody looked.')],
          note='Three of these four tell a reader in two years that nobody '
               'looked at anything.'),
      fig_cap='Four lines on the same copy. Only the first one does any '
              'work.'),

 dict(title='Indirect questions, under pressure', skill='grammar',
      kind='short',
      rubric='Correct each sentence, and say why the original was wrong.',
      how='Say the correction aloud, then name the fault in three words.',
      example='Could you tell me where do you live?  →  where you live '
              '— statement order',
      bank=['statement order', 'no do or does', 'if or whether',
            'opener too long'],
      bank_head='Four faults',
      pics=['openform', 'tick', 'speech', 'clock'],
      pairs=[['Could you tell me where do you live?',
              'where you live'],
             ['May I ask who does sign on the account?', 'who signs'],
             ['Can I just check is the address current?',
              'whether the address is current'],
             ['Would you mind telling me what is your tax number?',
              'what your tax number is']],
      fig=F.contrast('FOUR FAULTS, FOUR REPAIRS',
          'AS LEARNERS SAY IT', ['where do you live',
                                 'who does sign',
                                 'is the address current',
                                 'what is your tax number'],
          'AS IT HAS TO BE', ['where you live',
                              'who signs',
                              'whether the address is current',
                              'what your tax number is'],
          'the question stayed inside', 'the opener carries the question'),
      fig_cap='All four faults are the same fault: the question was asked '
              'twice.'),

 dict(title='Take a file out loud', skill='speaking',
      rubric='In pairs: your partner is a new customer. Ask all four file '
             'questions, indirectly, and give one sentence of explanation if '
             'you are asked why.',
      how='Four minutes. Your partner marks the four questions and counts '
          'your apologies. The target is zero.',
      model='Could you tell me where you are living now? Thank you. May I ask '
            'who else will sign on the account? Only you — then I will '
            'record you as the sole signatory, because I have to write down '
            'who may instruct us. And could you tell me what you will mainly '
            'use the account for, in your own words?',
      checklist=['All four questions asked',
                 'Three different openers at least',
                 'No apology before any question',
                 'One sentence of explanation, only if asked',
                 'The declaration left in the customer’s words'],
      fig=F.step_sequence('FOUR QUESTIONS, IN THE ORDER THAT WORKS',
          ['the identity document, sighted and dated',
           'the address, asked indirectly because the card may be old',
           'the signatory, with the one sentence ready',
           'the declaration, in the customer’s own words',
           'the outstanding items, written down and handed over'],
          stop_points=[2],
          note='The stop point is the third question. It is the one customers '
               'query, and the one that costs most if it is skipped.'),
      fig_cap='Five steps. Four questions and a piece of paper the customer '
              'takes away.'),

 dict(title='One line for the file', skill='writing',
      rubric='Write the single sighting line you would put on a copy of an '
             'identity card you have just seen.',
      how='Nine words or fewer. Today’s date. Your own name, readable.',
      model='Original identity card sighted at the desk. 3 December. D. Osman.',
      checklist=['What was seen, named',
                 'Where it was seen',
                 'Today’s date',
                 'A readable name',
                 'Nine words or fewer'],
      fig=F.mini_table('THE LINE, AND WHAT EACH PART ANSWERS',
          ['Part', 'The question it answers'],
          [['original identity card', 'what did you see?'],
           ['sighted at the desk', 'did you see it yourself?'],
           ['3 December', 'when did you write this?'],
           ['D. Osman', 'who can be asked about it?']],
          highlight=[3]),
      fig_cap='Four parts, nine words. The fourth part is the one that makes '
              'the line answerable in two years.'),
],

phrase_note='Four groups. The first two are the unit; the last two are what '
            'you say when somebody asks you why, or when something is '
            'missing.',
phrases=[['Asking a required question',
          ['Could you tell me where you are living now?',
           'May I ask who else will sign on the account?',
           'Can I just check whether this address is current?']],
         ['Asking for a document',
          ['May I see the original, just for a moment?',
           'Could I take a copy and give this straight back to you?',
           'Would you mind bringing the bill next time you come in?']],
         ['Explaining why you ask',
          ['I have to record who may instruct us.',
           'The file has to say it without me in the room.',
           'This goes on the file, so I have to ask it.']],
         ['Naming what is missing',
          ['There is one item outstanding: the proof of address.',
           'The copy has no sighting line on it.',
           'The card expired in January, so I need a current one.']]],
phrase_fig_title='TWELVE SENTENCES',
phrase_fig_cap='Twelve sentences. The third group is the one to learn by '
               'heart, because it is the one you will be asked for without '
               'warning.',

fluency=dict(title='A file in sixty seconds',
    rubric='Take a whole file out loud, in sixty seconds, with no notes.',
    how='Three partners. Ninety seconds with the first, seventy-five with the '
        'second, sixty with the third. All four questions every time.',
    point='You can run all four file questions at the speed of a real desk.',
    content=['Could you tell me where you are living now?',
             'May I see your identity card, just for a moment?',
             'May I ask who else will sign on the account?',
             'I have to record who may instruct us.',
             'Could you tell me what you will use it for, in your own words?',
             'One item is outstanding: the proof of address.'],
    words=['the file', 'the checklist', 'the identity document',
           'the proof of address', 'the authorised signatory',
           'the declaration'],
    icons=['kycfolder', 'civilextract', 'signature', 'openform'],
    ask='Which question fell out first when you had only sixty seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='TAKING THE FILE, ON ONE PAGE',
end_fig_steps=['A file is four answers, and each one has a document behind it.',
               'Ask a required question indirectly: the opener carries the '
               'question, and what follows it is a statement.',
               'Never apologise before a required question, or the customer '
               'argues instead of answering.',
               'One sentence of explanation, and only if you are asked.',
               'Sight the original, then write the line: what, where, '
               'today’s date, your name.',
               'The person in front of you is not always the authorised '
               'signatory.',
               'A complete file can still fail, if nobody asked who may '
               'instruct us.'],
end_fig_cap='The whole of Unit 1 on one page.',
end_fig_note='Seven lines. The fifth is nine words of writing, and the last '
             'is the one that costs fourteen months when it is missed.',
p10_ask='Which of the seven lines would change something at your own desk '
        'tomorrow morning?',
p10_recap=['You can ask all four file questions indirectly, and hold the '
           'third one with a single sentence.',
           'You can write a sighting line that still answers a question in '
           'two years.',
           'You can tell the difference between a complete file and a usable '
           'one.'],
)
