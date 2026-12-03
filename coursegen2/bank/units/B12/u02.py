# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=2,
level='B1.2',
allow=['consistent', 'disposal', 'inheritance', 'verbatim'],
title='Where the Money Came From',
strap='CEFR B1.2  ·  Grammar: the present perfect and the past simple  '
      '·  The hardest question in the file, asked once and written down exactly',
threads={'domain': ['the source of funds', 'the source of wealth',
                    'the supporting document'],
         'function': ['asking about money', 'recording an answer exactly',
                      'passing a file on']},
can_do=['ask where money has come from, once, and without arguing about it',
        'write down the answer in the customer’s own words',
        'name the one document that would support what I have been told',
        'pass a file on when the answer and the document do not agree',
        'see the difference between recording an answer and judging it'],
recycles='Unit 1, where you took the file and asked four questions. This is '
         'the fifth question, and it is the one customers expect least.',
prepares='Unit 3, where the money leaves, and the file you built has to '
         'explain why.',

warm=['A customer deposits four times his usual amount. What do you ask, and '
      'how many times do you ask it?',
      'He says: I sold my shop. What do you write down, and what do you ask '
      'for?',
      'His answer and his paper do not agree. What is your job at that '
      'moment, and what is not?'],
warm_fig=F.mini_table('TWO DIFFERENT QUESTIONS',
    ['The question', 'What it is about'],
    [['the source of funds', 'where this particular money came from'],
     ['the source of wealth', 'how the customer came to have money at all'],
     ['the supporting document', 'the paper that matches what you were told'],
     ['the referral', 'what you do when the two do not match']],
    highlight=[1]),
warm_fig_cap='Four rows. The first two sound the same to a customer and they '
             'are not the same question, which is why the answers get mixed.',
warm_fig_alt='One is about a single deposit. The other is about a whole '
             'working life.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE FIFTH QUESTION',
    [('the source of funds', 'cashbag'), ('the source of wealth', 'house'),
     ('the supporting document', 'attachment'),
     ('to record', 'pen'), ('the referral', 'escalladder')], cols=5,
    note='Five words. By the end of this unit you will ask the question, '
         'write the answer and know when to pass it on.'),
warm_fig2_cap='The words of the fifth question.',

preview_intro='Eight terms carry this unit. Read each one aloud and then the '
              'example. Two of them are easy to confuse, and the examples are '
              'built to keep them apart.',
set=[
 dict(term='the source of funds', pos='noun', thread='domain',
      definition='where one particular sum of money came from',
      example='The source of funds for this deposit is the sale of a shop in March.',
      collocation='to establish the source of funds', recycle=[5, 9, 10]),
 dict(term='the source of wealth', pos='noun', thread='domain',
      definition='how the customer came to have money at all, over years',
      example='His source of wealth is thirty years of trading; his source of funds today is one sale.',
      collocation='the source of wealth', recycle=[7]),
 dict(term='the supporting document', pos='noun', thread='domain',
      definition='the paper that matches what the customer has told you',
      example='Ask for one supporting document, not for everything the customer owns.',
      collocation='a supporting document  ·  to support an answer', recycle=[5, 6]),
 dict(term='the salary certificate', pos='noun', thread='domain',
      definition='a statement from an employer of what somebody is paid',
      example='A salary certificate supports a monthly figure, and it says nothing about a single large sum.',
      collocation='a salary certificate', recycle=[]),
 dict(term='the sale contract', pos='noun', thread='domain',
      definition='the written agreement by which something was sold',
      example='A sale contract with a date and a price supports the answer he gave you.',
      collocation='a sale contract  ·  the contract price', recycle=[6]),
 dict(term='the inheritance', pos='noun', thread='domain',
      definition='money or property received from somebody who has died',
      example='An inheritance is supported by a court paper, not by a family explanation.',
      collocation='to receive an inheritance', recycle=[]),
 dict(term='to record', pos='verb', thread='function',
      definition='to write down what you were told, in the words you were told it in',
      example='Record what he said. Do not tidy it, and do not improve it.',
      collocation='to record an answer  ·  recorded in the file', recycle=[8, 9, 10]),
 dict(term='the referral', pos='noun', thread='function',
      definition='passing a file to the officer whose decision it is',
      example='A referral is not an accusation. It is a file going to the person who decides.',
      collocation='to make a referral  ·  a written referral', recycle=[9, 10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF THE FIFTH QUESTION',
    [('the source of funds', 'where this money came from'),
     ('the source of wealth', 'how there came to be money'),
     ('the supporting document', 'the paper that matches'),
     ('the salary certificate', 'what an employer pays'),
     ('the sale contract', 'a date and a price'),
     ('the inheritance', 'from somebody who has died'),
     ('to record', 'their words, not yours'),
     ('the referral', 'to whoever decides')]),
set_fig_title='THE EIGHT WORDS OF THE FIFTH QUESTION',
set_fig_cap='Six things and two actions. The two actions are the whole of '
            'your job here.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud.',
    pairs=[['the source of funds', 'where this particular money came from'],
           ['the source of wealth', 'how there came to be money at all'],
           ['the supporting document', 'the paper that matches the answer'],
           ['the sale contract', 'an agreement with a date and a price'],
           ['to record', 'to write it in the words you were told'],
           ['the referral', 'a file going to whoever decides']]),
p1_ask='Which two of the eight would a customer think were the same question?',
p1_icons=['cashbag', 'house', 'attachment', 'escalladder'],
p1_recap=['Two questions that are not the same: where this money came from, '
          'and how there came to be money at all.',
          'Two actions that are yours: writing the answer down exactly, and '
          'passing the file on.'],

receptive=[
 dict(term='a lump sum', definition='one large payment rather than regular ones',
      example='A lump sum needs a reason with a date on it.'),
 dict(term='a title deed', definition='the paper showing who owns a property',
      example='A title deed shows ownership; it does not show that a sale happened.'),
 dict(term='a court paper', definition='a document issued by a court',
      example='An inheritance is usually supported by a court paper.'),
 dict(term='a gift', definition='money given with nothing expected back',
      example='A gift is an answer like any other, and it is written down like any other.'),
 dict(term='a pension', definition='regular money paid after somebody stops working',
      example='A pension explains a monthly figure and not a single large one.'),
 dict(term='savings', definition='money kept over time rather than earned at once',
      example='Savings over eleven years is an answer; savings is not an answer on its own.'),
 dict(term='a business partner', definition='somebody who owns part of the same business',
      example='If a partner is paying in, the partner belongs in the file too.'),
 dict(term='consistent', definition='saying the same thing as something else',
      example='The contract and the answer were consistent, so the file could move.'),
 dict(term='to establish', definition='to find out and record something as a fact',
      example='You establish the source of funds. Somebody else decides what it means.'),
 dict(term='a threshold', definition='the amount above which a rule starts to apply',
      example='Above the threshold the question is required, and below it you may still ask.'),
],
p2_ask='Which three of these ten are papers, and which three are kinds of '
       'money?',
p2_recap=['Eight terms you can now use, from the source of funds to the '
          'referral.',
          'Ten more you can recognise, from a lump sum to a threshold.'],

g_point='the present perfect against the past simple',
g_source='Barada Bank, account opening procedure, section 3',
g_rule=['The past simple is for a finished event with a time: I sold the shop '
        'in March.',
        'The present perfect is for something that still stands: I have owned '
        'the shop since 2019.',
        'Name a finished time and you must use the past simple. Not I have '
        'sold it in March.',
        'Use for with a length and since with a starting point: for eleven '
        'years, since 2019.',
        'In a source of funds answer both tenses appear, and your note has to '
        'keep them apart.'],
g_fig=('THE TWO TENSES IN ONE ANSWER', 'WHAT STILL STANDS',
       ['I have had the shop since 2011.',
        'I have saved a little every month.',
        'I have not worked since March.',
        'I have been a customer here for nine years.'],
       'WHAT FINISHED, AND WHEN',
       ['I sold the shop in March.',
        'My father died in 2019.',
        'The court issued the paper in June.',
        'I received the money last Tuesday.'],
       'the present perfect: the situation now',
       'the past simple: an event with a date'),
g_fig_cap='The left column is the source of wealth. The right column is the '
          'source of funds. The grammar is doing the sorting for you.',
g_mnemonic_title='STILL, OR FINISHED',
g_mnemonic=[('I have …', 'it still stands',
             'I have had the shop since 2011.', 'house'),
            ('I … ed, in March', 'finished, with a date',
             'I sold the shop in March.', 'calendar'),
            ('… for eleven years', 'a length',
             'I have traded for eleven years.', 'clock'),
            ('… since 2019', 'a starting point',
             'I have owned it since 2019.', 'star')],
g_mnemonic_cap='Four frames. The first two sort the answer; the last two are '
               'where most of the errors are.',
g_mnemonic_note='Still, or finished. If the customer names a date, you are in '
                'the past simple whatever the sentence feels like.',
g_tasks=[
 dict(kind='gap', rubric='Write the verb in the right tense, and say why that '
                         'tense and not the other.',
      example='I ____________ the shop in March.  (sell)  →  sold',
      how='Look for a finished time first. If there is one, the past simple '
          'wins.',
      pairs=[['I ____________ the shop in March.  (sell)', 'sold'],
             ['I ____________ the shop since 2011.  (have)', 'have had'],
             ['My father ____________ in 2019.  (die)', 'died'],
             ['I ____________ a little every month for years.  (save)',
              'have saved'],
             ['The court ____________ the paper in June.  (issue)', 'issued'],
             ['I ____________ here for nine years.  (bank)', 'have banked']]),
 dict(kind='gap', rubric='Write for or since, and say why.',
      example='____________ 2019  →  since',
      pairs=[['____________ 2019', 'since'],
             ['____________ eleven years', 'for'],
             ['____________ March', 'since'],
             ['____________ a long time', 'for'],
             ['____________ the day the shop closed', 'since'],
             ['____________ three months', 'for']]),
 dict(kind='choice', rubric='Choose the sentence that can go in the file, and '
                            'say why the other one cannot.',
      example='a) I have sold it in March.   b) I sold it in March.  →  b',
      pairs=[['a) I have sold it in March.   b) I sold it in March.', 'b'],
             ['a) I have had the shop since 2011.   b) I had the shop since 2011.',
              'a'],
             ['a) He died in 2019.   b) He has died in 2019.', 'a'],
             ['a) I have not worked since March.   b) I did not work since March.',
              'a'],
             ['a) I received it last Tuesday.   b) I have received it last Tuesday.',
              'a'],
             ['a) I have traded since eleven years.   b) I have traded for eleven years.',
              'b']]),
 dict(kind='order', rubric='Put the words in order, and say which tense you '
                           'have made.',
      example='shop / sold / I / March / the / in  →  I sold the shop in March.',
      pairs=[['shop / sold / I / March / the / in',
              'I sold the shop in March.'],
             ['had / have / I / shop / 2011 / since / the',
              'I have had the shop since 2011.'],
             ['worked / have / not / March / I / since',
              'I have not worked since March.'],
             ['money / received / I / Tuesday / the / last',
              'I received the money last Tuesday.'],
             ['for / traded / have / years / I / eleven',
              'I have traded for eleven years.'],
             ['paper / issued / court / the / June / in / the',
              'The court issued the paper in June.']]),
],
p3_ask='Why does a date in the sentence decide the tense, whatever the '
       'sentence is about?',
p3_icons=['calendar', 'clock', 'house', 'tick'],
p3_recap=['The past simple for a finished event with a time; the present '
          'perfect for what still stands.',
          'For takes a length and since takes a starting point, and a named '
          'time forces the past simple.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='Ask for one ____________ , not for everything he owns.  →  supporting document',
      how='The eight terms are on the preview page.',
      pairs=[['The ____________ for this deposit is the sale of a shop.',
              'source of funds'],
             ['His ____________ is thirty years of trading.',
              'source of wealth'],
             ['Ask for one ____________ , not for everything he owns.',
              'supporting document'],
             ['A ____________ supports a monthly figure, not a single sum.',
              'salary certificate'],
             ['A ____________ carries a date and a price.', 'sale contract'],
             ['An ____________ is supported by a court paper.', 'inheritance'],
             ['____________ what he said, and do not tidy it.', 'Record'],
             ['A ____________ is a file going to whoever decides.',
              'referral']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='contract / certificate / court paper / savings  —  savings is not a paper',
      pairs=[['sale contract / salary certificate / court paper / savings',
              'savings'],
             ['a lump sum / a pension / a gift / a title deed', 'a title deed'],
             ['to record / to establish / to verify / consistent',
              'consistent'],
             ['source of funds / source of wealth / referral / threshold',
              'referral']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to ____________ the source of funds  →  establish',
      pairs=[['to ____________ the source of funds', 'establish'],
             ['a ____________ document', 'supporting'],
             ['to receive an ____________ ', 'inheritance'],
             ['to make a ____________ ', 'referral'],
             ['the contract ____________ ', 'price'],
             ['a salary ____________ ', 'certificate']]),
 dict(kind='short', rubric='Answer about your own branch, in a few words, and '
                           'say what you would do differently.',
      example='Above what amount is the question required where you work?  (your own answer)',
      how='Answer about the deposits you actually see. Nobody marks this one.',
      pairs=[['Above what amount is the question required where you work?',
              'your own answer'],
             ['Who decides, in your bank, when an answer is not enough?',
              'your own answer'],
             ['Which supporting document do you see most often?',
              'your own answer'],
             ['What do you write when a customer will not answer?',
              'what he said, and a referral']]),
 dict(kind='match', rubric='Match the answer with the document that would '
                           'support it.',
      how='Say the whole sentence, not only the word.',
      example='I sold my shop in March.  —  a sale contract',
      pairs=[['I sold my shop in March.', 'a sale contract'],
             ['This is my salary for three months.', 'a salary certificate'],
             ['My father died and left it to me.', 'a court paper'],
             ['I have saved it since 2019.', 'old statements'],
             ['My partner is paying his half in.', 'the partner in the file'],
             ['I sold a flat I had owned for years.', 'a title deed and a contract']]),
],
p4_ask='Which answer in part 3 would you find hardest to support with one '
       'paper?',
p4_recap=['Five drills on the eight terms, including the document that '
          'supports each kind of answer.',
          'The last drill is the one that matters: an answer and its paper, '
          'matched.'],

listen_intro='Three recordings. The first is the question asked well. The '
             'second is an answer that did not match its paper. The third is '
             'a referral being written.',
listening=[
 dict(title='The shop he sold in March', genre='desk exchange',
      what='Delal asking where a large deposit came from, and writing the '
           'answer down in the words she was given',
      speakers=['Delal Osman', 'Mr Sabbagh'],
      conv_lines=[['L', 'Could you tell me where this money has come from?'],
                  ['R', 'I sold my shop. Is that a problem?'],
                  ['L', 'Not at all. When did you sell it?'],
                  ['R', 'In March. I had it since 2011.'],
                  ['L', 'Thank you. Do you have the contract with you?'],
                  ['R', 'At home. I can bring it tomorrow.']],
      conv_note='Six turns. One question, one date, one document, and nothing '
                'that sounds like doubt.',
      conv_cap='The fifth question, asked and answered in half a minute.',
      fig=F.exchange('ONE QUESTION, TWO TENSES IN THE ANSWER',
          'Delal', ['Could you tell me where this money has come from?',
                    'When did you sell it?',
                    'Do you have the contract with you?',
                    'I will write down exactly what you said.'],
          'Mr Sabbagh', ['I sold my shop. Is that a problem?',
                         'In March. I had it since 2011.',
                         'At home. I can bring it tomorrow.',
                         'Write it. I have nothing to hide.'],
          note='The customer gives both tenses without being asked. The note '
               'has to keep them apart.'),
      fig_cap='Four turns each. The officer asks once and writes twice.',
      script=[['Delal', 'Mr Sabbagh, the deposit this morning is a large one.'],
              ['Mr Sabbagh', 'It is. Four million, more or less.'],
              ['Delal', 'Could you tell me where this money has come from?'],
              ['Mr Sabbagh', 'I sold my shop. Is that a problem?'],
              ['Delal', 'Not at all. I have to write the answer down.'],
              ['Mr Sabbagh', 'Then write it. I have nothing to hide.'],
              ['Delal', 'When did you sell it?'],
              ['Mr Sabbagh', 'In March. I had the shop since 2011.'],
              ['Delal', 'So you have had it for about fourteen years.'],
              ['Mr Sabbagh', 'Fourteen years, yes. My brother had it before me.'],
              ['Delal', 'Do you have the sale contract with you?'],
              ['Mr Sabbagh', 'At home. I can bring it tomorrow morning.'],
              ['Delal', 'Tomorrow is fine. Is the price on it?'],
              ['Mr Sabbagh', 'The price is on it, and the date.'],
              ['Delal', 'Then that is the one paper I need.'],
              ['Mr Sabbagh', 'You do not want the shop papers from before?'],
              ['Delal', 'No. One document that matches your answer.'],
              ['Mr Sabbagh', 'People told me the bank asks for everything.'],
              ['Delal', 'Some do. I am asking for one thing.'],
              ['Mr Sabbagh', 'Why do you ask at all? The money is mine.'],
              ['Delal', 'Because the file has to say where it came from.'],
              ['Mr Sabbagh', 'And if I had said nothing?'],
              ['Delal', 'Then I would write that, and pass the file on.'],
              ['Mr Sabbagh', 'To whom?'],
              ['Delal', 'To the officer whose decision it is. Not mine.'],
              ['Mr Sabbagh', 'That is more honest than I expected.'],
              ['Delal', 'It is how it works. I establish, somebody else decides.'],
              ['Mr Sabbagh', 'Read me back what you have written.'],
              ['Delal', 'Sold my shop in March. Had it since 2011.'],
              ['Mr Sabbagh', 'That is what I said. Leave it like that.'],
              ['Delal', 'I will. Tomorrow, with the contract.'],
              ['Mr Sabbagh', 'Read back what you have written.'],
              ['Delal', 'Sold his shop in March; had owned it since 2011.'],
              ['Mr Sabbagh', 'That is right. Those are my words.'],
              ['Delal', 'They are. I have not improved them.'],
              ['Mr Sabbagh', 'Good. I will bring the contract at nine.']],
      pre=dict(kind='choice',
          rubric='Before you listen, choose how many documents she asks for.',
          how='Think about the warm-up. Decide, then listen and check.',
          example='She asks for   a) everything   b) one paper  →  b',
          bank=['one supporting document', 'the date', 'the price',
                'the words he used'],
          bank_head='What she actually needs',
          pics=['attachment', 'calendar', 'cashbag', 'pen'],
          pairs=[['Delal asks for everything he owns.   a) yes   b) no', 'b'],
                 ['The shop was sold in   a) March   b) May', 'a'],
                 ['Delal decides whether the answer is enough.   a) yes   b) no',
                  'b']]),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that word.',
          example='I ____________ my shop.  →  sold',
          pairs=[['I ____________ my shop.', 'sold'],
                 ['I had the shop ____________ 2011.', 'since'],
                 ['So you have had it ____________ about fourteen years.',
                  'for'],
                 ['One document that ____________ your answer.', 'matches'],
                 ['I establish, somebody else ____________ .', 'decides'],
                 ['Those are my ____________ .', 'words']]),
       'post': dict(kind='short',
          rubric='Think, then answer in a few words.',
          example='How many papers does she want?  (one)',
          pairs=[['Why does she read the note back to him?',
                  'so the words are his'],
                 ['What would she do if he said nothing?',
                  'write that and pass it on'],
                 ['Which tense does he use for the shop he owned?',
                  'the present perfect'],
                 ['Who decides whether the answer is enough?',
                  'another officer']])},
      point='You ask once, you write the answer in the customer’s own '
            'words, and you name the one document that would support it.'),

 dict(title='The answer and the paper that disagreed', genre='operations exchange',
      what='Bassel and Delal with a contract for a different sum from the one '
           'the customer deposited, and what each of them may and may not do',
      speakers=['Bassel Ayoub', 'Delal Osman'],
      conv_lines=[['L', 'The contract says one and a half million.'],
                  ['R', 'He deposited four.'],
                  ['L', 'So the paper does not support the answer.'],
                  ['R', 'Do I ask him again?'],
                  ['L', 'Once. Then you write both figures and refer it.'],
                  ['R', 'And I do not decide anything.']],
      conv_note='Six turns. The gap is found, one more question is allowed, '
                'and the file moves to whoever decides.',
      conv_cap='A mismatch handled in six turns and nobody accused.',
      fig=F.mini_table('WHAT YOU DO, AND WHAT YOU DO NOT',
          ['Yours', 'Not yours'],
          [['ask once more, plainly', 'ask the same question five times'],
           ['write both figures as they are', 'write what you think happened'],
           ['name the papers you were given', 'say whether the answer is true'],
           ['refer the file in writing', 'refuse or allow it yourself']],
          highlight=[3]),
      fig_cap='Four rows. The right-hand column is somebody else’s job, '
              'and in two of the four rows it is nobody’s.',
      script=[['Bassel', 'Delal, the Sabbagh contract came in this morning.'],
              ['Delal', 'Good. Then the file is complete.'],
              ['Bassel', 'The contract says one and a half million.'],
              ['Delal', 'He deposited four.'],
              ['Bassel', 'So the paper does not support the answer.'],
              ['Delal', 'It supports part of it. Not all of it.'],
              ['Bassel', 'That is a fair way to put it. Write it that way.'],
              ['Delal', 'Do I ask him again?'],
              ['Bassel', 'Once, plainly, and in the same words as before.'],
              ['Delal', 'And if he says the rest is savings?'],
              ['Bassel', 'Then you write savings, and the file still goes up.'],
              ['Delal', 'Even if that is a perfectly ordinary answer?'],
              ['Bassel', 'Even then. The figures do not match, and that is the fact.'],
              ['Delal', 'It feels like I am reporting him.'],
              ['Bassel', 'You are reporting a difference between two numbers.'],
              ['Delal', 'Put like that, it is not about him at all.'],
              ['Bassel', 'It is not. And the officer upstairs may close it in a day.'],
              ['Delal', 'What do I tell Mr Sabbagh?'],
              ['Bassel', 'That the file has gone up and somebody will call him.'],
              ['Delal', 'Not that there is a problem.'],
              ['Bassel', 'There may be no problem. Do not invent one.'],
              ['Delal', 'And if he asks why?'],
              ['Bassel', 'The contract and the deposit are different sums.'],
              ['Delal', 'That is the plain truth, and it is one sentence.'],
              ['Bassel', 'It is. Plain and short, and then stop.'],
              ['Delal', 'How long do these usually take?'],
              ['Bassel', 'Two or three days, when the file is written well.'],
              ['Delal', 'And when it is written badly?'],
              ['Bassel', 'Weeks, because the officer has to ask you everything again.'],
              ['Delal', 'Then I will put both figures and both dates in.'],
              ['Bassel', 'And his answer in his words. Nothing of yours.'],
              ['Delal', 'One question at the end, and that is all.'],
              ['Bassel', 'That is all. Send it this morning.'],
              ['Delal', 'Then I will write the two figures and the dates.'],
              ['Bassel', 'And his words, exactly as he gave them to you.']],
      pre=dict(kind='choice',
          rubric='Listen for what Delal may do, not for what went wrong.',
          how='Count the things that are hers and the things that are not.',
          example='She may   a) decide   b) refer  →  b',
          bank=['ask once more', 'write both figures', 'refer the file',
                'decide the answer'],
          bank_head='Three are hers and one is not',
          pics=['speech', 'pen', 'escalladder', 'tick'],
          pairs=[['Delal may ask him again.   a) once   b) five times', 'a'],
                 ['The file goes up even if the answer is ordinary.   a) yes   b) no',
                  'a'],
                 ['Delal tells him there is a problem.   a) yes   b) no', 'b']]),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that word.',
          example='The contract says one and a ____________ million.  →  half',
          pairs=[['The contract says one and a ____________ million.', 'half'],
                 ['It supports ____________ of it. Not all of it.', 'part'],
                 ['You are reporting a ____________ between two numbers.',
                  'difference'],
                 ['There may be no problem. Do not ____________ one.',
                  'invent'],
                 ['Two or three ____________ , when the file is written well.',
                  'days'],
                 ['And his words, ____________ as he gave them to you.',
                  'exactly']]),
       'post': dict(kind='short',
          rubric='Think, then answer in a few words.',
          example='What is she reporting?  (a difference between two numbers)',
          pairs=[['What is Delal actually reporting?',
                  'a difference between two numbers'],
                 ['Why does the file go up even if savings is a fair answer?',
                  'the figures still do not match'],
                 ['What does she tell Mr Sabbagh?',
                  'the file has gone up'],
                 ['What makes one of these take weeks?',
                  'a badly written file']])},
      point='When the answer and the paper disagree, you ask once more, write '
            'both figures as they stand, and refer the file.'),

 dict(title='Writing the referral', genre='colleague exchange',
      what='Nour Tannous showing Delal what a referral has to contain, and '
           'what has to be left out of it',
      speakers=['Nour Tannous', 'Delal Osman'],
      conv_lines=[['L', 'Read me your first sentence.'],
                  ['R', 'The customer may not be telling the truth.'],
                  ['L', 'Take that out. What did he actually say?'],
                  ['R', 'He said he sold his shop in March.'],
                  ['L', 'Start there. His words, then the figures.'],
                  ['R', 'And no sentence about what I think.']],
      conv_note='Six turns. One sentence removed, and the referral becomes '
                'something somebody can act on.',
      conv_cap='The first sentence of a referral, rewritten once.',
      fig=F.contrast('TWO FIRST SENTENCES',
          'WHAT NOT TO WRITE', ['The customer may not be telling the truth.',
                                'This looks like a false explanation.',
                                'I am not satisfied with his answer.',
                                'Something is wrong with this deposit.'],
          'WHAT TO WRITE', ['He said he sold his shop in March.',
                            'The contract shows 1.5m; the deposit was 4m.',
                            'He was asked again on 15 March.',
                            'His second answer was savings since 2019.'],
          'a view, which nobody can check',
          'facts, which anybody can check'),
      fig_cap='The right-hand column is longer and it is the only one an '
              'officer upstairs can do anything with.',
      script=[['Nour', 'Delal, read me the first sentence of your referral.'],
              ['Delal', 'The customer may not be telling the truth.'],
              ['Nour', 'Take that out. What did he actually say?'],
              ['Delal', 'He said he sold his shop in March.'],
              ['Nour', 'Start there. His words, then the figures.'],
              ['Delal', 'And no sentence about what I think?'],
              ['Nour', 'None. Your view is not evidence of anything.'],
              ['Delal', 'But I am the one who spoke to him.'],
              ['Nour', 'You are, and what you heard goes in. Not what you felt.'],
              ['Delal', 'How do I show that I asked twice?'],
              ['Nour', 'With two dates and the two answers he gave.'],
              ['Delal', 'The second answer was savings since 2019.'],
              ['Nour', 'Then write that, with the word savings in his words.'],
              ['Delal', 'Do I say the two answers are different?'],
              ['Nour', 'You do not have to. The reader can see it.'],
              ['Delal', 'And the documents?'],
              ['Nour', 'List what you were given, with dates and sums.'],
              ['Delal', 'The contract, with one and a half million on it.'],
              ['Nour', 'Good. And say what you asked for and did not get.'],
              ['Delal', 'He has not brought anything for the savings.'],
              ['Nour', 'That is a fact and it belongs in the referral.'],
              ['Delal', 'How long should the whole thing be?'],
              ['Nour', 'Eighty words. Longer than that and nobody reads to the end.'],
              ['Delal', 'And the last sentence?'],
              ['Nour', 'What you are asking for. Not what you recommend.'],
              ['Delal', 'So: please advise whether the account may continue.'],
              ['Nour', 'That is exactly right. Short, and a question.'],
              ['Delal', 'It feels thinner than the one I wrote.'],
              ['Nour', 'It is thinner. It is also the one that gets answered.'],
              ['Delal', 'May I read you the eighty words before I send it?'],
              ['Nour', 'Please do. Dates first, then his words.'],
              ['Delal', 'Asked on the fourth and on the eleventh of November.'],
              ['Nour', 'Good. That is a referral I can work with.'],
              ['Delal', 'I will rewrite it before lunch.'],
              ['Nour', 'Send it to me first. I will read it once.']],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a referral opens with.',
          how='Answer from the warm-up, then listen and check.',
          example='It opens with   a) your view   b) his words  →  b',
          bank=['his words', 'the figures', 'the documents',
                'what you are asking for'],
          bank_head='The four parts of a referral',
          pics=['speech', 'cashbag', 'attachment', 'openform'],
          pairs=[['A referral opens with   a) your view   b) his words', 'b'],
                 ['Delal writes what she recommends.   a) yes   b) no', 'b'],
                 ['The referral should be about   a) eighty words   b) three pages',
                  'a']]),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that word.',
          example='Your view is not ____________ of anything.  →  evidence',
          pairs=[['Your view is not ____________ of anything.', 'evidence'],
                 ['With two ____________ and the two answers he gave.',
                  'dates'],
                 ['The second answer was ____________ since 2019.', 'savings'],
                 ['List what you were ____________ , with dates and sums.',
                  'given'],
                 ['____________ words. Longer than that and nobody reads to the end.',
                  'Eighty'],
                 ['It is also the one that gets ____________ .', 'answered']]),
       'post': dict(kind='short',
          rubric='Think, then answer in a few words.',
          example='What goes in the last sentence?  (what you are asking for)',
          pairs=[['Why is the first sentence taken out?',
                  'it is a view, not a fact'],
                 ['How does Delal show she asked twice?',
                  'two dates and two answers'],
                 ['What belongs in the last sentence?',
                  'what she is asking for'],
                 ['Why is the thinner referral better?',
                  'it gets answered']])},
      point='A referral carries the customer’s words, the figures, the '
            'documents and a question, and carries no opinion at all.'),
],

read_intro='Three texts. The first is why the question exists. The second is '
           'how to write an answer down. The third is a referral that was '
           'answered in a day because it was written well.',
reading=[
 dict(title='Why the bank asks at all', genre='procedure note',
      source='Barada Bank, account opening procedure, section 3',
      source_tier='internal',
      point='The question exists so that the bank can say where money came '
            'from, and the officer at the desk establishes rather than '
            'decides.',
      fig=F.step_sequence('FROM A DEPOSIT TO A COMPLETE ANSWER',
          ['the deposit is above the amount where the question is required',
           'you ask once, plainly, and you do not apologise',
           'you write the answer in the words you were given',
           'you name the one document that would support it',
           'if the answer and the paper agree, the file closes here',
           'if they do not, you ask once more and refer the file'],
          stop_points=[2, 5],
          note='Two stop points. The first is where the words have to be '
               'exact. The second is where the file stops being yours.'),
      fig_cap='Six steps. Four of them are yours and the last one hands the '
              'file to somebody else.',
      text=['Every bank has an amount above which one question has to be '
            'asked: where has this money come from? The amount is different '
            'from bank to bank and the question is the same everywhere. It is '
            'not a judgement about the customer. It is a line in a file that '
            'has to be filled in.',
            'There are two questions here, and customers hear them as one. '
            'The source of funds is where this particular sum came from: a '
            'sale in March, three months of salary, a court paper from June. '
            'The source of wealth is larger and slower: how the customer came '
            'to have money at all. A shopkeeper of thirty years has a source '
            'of wealth that takes one sentence and a source of funds that '
            'takes a date.',
            'Ask once. Officers who ask three times in three different ways '
            'get three different answers, and then nobody can say what the '
            'customer actually said. Ask, wait, and write. If the answer is '
            'short, the note is short.',
            'Write it in the customer’s own words. Sold his shop in '
            'March is the answer. Proceeds of a commercial disposal is not '
            'the answer; it is you speaking and not him, and in six months '
            'nobody will be able to tell which. Do not tidy the grammar and '
            'do not improve the English.',
            'Then name one document. One. A sale contract with a date and a '
            'price supports a sale. A salary certificate supports a monthly '
            'figure and supports nothing about a single large sum. A court '
            'paper supports an inheritance. Asking a customer for everything '
            'he owns is not thoroughness; it is a failure to decide what you '
            'are looking for.',
            'If the answer and the paper agree, you are finished. If they do '
            'not, you may ask once more, in the same words you used before. '
            'Then you write both figures as they stand and you refer the '
            'file. You do not decide whether the explanation is good enough, '
            'because that is not your decision and saying so protects you as '
            'much as the customer.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What is the difference between asking and deciding?',
                 'How many documents should you ask a customer for?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='It is a line in a ____________ .  →  file',
          pairs=[['It is a line in a ____________ that has to be filled in.',
                  'file'],
                 ['There are ____________ questions here.', 'two'],
                 ['Ask ____________ .', 'once'],
                 ['Write it in the ____________ own words.',
                  'customer’s'],
                 ['If the answer and the paper agree, you are '
                  '____________ .', 'finished'],
                 ['You do not ____________ whether the explanation is good '
                  'enough.', 'decide']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='Why ask only once?  (three ways give three answers)',
          pairs=[['Why does asking three times make the file worse?',
                  'three different answers'],
                 ['Why not improve the customer’s English?',
                  'nobody can tell whose words they are'],
                 ['What does a salary certificate not support?',
                  'a single large sum'],
                 ['Who decides whether an explanation is good enough?',
                  'not the officer at the desk']])}),

 dict(title='His words, not your words', genre='argued explanation',
      source='Barada Bank, training note for new officers',
      source_tier='internal',
      point='A recorded answer is evidence only if it is the customer’s '
            'sentence, and a tidied answer is the officer’s guess.',
      fig=F.contrast('THE SAME ANSWER, RECORDED TWO WAYS',
          'TIDIED', ['Proceeds of a commercial disposal.',
                     'Accumulated personal savings.',
                     'Family transfer from abroad.',
                     'Receipt of a legacy.'],
          'AS HE SAID IT', ['I sold my shop in March.',
                            'I have put money aside since 2019.',
                            'My daughter sends me money every month.',
                            'My father died and left me the flat.'],
          'four phrases nobody said',
          'four sentences somebody can be asked about'),
      fig_cap='The left column is shorter, grander and worth nothing. Nobody '
              'can be asked to confirm words they never used.',
      text=['There is a habit that spreads quickly among new officers and '
            'costs the bank weeks. The customer says something plain, and the '
            'officer writes something that sounds better. I sold my shop in '
            'March becomes proceeds of a commercial disposal. The officer '
            'feels more professional and the file has just lost its only '
            'piece of evidence.',
            'Think about what happens next. In four months somebody reads the '
            'file and telephones the customer. They read the sentence back to '
            'him. If the sentence is his, he either confirms it or corrects '
            'it, and either way the file moves. If the sentence is yours, he '
            'does not recognise it, and now there are two problems instead of '
            'one.',
            'The same applies to grammar. If a customer says I have sold the '
            'shop last March, write it as he said it. You know it should be I '
            'sold the shop last March, and you are not marking his English. '
            'What you may do, and should, is ask a question that gets the '
            'date into the note: so the sale was in March? Then the date is '
            'in the file, in his answer, without you having written a word of '
            'your own.',
            'Record what is missing as plainly as what is there. He has not '
            'brought the contract is a fact. He refuses to bring it is '
            'something else, and it is only a fact if he said so. Did not '
            'bring and refuses to bring are two very different files.',
            'There is one place where your own words belong, and it is the '
            'last line: what you are asking the next reader to do. Please '
            'advise whether the account may continue. That is a question, it '
            'is yours, and it is the only sentence in the note that is.',
            'None of this is about protecting yourself, although it does. It '
            'is about the file being usable by somebody who was not in the '
            'room, which is the only test a file has to pass.'],
      pre=dict(rubric='Before you read, decide where you stand.',
          how='Two sentences each, in pairs.',
          items=['Is it wrong to make a customer’s answer sound more '
                 'professional?',
                 'What is the difference between did not bring and refuses to '
                 'bring?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='The officer writes something ____________ .  →  better',
          pairs=[['The customer says something plain, and the officer writes '
                  'something that sounds ____________ .', 'better'],
                 ['In four months somebody reads the file and ____________ '
                  'the customer.', 'telephones'],
                 ['You are not ____________ his English.', 'marking'],
                 ['He has not brought the contract is a ____________ .',
                  'fact'],
                 ['Your own words belong in the ____________ line.', 'last'],
                 ['The only test a file has to ____________ .', 'pass']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='Where do your own words belong?  (the last line)',
          pairs=[['What happens when a reader reads your sentence back to the '
                  'customer?',
                  'he does not recognise it'],
                 ['How do you get a date into the note without writing your '
                  'own words?',
                  'ask a question about the date'],
                 ['Which two sentences are very different files?',
                  'did not bring and refuses'],
                 ['What is the only test a file has to pass?',
                  'somebody else can use it']])}),

 dict(title='The referral that was answered in a day', genre='case account',
      source='Barada Bank, compliance review, one referral',
      source_tier='internal',
      point='Eighty words written as facts got an answer in a day, where '
            'three pages of opinion had taken five weeks.',
      fig=F.mini_table('TWO REFERRALS ON THE SAME KIND OF FILE',
          ['What was written', 'What happened'],
          [['three pages, opinion first', 'five weeks, nine questions back'],
           ['eighty words, facts only', 'answered the next morning'],
           ['no dates on the questions', 'officer had to telephone the desk'],
           ['two dates and two answers', 'nothing to ask the desk about']],
          highlight=[1]),
      fig_cap='The difference is not length. It is whether the reader has to '
              'come back to you.',
      text=['In November a branch referred two files to compliance in the '
            'same week. Both were ordinary. In each case a customer had '
            'deposited more than his explanation covered, and in each case '
            'the officer had done the right thing by referring it.',
            'The first referral ran to three pages. It opened with the '
            'officer’s view that the customer was probably hiding '
            'something. It described his manner at the desk. It did not give '
            'the date on which he had been asked, it did not quote what he '
            'had said, and it gave the deposit as approximately four million.',
            'The compliance officer sent nine questions back to the branch. '
            'When was he asked? What exactly did he say? What is the figure '
            'on the contract? Each question took a day or two to answer, '
            'because the officer who wrote the referral was on the counter '
            'and the file was in another building. The matter closed five '
            'weeks later, with nothing wrong found.',
            'The second referral was eighty words. It gave the two dates on '
            'which the customer had been asked, his two answers in his own '
            'words, the figure on the contract, the figure of the deposit, '
            'and one sentence saying what had been asked for and not '
            'received. The last line was a question: please advise whether '
            'the account may continue.',
            'It was answered the next morning. The compliance officer had '
            'everything she needed to form a view, formed it, and wrote two '
            'sentences back. Nothing was wrong in that case either.',
            'The review drew one conclusion, and it was not about either of '
            'the two officers who wrote the referrals. Referrals that open with a view create work, because '
            'a view cannot be checked and has to be turned back into facts by '
            'somebody with less information than the writer had. The branch '
            'was given a four-line form in December, and the average time '
            'to close a referral fell from eleven days to three.'],
      pre=dict(rubric='Before you read, predict the difference.',
          how='Two sentences each, in pairs.',
          items=['Why might a longer referral be answered more slowly?',
                 'What can a reader not do with somebody else’s '
                 'opinion?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='The first referral ran to ____________ pages.  →  three',
          pairs=[['The first referral ran to ____________ pages.', 'three'],
                 ['The compliance officer sent ____________ questions back.',
                  'nine'],
                 ['The matter closed five ____________ later.', 'weeks'],
                 ['The second referral was ____________ words.', 'eighty'],
                 ['It was answered the next ____________ .', 'morning'],
                 ['The average time fell from eleven days to ____________ .',
                  'three']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='What created the work?  (opinion instead of facts)',
          pairs=[['What made the first referral slow?',
                  'a view instead of facts'],
                 ['Why did the nine questions take weeks?',
                  'the writer was on the counter'],
                 ['What was the last line of the second referral?',
                  'a question'],
                 ['What did the branch get in December?',
                  'a four-line form']])}),
],

speaking=[
 dict(title='Asking once, plainly',
      rubric='Ask the source-of-funds question and take the answer down.',
      how='In pairs. A is the officer, B is the customer. Ask once. Write '
          'what B says in B’s words. Then read it back and let B '
          'correct you. Swap.',
      point='One question, one answer, read back for the customer to '
            'confirm.',
      icons=['speech','pen','clock','tick'],
      genre='desk role-play',
      frame=[['Change this', 'to this'],
             ['a piece of land', 'a shop, a flat, a car'],
             ['March last year', 'any month and year you like'],
             ['a contract', 'a certificate, a court paper'],
             ['tomorrow', 'any day the customer could manage']],
      conv=['Delal Osman','Rana Khoury'],
      conv_lines=[['L','May I ask where the funds have come from?'],
                  ['R','I sold a piece of land. Last year, I think March.'],
                  ['L','So the sale was in March last year?'],
                  ['R','March, yes.'],
                  ['L','I will write: sold a piece of land in March last '
                        'year. Is that right?'],
                  ['R','That is right.']],
      model=[['You','May I ask where the funds have come from?'],
             ['Customer','I sold a piece of land. Last year, around March.'],
             ['You','So the sale was in March last year?'],
             ['Customer','March, yes.'],
             ['You','I will write it as you said it: sold a piece of land in '
                    'March last year.'],
             ['Customer','Fine.'],
             ['You','And is there a contract for the sale?'],
             ['Customer','At home. I can bring it tomorrow.']],
      prompts=['the money came from three months of salary',
               'the money came from an inheritance after a death in June',
               'the money came from a shop the customer sold in March',
               'the customer says he has been saving since 2019'],
      checklist=['one question, not three',
                 'the answer written in the customer’s words',
                 'read back before you write it down',
                 'one document named, not several']),

 dict(title='The difference you have to mention',
      rubric='Tell the customer that two figures do not agree, without '
             'saying he is wrong.',
      how='In pairs. A is the officer, B is the customer. State both '
          'figures. Ask once. Do not explain the difference for him and do '
          'not accept an explanation as settled. Swap.',
      point='You report a difference between two numbers. You do not say '
            'what caused it.',
      icons=['balance','speech','statement','escalladder'],
      genre='difficult conversation',
      frame=[['Change this', 'to this'],
             ['one and a half million', 'any figure smaller than the deposit'],
             ['four million', 'any deposit you have actually seen'],
             ['money I already had', 'a gift, a loan, a second sale'],
             ['one more paper', 'a contract, a certificate, a court paper']],
      conv=['Delal Osman','Bassel Ayoub'],
      conv_lines=[['L','The contract says one and a half million. The '
                        'deposit is four.'],
                  ['R','Is that a problem?'],
                  ['L','I am not saying it is. I am saying the two figures '
                        'are different.'],
                  ['R','There was other money with it.'],
                  ['L','Then I will write that, and a colleague will look at '
                        'the file.']],
      model=[['You','There is one thing I have to ask you about.'],
             ['Customer','Go on.'],
             ['You','The contract you brought is for one and a half million. '
                    'The deposit is four million.'],
             ['Customer','Is that a problem?'],
             ['You','I am not saying it is. The two figures are different, '
                    'and I have to write that down.'],
             ['Customer','Some of it was money I already had.'],
             ['You','I will record that as you have said it.'],
             ['Customer','And then?'],
             ['You','A colleague reviews the file. You may be asked for one '
                    'more paper.']],
      prompts=['the salary certificate shows far less than the monthly '
               'deposits',
               'the court paper is dated two years before the transfer',
               'the contract has no price on it at all',
               'the customer gives two different dates for the same sale'],
      checklist=['both figures said out loud',
                 'no accusation and no guess at the cause',
                 'the customer’s explanation recorded, not accepted',
                 'the next step named']),

 dict(title='Handing the file on',
      rubric='Give a colleague the file in sixty seconds.',
      how='In threes. A hands over, B receives and may ask two questions, C '
          'times it and marks the checklist. Rotate.',
      point='A spoken handover is dates, words and the one thing missing.',
      icons=['folder','clock','speech','tick'],
      genre='handover role-play',
      frame=[['Change this', 'to this'],
             ['the Sabbagh file', 'any file name you like'],
             ['the fourth of November', 'any two dates, in order'],
             ['I sold my shop in March', 'any answer, in the customer’s words'],
             ['the contract', 'the certificate, the court paper']],
      conv=['Bassel Ayoub','Nour Tannous'],
      conv_lines=[['L','Account opened in March. Deposit on the fourth of '
                        'November.'],
                  ['R','What did he say about it?'],
                  ['L','He said: I sold my shop in March.'],
                  ['R','And the contract?'],
                  ['L','Not brought yet. He has been asked twice.']],
      model=[['You','This is the Sabbagh file. May I give you the dates '
                    'first?'],
             ['Colleague','Please.'],
             ['You','Asked on the fourth of November and again on the '
                    'eleventh.'],
             ['Colleague','And what did he say?'],
             ['You','Both times: I sold my shop in March.'],
             ['Colleague','Do we have the contract?'],
             ['You','No. That is the one thing outstanding.'],
             ['Colleague','What are you asking me for?'],
             ['You','Whether the account may continue while we wait for it.']],
      prompts=['a file where the customer answered once and then stopped '
               'replying',
               'a file where the document arrived but has no date on it',
               'a file where two officers recorded two different answers',
               'a file where nothing is missing and you are referring it '
               'anyway'],
      checklist=['dates first',
                 'the customer’s own sentence quoted',
                 'one missing item named',
                 'a question at the end, not a recommendation']),
],
writing=[
 dict(title='The note on the file',
      rubric='Write the source-of-funds note. Forty to sixty words.',
      how='Alone, eight minutes. Then swap with a partner and underline '
          'every word that is yours rather than the customer’s.',
      point='A note is two dates, one quoted answer and one document.',
      genre='file note',
      icons=['pen','calendar','statement','tick'],
      scaffold=['The account and the customer, named',
                'The date you asked, and the answer in quotation marks',
                'The second date, if you asked again',
                'The one document requested, and whether it came',
                'Your own name and today’s date'],
      model=['Source of funds, Sabbagh, account 4411-092.',
             'Asked 4 November. Customer said: “I sold my shop in '
             'March.”',
             'Asked again 11 November. Same answer, same words.',
             'Supporting document requested: sale contract. Not received.',
             'Source of wealth: shopkeeper in Damascus since 1998.',
             'Recorded by D. Osman, 11 November.'],
      checklist=['every date written in full',
                 'the customer’s answer in quotation marks',
                 'one document named',
                 'nothing in the note that the customer did not say'],
      prompts=['a customer who gave an inheritance as the source',
               'a customer who has been saving since 2019',
               'a customer who gave two answers two weeks apart']),

 dict(title='Eighty words to compliance',
      rubric='Write the referral. Eighty words, no opinion.',
      how='Alone, twelve minutes. Then read a partner’s and cross out '
          'any sentence that gives a view rather than a fact.',
      point='Facts, then the figures, then one question.',
      genre='internal referral',
      icons=['envelope','balance','escalladder','pen'],
      scaffold=['The account, in one line',
                'The dates on which the customer was asked',
                'What he said, in his own words',
                'The two figures, exactly',
                'What is still missing',
                'One question for the reader'],
      model=['Referral: account 4411-092, Sabbagh.',
             'Asked on 4 and 11 November where the funds came from.',
             'Both times the customer said: “I sold my shop in '
             'March.”',
             'Sale contract produced 18 November: price 1,500,000.',
             'Deposit of 4 November: 4,000,000.',
             'The customer says the remainder was money he already held.',
             'No further document has been received.',
             'Please advise whether the account may continue.'],
      checklist=['no sentence that says what you think',
                 'both figures given exactly',
                 'the customer’s words quoted, not put in your own words',
                 'the last line is a question']),

 dict(title='Asking for the one paper',
      rubric='Write to the customer and ask for the document. Fifty words.',
      how='Alone, eight minutes. Then read it as if you were the customer '
          'and mark any line that sounds like an accusation.',
      point='Name the document, say why, give a date, give a name.',
      genre='customer letter',
      icons=['envelope','calendar','phone','tick'],
      scaffold=['Thank him for the conversation, with its date',
                'Name the one document, and what must be on it',
                'Say in a few words why it is needed',
                'Give a date he can meet',
                'Give your name and a number'],
      model=['Dear Mr Sabbagh,',
             'Thank you for speaking with me on 11 November.',
             'To complete your file we need the sale contract for the shop, '
             'with the date and the price.',
             'A copy is enough.',
             'Could you bring or send it by 30 November?',
             'If anything is unclear, please telephone me on 2231 118.',
             'Yours sincerely,',
             'Delal Osman, Relationship Officer'],
      checklist=['one document named exactly',
                 'a reason given in a few words',
                 'a date the customer can meet',
                 'a name and a number to reply to']),
],

cases_intro='Three situations from one desk in one November. Work in threes: '
            'two play it out and one holds the note and reads back what the '
            'file would actually say afterwards. Ten minutes each for the '
            'first two, fifteen for the third.',
cases=[
 dict(title='The shop that was sold twice', tier='B',
      who=['Delal Osman'],
      point='When a customer gives two different dates, you record both and '
            'you do not choose between them.',
      situation=['A customer deposited a large sum three weeks ago. When you '
                 'asked him where it came from, he said he had sold his shop '
                 'in March. You wrote that down in his words.',
                 'He has come back today with the contract. The contract is '
                 'dated September, not March, and when you mention the month '
                 'he says March was when he agreed the sale and September '
                 'was when the paper was signed. That may well be true. It '
                 'is also the second date you have been given for the same '
                 'sale.'],
      facts=['The first answer was recorded on 4 November, in his words.',
             'The contract is dated September.',
             'His explanation of the two dates is reasonable.',
             'Nothing in the file says which date is the sale.'],
      question='What goes in the note today, and what do you ask him?',
      questions=['Why do you keep the first answer rather than correct it?',
                 'What exactly do you write about the two dates?',
                 'He asks whether you think he is lying. Answer him in your '
                 'own words.'],
      how='In threes. Ten minutes. One is the customer, one the officer, one '
          'reads the earlier note aloud whenever a date is mentioned.',
      ask='Say the sentence you would add to the note, out loud.',
      words=['the source of funds', 'the supporting document',
             'the sale contract', 'to record'],
      language=[['Putting both dates in',
                 ['He said March on the fourth of November.',
                  'The contract is dated September.']],
                ['Asking without accusing',
                 ['Could you tell me which date is the sale itself?',
                  'May I ask what happened between March and September?']],
                ['Answering the question behind the question',
                 ['I am not deciding anything. I am recording what you tell '
                  'me.',
                  'Two dates is not a problem. An unexplained gap is.']]]),

 dict(title='The salary that does not cover it', tier='B',
      who=['Delal Osman', 'Bassel Ayoub'],
      point='A difference between two figures is reported, not explained '
            'away by the officer.',
      situation=['A customer has a salary certificate showing one hundred '
                 'and twenty thousand a month. Over four months he has '
                 'deposited two million one hundred thousand. He is pleasant, '
                 'he banks here every week, and everybody at the branch likes '
                 'him.',
                 'When you raise it, he says that his brother in Beirut sends '
                 'money for their mother’s treatment and that it passes '
                 'through his account. There is no document for that, and he '
                 'is surprised that there needs to be one. Your colleague '
                 'tells you quietly that he has known the family for years.'],
      facts=['The salary certificate covers about a quarter of the deposits.',
             'His explanation is a transfer from a relative abroad.',
             'No document supports the transfers.',
             'A colleague says he knows the family well, and has written '
             'nothing down.'],
      question='What do you write, and what do you do with what your '
               'colleague has told you?',
      questions=['Why does a colleague’s word not go in the file as a '
                 'fact?',
                 'What one document would you ask for, and why that one?',
                 'He says you think he has done something wrong. Answer him '
                 'your own words.'],
      how='In threes. Ten minutes. One is the customer, one the officer, one '
          'is the colleague and may speak only once.',
      ask='Say how you would report the difference in one sentence.',
      words=['the source of funds', 'the salary certificate',
             'the supporting document', 'consistent'],
      language=[['Reporting the difference',
                 ['The certificate covers part of the deposits, not all of '
                  'them.',
                  'The two figures are not consistent, and I have to write '
                  'that.']],
                ['Keeping the colleague out of the file',
                 ['I can record what the customer says, not what you say '
                  'about him.',
                  'If you know something, it has to come from him or go in '
                  'your name.']],
                ['Answering the accusation',
                 ['Nobody has said anything is wrong.',
                  'I am asking the same question I ask everybody above this '
                  'amount.']]]),

 dict(title='The referral that came back nine times', tier='C',
      who=['Delal Osman', 'Nour Tannous'],
      point='A referral written as a view creates weeks of work; the same '
            'facts in eighty words close it in a day.',
      situation=['A referral your branch sent in September has just closed, '
                 'five weeks after it went up, with nothing found. In that '
                 'time compliance sent nine questions back, each one taking '
                 'two days because the officer who wrote it was on the '
                 'counter and the file was in another building.',
                 'You have the referral in front of you. Three pages. It '
                 'opens with the sentence the customer is probably hiding '
                 'something. It describes how he behaved at the desk. It does '
                 'not say on what date he was asked, it does not quote what '
                 'he said, and it gives the deposit as approximately four '
                 'million. The officer who wrote it is upset that it took so '
                 'long.'],
      facts=['Five weeks, nine questions, nothing found.',
             'The referral opened with the officer’s view.',
             'No dates, no quoted answer, an approximate figure.',
             'The officer was on the counter and could not be reached '
             'quickly.'],
      question='Rewrite it in eighty words, and say what changes in the '
               'branch.',
      questions=['Why can a reader not work with the first sentence at all?',
                 'Which four facts does the new version have to carry?',
                 'The officer says she wrote everything she knew. Say what '
                 'the problem actually was.'],
      how='In threes. Fifteen minutes. One writes the eighty words, one is '
          'compliance and asks a question for anything missing, one counts '
          'the words.',
      ask='Read your eighty words aloud and let compliance ask one question.',
      words=['the referral', 'the source of funds', 'to record',
             'the supporting document', 'the sale contract'],
      language=[['Opening with a fact',
                 ['Asked on 4 and 11 November.',
                  'The customer said, both times: …']],
                ['Giving figures exactly',
                 ['Contract price 1,500,000. Deposit 4,000,000.',
                  'No further document received.']],
                ['Ending with a question',
                 ['Please advise whether the account may continue.',
                  'Please advise what further document is required.']]]),
],

review_intro='Six items. Four are drills and two are the work itself. Give '
             'the last two the time they need, because the note and the '
             'referral are what this unit is for.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say which other term was the near '
             'miss.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='A ____________ shows a monthly figure.  →  salary '
              'certificate',
      bank=['the source of funds', 'the source of wealth',
            'the supporting document', 'the salary certificate',
            'the sale contract', 'the inheritance', 'to record',
            'the referral'],
      bank_head='The eight terms',
      pics=['statement', 'house', 'attachment', 'escalladder'],
      pairs=[['The deposit of the fourth of November is the ____________ .',
              'source of funds'],
             ['Thirty years as a shopkeeper is his ____________ .',
              'source of wealth'],
             ['A figure on its own proves nothing without a ____________ .',
              'supporting document'],
             ['It covers a monthly amount and nothing more, so it is only a '
              '____________ .', 'salary certificate'],
             ['It carries a date and a price, so the ____________ supports '
              'the sale.', 'sale contract'],
             ['A court paper is what supports an ____________ .',
              'inheritance'],
             ['Your job at the desk is to establish and to ____________ .',
              'record'],
             ['Eighty words of facts and a question is a good ____________ .',
              'referral']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the source of funds', 'statement'),
           ('the source of wealth', 'house'),
           ('the supporting document', 'attachment'),
           ('the salary certificate', 'openform'),
           ('the sale contract', 'pen'),
           ('the inheritance', 'balance'),
           ('to record', 'book'),
           ('the referral', 'escalladder')], cols=4,
          note='Cover the words and say them from the pictures.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase, with its '
              'article.'),

 dict(title='Four sentences, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each sentence, then choose the '
             'form that fits, and say why the other one is wrong.',
      how='Your teacher reads each sentence twice, at normal speed. Do not '
          'look at the page while you listen.',
      example='I   a) sold   b) have sold   my shop in March.  →  a',
      bank=['a date, so past simple', 'no date, so present perfect',
            'for with a length of time', 'since with a point in time'],
      bank_head='Why the other one is wrong',
      pairs=[['I   a) sold   b) have sold   my shop in March.', 'a'],
             ['He   a) ran   b) has run   the shop since 1998.', 'b'],
             ['She has banked here   a) for   b) since   eleven years.', 'a'],
             ['We   a) received   b) have received   nothing so far.', 'b']],
      pics=['speech', 'calendar', 'clock', 'tick'],
      fig=F.contrast('THE TEST, IN ONE LINE EACH',
          'STILL TRUE NOW', ['He has run the shop since 1998.',
                             'She has banked here for eleven years.',
                             'We have received nothing so far.',
                             'He has not brought the contract.'],
          'FINISHED, WITH A DATE', ['He sold the shop in March.',
                                    'She opened the account in 2015.',
                                    'We asked him on 4 November.',
                                    'He brought the contract on the '
                                    'eighteenth.'],
          'source of wealth', 'source of funds'),
      fig_cap='Left column, no date and still running. Right column, a date '
              'and finished.'),

 dict(title='Four notes, cold', skill='reading', kind='short',
      rubric='Read each note as it stands, then say what is wrong with it '
             'and what you would write instead.',
      how='One sentence each. Name the fault, then give the repair.',
      example='Proceeds of a commercial disposal.  →  not his words: '
              'write I sold my shop in March',
      bank=['not the customer’s words', 'no date',
            'an opinion, not a fact', 'an approximate figure'],
      bank_head='What goes wrong in a note',
      pics=['pen', 'calendar', 'statement', 'book'],
      pairs=[['Proceeds of a commercial disposal.',
              'not the customer’s words'],
             ['Customer asked about the deposit. Said he sold a shop.',
              'no date'],
             ['Customer was not being honest with me.',
              'an opinion, not a fact'],
             ['Deposit of approximately four million.',
              'an approximate figure']],
      fig=F.form_annotated('ONE GOOD NOTE, AND THREE BAD ONES',
          'the same file, four times',
          [['complete', 'Asked 4 Nov. He said: I sold my shop in March. '
                        'Deposit 4,000,000.'],
           ['his words gone', 'Proceeds of a commercial disposal.'],
           ['no date', 'Customer said he sold a shop.'],
           ['an opinion', 'Customer was not being honest.']],
          callouts=[(0, 'A date, a quoted answer and an exact figure.'),
                    (3, 'Nobody can check this, and nobody can act on it.')],
          note='Three of these four will come back to you as a question in '
               'four months.'),
      fig_cap='Four notes on the same file. Only the first one answers '
              'anything.'),

 dict(title='Perfect or past, under pressure', skill='grammar', kind='short',
      rubric='Correct each sentence, and say in three words why the original '
             'was wrong.',
      how='Say the correction aloud, then name the fault.',
      example='I have sold it in March.  →  I sold it in March '
              '— a date, so past simple',
      bank=['a date, so past simple', 'still true, so perfect',
            'for, not since', 'not yet, so perfect'],
      bank_head='Four faults',
      pics=['openform', 'clock', 'calendar', 'tick'],
      pairs=[['I have sold my shop in March.', 'I sold my shop in March'],
             ['He works here since 2019.', 'He has worked here since 2019'],
             ['She has banked here since eleven years.',
              'for eleven years'],
             ['He did not bring the contract yet.',
              'He has not brought the contract yet']],
      fig=F.mini_table('THE FOUR FAULTS AND THE ONE TEST',
          ['What went wrong', 'The test that catches it'],
          [['a date with the perfect', 'is there a date? then past simple'],
           ['past simple for something still true', 'is it still true? then '
            'perfect'],
           ['since with a length of time', 'a length takes for'],
           ['past simple with yet', 'yet belongs with the perfect']],
          highlight=[0]),
      fig_cap='Four faults, one test each. The first is the one that costs a '
              'file its date.'),

 dict(title='Ask, record, read back', skill='speaking',
      rubric='In pairs: your partner has deposited a large sum. Ask where it '
             'came from, write the answer in their words, and read it back '
             'for them to confirm.',
      how='Four minutes. Your partner marks whether you asked once and '
          'whether the words you read back were theirs.',
      model=['May I ask where the funds have come from?',
             'So the sale was in March last year?',
             'I will write it as you said it: I sold a piece of land in '
             'March.',
             'Is there a contract for the sale?',
             'Thank you. A colleague may ask you for a copy of it.'],
      checklist=['Asked once, not three times',
                 'The answer written in the customer’s words',
                 'Read back before it went in the file',
                 'One document named, not several',
                 'No judgement offered and none implied'],
      fig=F.step_sequence('ASK, RECORD, READ BACK',
          ['ask once, plainly, with no apology',
           'wait, and write what you hear',
           'read it back and let the customer correct it',
           'name the one document that would support it',
           'if the figures disagree, say so and refer the file'],
          stop_points=[2],
          note='The stop point is the reading back. It is what turns a note '
               'into evidence.'),
      fig_cap='Five steps. The third one takes ten seconds and is the one '
              'everybody skips.'),

 dict(title='Eighty words, no opinion', skill='writing',
      rubric='Write the referral for a file where the contract shows one and '
             'a half million and the deposit was four million.',
      how='Eighty words. Facts, then figures, then one question. Count the '
          'words.',
      model=['Referral: account 5208-317, Hamwi.',
             'Asked on 12 and 19 October where the funds came from.',
             'Both times: “My brother sent it from Beirut.”',
             'Salary certificate on file: 120,000 a month.',
             'Deposits June to September: 2,100,000.',
             'No document for any transfer from abroad has been produced.',
             'Customer asked again on 19 October; none received.',
             'Please advise what further document is required.'],
      checklist=['Two dates, written in full',
                 'The answer in quotation marks',
                 'Both figures exact',
                 'No sentence giving a view',
                 'A question as the last line'],
      fig=F.mini_table('WHAT EACH LINE OF A REFERRAL IS FOR',
          ['The line', 'The question it answers'],
          [['asked on 4 and 11 November', 'when was he asked?'],
           ['“I sold my shop in March”', 'what exactly did he '
            'say?'],
           ['1,500,000 against 4,000,000', 'what is the difference?'],
           ['please advise whether …', 'what are you asking me to do?']],
          highlight=[3]),
      fig_cap='Four lines, four questions answered. Without the fourth, the '
              'reader has to telephone you.'),
],

phrase_note='Four groups. The first two are the unit; the last two are what '
            'you say when a customer asks why, and when two figures do not '
            'agree.',
phrases=[['Asking where money came from',
          ['May I ask where the funds have come from?',
           'Could you tell me what the money is from?',
           'Can I just check whether this is the sale you mentioned?']],
         ['Recording it in his words',
          ['I will write it as you said it.',
           'Let me read that back to you.',
           'Is that right, in your words?']],
         ['Explaining why you ask',
          ['I ask everybody above this amount.',
           'I establish it, and a colleague decides.',
           'This goes on the file, so it has to be written down.']],
         ['Naming a difference',
          ['The two figures are not consistent.',
           'The contract is for less than the deposit.',
           'I am not saying there is a problem. I am saying they differ.']]],
phrase_fig_title='TWELVE SENTENCES',
phrase_fig_cap='Twelve sentences. The fourth group is the one to learn by '
               'heart, because you will need it while a customer is looking '
               'at you.',

fluency=dict(title='A source in sixty seconds',
    rubric='Ask, record, read back and name the document, out loud, in sixty '
           'seconds.',
    how='Three partners. Ninety seconds with the first, seventy-five with the '
        'second, sixty with the third. All four moves every time.',
    point='You can run the whole source-of-funds question at the speed of a '
          'real desk.',
    content=['May I ask where the funds have come from?',
             'So the sale was in March last year?',
             'I will write it as you said it.',
             'Is there a contract for the sale?',
             'I ask everybody above this amount.',
             'The two figures are not consistent, and I have to write that.'],
    words=['the source of funds', 'the source of wealth',
           'the supporting document', 'the sale contract', 'to record',
           'the referral'],
    icons=['statement', 'pen', 'attachment', 'escalladder'],
    ask='Which move fell out first when you had only sixty seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='WHERE THE MONEY CAME FROM, ON ONE PAGE',
end_fig_steps=['Source of wealth is how the customer came to have money: no '
               'date, present perfect.',
               'Source of funds is where this sum came from: a date, past '
               'simple.',
               'Ask once. Three askings give three answers and no file.',
               'Write it in his words, grammar and all, and read it back.',
               'Name one document, and the right one: a salary certificate '
               'supports a monthly figure and nothing else.',
               'If the answer and the paper disagree, say so plainly and '
               'refer the file.',
               'You establish and you record. Somebody else decides.'],
end_fig_cap='The whole of Unit 2 on one page.',
end_fig_note='Seven lines. The fourth is the one that makes a file usable in '
             'two years, and the last is the one that protects you.',
p10_ask='Which of the seven lines is least like what happens at your desk '
        'now?',
p10_recap=['You can ask the source-of-funds question once and record the '
           'answer in the customer’s own words.',
           'You can choose between the present perfect and the past simple '
           'by asking whether there is a date.',
           'You can report a difference between two figures without '
           'accusing anybody of anything.'],
)
