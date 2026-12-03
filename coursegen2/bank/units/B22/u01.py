# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=1,
level='B2.2',
allow=['attestation', 'questionnaire', 'respondent', 'undertaking',
       'nominalisation', 'annex'],
title='The Questionnaire, Answered',
strap='CEFR B2.2  ·  Grammar: formal written register, and undoing a '
      'nominalisation  ·  Forty questions from a bank that will never meet '
      'you, and what an incomplete answer is read as',
threads={'domain': ['the questionnaire', 'the respondent bank',
                    'the ownership structure'],
         'function': ['answering a formal question completely',
                      'saying what the bank does not know',
                      'signing for the institution']},
can_do=['answer a formal written question completely and without hedging',
        'say in writing what the bank does not know, and why it does not '
        'know it',
        'attach evidence and list it so that a stranger can follow it',
        'ask a counterparty to clarify a question without sounding evasive',
        'sign an attestation knowing what it commits the bank to'],
recycles='Book 2, where you wrote a reply that answered every question a '
         'customer asked. This is the same discipline, addressed to an '
         'institution that can close your account.',
prepares='Unit 2, where you sit across a table from the same institution '
         'and negotiate instead of answering.',

warm=['Forty questions arrive from a bank in another country. Nobody there '
      'has met anybody here. What are they actually trying to find out?',
      'One question cannot be answered truthfully in one word. Is it safer '
      'to leave it blank, or to write three sentences?',
      'An answer that is true, short and incomplete: what does the reader '
      'on the other end conclude from it?'],
warm_fig=F.step_sequence('WHAT HAPPENS TO AN ANSWER AFTER YOU SEND IT',
    ['the questionnaire arrives, with a date by which it is wanted',
     'departments are asked for the facts that only they hold',
     'the answers are drafted, and the gaps in them are named',
     'the evidence is attached and listed, item by item',
     'a senior officer signs the attestation for the institution',
     'a stranger reads it who cannot telephone you to ask',
     'the relationship is renewed, questioned further, or ended'],
    stop_points=[5],
    note='The stop point is the reader you will never speak to. Everything '
         'before it is work and everything after it is consequence.'),
warm_fig_cap='Seven steps. The sixth is the one that decides what the first '
             'five were worth.',
warm_fig_alt='Nobody at the other end is being difficult. They are being '
             'asked the same questions by somebody above them.',
warm_fig2=F.icon_cards('FIVE WORDS OF A QUESTIONNAIRE',
    [('the questionnaire', 'kycfolder'), ('the respondent bank', 'vaultdoor'),
     ('the ownership structure', 'orgchart'), ('the annex', 'attachment'),
     ('the attestation', 'signature')], cols=5,
    note='Five words. By the end of this unit you can answer forty '
         'questions and say exactly what you have signed.'),
warm_fig2_cap='The words of a correspondent questionnaire.',

preview_intro='Eight terms carry this unit. Read each one aloud and then '
              'the example. Three of them are things you attach and two of '
              'them are things you promise.',
set=[
 dict(term='the questionnaire', pos='noun', thread='domain',
      definition='a standard set of written questions a bank sends to '
                 'another bank before it will deal with it, or to keep '
                 'dealing with it',
      example='The questionnaire is not an accusation; it is the form in '
              'which one institution satisfies itself about another.',
      collocation='to complete a questionnaire  ·  the annual '
                  'questionnaire', recycle=[5, 10]),
 dict(term='the respondent bank', pos='noun', thread='domain',
      definition='the bank that answers the questionnaire, because it holds '
                 'an account with the bank asking',
      example='In this exchange we are the respondent bank, and the account '
              'we need is theirs to withdraw.',
      collocation='the respondent bank  ·  as respondent', recycle=[6]),
 dict(term='the ownership structure', pos='noun', thread='domain',
      definition='who owns the bank, who owns those owners, and up to the '
                 'last named person or state body',
      example='The ownership structure has to be followed up to a person or '
              'a state, and a box that stops at a company is not an answer.',
      collocation='the ownership structure  ·  to set out the ownership',
      recycle=[3, 8]),
 dict(term='the operating licence', pos='noun', thread='domain',
      definition='the permission from the central bank or supervisor that '
                 'lets a bank do business at all',
      example='The operating licence is the first annex, because without it '
              'nothing else in the file matters.',
      collocation='the operating licence  ·  licensed by', recycle=[5]),
 dict(term='the attestation', pos='noun', thread='function',
      definition='a signed statement that what has been answered is true, '
                 'made on behalf of the institution',
      example='An attestation is signed by a person and binds a bank, and '
              'that is why it is not signed in a hurry.',
      collocation='to sign an attestation  ·  the attestation page',
      recycle=[7, 10]),
 dict(term='the annex', pos='noun', thread='domain',
      definition='a document attached to an answer as the evidence for it',
      example='Every answer that rests on a document names the annex, and '
              'every annex is listed where the reader can find it.',
      collocation='at annex 3  ·  attached as an annex', recycle=[6, 8]),
 dict(term='to disclose', pos='verb', thread='function',
      definition='to state something that the other side would not '
                 'otherwise know, because you are asked or because you '
                 'should be',
      example='We disclose the two investigations in the answer itself, '
              'rather than hoping the question is read narrowly.',
      collocation='to disclose fully  ·  disclosed at annex 7',
      recycle=[5, 9]),
 dict(term='the undertaking', pos='noun', thread='function',
      definition='a promise about future conduct, given in writing by the '
                 'institution',
      example='An undertaking to notify them of a change in ownership is '
              'cheap to give and expensive to forget.',
      collocation='to give an undertaking  ·  the undertaking at clause 4',
      recycle=[9, 10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A QUESTIONNAIRE',
    [('the questionnaire', 'forty questions from a stranger'),
     ('the respondent bank', 'the one that answers: us'),
     ('the ownership structure', 'followed up to a person or a state'),
     ('the operating licence', 'the first annex of all'),
     ('the attestation', 'one signature, the whole institution'),
     ('the annex', 'the evidence, numbered'),
     ('to disclose', 'to say it before you are caught not saying it'),
     ('the undertaking', 'a promise about what you will do next')]),
set_fig_title='THE EIGHT WORDS OF A QUESTIONNAIRE',
set_fig_cap='Forty questions, one signature and a reader who cannot '
            'telephone you.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud, with the article.',
    pairs=[['the questionnaire', 'a standard set of written questions'],
           ['the respondent bank', 'the bank that answers'],
           ['the ownership structure', 'who owns it, up to a person'],
           ['the attestation', 'a signed statement that it is all true'],
           ['the annex', 'the evidence, attached and numbered'],
           ['the undertaking', 'a promise about future conduct']]),
p1_ask='Which of the eight commits the bank furthest into the future?',
p1_icons=['kycfolder', 'vaultdoor', 'orgchart', 'signature'],
p1_recap=['Three things you attach: the operating licence, the ownership '
          'structure and the annexes behind them.',
          'Two things you promise: that the answers are true, and what the '
          'bank will do if a fact changes.'],

receptive=[
 dict(term='the nostro account', definition='our account, held at their '
                                            'bank, in their currency',
      example='A nostro account is the one we hold with them, and it is the '
              'one the questionnaire is about.'),
 dict(term='the vostro account', definition='their account, held at our '
                                            'bank, in our currency',
      example='The vostro account is the mirror of the nostro, kept on the '
              'other set of books.'),
 dict(term='the ultimate parent', definition='the company or body at the '
                                             'top of the ownership chain',
      example='The ultimate parent is where the chart has to end, and a '
              'chart that ends anywhere else is unfinished.'),
 dict(term='the beneficial owner',
      definition='the person who really benefits from an ownership, '
                 'whatever the papers say',
      example='The beneficial owner may not be the registered shareholder, '
              'which is exactly why the question is asked.'),
 dict(term='the screening tool', definition='the software a bank uses to '
                                            'check names against lists',
      example='The screening tool is named in the answer, with the version '
              'and who maintains it.'),
 dict(term='the periodic review', definition='the regular re-examination of '
                                             'a relationship that already '
                                             'exists',
      example='A periodic review is not a sign of suspicion; it falls due '
              'on a date like a rent.'),
 dict(term='the refresh cycle', definition='how often the file behind a '
                                           'relationship is brought up to '
                                           'date',
      example='The refresh cycle is annual for most relationships and '
              'shorter for a few.'),
 dict(term='enhanced due diligence',
      definition='extra checking applied where the risk is judged higher',
      example='Enhanced due diligence means more questions and more '
              'evidence, not an assumption of wrongdoing.'),
 dict(term='the termination notice',
      definition='the letter that ends a correspondent relationship, with '
                 'the date it takes effect',
      example='A termination notice gives a date, and after that date the '
              'payments simply stop.'),
 dict(term='the governance framework',
      definition='the written arrangement of who decides what, and who '
                 'checks them',
      example='The governance framework is a diagram and a page of text, '
              'and both are asked for.'),
],
p2_ask='Which three of these ten would you have to ask another department '
       'for?',
p2_recap=['Eight terms you can now use, from the questionnaire to the '
          'undertaking.',
          'Ten more you can recognise, from the nostro account to the '
          'governance framework.'],

g_point='formal written register, and undoing a nominalisation',
g_source='Barada Bank, correspondent banking manual, section 2',
g_rule=['A formal answer makes the institution the subject, not you: the '
        'bank maintains a sanctions screening tool, not we have got '
        'software for that.',
        'Point at evidence with a fixed phrase and a number: this is set '
        'out at annex 4. Never leave the reader to search.',
        'Name a gap in the same sentence as its reason: the bank does not '
        'hold a 2019 report, because the department was created in 2021.',
        'A nominalisation turns a verb into a noun and hides who acts: '
        'verification is undertaken says nothing about who verifies.',
        'Undo a nominalisation whenever the reader needs the actor: the '
        'compliance unit verifies every new account within two days.'],
g_fig=('TWO WAYS TO WRITE THE SAME ANSWER', 'NOMINALISED, AND HIDDEN',
       ['Verification of ownership is undertaken.',
        'Enhancement of monitoring has taken place.',
        'Non-availability of the report is noted.',
        'Notification of changes will be effected.'],
       'A VERB, AND AN ACTOR',
       ['The compliance unit verifies who owns each account.',
        'The bank has monitored these accounts daily since March.',
        'The bank does not hold that report, for the reason below.',
        'The bank undertakes to notify you within ten days.'],
       'four answers with nobody in them',
       'four answers a stranger can act on'),
g_fig_cap='The left column is longer, vaguer and sounds more official. The '
          'right column is what a reader can rely on.',
g_mnemonic_title='MAINTAINS · SET OUT AT · DOES NOT HOLD · UNDERTAKES TO',
g_mnemonic=[('The bank maintains …', 'standing practice, stated as fact',
             'The bank maintains a screening tool covering all payments.',
             'vaultdoor'),
            ('This is set out at annex …', 'where the evidence is',
             'This is set out at annex 4, pages 2 to 5.', 'attachment'),
            ('The bank does not hold … because …', 'a gap, with its reason',
             'The bank does not hold a 2019 report, because the unit was '
             'created in 2021.', 'cross'),
            ('The bank undertakes to …', 'a promise about what comes next',
             'The bank undertakes to notify you of any change in ownership '
             'within ten days.', 'signature')],
g_mnemonic_cap='Four frames. Almost every line of a completed questionnaire '
               'is one of these four.',
g_mnemonic_note='Answer it, attach it, sign it — and where you cannot answer '
                'it, say why in the same breath. The third frame is the one '
                'that keeps a file honest.',
g_tasks=[
 dict(kind='gap', rubric='Write the frame this answer needs, and say which '
                         'of the four jobs it is doing.',
      example='____________ a screening tool covering all payments.  →  The '
              'bank maintains',
      how='Ask whether the line states practice, points at evidence, names '
          'a gap, or promises.',
      pairs=[['____________ a screening tool covering all payments.',
              'The bank maintains'],
             ['____________ annex 4, pages 2 to 5.', 'This is set out at'],
             ['____________ a 2019 report, because the unit was created in '
              '2021.', 'The bank does not hold'],
             ['____________ notify you of any change within ten days.',
              'The bank undertakes to'],
             ['____________ a written policy approved by its board in '
              'March.', 'The bank maintains'],
             ['____________ annex 11, which is the licence itself.',
              'This is set out at']]),
 dict(kind='short', rubric='Undo the nominalisation so that somebody does '
                           'something, and say who you had to name.',
      example='Verification of ownership is undertaken.  →  The compliance '
              'unit verifies who owns each account.',
      how='Find the hidden verb, give it an actor, and give the actor a '
          'time or a frequency where you can.',
      pairs=[['Verification of ownership is undertaken.',
              'The compliance unit verifies who owns each account'],
             ['Enhancement of monitoring has taken place.',
              'The bank has monitored these accounts daily since March'],
             ['Notification of changes will be effected.',
              'The bank will notify you of any change'],
             ['Review of the relationship is conducted annually.',
              'The relationship manager reviews the relationship each '
              'January']]),
 dict(kind='choice', rubric='Choose the answer a stranger can act on, and '
                            'say what the other one leaves out.',
      example='a) Screening is performed.  b) The bank screens every '
              'payment before release.  →  b',
      pairs=[['a) Screening is performed.   b) The bank screens every '
              'payment before release.', 'b'],
             ['a) The report is unavailable.   b) The bank does not hold '
              'that report, because the unit was created later.', 'b'],
             ['a) Appropriate measures are in place.   b) The bank checks '
              'each new account against two lists.', 'b'],
             ['a) This is set out at annex 4.   b) This is set out in the '
              'attached documentation.', 'a']]),
 dict(kind='gap', rubric='Write the formal word, and say what the plainer '
                         'word would have cost you here.',
      example='The bank ____________ the two investigations at annex 7.  '
              '(tell them about)  →  discloses',
      pairs=[['The bank ____________ the two investigations at annex 7.  '
              '(tell them about)', 'discloses'],
             ['The ____________ is signed by the deputy general manager.  '
              '(paper saying it is all true)', 'attestation'],
             ['The ____________ is set out at annex 2.  (who owns us)',
              'ownership structure'],
             ['The bank gives an ____________ to notify any change.  '
              '(promise)', 'undertaking'],
             ['We are the ____________ bank in this relationship.  (the '
              'one answering)', 'respondent'],
             ['The licence is attached as ____________ 1.  (document behind '
              'the answer)', 'annex']]),
],
p3_ask='Which of the four frames does your own department write worst?',
p3_icons=['vaultdoor', 'attachment', 'cross', 'signature'],
p3_recap=['Four frames carry a whole questionnaire: maintains, set out at, '
          'does not hold, undertakes to.',
          'A nominalisation hides the actor. Undo it wherever the reader '
          'has to rely on somebody doing something.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='Forty questions from a bank that has never met us is a '
              '____________ .  →  questionnaire',
      how='The eight terms are on the preview page.',
      pairs=[['Forty questions from a bank that has never met us is a '
              '____________ .', 'questionnaire'],
             ['The bank that answers them is the ____________ .',
              'respondent bank'],
             ['Who owns us, followed up to a person, is the ____________ .',
              'ownership structure'],
             ['The permission that lets us do business at all is the '
              '____________ .', 'operating licence'],
             ['The signed page saying every answer is true is the '
              '____________ .', 'attestation'],
             ['A document attached as the evidence for an answer is an '
              '____________ .', 'annex'],
             ['To state something they would not otherwise know is to '
              '____________ it.', 'disclose'],
             ['A written promise about future conduct is an ____________ .',
              'undertaking']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='the licence / the ownership chart / the audited accounts / '
              'the undertaking  —  an undertaking is a promise, not a '
              'document about the past',
      pairs=[['the operating licence / the ownership structure / the '
              'audited accounts / the undertaking', 'the undertaking'],
             ['the nostro account / the vostro account / the termination '
              'notice / the ultimate parent', 'the termination notice'],
             ['to disclose / to attest / to undertake / the refresh cycle',
              'the refresh cycle'],
             ['the periodic review / the refresh cycle / enhanced due '
              'diligence / the annex', 'the annex']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to sign an ____________  →  attestation',
      pairs=[['to sign an ____________ ', 'attestation'],
             ['to complete a ____________ ', 'questionnaire'],
             ['to give an ____________ ', 'undertaking'],
             ['to ____________ fully', 'disclose'],
             ['at ____________ 3', 'annex'],
             ['the ____________ bank, which answers', 'respondent']]),
 dict(kind='short', rubric='Answer about your own institution, in a few '
                           'words, and say what you would want changed.',
      example='Who signs an attestation where you work?  (your own answer)',
      how='Answer about the questionnaires your own bank actually receives. '
          'Nobody marks this one.',
      pairs=[['How many correspondent questionnaires does your bank answer '
              'in a year?', 'your own answer'],
             ['Who holds the ownership chart, and how old is the copy you '
              'would send?', 'your own answer'],
             ['Who is allowed to sign an attestation, and who drafts it?',
              'your own answer'],
             ['Which question on a questionnaire does your bank answer '
              'worst?', 'your own answer']]),
 dict(kind='match', rubric='Match each answer with the department that is '
                           'the only possible source of it.',
      how='Say the whole sentence, not only the word.',
      example='the ownership structure  —  the company secretary, who keeps '
              'the register',
      pairs=[['the ownership structure',
              'the company secretary, who keeps the register'],
             ['the operating licence', 'legal, which holds the original'],
             ['the screening tool and its version',
              'compliance, which maintains it'],
             ['last year’s audited accounts', 'finance, after the auditors'],
             ['the governance framework',
              'the board secretary, who drafts the terms of reference'],
             ['the undertaking about future changes',
              'the general manager, who alone may promise it']]),
],
p4_ask='Which of these six sources would take longest to reach in your own '
       'bank, and why?',
p4_recap=['Five drills on the eight terms, including who the only possible '
          'source of each answer is.',
          'No single department can complete a questionnaire. The officer '
          'who owns it owns the chasing as well.'],
listen_intro='Three recordings. The first is two officers working out what a '
             'question is actually asking. The second is an argument about '
             'the words not applicable. The third is the correspondent on '
             'the telephone, asking why one answer is different from last '
             'year’s.',
listening=[
 dict(title='What is this question actually asking?',
      genre='colleague exchange',
      speakers=['Nour Tannous', 'Delal Osman'],
      what='Nour Tannous and Delal Osman reading one question of a '
           'correspondent questionnaire three times and deciding what it is '
           'really after',
      point='A question is read for what the reader needs to establish, not '
            'for the shortest sentence that is technically true.',
      conv_lines=[['L', 'Read question nineteen aloud and stop there.'],
                  ['R', 'Does the bank permit payable-through accounts?'],
                  ['L', 'Good. Now what is he trying to establish?'],
                  ['R', 'Whether somebody we cannot see uses our account.'],
                  ['L', 'So no on its own is a true answer and a bad one.'],
                  ['R', 'I add how we would know, and where that is set out.']],
      conv_note='Three moves: read the question, name what it establishes, '
                'then answer it and show how you would know.',
      conv_cap='One question, read three times. The third reading is the '
               'one that produces an answer the reader can use.',
      fig=F.mini_table('ONE QUESTION, THREE READINGS',
          ['How it is read', 'What comes out'],
          [['as words', 'no'],
           ['as a worry', 'he fears an invisible user of our account'],
           ['as a worry we can answer',
            'no, and here is the control that would catch one']],
          highlight=[2]),
      fig_cap='Three readings of six words. Only the third produces a line '
              'worth signing.',
      script=[['Nour', 'Bring the questionnaire over. Which question stopped '
                       'you?'],
              ['Delal', 'Nineteen. Does the bank permit payable-through '
                        'accounts?'],
              ['Nour', 'And your draft answer is one word.'],
              ['Delal', 'No. Because we do not permit them.'],
              ['Nour', 'That is true. Read the question again, slowly.'],
              ['Delal', 'Does the bank permit payable-through accounts?'],
              ['Nour', 'Now tell me what the man at the other end fears.'],
              ['Delal', 'That somebody he has never screened is using our '
                        'account.'],
              ['Nour', 'That is the question. The words are only its '
                       'clothing.'],
              ['Delal', 'So no is true and tells him nothing.'],
              ['Nour', 'It tells him you read six words and stopped.'],
              ['Delal', 'What would you put instead?'],
              ['Nour', 'Three things. The answer, the rule, and how we '
                       'would know.'],
              ['Delal', 'The bank does not permit payable-through '
                        'accounts.'],
              ['Nour', 'Good. Now the rule, and where it lives.'],
              ['Delal', 'It is prohibited by our account-opening policy, at '
                        'annex six.'],
              ['Nour', 'And how would you know if somebody tried?'],
              ['Delal', 'Every new account is opened by one of four '
                        'officers.'],
              ['Nour', 'Say the control, not the number of officers.'],
              ['Delal', 'Each account has a named holder, verified before '
                        'the first payment.'],
              ['Nour', 'Now put the three together and read it out.'],
              ['Delal', 'The bank does not permit payable-through accounts. '
                        'This is prohibited by policy.'],
              ['Nour', 'Keep going. He is still waiting for the control.'],
              ['Delal', 'Each account has one verified holder, checked '
                        'before any payment leaves.'],
              ['Nour', 'And the annex?'],
              ['Delal', 'The policy is set out at annex six, clause four.'],
              ['Nour', 'That is an answer. Forty words instead of one.'],
              ['Delal', 'Forty words for every question is a long document.'],
              ['Nour', 'Not every question. This one asks about a risk.'],
              ['Delal', 'How do I tell which ones do?'],
              ['Nour', 'If a yes would worry him, he wants the control as '
                       'well.'],
              ['Delal', 'And if the question is only a fact?'],
              ['Nour', 'Then give the fact and the annex, and move on.'],
              ['Delal', 'Question twenty asks for our licence number.'],
              ['Nour', 'Fact. Number, date, issuing authority, annex one.'],
              ['Delal', 'Question twenty-one asks about sanctions '
                        'screening.'],
              ['Nour', 'Risk. So the tool, the lists, who maintains it.'],
              ['Delal', 'I can see the pattern now.'],
              ['Nour', 'Then read all forty once before you draft any of '
                       'them.'],
              ['Delal', 'Why all forty first?'],
              ['Nour', 'Because four of them are the same question, and you '
                       'will contradict yourself.'],
              ['Delal', 'The same question four times? Why would they do '
                        'that?'],
              ['Nour', 'The form was written by three departments over nine '
                       'years.'],
              ['Delal', 'So nobody ever took the old questions out.'],
              ['Nour', 'Nobody dared. Each one was somebody’s requirement '
                       'once.'],
              ['Delal', 'Then I answer all four the same way, word for '
                        'word.'],
              ['Nour', 'Word for word, and refer the three back to the '
                       'fullest one.'],
              ['Delal', 'And if the four answers have to differ slightly?'],
              ['Nour', 'Then they are not the same question, and you have '
                       'just found something.'],
              ['Delal', 'How long should the whole return take me?'],
              ['Nour', 'Three weeks, of which two are waiting for other '
                       'departments.'],
              ['Delal', 'That is why you told me to read all forty today.'],
              ['Nour', 'Read them today, and send out every request for a '
                       'fact tomorrow.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['What is a reader of a questionnaire actually trying to '
                 'establish?',
                 'When is a true one-word answer still a bad answer?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say why Nour '
                 'insists on it.',
          example='The words are only its ____________ .  →  clothing',
          pairs=[['The words are only its ____________ .', 'clothing'],
                 ['The answer, the rule, and how we would '
                  '____________ .', 'know'],
                 ['It is prohibited by our account-opening ____________ .',
                  'policy'],
                 ['The policy is set out at ____________ six, clause four.',
                  'annex'],
                 ['If a yes would ____________ him, he wants the control as '
                  'well.', 'worry'],
                 ['Four of them are the same question, and you will '
                  '____________ yourself.', 'contradict']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which line of the '
                 'recording settles it.',
          example='What are the three parts of a risk answer?  (the answer, '
                  'the rule, the control)',
          pairs=[['What three things does a risk question need?',
                  'the answer, the rule, the control'],
                 ['What does a fact question need?',
                  'the fact and the annex'],
                 ['How do you tell a risk question from a fact question?',
                  'ask whether a yes would worry him'],
                 ['Why read all forty before drafting any?',
                  'four of them are the same question']])}),

 dict(title='The two words we are not going to write',
      genre='drafting review',
      speakers=['Lina Haffar', 'Delal Osman'],
      what='Lina Haffar going through a draft with Delal Osman and striking '
           'out every answer that reads not applicable without a reason',
      point='Not applicable tells the reader nothing about why, and a '
            'reader who cannot telephone you reads it as a refusal.',
      conv_lines=[['L', 'Question eight. Your answer is two words.'],
                  ['R', 'Not applicable. We have no branches abroad.'],
                  ['L', 'Then write that. He cannot hear the second half.'],
                  ['R', 'The bank has no branches outside the country.'],
                  ['L', 'Better. Now add the one thing he will ask next.'],
                  ['R', 'And no plan to open one in the next two years.']],
      conv_note='Not applicable is never wrong and never enough. Say the '
                'fact that makes it not applicable.',
      conv_cap='Two words struck out and eleven written. The reader stops '
               'guessing at the eleventh.',
      fig=F.contrast('WHAT HE READS, AND WHAT YOU MEANT',
          'what you wrote', ['Not applicable.',
                             'None.',
                             'See attached.',
                             'Under review.'],
          'what he is entitled to read', ['you did not read the question',
                                          'you have not counted',
                                          'you want him to search',
                                          'something is wrong and hidden'],
          'four answers of two words',
          'four conclusions you did not intend'),
      fig_cap='Nobody writes these four to mislead. All four mislead.',
      script=[['Lina', 'Sit down. I have read the whole draft once.'],
              ['Delal', 'Is it close?'],
              ['Lina', 'It is honest and it is half written. Question '
                       'eight.'],
              ['Delal', 'Not applicable. We have no branches abroad.'],
              ['Lina', 'You have just told me the reason out loud.'],
              ['Delal', 'But it is not on the page.'],
              ['Lina', 'He cannot hear you. He is four countries away.'],
              ['Delal', 'The bank has no branches outside the country.'],
              ['Lina', 'Good. And the question he asks next?'],
              ['Delal', 'Whether we plan to open any.'],
              ['Lina', 'Answer it before he asks. Saves a fortnight.'],
              ['Delal', 'And no plan to open one in the next two years.'],
              ['Lina', 'Now question twelve. You have written none.'],
              ['Delal', 'There were no regulatory fines last year.'],
              ['Lina', 'None of what, over what period, decided by whom?'],
              ['Delal', 'No fine was imposed on the bank in the last three '
                        'years.'],
              ['Lina', 'Say who would have imposed one. He does not know '
                       'our system.'],
              ['Delal', 'No fine was imposed by the supervisor in the last '
                        'three years.'],
              ['Lina', 'That is an answer. Question twenty-two.'],
              ['Delal', 'See attached.'],
              ['Lina', 'Attached to what, on which page?'],
              ['Delal', 'The policy. It is in the bundle somewhere.'],
              ['Lina', 'Somewhere is where answers go to die.'],
              ['Delal', 'This is set out at annex six, pages one to four.'],
              ['Lina', 'Always the annex and the pages. Question thirty.'],
              ['Delal', 'Under review. The policy is being rewritten.'],
              ['Lina', 'Stop. What does he read there?'],
              ['Delal', 'That something is wrong and we are not saying '
                        'what.'],
              ['Lina', 'Exactly. So say what is being reviewed and why.'],
              ['Delal', 'The policy is being updated to reflect the new '
                        'reporting rules.'],
              ['Lina', 'And when it will be done, with a month in it.'],
              ['Delal', 'Approval is expected by the board in March.'],
              ['Lina', 'Now the rule behind all four of those.'],
              ['Delal', 'Never write a short answer that leaves a reason '
                        'out.'],
              ['Lina', 'Say it the other way round.'],
              ['Delal', 'Every answer carries its reason and, where there '
                        'is one, its annex.'],
              ['Lina', 'And if there genuinely is nothing to say?'],
              ['Delal', 'Then I write that the bank does not hold it, and '
                        'why.'],
              ['Lina', 'Good. Redraft the eleven I have marked.'],
              ['Delal', 'All eleven say not applicable, do they?'],
              ['Lina', 'Nine do. Two say yes and then argue with '
                       'themselves.'],
              ['Delal', 'Argue with themselves how?'],
              ['Lina', 'Question four says we screen all payments. '
                       'Question twenty-nine says most.'],
              ['Delal', 'Both are drafts of mine, and both felt true when I '
                        'wrote them.'],
              ['Lina', 'They cannot both be true, and he will notice before '
                       'you do.'],
              ['Delal', 'All payments, then. The tool covers every '
                        'message.'],
              ['Lina', 'Then say every message, and say what is checked by '
                       'hand as well.'],
              ['Delal', 'Nothing is checked by hand unless the tool stops '
                        'it.'],
              ['Lina', 'Write that. It is a better answer than either '
                       'draft.'],
              ['Delal', 'Should I read the whole thing again for '
                        'contradictions?'],
              ['Lina', 'Twice. Once for contradictions, once reading only '
                       'the answers.'],
              ['Delal', 'Why only the answers?'],
              ['Lina', 'Because that is how he reads it, and it should '
                       'still make sense.']],
      pre=dict(rubric='Before you listen, answer from your own experience.',
          how='Two sentences each, in pairs. Then listen and compare.',
          items=['What does a reader conclude from the words not '
                 'applicable?',
                 'Is there a case where two words really are enough?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say what the two '
                 'words Lina struck out would have left open.',
          example='____________ is where answers go to die.  →  Somewhere',
          pairs=[['____________ is where answers go to die.', 'Somewhere'],
                 ['The bank has no branches outside the ____________ .',
                  'country'],
                 ['No fine was imposed by the ____________ in the last '
                  'three years.', 'supervisor'],
                 ['This is set out at annex six, ____________ one to four.',
                  'pages'],
                 ['The policy is being updated to reflect the new '
                  '____________ rules.', 'reporting'],
                 ['Approval is expected by the ____________ in March.',
                  'board']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which of Lina’s lines '
                 'settles it.',
          example='What is wrong with "somewhere"?  (answers go there to '
                  'die)',
          pairs=[['What does every answer carry?',
                  'its reason, and its annex'],
                 ['What must a pointing answer name?',
                  'the annex and the pages'],
                 ['What does "under review" need added to it?',
                  'what is being reviewed, why, and by when'],
                 ['What do you write when there genuinely is nothing?',
                  'that the bank does not hold it, and why']])}),

 dict(title='Why is this answer different from last year’s?',
      genre='customer telephone call',
      speakers=['Lina Haffar', 'Ms Varga'],
      what='Ms Varga at the correspondent telephoning Lina Haffar because '
           'one answer has changed since the last questionnaire and nobody '
           'explained the change',
      point='A changed answer is not a problem; a changed answer with no '
            'explanation beside it is the thing that starts an '
            'investigation.',
      conv_lines=[['L', 'Last year you said two officers. Now you say '
                        'four.'],
                  ['R', 'Both are true. The unit grew in September.'],
                  ['L', 'Why did nobody write that on the form?'],
                  ['R', 'Because we answered the question and not the '
                        'change.'],
                  ['L', 'I had to telephone a bank to learn it had grown.'],
                  ['R', 'Next year the change and its date go in the '
                        'answer.']],
      conv_note='The caller is not accusing anybody. She is closing a gap '
                'that the form left open and her own file cannot carry.',
      conv_cap='A changed number, a missing sentence, and one telephone '
               'call that should not have been needed.',
      fig=F.step_sequence('WHAT A CHANGED ANSWER SETS OFF',
          ['the new questionnaire is compared with last year’s, line by line',
           'two answers are found that differ, and neither says why',
           'the reviewer cannot close the file on her own judgement',
           'she escalates, or she telephones the respondent bank',
           'the explanation turns out to be ordinary and good news',
           'the file is closed four weeks after it could have been'],
          stop_points=[3],
          note='The stop point is where a sentence you did not write costs '
               'four weeks of somebody else’s time.'),
      fig_cap='Six steps that one sentence in the answer would have '
              'prevented.',
      script=[['Varga', 'Thank you for taking the call. I have the two '
                        'forms in front of me.'],
              ['Lina', 'Last year’s and this year’s.'],
              ['Varga', 'Yes. Question twenty-six. The size of your '
                        'compliance unit.'],
              ['Lina', 'Four officers. That is right.'],
              ['Varga', 'Last year the same question says two.'],
              ['Lina', 'Also right. We recruited two in September.'],
              ['Varga', 'I believe you. My file cannot say I believe you.'],
              ['Lina', 'What does your file need?'],
              ['Varga', 'A reason beside the number, in your own answer.'],
              ['Lina', 'Rather than a telephone call in January.'],
              ['Varga', 'A call is the expensive version of a sentence.'],
              ['Lina', 'Is it only question twenty-six?'],
              ['Varga', 'No. Question nine has changed as well.'],
              ['Lina', 'The ownership. We had a shareholder change in '
                       'June.'],
              ['Varga', 'That one worried me more, if I am honest.'],
              ['Lina', 'Because ownership moving quietly is the pattern you '
                       'look for.'],
              ['Varga', 'It is. And you had told us, in a letter.'],
              ['Lina', 'In June, with the registration extract attached.'],
              ['Varga', 'The letter is in the relationship file, not the '
                        'questionnaire file.'],
              ['Lina', 'Two files, two readers, and neither sees the '
                       'other.'],
              ['Varga', 'That is my institution’s problem and your '
                        'inconvenience.'],
              ['Lina', 'So we repeat the letter inside the answer.'],
              ['Varga', 'One line. Changed in June, notified by letter, '
                        'extract at annex two.'],
              ['Lina', 'That is cheap. I will have the draft amended '
                       'today.'],
              ['Varga', 'I would rather have it next year, done once, than '
                        'today in a hurry.'],
              ['Lina', 'May I ask you something while I have you?'],
              ['Varga', 'Of course.'],
              ['Lina', 'How many of these forty questions do you actually '
                       'read?'],
              ['Varga', 'All of them. I read about sixty of these a '
                        'month.'],
              ['Lina', 'And what makes one easy?'],
              ['Varga', 'Every answer carries its own reason, so I never '
                        'have to ask.'],
              ['Lina', 'And what makes one slow?'],
              ['Varga', 'Short answers. They look efficient and they cost '
                        'me a week each.'],
              ['Lina', 'You have just written our drafting rule for us.'],
              ['Varga', 'Then write one more thing in next year’s.'],
              ['Lina', 'Go on.'],
              ['Varga', 'A page at the front listing everything that has '
                        'changed since last time.'],
              ['Lina', 'With the date of each change.'],
              ['Varga', 'With the date. I would read that page first, every '
                        'time.'],
              ['Lina', 'It will be there. Thank you for telephoning instead '
                       'of escalating.'],
              ['Varga', 'I nearly did. The ownership line was two days from '
                        'an escalation.'],
              ['Lina', 'May I ask what would have happened then?'],
              ['Varga', 'It would have gone to a committee that has never '
                        'heard of you.'],
              ['Lina', 'And that committee reads only the papers in front '
                       'of it.'],
              ['Varga', 'Thirty files in an afternoon, and one question '
                        'about each.'],
              ['Lina', 'Whether the relationship can be defended if it is '
                       'examined.'],
              ['Varga', 'You have read the casebook, I see.'],
              ['Lina', 'We teach it. I had not expected to hear it on the '
                       'telephone.'],
              ['Varga', 'It is not a threat. It is what my own file has to '
                        'carry.'],
              ['Lina', 'Then we will make your file easy to carry.'],
              ['Varga', 'That is the whole of it. Nobody here wants to '
                        'close an account.'],
              ['Lina', 'Send me the three lines you would most like '
                       'changed.'],
              ['Varga', 'I will send them this afternoon, with the question '
                        'numbers.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['Why would a changed answer worry a reader more than a bad '
                 'one?',
                 'What is the cheapest way to stop that worry?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say why Ms Varga '
                 'needs it.',
          example='A call is the ____________ version of a sentence.  →  '
                  'expensive',
          pairs=[['A call is the ____________ version of a sentence.',
                  'expensive'],
                 ['Changed in June, notified by letter, extract at '
                  '____________ two.', 'annex'],
                 ['Ownership moving ____________ is the pattern you look '
                  'for.', 'quietly'],
                 ['Short answers look ____________ and cost me a week '
                  'each.', 'efficient'],
                 ['A page at the front listing everything that has '
                  '____________ .', 'changed'],
                 ['The ownership line was two days from an ____________ .',
                  'escalation']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which line of the call '
                 'settles it.',
          example='What makes a questionnaire easy for her?  (every answer '
                  'carries its reason)',
          pairs=[['What makes a questionnaire easy to read?',
                  'every answer carries its own reason'],
                 ['Why did the letter not help?',
                  'it was in a different file from the questionnaire'],
                 ['What page does she want at the front?',
                  'everything that has changed, with dates'],
                 ['What nearly happened to the ownership line?',
                  'it was two days from being escalated']])}),
],
read_intro='Three texts. The first is six questions from a real-shaped '
           'questionnaire with the answers one bank gave. The second is one '
           'page on why an incomplete answer is read as a refusal. The '
           'third is a termination letter, and the three answers behind it.',
reading=[
 dict(title='Six questions, and the answers one bank gave',
      genre='annotated form',
      source='Barada Bank, correspondent file, 2024 return',
      source_tier='internal',
      point='A good answer is longer than the question, states its reason, '
            'and names the document that proves it.',
      fig=F.mini_table('SIX QUESTIONS, AND WHAT EACH ONE IS AFTER',
          ['The question', 'What the reader is establishing'],
          [['the operating licence',
            'that we are a bank at all, and still licensed'],
           ['the ownership structure',
            'that nobody is hiding behind a company'],
           ['payable-through accounts',
            'that nobody unscreened is using our account'],
           ['sanctions screening',
            'that a name on a list would be caught here'],
           ['regulatory action', 'that we would tell him if it happened'],
           ['the governance framework',
            'that somebody above the officer is responsible']],
          highlight=[2]),
      fig_cap='Six questions. Not one of them is about the words in it.',
      text=['A correspondent questionnaire looks like a form and behaves '
            'like an interview. The institution asking is deciding whether '
            'to keep an account open for a bank its officers have never '
            'visited, in a country most of them will never see. Nothing in '
            'the exchange is personal. The reader is being asked the same '
            'questions by somebody above him, and the answers he receives '
            'are the only evidence he will ever have.',
            'Question one asks for the operating licence: its number, the '
            'authority that issued it, and the date. The answer gives all '
            'three and attaches the licence at annex one. A bank that '
            'answers with a number alone invites a second letter, and a '
            'second letter costs a fortnight at each end. Nothing is gained '
            'by making the reader ask twice.',
            'Question two asks for the ownership structure. Here the '
            'discipline is to follow the chain to its end. A shareholder '
            'that is a company is not an answer; it is the next question. '
            'The bank sets out each layer, names the ultimate parent, and '
            'attaches the registration extract that shows it. Where a layer '
            'is held by a state body, that is said plainly, with the name '
            'of the body.',
            'Question three asks whether the bank permits payable-through '
            'accounts. The honest answer is one word, and the useful answer '
            'is three sentences: the bank does not permit them, this is '
            'prohibited by the account-opening policy at annex six, and '
            'every account has a single verified holder checked before any '
            'payment leaves. The reader now has the answer, the rule and '
            'the control, and can close the question without writing back.',
            'Question four asks about sanctions screening, and the answer '
            'names the tool, the lists it screens against, how often those '
            'lists are updated, and who maintains the arrangement. Question '
            'five asks whether the bank has been the subject of regulatory '
            'action. No fine was imposed by the supervisor in the last '
            'three years; one observation was made in 2023 and closed in '
            'the same year, and the closure letter is at annex nine. '
            'Disclosing the observation costs nothing. Concealing it would '
            'cost the relationship if it surfaced later from another '
            'source.',
            'Question six asks for the governance framework, which is where '
            'new officers are tempted to send a diagram and stop. The '
            'answer sends the diagram and one page of text: which committee '
            'approves what, who reports to the board, how often, and what '
            'the board sees. The point of the question is not the chart. It '
            'is whether anybody above the officer answering is accountable '
            'for the answer, and the chart alone does not say so.',
            'Read the six answers together and a pattern comes out of them. '
            'Each one states a fact, gives the reason that makes the fact '
            'what it is, and names the document a stranger could check it '
            'against. Nothing is asserted about the bank’s own good '
            'character, because nobody at the other end can test such a '
            'claim and every bank makes it. What can be tested is a licence '
            'number, a registration extract, a dated closure letter and a '
            'set of terms of reference. Six answers of that shape close six '
            'questions, and a seventh letter never comes.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What is a correspondent reader actually deciding?',
                 'Why is a one-word answer sometimes expensive?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='A form that behaves like an ____________ .  →  interview',
          pairs=[['A questionnaire looks like a form and behaves like an '
                  '____________ .', 'interview'],
                 ['A shareholder that is a company is not an answer; it is '
                  'the next ____________ .', 'question'],
                 ['The useful answer gives the answer, the rule and the '
                  '____________ .', 'control'],
                 ['Disclosing the observation costs ____________ .',
                  'nothing'],
                 ['A second letter costs a ____________ at each end.',
                  'fortnight'],
                 ['The point of question six is whether anybody above the '
                  'officer is ____________ .', 'accountable']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the text '
                 'settles it.',
          example='What does a licence answer attach?  (the licence, at '
                  'annex one)',
          pairs=[['Why follow an ownership chain to its end?',
                  'a company shareholder is only the next question'],
                 ['What three things does the payable-through answer give?',
                  'the answer, the rule and the control'],
                 ['Why disclose a closed observation?',
                  'it costs nothing and concealment costs the relationship'],
                 ['Why is a diagram alone not enough for question six?',
                  'it does not show who is accountable']])}),

 dict(title='Why silence is read as a refusal', genre='argued explanation',
      source='Barada Bank, correspondent banking manual, section 2',
      source_tier='internal',
      point='A reader who cannot telephone you has to interpret a gap, and '
            'every interpretation available to him is worse than the truth.',
      fig=F.contrast('WHAT A GAP MEANS TO YOU, AND TO HIM',
          'what you meant', ['the question did not apply',
                             'the figure was not to hand',
                             'another department had not replied',
                             'the policy was being rewritten'],
          'what he must consider', ['you did not read it',
                                    'you do not measure it',
                                    'you do not control it',
                                    'something went wrong'],
          'four ordinary reasons',
          'four conclusions he is paid to consider'),
      fig_cap='He is not assuming the worst out of unkindness. He is '
              'assuming it because nothing on the page rules it out.',
      text=['The hardest thing to teach a new officer about a questionnaire '
            'is that the reader is not allowed to be reasonable. He is '
            'allowed to be fair, which is a different thing. Fairness means '
            'reading what is in front of him carefully. It does not mean '
            'supplying, out of goodwill, the sentence that the respondent '
            'bank left out.',
            'Consider a blank. An officer leaves question eight blank '
            'because the bank has no branches abroad and the question is '
            'about overseas branch supervision. To her the blank is '
            'obvious. To the reader it is one of four things: the question '
            'does not apply, the answer is embarrassing, nobody got to it, '
            'or the bank does not know. He cannot choose between those four '
            'on the evidence he has, and he cannot leave the file open for '
            'ever, so he writes a second letter or he records the gap and '
            'moves the relationship into a slower queue.',
            'Now consider the words not applicable. They remove one of the '
            'four possibilities and leave three. They tell him the officer '
            'read the question. They do not tell him why the question does '
            'not apply, and the reason matters: a bank with no overseas '
            'branches is in a different position from a bank whose overseas '
            'branches are supervised by somebody else. Two words have done '
            'a quarter of the work.',
            'The sentence that finishes the job is short. The bank has no '
            'branches outside the country, and no plan to open one in the '
            'next two years. Eighteen words. They close the question, '
            'answer the obvious follow-up, and leave the reader nothing to '
            'interpret. The cost of writing them is thirty seconds. The '
            'cost of not writing them, measured honestly, is a second '
            'letter, two more weeks, and a note in a file that says the '
            'answers were incomplete.',
            'The same logic applies to every pointing answer. See attached '
            'asks a reader with sixty of these a month to search a bundle '
            'for you, and a reader who searches once will not search twice. '
            'This is set out at annex six, pages one to four names the '
            'place and ends the search. There is no version of the first '
            'that is faster for anybody, including the officer who wrote '
            'it, because she is the one who answers the second letter.',
            'None of this is about being forthcoming for its own sake. It '
            'is about the arithmetic of a relationship. Each unexplained '
            'answer is a small debt, payable later, at interest, by '
            'somebody in your own bank. Each answer that carries its reason '
            'and its annex is a question that never comes back. A '
            'questionnaire written on that principle takes a week longer to '
            'draft and saves two months of correspondence, and the officer '
            'who has done it once never drafts one the other way again.'],
      pre=dict(rubric='Before you read, answer from the first text.',
          how='Two sentences each, in pairs. Then read and compare.',
          items=['What four things can a blank mean to a reader?',
                 'Why can a fair reader not simply assume the ordinary '
                 'explanation?']),
      **{'while': dict(kind='short',
          rubric='Read, then answer in the words of the text, and say which '
                 'paragraph settles it.',
          example='What is the reader allowed to be?  →  fair, not '
                  'reasonable',
          pairs=[['What is the reader allowed to be?',
                  'fair, and not reasonable'],
                 ['How much of the work do the words not applicable do?',
                  'a quarter of the work'],
                 ['How long does it take to write the eighteen words?',
                  'thirty seconds'],
                 ['What is each unexplained answer?',
                  'a small debt, payable later, at interest']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which line of the text '
                 'settles it.',
          example='How many words close question eight?  (eighteen)',
          pairs=[['What is the difference between fair and reasonable here?',
                  'fair reads carefully; reasonable supplies what is '
                  'missing'],
                 ['What does "not applicable" leave open?',
                  'why the question does not apply'],
                 ['Who pays for an unexplained answer?',
                  'the officer who wrote it, later'],
                 ['What does a week of extra drafting buy?',
                  'two months of correspondence saved']])}),

 dict(title='A termination letter, and the three answers behind it',
      genre='case note',
      source='the Institute of Banking Studies, correspondent banking '
             'casebook',
      source_tier='published',
      point='A relationship is almost never ended by one bad answer; it is '
            'ended by a pattern of answers that leave the reader unable to '
            'defend the file.',
      fig=F.step_sequence('FROM THREE ANSWERS TO A TERMINATION NOTICE',
          ['the return arrives, complete on its face, and is read',
           'three answers give a fact with no reason and no annex',
           'a clarification letter is sent and answered in the same style',
           'the reviewer records that she cannot evidence the relationship',
           'the file goes to a committee that has never heard of the bank',
           'a termination notice is issued, giving ninety days'],
          stop_points=[3],
          note='The stop point is the second letter. The same style twice '
               'is read as a position, not an oversight.'),
      fig_cap='Six steps, and the bank that was terminated never knew which '
              'three answers did it.',
      text=['The case is published in outline, with the names removed. A '
            'mid-sized bank had held a correspondent account for eleven '
            'years without incident. Its payments were small, its business '
            'was ordinary, and it had never been the subject of any '
            'regulatory action. In the twelfth year it received a '
            'termination notice giving ninety days and no explanation '
            'beyond a reference to commercial policy.',
            'What the casebook reconstructs, from the correspondent’s own '
            'file, is that three answers decided it. The first was question '
            'nine, on ownership. A shareholder holding nineteen per cent '
            'was given as a company name, with no further layer and no '
            'extract attached. The second was question twenty-two, on the '
            'monitoring of unusual payments, answered with the words '
            'appropriate systems are in place. The third was question '
            'thirty-one, on training, answered with a single figure and no '
            'period: ninety-two per cent.',
            'None of those three answers is false. The nineteen per cent '
            'shareholder was a holding company owned by two named '
            'individuals, both unremarkable. The monitoring systems were '
            'real and were later described, in a letter, in terms the '
            'reviewer accepted. The ninety-two per cent was a true figure '
            'for the previous calendar year. Every one of the three could '
            'have been completed in a sentence.',
            'The clarification letter asked for exactly those three things. '
            'It was answered within the deadline, politely, and in the same '
            'style: the shareholder was described as a private holding '
            'company, the systems as fully compliant, and the training '
            'figure repeated. At that point the reviewer wrote the sentence '
            'that ended the relationship. She recorded that she was unable '
            'to evidence the ownership of a nineteen per cent holding or '
            'the operation of transaction monitoring, and that a '
            'clarification had not produced the evidence.',
            'The file then left her desk. The committee that received it '
            'had never heard of the bank, had no view about the country, '
            'and had thirty files that afternoon. It had one question: can '
            'this relationship be defended if it is examined? On the papers '
            'in front of it, the answer was no, and the notice was issued '
            'the same week.',
            'The lesson the casebook draws is not that the correspondent '
            'behaved well, and it does not argue that it did. The lesson is '
            'about where the decision was actually made. It was not made in '
            'the committee, which only read what was in front of it. It was '
            'made eleven months earlier, by whoever wrote three short '
            'answers and nobody read them back against the question. A '
            'relationship of eleven years was carried, at the end, by three '
            'sentences that were never written.',
            'There is a second lesson, which the casebook leaves to the '
            'reader. Nobody in the terminated bank ever learned which three '
            'answers had done it. The notice referred to commercial policy, '
            'as such notices do, and the officers who had drafted the '
            'return went on drafting returns in the same style for other '
            'correspondents. A bank cannot correct a habit nobody has told '
            'it about. That is the argument for reading your own return '
            'once, as a stranger would, before anybody signs it.'],
      pre=dict(rubric='Before you read, answer from the second text.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Can one short answer end a relationship on its own?',
                 'What does a committee that has never heard of your bank '
                 'read?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why it is the '
                 'turning point.',
          example='A notice giving ninety ____________ .  →  days',
          pairs=[['The account had been held for eleven ____________ '
                  'without incident.', 'years'],
                 ['Question twenty-two was answered with the words '
                  '____________ systems are in place.', 'appropriate'],
                 ['The training answer gave a figure and no ____________ .',
                  'period'],
                 ['The clarification was answered in the same '
                  '____________ .', 'style'],
                 ['She recorded that she was unable to ____________ the '
                  'ownership.', 'evidence'],
                 ['The committee had one question: can this relationship be '
                  '____________ ?', 'defended']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which paragraph settles '
                 'it.',
          example='Where was the decision actually made?  (eleven months '
                  'earlier, by the drafter)',
          pairs=[['Were any of the three answers false?',
                  'no, all three were true'],
                 ['What did the second letter establish?',
                  'that the style was a position, not an oversight'],
                 ['What was the committee’s only question?',
                  'whether the relationship could be defended'],
                 ['Where was the decision really made?',
                  'eleven months earlier, by whoever drafted three '
                  'answers']])}),
],
speaking=[
 dict(title='Read the question, name the worry, answer it',
      genre='drafting role-play',
      point='Before you draft any answer aloud, say what the reader is '
            'trying to establish. The answer then writes itself.',
      rubric='In threes. One reads a question aloud. One names what the '
             'reader is establishing. One gives the answer in the three '
             'parts: the answer, the rule, and how we would know.',
      how='Use the four frames. Change roles after every two questions, so '
          'that each of you does all three jobs twice.',
      ask='Which question in your own bank’s last return was answered '
          'without its reason?',
      icons=['speech', 'kycfolder', 'tick'],
      conv=['Nour Tannous', 'Delal Osman'],
      conv_lines=[['L', 'Question twenty-one. Sanctions screening.'],
                  ['R', 'He is establishing that a listed name is caught '
                        'here.'],
                  ['L', 'Then answer it in three parts.'],
                  ['R', 'The bank maintains a screening tool covering all '
                        'payments.'],
                  ['L', 'The rule and the control.'],
                  ['R', 'Lists are updated daily; compliance maintains it, '
                        'annex eight.']],
      conv_note='Three jobs, three voices. Nobody drafts and judges the '
                'same line in the same breath.',
      model=[['Nour', 'Question twenty-six. The size of the compliance '
                      'unit.'],
             ['Delal', 'He is establishing that somebody is actually doing '
                       'the work.'],
             ['Nour', 'Answer it.'],
             ['Delal', 'The unit has four officers, two recruited in '
                       'September.'],
             ['Nour', 'Why the date?'],
             ['Delal', 'Because the figure changed, and the change needs '
                       'its reason.'],
             ['Nour', 'And the annex?'],
             ['Delal', 'The structure is set out at annex five, page two.']],
      frame=[['Change this', 'to this'],
             ['the question', 'any question from any questionnaire'],
             ['the worry', 'what the reader is trying to establish'],
             ['the answer', 'one of the four frames, said whole'],
             ['the annex', 'the document and the page, every time']],
      fig=F.icon_cards('THREE THINGS TO SAY, IN THIS ORDER',
          [('the question, read aloud', 'kycfolder'),
           ('what the reader is establishing', 'person'),
           ('the answer, with its rule and its annex', 'attachment')],
          cols=3,
          note='Say all three before you write anything down. The middle '
               'card is the one that is always skipped.'),
      fig_cap='Three cards, one order. Skip the middle one and you answer '
              'the words instead of the question.',
      checklist=['I read the question aloud before answering it.',
                 'I said what the reader was trying to establish.',
                 'I used one of the four frames.',
                 'I named the annex and the page.',
                 'I did not write a short answer with its reason left '
                 'out.']),

 dict(title='Asking a counterparty what a question means',
      genre='institutional telephone call',
      point='Asking for clarification is not evasion if you say what you '
            'think the question means and offer the answer to both '
            'readings.',
      rubric='In pairs, on the telephone. One is the respondent officer who '
             'cannot tell which of two things a question is asking. One is '
             'the correspondent reviewer who did not write the form.',
      how='Say the question, say the two readings, offer to answer both, '
          'and give a date. Then swap, with a different question.',
      ask='What stops officers in your bank from telephoning to ask?',
      icons=['phone', 'speech', 'calendar'],
      conv=['Delal Osman', 'Ms Varga'],
      conv_lines=[['L', 'Question fourteen. Two readings, and I want the '
                        'right one.'],
                  ['R', 'Tell me both and I will say which we mean.'],
                  ['L', 'Accounts for other banks, or accounts for '
                        'exchange houses?'],
                  ['R', 'Both, in fact. The form is older than the '
                        'question.'],
                  ['L', 'Then I answer both, separately, by Thursday.'],
                  ['R', 'Separately is exactly right. Thank you for '
                        'asking.']],
      conv_note='Nothing here is a concession. Two readings named out loud '
                'cost one minute and prevent a wrong answer on a signed '
                'form.',
      model=[['Delal', 'May I ask about question fourteen before I draft '
                       'it?'],
             ['Varga', 'Go ahead.'],
             ['Delal', 'It asks about accounts held for other financial '
                       'institutions.'],
             ['Varga', 'That is right.'],
             ['Delal', 'I can read that as other banks, or as exchange '
                       'houses as well.'],
             ['Varga', 'Answer it as both, with the two numbers '
                       'separately.'],
             ['Delal', 'And if we hold none of the second kind?'],
             ['Varga', 'Then say so, and say since when.']],
      frame=[['Change this', 'to this'],
             ['the question number', 'any question you cannot read once'],
             ['reading one', 'the narrow reading, said plainly'],
             ['reading two', 'the wide reading, said plainly'],
             ['the offer', 'to answer both, separately, by a named day']],
      fig=F.mini_table('ASKING WITHOUT SOUNDING EVASIVE',
          ['Sounds evasive', 'Sounds like an officer'],
          [['We are not sure what you mean.',
            'I can read this two ways; here are both.'],
           ['Could you clarify the question?',
            'Does it cover exchange houses as well as banks?'],
           ['We will come back to you.',
            'I will answer both readings separately by Thursday.'],
           ['It depends how you define it.',
            'On the narrow reading, four; on the wide reading, nine.']],
          highlight=[3]),
      fig_cap='The right column is longer and nobody reads it as a delay.',
      checklist=['I named the question by its number.',
                 'I said both readings in plain words.',
                 'I offered to answer both, separately.',
                 'I gave a day, not a word like shortly.',
                 'I did not ask them to define their own question for '
                 'me.']),

 dict(title='Signing it, and saying what you have signed',
      genre='senior review',
      point='The person who signs an attestation says out loud what it '
            'commits the bank to, and the drafter confirms each one.',
      rubric='In pairs. One is the senior officer about to sign. One is the '
             'drafter. The signer names three things the document commits '
             'the bank to; the drafter confirms or corrects each.',
      how='Use the frames. The signer must find at least one undertaking '
          'and say how long it lasts. Swap and use a different return.',
      ask='Who signs these in your bank, and how long do they have the '
          'draft before signing it?',
      icons=['signature', 'clock', 'balance'],
      conv=['Lina Haffar', 'Delal Osman'],
      conv_lines=[['L', 'Before I sign, tell me what I am promising.'],
                  ['R', 'To notify any change in ownership within ten '
                        'days.'],
                  ['L', 'For how long does that promise run?'],
                  ['R', 'Until the relationship ends, or we withdraw it in '
                        'writing.'],
                  ['L', 'And who in this bank knows that on a Tuesday in '
                        'June?'],
                  ['R', 'Nobody yet. That is the gap I have to close.']],
      conv_note='The signature is the cheap part. The sentence about who '
                'will remember the promise is the expensive one.',
      model=[['Lina', 'Three things this commits us to. You first.'],
             ['Delal', 'That every answer is true as at the first of '
                       'March.'],
             ['Lina', 'Second.'],
             ['Delal', 'To notify any ownership change within ten days.'],
             ['Lina', 'Third.'],
             ['Delal', 'To give them the audited accounts each year '
                       'unasked.'],
             ['Lina', 'That third one is new. Who has agreed to do it?'],
             ['Delal', 'Nobody. I will take it out or get it owned '
                       'today.']],
      frame=[['Change this', 'to this'],
             ['the document', 'any attestation page from any return'],
             ['commitment one', 'the truth of the answers, at a named date'],
             ['commitment two', 'an undertaking, with how long it runs'],
             ['the gap', 'who in the bank will remember it next June']],
      fig=F.step_sequence('WHAT A SIGNATURE DOES, IN ORDER',
          ['the drafter names each commitment out loud',
           'the signer asks how long each undertaking runs',
           'the signer asks who inside the bank will remember it',
           'an undertaking with no owner is removed or given one',
           'the attestation is signed, with the date of the facts',
           'the owned undertakings are written into somebody’s diary'],
          stop_points=[4],
          note='The stop point is the only one that matters a year later: '
               'a promise with no owner is a promise that will be broken.'),
      fig_cap='Six steps before a signature. The fourth is the one that '
              'keeps the bank honest.',
      checklist=['I named three things the document commits us to.',
                 'I said how long each undertaking runs.',
                 'I named who inside the bank will remember it.',
                 'I removed or found an owner for any undertaking without '
                 'one.',
                 'I gave the date the facts are true as at.']),
],
writing=[
 dict(title='Six answers, each carrying its reason',
      genre='completed questionnaire extract',
      point='Six answers written to the house rule: the frame, the reason, '
            'and the annex with its page.',
      rubric='Write the bank’s answers to six questions: the operating '
             'licence, the ownership structure, payable-through accounts, '
             'sanctions screening, regulatory action, and the governance '
             'framework.',
      how='Use the four frames. Every answer names its annex and its page. '
          'Where the bank does not hold something, say so and say why in '
          'the same sentence.',
      prompts=['the licence: number, authority, date, annex',
               'the ownership: each layer, the ultimate parent, the extract',
               'payable-through accounts: the answer, the rule, the control',
               'screening: the tool, the lists, who maintains it',
               'regulatory action: what happened, when, and how it closed',
               'governance: which committee, reporting to whom, how often'],
      scaffold=['Licence: number ____________ , issued by ____________ on '
                '____________ . Annex ____________ .',
                'Ownership: ____________ per cent held by ____________ , '
                'whose ultimate parent is ____________ . Annex '
                '____________ .',
                'Payable-through accounts: the bank does not permit them. '
                'This is prohibited by ____________ . Each account has '
                '____________ .',
                'Screening: the bank maintains ____________ , screening '
                'against ____________ , updated ____________ .',
                'Regulatory action: ____________ was made in ____________ '
                'and closed in ____________ . Annex ____________ .',
                'Governance: ____________ approves ____________ and reports '
                'to ____________ ____________ times a year.'],
      model=['Licence: number 1104, issued by the central bank on 12 June '
             '2009 and current. Annex 1.',
             'Ownership: 54 per cent held by Qasioun Holding, whose '
             'ultimate parent is a family partnership of three named '
             'individuals; 19 per cent held by Orontes Investment Company, '
             'ultimately owned by two named individuals; 27 per cent held '
             'by the state investment body. Registration extracts at annex '
             '2, pages 1 to 6.',
             'Payable-through accounts: the bank does not permit them. This '
             'is prohibited by the account-opening policy, annex 6, clause '
             '4. Each account has a single verified holder, checked before '
             'any payment is released.',
             'Screening: the bank maintains a payment screening tool '
             'covering all outgoing and incoming payments, screening '
             'against the published international lists and the central '
             'bank’s own list, updated daily. The tool is maintained by the '
             'compliance unit. Annex 8.',
             'Regulatory action: no fine has been imposed on the bank. One '
             'supervisory observation was made in March 2023 concerning '
             'record retention and was closed in November 2023. The closure '
             'letter is at annex 9.',
             'Governance: the compliance committee approves policy and '
             'reports to the board four times a year; the board receives a '
             'written compliance report at each of those meetings. The '
             'terms of reference are at annex 10, pages 1 to 3.'],
      fig=F.mini_table('WHAT EACH ANSWER MUST CARRY',
          ['The part', 'Without it, the reader'],
          [['the frame', 'cannot tell fact from promise'],
           ['the reason', 'must choose between four explanations'],
           ['the annex and page', 'searches once and then stops'],
           ['the date', 'cannot tell when it stopped being true']],
          highlight=[3]),
      fig_cap='Four parts. The fourth is the one nobody misses until a year '
              'later.',
      checklist=['Every answer uses one of the four frames.',
                 'Every answer carries its reason in the same sentence.',
                 'Every answer that rests on a document names the annex and '
                 'the page.',
                 'The ownership is followed to a person or a state body.',
                 'The closed observation is disclosed, not omitted.']),

 dict(title='The page at the front: what has changed',
      genre='covering page',
      point='A page listing every change since the last return, with its '
            'date, is read first and prevents the telephone call.',
      rubric='Write the covering page Ms Varga asked for: every answer that '
             'has changed since last year, what it changed from and to, the '
             'date of the change, and where the evidence is.',
      how='One line per change, in question order. Each line gives the old '
          'position, the new position, the date, and the annex. No line '
          'explains or apologises.',
      prompts=['the question number and what it asks',
               'what the answer was last year',
               'what it is this year',
               'the date the fact changed',
               'the annex where the change is evidenced'],
      scaffold=['Q____  ____________ : was ____________ , now ____________ '
                '. Changed ____________ . Annex ____________ .',
                'Q____  ____________ : was ____________ , now ____________ '
                '. Changed ____________ . Annex ____________ .',
                'Q____  ____________ : was ____________ , now ____________ '
                '. Changed ____________ . Annex ____________ .',
                'Q____  ____________ : was ____________ , now ____________ '
                '. Changed ____________ . Annex ____________ .',
                'No other answer has changed since the return of '
                '____________ .',
                'Each change above was notified at the time, except where '
                'stated.'],
      model=['Q9  Ownership: was 19 per cent held by Orontes Investment '
             'Company, now 19 per cent held by two named individuals '
             'directly. Changed 14 June 2024, notified by letter of 18 June '
             '2024. Annex 2, page 4.',
             'Q26  Size of the compliance unit: was two officers, now four. '
             'Changed 1 September 2024 on the recruitment of two officers. '
             'Annex 5, page 2.',
             'Q31  Staff trained in the year: was 92 per cent for 2023, now '
             '97 per cent for 2024. Changed with the completion of the '
             'December course. Annex 12.',
             'Q34  Branch network: was 18 branches, now 17. Changed 30 '
             'April 2024 on the closure of the Hama Street branch. Annex '
             '13.',
             'No other answer has changed since the return of 4 March '
             '2024.',
             'Each change above was notified at the time, except Q31, which '
             'is an annual figure and is not separately notifiable.'],
      fig=F.contrast('TWO WAYS TO HANDLE A CHANGED ANSWER',
          'leave it to be found', ['the number simply differs',
                                   'the reviewer compares line by line',
                                   'she cannot close it on her judgement',
                                   'a letter, or an escalation'],
          'put it at the front', ['the change is the first thing read',
                                  'the date and the annex are beside it',
                                  'she closes the question at once',
                                  'nothing leaves her desk'],
          'four weeks, and a note on the file',
          'one page, written once'),
      fig_cap='The same four changes, handled two ways. Only the cost is '
              'different.',
      checklist=['Every changed answer is listed, in question order.',
                 'Each line gives what it was and what it is.',
                 'Each line gives the date the fact changed.',
                 'Each line names the annex.',
                 'The page says plainly that nothing else has changed.']),

 dict(title='A file note on what we have undertaken',
      genre='internal file note',
      point='Every undertaking given to an outside institution is written '
            'down with an owner and a date, or it will be broken by '
            'somebody who never saw it.',
      rubric='Write the internal note that goes round after the return is '
             'signed: each undertaking the bank has given, who owns it, '
             'what triggers it, and how long it runs.',
      how='One entry per undertaking. Name a department and a post, not a '
          'person, so that the note survives the person leaving.',
      prompts=['what was undertaken, in the words of the return',
               'what event triggers it',
               'how many days the bank then has',
               'which post owns it',
               'when it stops being owed'],
      scaffold=['Undertaking: ____________ . Trigger: ____________ . Time: '
                '____________ . Owner: ____________ .',
                'Undertaking: ____________ . Trigger: ____________ . Time: '
                '____________ . Owner: ____________ .',
                'Undertaking: ____________ . Trigger: ____________ . Time: '
                '____________ . Owner: ____________ .',
                'All of the above run until ____________ .',
                'This note is reviewed when ____________ .',
                'Copies: ____________ , ____________ , ____________ .'],
      model=['Undertaking: to notify any change in the ownership '
             'structure. Trigger: any change in a holding of 10 per cent or '
             'more. Time: 10 days from the change being registered. Owner: '
             'the company secretary.',
             'Undertaking: to notify any regulatory action against the '
             'bank. Trigger: receipt of any formal notice from the '
             'supervisor. Time: 5 working days from receipt. Owner: the '
             'head of compliance.',
             'Undertaking: to provide the audited accounts each year '
             'without being asked. Trigger: board approval of the accounts. '
             'Time: 30 days from approval. Owner: the head of finance.',
             'All of the above run until the relationship ends or the '
             'undertaking is withdrawn in writing and acknowledged.',
             'This note is reviewed when the next return is drafted, and on '
             'any change of owner of any entry above.',
             'Copies: the deputy general manager, the head of compliance, '
             'the company secretary, the head of finance.'],
      fig=F.mini_table('THREE UNDERTAKINGS, AND WHO FAILS THEM',
          ['The undertaking', 'Who breaks it, and how'],
          [['notify an ownership change',
            'a registration filed with nobody told'],
           ['notify a regulatory notice',
            'a letter that stays in one department'],
           ['send the accounts unasked',
            'a year when nobody remembers it is owed'],
           ['any undertaking with no named owner',
            'everybody, within about fourteen months']],
          highlight=[3]),
      fig_cap='Three promises and one rule. The last row is the only one '
              'that is certain.',
      checklist=['Every undertaking in the return appears in the note.',
                 'Each has a trigger stated as an event.',
                 'Each has a number of days.',
                 'Each is owned by a post, not a person.',
                 'The note says when it is next reviewed.']),
],
cases_intro='Three situations from one correspondent file. Work in threes: '
            'two argue it out and one holds the questionnaire and reads '
            'back, word for word, what the question actually asks. Twelve '
            'minutes each for the first two, eighteen for the third.',
cases=[
 dict(title='The question we cannot answer in one word', tier='B',
      who=['Delal Osman', 'Nour Tannous'],
      point='A question whose honest answer is complicated is answered in '
            'full, at length, with the complication stated first.',
      situation=['Question seventeen asks whether the bank holds any '
                 'accounts for money service businesses. The honest answer '
                 'is that it holds four, that two of them are exchange '
                 'houses licensed by the central bank, that one is an '
                 'exchange house whose licence application is pending, and '
                 'that the fourth is a company that describes itself as a '
                 'trading firm and whose payment pattern looks like a money '
                 'service business to everybody in compliance.',
                 'The return is due on Thursday. One senior colleague wants '
                 'the answer to be four, with a note that all are licensed, '
                 'on the ground that the fourth is legally a trading firm '
                 'and the pending one will be licensed within weeks. '
                 'Another wants the whole position set out. Nobody is '
                 'proposing to write anything untrue.'],
      facts=['The bank holds four such accounts.',
             'Two are licensed; one application is pending.',
             'The fourth is legally a trading firm.',
             'The return is due on Thursday.'],
      question='What do you write, and in what order do you write it?',
      questions=['Write the answer to question seventeen, in full, as you '
                 'would send it.',
                 'What is lost by writing four, all licensed, and what is '
                 'lost by writing the whole position?',
                 'The fourth account is the real question. Say in your own '
                 'words where that question goes, and what you write on the '
                 'form in the meantime.'],
      how='In threes. Twelve minutes. One is the drafter, one the senior '
          'colleague who wants it short, one holds the question and reads '
          'it back whenever the talk goes off the question.',
      ask='Say the first sentence of your answer out loud.',
      words=['the questionnaire', 'to disclose', 'the annex',
             'the attestation'],
      language=[['Putting the complication first',
                 ['The bank holds four such accounts, of which one is '
                  'pending licence.',
                  'One further account requires explanation and is dealt '
                  'with below.']],
                ['Describing a doubt without ruling on it',
                 ['The fourth account is held by a company registered as a '
                  'trading firm.',
                  'Its payment pattern has been referred to the compliance '
                  'committee.']],
                ['Saying where it goes',
                 ['The committee meets on the twelfth and the outcome will '
                  'be notified.',
                  'We will write to you with the outcome within ten days of '
                  'that meeting.']]]),

 dict(title='The box nobody can fill', tier='B',
      who=['Delal Osman', 'Lina Haffar'],
      point='An ownership chain that stops at a company is not an answer, '
            'and the bank that cannot complete it says exactly where it '
            'stops and what it has done to get further.',
      situation=['The ownership chart is complete except for one box. A '
                 'holding of eleven per cent stands in the name of a '
                 'company registered in another country. The company '
                 'secretary has written to it twice. The registered agent '
                 'has replied that it does not disclose beneficial '
                 'ownership to third parties and has referred the bank to '
                 'the public register, which names only the agent.',
                 'The shareholder has held the eleven per cent for nine '
                 'years, votes with the majority at every meeting, and has '
                 'never sought a board seat. Nobody in the bank believes '
                 'there is anything behind it. Nobody in the bank can prove '
                 'it either, and the questionnaire asks for the beneficial '
                 'owner of every holding above ten per cent.'],
      facts=['An eleven per cent holding stops at a company.',
             'Two letters have been sent and answered unhelpfully.',
             'The public register names only the agent.',
             'The holding has been unchanged for nine years.'],
      question='What goes in the box, and what goes with it?',
      questions=['Write the answer, including what the bank has done and '
                 'what it has not been able to establish.',
                 'Say what nine unchanged years of a holding prove and '
                 'what they do not prove, and decide on that basis whether '
                 'the fact belongs in the answer.',
                 'The reader may escalate this. Write the one sentence that '
                 'makes escalation less likely without claiming anything '
                 'you cannot evidence.'],
      how='In threes. Twelve minutes. One is the drafter, one the deputy '
          'general manager who has to sign it, one holds the question about '
          'beneficial ownership and reads it back exactly.',
      ask='Say out loud the sentence you would not write.',
      words=['the ownership structure', 'to disclose', 'the annex',
             'the undertaking'],
      language=[['Naming the limit of what you know',
                 ['The bank has not been able to establish the beneficial '
                  'ownership of this holding.',
                  'The registered agent declines to disclose it, and the '
                  'public register names only the agent.']],
                ['Showing the work you did',
                 ['The company secretary wrote on 3 February and 19 March; '
                  'both replies are at annex 3.',
                  'The holding and its voting record are set out at annex '
                  '2, page 5.']],
                ['Undertaking what you can',
                 ['The bank undertakes to notify you if the beneficial '
                  'ownership is established.',
                  'The bank undertakes to report any change in this holding '
                  'within ten days.']]]),

 dict(title='Two deadlines, one week', tier='C',
      who=['Lina Haffar', 'Delal Osman'],
      point='When a questionnaire and a board paper fall in the same week, '
            'the choice is not which to do well; it is what each one may '
            'borrow from the other.',
      situation=['The correspondent return is due on Thursday. A board '
                 'paper on the compliance programme is due to the board '
                 'secretary on Wednesday for a meeting the following '
                 'Tuesday. Both need the same five facts: the size of the '
                 'unit, the screening arrangements, the training figures, '
                 'the open supervisory items, and the governance reporting '
                 'line. One officer is drafting both. Two of the five facts '
                 'are held by departments that have not yet replied.',
                 'The deputy general manager is away until Wednesday '
                 'afternoon and is the only person who may sign the '
                 'attestation. The board paper can be signed by the head of '
                 'compliance. One senior colleague has suggested sending '
                 'the return with the two outstanding facts marked as to '
                 'follow, which has never been done in this bank and which '
                 'the manual does not forbid.'],
      facts=['The return is due Thursday; the board paper Wednesday.',
             'Both need the same five facts.',
             'Two of the five have not arrived.',
             'Only the deputy general manager may sign the attestation, and '
             'she returns Wednesday afternoon.'],
      question='What do you do with the week, and what do you refuse to do?',
      questions=['Set out the week, day by day, with who is chasing what '
                 'and who signs what.',
                 'Set out the case for and against marking an answer '
                 'to follow on a signed attestation, and then take a '
                 'position.',
                 'The two documents share five facts and two audiences. Say '
                 'in your own words what each document must say differently '
                 'about the same fact, and why.'],
      how='In threes. Eighteen minutes. One holds the week as a calendar, '
          'one argues for sending on time, one argues for sending complete. '
          'The calendar holder decides at the end and says why.',
      ask='Name the one thing you would not do, whatever the deadline.',
      words=['the attestation', 'the questionnaire', 'the undertaking',
             'to disclose'],
      language=[['Asking for a fact with a deadline in the sentence',
                 ['I need the training figure by Tuesday noon for a '
                  'signed return.',
                  'If it cannot come by then, tell me today so that I can '
                  'write the gap.']],
                ['Writing a gap honestly',
                 ['The bank does not hold the 2024 figure at the date of '
                  'this return.',
                  'It will be provided by 15 March, and the return will be '
                  'supplemented.']],
                ['Saying no to a shortcut',
                 ['I would rather ask for three days than sign something '
                  'marked to follow.',
                  'The attestation covers every answer, and a blank is an '
                  'answer we have not made.']]]),
],
review_intro='Six items. Four are drills and two are the work itself. The '
             'covering page and the ninety-second account of what you have '
             'signed are what this unit is for, so give them the time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say why the nearest other term '
             'would have been wrong.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='A promise about future conduct, in writing.  →  undertaking',
      bank=['the questionnaire', 'the respondent bank',
            'the ownership structure', 'the operating licence',
            'the attestation', 'the annex', 'to disclose',
            'the undertaking'],
      bank_head='The eight terms',
      pics=['kycfolder', 'vaultdoor', 'orgchart', 'signature'],
      pairs=[['A standard set of written questions from an institution that '
              'has never visited you is a ____________ .', 'questionnaire'],
             ['The institution that holds the account and must answer is '
              'the ____________ .', 'respondent bank'],
             ['A chart that must end at a person or a state body sets out '
              'the ____________ .', 'ownership structure'],
             ['Without the ____________ , nothing else in the file matters.',
              'operating licence'],
             ['One signature that binds a whole bank is on the '
              '____________ .', 'attestation'],
             ['The evidence behind an answer, numbered and paginated, is '
              'the ____________ .', 'annex'],
             ['To say something before another source says it for you is to '
              '____________ it.', 'disclose'],
             ['A promise about future conduct, given in writing, is an '
              '____________ .', 'undertaking']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the questionnaire', 'kycfolder'),
           ('the respondent bank', 'vaultdoor'),
           ('the ownership structure', 'orgchart'),
           ('the operating licence', 'civilextract'),
           ('the attestation', 'signature'),
           ('the annex', 'attachment'),
           ('to disclose', 'speech'),
           ('the undertaking', 'signcard')], cols=4,
          note='Cover the words and say them from the pictures, with the '
               'article.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase.'),

 dict(title='Two answers, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the answer '
             'a reader can close the question on, and say what the other '
             'one leaves open.',
      how='Your teacher reads each pair twice, at normal speed. Do not look '
          'at the page while you listen.',
      example='a) Under review.   b) The policy is being updated to reflect '
              'the new reporting rules.  →  b',
      bank=['closes the question', 'leaves it open'],
      bank_head='Which one',
      pics=['speech', 'tick', 'cross', 'attachment'],
      pairs=[['a) Appropriate systems are in place.   b) Payments above a '
              'set size are reviewed by a second officer the same day.',
              'b'],
             ['a) Ninety-two per cent.   b) Ninety-two per cent of staff, '
              'for the year to December 2023.', 'b'],
             ['a) The holding is owned by a private company.   b) The '
              'holding is owned by two named individuals, at annex 3.',
              'b'],
             ['a) No fine was imposed by the supervisor in three years.   '
              'b) We have a clean record.', 'a']],
      fig=F.contrast('TWO ANSWERS, ONE OF THEM UNFINISHED',
          'what closes a question', ['a figure with its period',
                                     'a control with a frequency',
                                     'a name with an annex',
                                     'a fact with who decided it'],
          'what leaves one open', ['a figure on its own',
                                   'the word appropriate',
                                   'a company with no layer behind it',
                                   'a claim about ourselves'],
          'four answers he can file',
          'four answers he must chase'),
      fig_cap='Eight answers, four of them finished. The difference is '
              'never length for its own sake.'),

 dict(title='Six questions, six worries', skill='reading', kind='match',
      rubric='Match each question with what the reader is actually trying '
             'to establish, and say which annex you would attach.',
      how='Work from the first reading. Say the whole sentence.',
      example='Please state the number and date of your licence.  —  '
              'that we are a bank at all',
      bank=['annex 1', 'annex 2', 'annex 5', 'annex 6', 'annex 8',
            'annex 10'],
      bank_head='Which annex',
      pics=['civilextract', 'orgchart', 'kycfolder', 'attachment'],
      pairs=[['Please state the number and date of your licence.',
              'that we are a bank at all, and still licensed'],
             ['Identify the beneficial owner of each holding above ten per '
              'cent.', 'that nobody is standing behind a company'],
             ['Does the bank permit payable-through accounts?',
              'that nobody unscreened is using our account'],
             ['Describe your arrangements for screening payments.',
              'that a listed name would be caught here'],
             ['Has the bank been the subject of regulatory action?',
              'that we would tell him if it happened'],
             ['Set out your governance and board reporting arrangements.',
              'that somebody above the officer is answerable']],
      fig=F.mini_table('SIX QUESTIONS, SIX ANNEXES',
          ['The question', 'What you attach'],
          [['the licence', 'the licence itself'],
           ['the ownership', 'the registration extracts'],
           ['payable-through accounts', 'the account-opening policy'],
           ['screening', 'the screening procedure and list schedule'],
           ['regulatory action', 'the closure letter'],
           ['governance', 'the terms of reference']],
          highlight=[4]),
      fig_cap='Six questions and six documents. An answer with no document '
              'behind it is a claim.'),

 dict(title='Four nominalisations, undone', skill='grammar', kind='short',
      rubric='Rewrite each line so that somebody does something, and say '
             'what you had to find out in order to write it.',
      how='Give the actor, the verb, and a time or a frequency. Where you '
          'would have to ask somebody, say who.',
      example='Reconciliation of the account is performed.  →  The '
              'operations unit reconciles the account every morning.',
      bank=['the compliance unit', 'the operations unit', 'the board',
            'the company secretary', 'the head of finance'],
      bank_head='Possible actors',
      pics=['person', 'desk', 'orgchart', 'clock'],
      pairs=[['Reconciliation of the account is performed.',
              'The operations unit reconciles the account every morning'],
             ['Maintenance of the ownership register is undertaken.',
              'The company secretary keeps the ownership register'],
             ['Review of this policy takes place periodically.',
              'The board reviews this policy once a year'],
             ['Submission of the accounts will be effected.',
              'The head of finance sends the accounts within thirty days of '
              'approval']],
      fig=F.grammar_mnemonic('UNDO IT, OR LEAVE IT',
          [('Verification is undertaken.', 'nobody verifies',
            'leave it only where the actor truly does not matter', 'cross'),
           ('The unit verifies each account.', 'somebody verifies',
            'the reader can rely on this', 'tick'),
           ('Notification will be effected.', 'nobody notifies',
            'a promise with no promisor', 'cross'),
           ('The bank will notify you within ten days.', 'the bank '
            'notifies', 'a promise with a clock on it', 'tick')],
          note='Two pairs. The difference between each pair is one person '
               'and one number.'),
      fig_cap='Four lines. Two of them could be relied on in a dispute.'),

 dict(title='Ninety seconds on what we have signed', skill='speaking',
      rubric='In pairs, take the attestation page you wrote in 8.1 and give '
             'the ninety-second account of it: what it says is true, as at '
             'which date, what the bank has promised, and who owns each '
             'promise.',
      how='Ninety seconds each, timed. The listener marks the checklist and '
          'then names the one promise with the weakest owner.',
      model=[['Delal', 'This attests that every answer is true as at 1 '
                       'March.'],
             ['Lina', 'And the promises?'],
             ['Delal', 'Three. Ownership changes in ten days, owned by the '
                       'company secretary.'],
             ['Lina', 'Second.'],
             ['Delal', 'Regulatory notices in five working days, owned by '
                       'compliance.'],
             ['Lina', 'Third.'],
             ['Delal', 'The accounts each year unasked, owned by finance, '
                       'thirty days from approval.'],
             ['Lina', 'Which of the three would fail first?'],
             ['Delal', 'The third. Nobody has ever been asked to remember '
                       'it in June.']],
      fig=F.icon_cards('FOUR THINGS IN NINETY SECONDS',
          [('what is attested, and as at when', 'signature'),
           ('each promise, in the words of the return', 'signcard'),
           ('who owns each promise, by post', 'orgchart'),
           ('which promise would fail first', 'clock')], cols=4,
          note='The fourth is the one your listener is waiting for.'),
      fig_cap='Four cards, ninety seconds. The fourth card is the whole '
              'point of the exercise.',
      checklist=['I said what is attested and the date it is true as at.',
                 'I named every promise in the words of the return.',
                 'I gave each promise an owner by post.',
                 'I named the promise that would fail first, and why.',
                 'I finished inside ninety seconds.']),

 dict(title='The covering page, in twenty minutes', skill='writing',
      rubric='Write the covering page for a return of your own: every '
             'answer that has changed since the last one, what it changed '
             'from and to, the date, and the annex. Four lines, then the '
             'line that says nothing else has changed.',
      how='Twenty minutes, in question order, one line per change. Invent '
          'the figures if you must, but keep the shape exactly. Then '
          'exchange and mark against the checklist.',
      model=['Q9  Ownership: was 19 per cent held by a holding company, now '
             '19 per cent held by two named individuals. Changed 14 June '
             '2024, notified by letter of 18 June. Annex 2, page 4.',
             'Q22  Transaction monitoring: was reviewed weekly, now '
             'reviewed daily for payments above a set size. Changed 1 '
             'October 2024 on approval of the revised policy. Annex 6, page '
             '7.',
             'Q26  Size of the compliance unit: was two officers, now four. '
             'Changed 1 September 2024. Annex 5, page 2.',
             'Q34  Branch network: was 18 branches, now 17. Changed 30 '
             'April 2024 on the closure of one branch. Annex 13.',
             'No other answer has changed since the return of 4 March '
             '2024.',
             'Each change above was notified at the time, except Q26, which '
             'is not separately notifiable.'],
      fig=F.mini_table('WHAT EACH LINE OF THE PAGE MUST CARRY',
          ['The part', 'Why'],
          [['the question number', 'so he can find it without searching'],
           ['was, and now', 'so he need not compare two forms himself'],
           ['the date it changed',
            'so he can see nothing moved quietly'],
           ['the annex', 'so the change is evidenced, not asserted'],
           ['nothing else has changed',
            'so he can stop looking, which is the whole gift']],
          highlight=[4]),
      fig_cap='Five parts. The last line is the one that saves him an '
              'afternoon.',
      checklist=['Every changed answer is on the page, in question order.',
                 'Each line says what it was and what it is.',
                 'Each line gives the date the fact changed.',
                 'Each line names the annex.',
                 'The page ends by saying plainly that nothing else has '
                 'changed.']),
],
phrase_note='Four groups. The first two are the unit; the last two are what '
            'you say when you cannot answer a question and when somebody '
            'senior wants an answer shortened.',
phrases=[['The four frames',
          ['The bank maintains a screening tool covering all payments.',
           'This is set out at annex 6, pages 1 to 4.',
           'The bank does not hold that report, because the unit was '
           'created in 2021.',
           'The bank undertakes to notify you of any change within ten '
           'days.']],
         ['Finishing an answer',
          ['Ninety-two per cent of staff, for the year to December 2023.',
           'No fine was imposed by the supervisor in the last three years.',
           'The ultimate parent is a partnership of three named '
           'individuals.']],
         ['When you cannot answer it',
          ['The bank has not been able to establish the beneficial '
           'ownership of this holding.',
          'The registered agent declines to disclose it; both replies are '
          'at annex 3.',
          'The bank undertakes to notify you if it is established.']],
         ['When somebody wants it shortened',
          ['A short answer here costs us a second letter and a fortnight.',
           'I would rather send three sentences than answer this twice.',
           'The attestation covers every answer, so a blank is an answer we '
           'have not made.']]],
phrase_fig_title='THIRTEEN SENTENCES',
phrase_fig_cap='Thirteen sentences. The last group is the one to learn by '
               'heart, because you will need it with somebody senior who is '
               'in a hurry and not unreasonable.',

fluency=dict(title='A questionnaire in sixty seconds',
    rubric='Say the whole discipline aloud: what a questionnaire is for, '
           'the four frames, what every answer carries, and what a blank is '
           'read as.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All four frames every time.',
    point='You can state the whole drafting discipline at the speed of a '
          'handover to somebody taking the file over from you.',
    content=['A questionnaire is an interview in writing, read by somebody '
             'who cannot telephone you.',
             'Four frames carry it: maintains, set out at, does not hold, '
             'undertakes to.',
             'Every answer carries its reason, and every answer resting on '
             'a document names the annex and the page.',
             'A risk question needs three parts: the answer, the rule and '
             'the control.',
             'A blank is read as a refusal, and not applicable does a '
             'quarter of the work.',
             'The attestation covers every answer, so a promise with no '
             'owner will be broken.'],
    words=['the questionnaire', 'the attestation', 'the annex',
           'to disclose', 'the undertaking', 'the ownership structure'],
    icons=['kycfolder', 'attachment', 'signature', 'orgchart'],
    ask='Which of the six lines fell out first when you had only sixty '
        'seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='THE QUESTIONNAIRE, ANSWERED, ON ONE PAGE',
end_fig_steps=['A questionnaire is an interview conducted in writing by '
               'somebody who will never meet you.',
               'Four frames carry almost every line: maintains, set out '
               'at, does not hold, undertakes to.',
               'Undo a nominalisation wherever the reader has to rely on '
               'somebody doing something.',
               'A risk question wants the answer, the rule and the '
               'control. A fact question wants the fact and the annex.',
               'Every answer carries its reason, and every annex carries '
               'its page number.',
               'A blank is read as a refusal, and a changed answer with no '
               'explanation is read as concealment.',
               'The attestation covers every answer, and an undertaking '
               'with no owner is a promise already broken.'],
end_fig_cap='The whole of Unit 1 on one page.',
end_fig_note='Seven lines. The fifth saves a fortnight each time and the '
             'last is the one that saves a relationship.',
p10_ask='Which of the seven lines would change the next return your bank '
        'sends?',
p10_recap=['You can answer a formal question completely, in one of four '
           'frames, with its reason and its annex.',
           'You can say in writing what the bank does not know, what it has '
           'done to find out, and what it undertakes if it does.',
           'You can say out loud what an attestation commits the bank to, '
           'and give every undertaking an owner before it is signed.'],
)
