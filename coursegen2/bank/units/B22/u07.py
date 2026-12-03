# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=7,
level='B2.2',
allow=['redress', 'goodwill', 'spokesperson', 'embargo', 'hedge'],
title='When We Are the Ones Who Were Wrong',
strap='CEFR B2.2  ·  Grammar: careful public language  ·  What happened, '
      'what we are doing, and what we do not yet know — in that order, and '
      'with nothing in it that will have to be withdrawn',
threads={'domain': ['the statement', 'the holding line', 'the redress'],
         'function': ['saying what is known and marking what is not',
                      'apologising once, plainly, and no more than once',
                      'refusing a question without refusing the questioner']},
can_do=['say what is known and mark clearly what is not',
        'apologise once, plainly, without conceding what is not conceded',
        'name a remedy with a date',
        'refuse a question without refusing the questioner',
        'correct the record in public when a figure turns out to be wrong'],
recycles='Unit 6, where a programme was explained to a board. The same '
         'facts now have to be explained to people outside the bank, and '
         'to customers, on the day.',
prepares='Unit 8, where a single long file is read years later by somebody '
         'who was not there, and the record is all they have.',

warm=['A question has an honest answer of we do not yet know. How do you '
      'say it so that it does not sound like a refusal?',
      'The only figure you have today will be wrong by Friday. Do you use '
      'it?',
      'What is the difference between apologising and accepting a legal '
      'liability, in one sentence each?'],
warm_fig=F.step_sequence('THE FIRST SIX HOURS',
    ['establish what is known, and write it in one paragraph',
     'establish what is not yet known, and write that down too',
     'agree the holding line, which is true and will not need withdrawing',
     'tell the people affected before you tell anybody else',
     'notify the regulator, in the form and the time its rules require',
     'issue the statement: what happened, what we are doing, what we do '
     'not know',
     'say when the next thing will be said, and say something then'],
    stop_points=[3, 6],
    note='Two stop points: the holding line, which buys the time, and the '
         'promise of a next statement, which is the only thing that stops '
         'the story being written without you.'),
warm_fig_cap='Seven steps in six hours. The fourth is the one that is '
             'skipped, and the one everybody afterwards asks about.',
warm_fig_alt='Public language is not softer language. It is language that '
             'will still be true on Friday.',
warm_fig2=F.icon_cards('FIVE WORDS OF A BAD WEEK',
    [('the statement', 'openform'), ('the holding line', 'speech'),
     ('the apology', 'balance'), ('the redress', 'notepair'),
     ('the spokesperson', 'person')], cols=5,
    note='Five words. By the end of this unit you can draft a statement, '
         'hold a line and correct a figure in public.'),
warm_fig2_cap='The words of the week when the bank is the one that was '
              'wrong.',

preview_intro='Eight terms carry this unit. Read each one aloud and then '
              'the example. Five are documents or sums of money, one is a '
              'person, and two are things you do.',
set=[
 dict(term='the statement', pos='noun', thread='domain',
      definition='the bank’s own account of what happened, issued in its '
                 'name and quotable in full',
      example='A statement is written on the assumption that every '
              'sentence will be quoted on its own, without the others.',
      collocation='to issue a statement  ·  the agreed statement',
      recycle=[7, 10]),
 dict(term='the holding line', pos='noun', thread='domain',
      definition='the short, true thing the bank says while it still does '
                 'not know enough to say more',
      example='A holding line must survive the week: if it may have to be '
              'withdrawn on Friday, it is not a holding line.',
      collocation='to agree a holding line  ·  to hold the line',
      recycle=[8]),
 dict(term='the apology', pos='noun', thread='function',
      definition='a plain expression of regret for what the bank did, made '
                 'once and not repeated in every paragraph',
      example='An apology is one sentence; an apology in every paragraph '
              'reads as a request to be forgiven rather than a statement '
              'of fact.',
      collocation='an unqualified apology  ·  to apologise for',
      recycle=[9]),
 dict(term='the redress', pos='noun', thread='function',
      definition='putting the customer back where they would have been, '
                 'with the money and the record corrected',
      example='Redress is a sum, a date and a correction to the record, '
              'and a letter that names all three is believed.',
      collocation='to offer redress  ·  the redress exercise',
      recycle=[8, 9]),
 dict(term='the goodwill payment', pos='noun', thread='domain',
      definition='a payment made for the trouble caused, separate from '
                 'putting the money right',
      example='A goodwill payment is named separately, so that nobody '
              'confuses being compensated with being apologised to.',
      collocation='a goodwill payment of  ·  without admission',
      recycle=[9]),
 dict(term='the spokesperson', pos='noun', thread='domain',
      definition='the one named person who speaks for the bank on this '
                 'matter, and the only one',
      example='A bank with two spokespeople has two positions by Thursday, '
              'whatever both of them intend.',
      collocation='the bank’s spokesperson  ·  to speak on the record',
      recycle=[10]),
 dict(term='to correct the record', pos='verb', thread='function',
      definition='to say publicly that something the bank said is wrong, '
                 'and what the right version is',
      example='Correcting the record early costs a paragraph; correcting '
              'it when somebody else finds the error costs the week.',
      collocation='to correct the record  ·  a correction issued',
      recycle=[10]),
 dict(term='the lessons learned', pos='noun', thread='function',
      definition='what the bank has changed as a result, written as '
                 'actions with owners and dates',
      example='Lessons learned that are not actions with dates are '
              'sentences, and a published outcome made of sentences is '
              'read as an evasion.',
      collocation='the lessons learned  ·  to publish the outcome',
      recycle=[10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A BAD WEEK',
    [('the statement', 'the bank’s own account, quotable in full'),
     ('the holding line', 'the true short thing, said while you look'),
     ('the apology', 'one sentence, once, for what you did'),
     ('the redress', 'the money, the date and the record put right'),
     ('the goodwill payment', 'for the trouble, named separately'),
     ('the spokesperson', 'one named voice, and only one'),
     ('to correct the record', 'to say publicly that you were wrong'),
     ('the lessons learned', 'what changed, as actions with dates')]),
set_fig_title='THE EIGHT WORDS OF A BAD WEEK',
set_fig_cap='One statement, one line, one apology, one voice. The '
            'discipline of this unit is almost entirely a discipline of '
            'one.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud, with the article.',
    pairs=[['the statement', 'the bank’s own account, quotable in full'],
           ['the holding line', 'the true short thing, said while you '
                                'look'],
           ['the apology', 'one sentence, once, for what you did'],
           ['the redress', 'the money, the date and the record put right'],
           ['the spokesperson', 'one named voice, and only one'],
           ['to correct the record', 'to say publicly that you were '
                                     'wrong']]),
p1_ask='Which two of the eight are about money, and what is the difference '
       'between them?',
p1_icons=['openform', 'speech', 'balance', 'person'],
p1_recap=['A statement says what happened, what the bank is doing, and '
          'what it does not yet know. A holding line is the short true '
          'thing said while it looks.',
          'Redress puts the customer back where they were; a goodwill '
          'payment is for the trouble, and the two are named separately.'],

receptive=[
 dict(term='the press enquiry',
      definition='a question from a journalist, usually with a deadline '
                 'attached to it',
      example='A press enquiry always has a time on it, and a bank that '
              'misses it is written about without its answer.'),
 dict(term='the embargo',
      definition='an agreed time before which information given to a '
                 'journalist may not be published',
      example='An embargo is an agreement and not a control, and it '
              'protects nothing you would mind seeing early.'),
 dict(term='the briefing note',
      definition='the internal paper that gives everybody who may be asked '
                 'the same facts',
      example='A briefing note exists so that the branch and the head '
              'office say the same thing on Wednesday afternoon.'),
 dict(term='the question-and-answer sheet',
      definition='the list of likely questions with the agreed answer to '
                 'each, including the ones with no good answer',
      example='The useful half of a question-and-answer sheet is the '
              'questions nobody wants to see written down.'),
 dict(term='the customer letter',
      definition='the individual letter to each affected customer, with '
                 'their own facts in it',
      example='A customer letter that reads like a statement has told the '
              'customer they are a category.'),
 dict(term='the branch script',
      definition='the short text the counter uses when a customer asks, '
                 'with the one thing staff may add',
      example='A branch script that forbids everything turns every counter '
              'into a referral desk.'),
 dict(term='the complaints spike',
      definition='the sharp rise in complaints that follows the letters '
                 'going out',
      example='The spike is planned for: letters are sent in waves so that '
              'the telephones can answer them.'),
 dict(term='the regulator notification',
      definition='the formal report to the supervisor, in the form and '
                 'within the time its rules require',
      example='The notification goes in on the rule’s clock and not on the '
              'bank’s, and late is the part that is remembered.'),
 dict(term='the independent review',
      definition='an examination by somebody outside the bank, whose terms '
                 'of reference are published',
      example='An independent review is only independent if its terms of '
              'reference were not written to produce a conclusion.'),
 dict(term='the published outcome',
      definition='the account published when the matter is finished, with '
                 'what was done and what changed',
      example='The published outcome is read by people deciding whether to '
              'believe the bank next time.'),
],
p2_ask='Which three of these ten exist to make different people say the '
       'same thing?',
p2_recap=['Eight terms you can now use, from the statement to the lessons '
          'learned.',
          'Ten more you can recognise, from the press enquiry to the '
          'published outcome.'],

g_point='careful public language: the passive used honestly, and hedges '
        'that are not evasions',
g_source='Barada Bank, communications policy, section 3',
g_rule=['Say what happened in the active voice wherever the bank is the '
        'actor: we applied the charge twice. Not charges were applied '
        'twice, which hides the only actor there is.',
        'The passive is honest where the actor is genuinely unknown or '
        'irrelevant: eleven hundred accounts were affected. Use it for the '
        'scale and not for the fault.',
        'A hedge that names its own limit is not an evasion: on the '
        'figures available this morning, about eleven hundred accounts. A '
        'hedge that names nothing is: a number of accounts may have been '
        'affected.',
        'Mark what you do not know in its own sentence, and say when you '
        'will know: we do not yet know how the charge was applied twice. '
        'We expect to know by Friday.',
        'Apologise in the active, once, for the thing you did: we are '
        'sorry. We took money we should not have taken. Not mistakes were '
        'made and we regret any inconvenience caused.'],
g_fig=('THE SAME FACTS, TWO WAYS', 'HONEST',
       ['We applied the charge twice.',
        'Eleven hundred accounts were affected.',
        'On the figures available this morning, about eleven hundred.',
        'We do not yet know how it happened. We expect to know by '
        'Friday.'],
       'EVASIVE',
       ['Charges were applied twice.',
        'A number of customers may have been impacted.',
        'The figure is in the region of a thousand or so.',
        'Investigations are ongoing and it would be premature to '
        'speculate.'],
       'four sentences that will still be true on Friday',
       'four sentences that will be quoted back to you'),
g_fig_cap='The left column has an actor where there is one and a limit on '
          'every number. The right column has neither.',
g_mnemonic_title='WHAT HAPPENED · WHAT WE ARE DOING · WHAT WE DO NOT YET '
                 'KNOW · WHEN WE WILL SAY MORE',
g_mnemonic=[('What happened', 'active, and ours',
             'We applied the charge twice, to about eleven hundred '
             'accounts.', 'openform'),
            ('What we are doing', 'with a date on it',
             'Every account will be refunded in full by 30 June.',
             'notepair'),
            ('What we do not yet know', 'in its own sentence',
             'We do not yet know how the charge came to be applied '
             'twice.', 'balance'),
            ('When we will say more', 'a day, not soon',
             'We will say more on Friday, whether or not we have the '
             'answer.', 'calendar')],
g_mnemonic_cap='Four parts. The third is the one that makes the other '
               'three believed, and the fourth is the one that keeps the '
               'story yours.',
g_mnemonic_note='What happened, what we are doing, what we do not yet '
                'know, and when we will say more. Active where the bank '
                'acted, passive only for scale, and a limit on every '
                'number.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing word, and say why the honest '
                         'version needs it.',
      example='____________ applied the charge twice.  →  We',
      how='Ask who the actor is, and whether the sentence has lost them.',
      pairs=[['____________ applied the charge twice.', 'We'],
             ['On the figures available this ____________ , about eleven '
              'hundred accounts.', 'morning'],
             ['We do not ____________ know how it happened.', 'yet'],
             ['Every account will be refunded in full ____________ 30 '
              'June.', 'by'],
             ['We will say more on ____________ , whether or not we have '
              'the answer.', 'Friday'],
             ['We are sorry. We ____________ money we should not have '
              'taken.', 'took']]),
 dict(kind='short', rubric='Rewrite each sentence so that the actor is in '
                           'it and every number has a limit, and say what '
                           'you changed.',
      example='Charges were applied twice.  →  We applied the charge '
              'twice.',
      how='Active where the bank acted. Passive only for the scale. A date '
          'on every remedy.',
      pairs=[['Charges were applied twice.',
              'We applied the charge twice'],
             ['A number of customers may have been impacted.',
              'On the figures available this morning, about eleven '
              'hundred accounts were affected'],
             ['Refunds will be made in due course.',
              'Every account will be refunded in full by 30 June'],
             ['Mistakes were made and we regret any inconvenience caused.',
              'We are sorry. We took money we should not have taken']]),
 dict(kind='choice', rubric='Choose the sentence that will still be true on '
                            'Friday, and say what the other one risks.',
      example='a) About eleven hundred accounts, on the figures we '
              'have today.   b) Around a thousand accounts.  →  a',
      pairs=[['a) About eleven hundred accounts, on the figures '
              'available this morning.   b) Around a thousand accounts.',
              'a'],
             ['a) No customer will be left out of pocket.   b) Every '
              'account we have identified will be refunded in full by 30 '
              'June.', 'b'],
             ['a) We do not yet know how it happened, and expect to know '
              'by Friday.   b) It would be premature to speculate.', 'a'],
             ['a) This cannot happen again.   b) The check that failed is '
              'now performed daily and signed.', 'b']]),
 dict(kind='gap', rubric='Write the missing word, and say what the sentence '
                         'would promise without it.',
      example='Every account we have ____________ will be refunded.  →  '
              'identified',
      pairs=[['Every account we have ____________ will be refunded in '
              'full.', 'identified'],
             ['The check that failed is now performed daily and '
              '____________ .', 'signed'],
             ['A goodwill payment of a named amount is offered '
              '____________ addition to the refund.', 'in'],
             ['We will write to every affected customer ____________ '
              '14 June.', 'by'],
             ['We have notified the regulator and will publish the '
              '____________ when the matter is closed.', 'outcome'],
             ['If this figure changes we will say so, and say ____________ '
              'it changed.', 'why']]),
],
p3_ask='Which of the four parts does your own bank find hardest to put in '
       'writing?',
p3_icons=['openform', 'notepair', 'balance', 'calendar'],
p3_recap=['Active where the bank acted; passive only for the scale. Every '
          'number carries the day it was counted.',
          'What you do not know gets its own sentence and a date, and the '
          'apology is one sentence, once.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The one named voice, and only one, is the ____________ .  →  '
              'spokesperson',
      how='The eight terms are on the preview page.',
      pairs=[['The bank’s own account, quotable in full, is the '
              '____________ .', 'statement'],
             ['The short true thing said while the bank still looks is the '
              '____________ .', 'holding line'],
             ['One sentence, once, for what the bank did, is the '
              '____________ .', 'apology'],
             ['The money, the date and the record put right together make '
              'the ____________ .', 'redress'],
             ['A sum for the trouble caused, named separately, is a '
              '____________ .', 'goodwill payment'],
             ['The one named voice, and only one, is the ____________ .',
              'spokesperson'],
             ['To say publicly that something you said was wrong is to '
              '____________ .', 'correct the record'],
             ['What changed, written as actions with dates, are the '
              '____________ .', 'lessons learned']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='the statement / the holding line / the briefing note / the '
              'redress  —  redress is money, not words',
      pairs=[['the statement / the holding line / the briefing note / the '
              'redress', 'the redress'],
             ['the press enquiry / the embargo / the complaints spike / '
              'the branch script', 'the complaints spike'],
             ['the refund / the goodwill payment / the correction to the '
              'record / the spokesperson', 'the spokesperson'],
             ['the regulator notification / the independent review / the '
              'published outcome / the holding line', 'the holding line']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to ____________ a statement  →  issue',
      pairs=[['to ____________ a statement', 'issue'],
             ['to ____________ the line', 'hold'],
             ['to ____________ redress', 'offer'],
             ['to ____________ the record', 'correct'],
             ['to ____________ the regulator', 'notify'],
             ['to ____________ the outcome', 'publish']]),
 dict(kind='short', rubric='Answer about your own bank, in a few words, and '
                           'say in your own words what you would change.',
      example='Who speaks for your bank publicly?  (your own answer)',
      how='Answer about your own bank as it actually is. Nobody marks this '
          'one.',
      pairs=[['Who is the named spokesperson where you work?',
              'your own answer'],
             ['Has a branch ever been given a script, and did it help?',
              'your own answer'],
             ['When did your bank last write to customers about its own '
              'error?', 'your own answer'],
             ['Who would decide the wording of a holding line?',
              'your own answer']]),
 dict(kind='match', rubric='Match each audience with what they need first.',
      how='Say the whole sentence, not only the word.',
      example='the affected customer  —  their own facts, and the date '
              'their money comes back',
      pairs=[['the affected customer',
              'their own facts, and the date their money comes back'],
             ['the counter staff',
              'a short script, and the one thing they may add'],
             ['the journalist', 'what happened, in sentences that can be '
                                'quoted alone'],
             ['the regulator', 'the notification, in its form and on its '
                               'clock'],
             ['the board', 'what the bank does not yet know, and when it '
                           'will'],
             ['the customer who was not affected',
              'one line saying so, and how to check']]),
],
p4_ask='Which of these six audiences does your own bank serve worst in the '
       'first six hours?',
p4_recap=['Eight terms you can use in a statement, and ten you can '
          'recognise in a bad week.',
          'Six audiences, six different first needs, and the same facts '
          'underneath all of them.'],
listen_intro='Three recordings. The first is a spokesperson taking three '
             'questions, two of which can be answered today. The second is '
             'a branch manager being given the script and the one thing he '
             'may add. The third is the same answer rehearsed twice, once '
             'as an apology and once as an excuse.',
listening=[
 dict(title='Three questions, two answers', genre='press briefing',
      speakers=['Lina Haffar', 'Mr Rateb Haddad'],
      what='a deputy general manager taking three questions from a '
           'financial journalist about a duplicated charge, answering two '
           'and marking the third as not yet known, with a date',
      point='A question you cannot answer is answered by saying so and '
            'giving the day you will, which is an answer and is heard as '
            'one.',
      conv_lines=[['L', 'How many accounts?'],
                  ['R', 'About eleven hundred, on the figures we have '
                        'today.'],
                  ['L', 'And when is the money back?'],
                  ['R', 'Every account we have identified, in full, by 30 '
                        'June.'],
                  ['L', 'How did it happen?'],
                  ['R', 'We do not yet know. We expect to know by '
                        'Friday.']],
      conv_note='Three questions, two answers and one date. Nothing said '
                'here will have to be withdrawn.',
      conv_cap='The third answer is the one that makes the first two '
               'believed.',
      fig=F.mini_table('THREE QUESTIONS, THREE KINDS OF ANSWER',
          ['The question', 'The answer today'],
          [['how many accounts?',
            'a number, with the day it was counted'],
           ['when is the money back?',
            'a date, and what in full means'],
           ['how did it happen?',
            'we do not yet know, and when we will'],
           ['whose fault is it?', 'the same answer as the third']],
          highlight=[2]),
      fig_cap='Four questions. Two have answers today, and the other two '
              'have the same honest answer.',
      script=[['Rateb', 'Thank you for taking the call. How many accounts '
                        'are affected?'],
              ['Lina', 'About eleven hundred, on the figures we have '
                       'today.'],
              ['Rateb', 'About?'],
              ['Lina', 'The number may move. If it does I will tell you, '
                       'and tell you why.'],
              ['Rateb', 'Up or down?'],
              ['Lina', 'I do not know. I would rather say that than '
                       'guess.'],
              ['Rateb', 'What exactly happened?'],
              ['Lina', 'We applied a monthly charge twice, in March and '
                       'again in April.'],
              ['Rateb', 'To the same accounts both times?'],
              ['Lina', 'To the same accounts both times, as far as we can '
                       'see.'],
              ['Rateb', 'How much, on an average account?'],
              ['Lina', 'A small sum each month. I will give you the range '
                       'rather than an average.'],
              ['Rateb', 'Why the range?'],
              ['Lina', 'Because an average would make it sound smaller '
                       'than it is for some people.'],
              ['Rateb', 'When is the money back?'],
              ['Lina', 'Every account we have identified, in full, by 30 '
                       'June.'],
              ['Rateb', 'And interest?'],
              ['Lina', 'Interest on the amount, for the period we held it, '
                       'at our own deposit rate.'],
              ['Rateb', 'Anything else?'],
              ['Lina', 'A goodwill payment as well, named separately in '
                       'the letter.'],
              ['Rateb', 'How did it happen?'],
              ['Lina', 'We do not yet know how the charge came to be '
                       'applied twice.'],
              ['Rateb', 'You must have some idea.'],
              ['Lina', 'I have two ideas and no evidence for either.'],
              ['Rateb', 'Tell me the two ideas.'],
              ['Lina', 'No. If I name the wrong one you will print it and '
                       'I will have to correct it.'],
              ['Rateb', 'That is fair. When will you know?'],
              ['Lina', 'We expect to know by Friday. I will say something '
                       'on Friday either way.'],
              ['Rateb', 'Even if the answer is still no answer?'],
              ['Lina', 'Even then. Silence on Friday would be worse than '
                       'nothing to report.'],
              ['Rateb', 'Has the regulator been told?'],
              ['Lina', 'Yesterday, in the form their rules require.'],
              ['Rateb', 'Who is responsible?'],
              ['Lina', 'The bank is. I am the bank for the purposes of '
                       'this conversation.'],
              ['Rateb', 'I meant internally.'],
              ['Lina', 'I know what you meant, and that is the same answer '
                       'as how did it happen.'],
              ['Rateb', 'Will anybody lose their job?'],
              ['Lina', 'I am not going to discuss any individual, now or '
                       'on Friday.'],
              ['Rateb', 'Is that a policy or a preference?'],
              ['Lina', 'It is what I would want if it were me, and it is '
                       'also the policy.'],
              ['Rateb', 'One more. Have you apologised?'],
              ['Lina', 'In the statement, in the first line. We are sorry. '
                       'We took money we should not have taken.'],
              ['Rateb', 'That is a short sentence for a bank.'],
              ['Lina', 'It is the only length that is believed.'],
              ['Rateb', 'One more. Will anybody lose their job?'],
              ['Lina', 'I am not going to talk about an individual.'],
              ['Rateb', 'Readers will ask.'],
              ['Lina', 'Then tell them I was asked and refused, and tell '
                       'them why.'],
              ['Rateb', 'Why, then?'],
              ['Lina', 'Because the check that failed is the story, and a '
                       'name is not a remedy.'],
              ['Rateb', 'And if the check fails again in August?'],
              ['Lina', 'Then I will be answering a different question, '
                       'and I will answer it.'],
              ['Rateb', 'Last one. Why are you taking this call at all?'],
              ['Lina', 'Because you will write it either way, and a '
                       'statement with a person behind it is worth four '
                       'without one.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['How would you answer a question you cannot answer?',
                 'Why give a range rather than an average?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say why the '
                 'speaker chose it.',
          example='About eleven hundred, on the figures we have '
                  '____________ .  →  today',
          pairs=[['About eleven hundred, on the figures we have '
                  '____________ .', 'today'],
                 ['I have two ideas and no ____________ for either.',
                  'evidence'],
                 ['We expect to know by ____________ .', 'Friday'],
                 ['Silence on Friday would be worse than nothing to '
                  '____________ .', 'report'],
                 ['Interest on the amount, for the period we '
                  '____________ it.', 'held'],
                 ['It is the only ____________ that is believed.',
                  'length']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why not give an average?  (it would sound smaller '
                  'than it is for some)',
          pairs=[['Why does she give a range rather than an average?',
                  'an average would make it sound smaller than it is for '
                  'some people'],
                 ['Why will she not name her two ideas?',
                  'she would have to correct it publicly if the wrong one '
                  'were printed'],
                 ['What will happen on Friday if there is still no '
                  'answer?',
                  'she will say so anyway, because silence would be '
                  'worse'],
                 ['How does she answer who is responsible?',
                  'the bank is, and she is the bank for that '
                  'conversation']])}),

 dict(title='The script, and the one thing you may add',
      genre='briefing a branch',
      speakers=['Nour Tannous', 'Mazen Dib'],
      what='a head of compliance giving a regional manager the branch '
           'script, the three things the counter must not do, and the one '
           'sentence staff are free to add in their own words',
      point='A script that forbids everything turns a counter into a '
            'referral desk, so the useful part of a script is the one '
            'thing it permits.',
      conv_lines=[['L', 'Four sentences, and one thing you may add.'],
                  ['R', 'What may we add?'],
                  ['L', 'That you are sorry, in your own words.'],
                  ['R', 'And if they ask how it happened?'],
                  ['L', 'We do not yet know, and we will write to you by '
                        '14 June.'],
                  ['R', 'That I can say with a straight face.']],
      conv_note='Four sentences nobody may change and one sentence nobody '
                'may take away.',
      conv_cap='A counter that may apologise in its own words is a counter '
               'customers believe.',
      fig=F.step_sequence('WHAT THE COUNTER SAYS',
          ['yes, the bank has made an error with a charge',
           'if your account is affected you will have a letter by 14 June',
           'the money and the interest come back in full by 30 June',
           'we do not yet know how it happened, and we will say when we do',
           'the one addition: that you are sorry, in your own words',
           'what not to do: name an individual, guess a figure, promise a '
           'date',
           'where to send anybody who asks anything else'],
          stop_points=[5],
          note='The fifth step is the one that makes the first four '
               'bearable to say thirty times in a morning.'),
      fig_cap='Seven lines on a card by the till. The fifth is the only one '
              'in the teller’s own words.',
      script=[['Nour', 'Four sentences for the counter, and one thing they '
                       'may add.'],
              ['Mazen', 'Read me the four.'],
              ['Nour', 'Yes, the bank has made an error with a charge.'],
              ['Mazen', 'Starting with yes. That is unusual for us.'],
              ['Nour', 'It is the whole point. A no at the counter is '
                       'repeated outside it.'],
              ['Mazen', 'Go on.'],
              ['Nour', 'If your account is affected you will have a letter '
                       'by 14 June.'],
              ['Mazen', 'And if they ask whether theirs is affected?'],
              ['Nour', 'The teller may check and say yes or no. That is '
                       'the third sentence.'],
              ['Mazen', 'They can check at the counter?'],
              ['Nour', 'From Monday, on one screen, by account number.'],
              ['Mazen', 'That will save us a thousand telephone calls.'],
              ['Nour', 'It is why the letters start on Monday and not '
                       'Friday.'],
              ['Mazen', 'The fourth sentence?'],
              ['Nour', 'The money and the interest come back in full by 30 '
                       'June.'],
              ['Mazen', 'What about the goodwill payment?'],
              ['Nour', 'In the letter, not at the counter. It needs the '
                       'figure beside it.'],
              ['Mazen', 'Agreed. And what may they add?'],
              ['Nour', 'That they are sorry, in their own words.'],
              ['Mazen', 'In their own words. Not the official sentence.'],
              ['Nour', 'Not the official sentence. Thirty times in a '
                       'morning it stops sounding like one.'],
              ['Mazen', 'What must they not do?'],
              ['Nour', 'Three things. Never name an individual, inside the '
                       'bank or outside it.'],
              ['Mazen', 'Second?'],
              ['Nour', 'Never guess a figure. The screen or the letter, '
                       'and nothing from memory.'],
              ['Mazen', 'Third?'],
              ['Nour', 'Never promise a date that is not one of the two on '
                       'the card.'],
              ['Mazen', 'What if a customer is angry and wants a manager?'],
              ['Nour', 'They get one. That is not an exception; it is the '
                       'service.'],
              ['Mazen', 'And if the manager is asked how it happened?'],
              ['Nour', 'The same sentence as the teller. We do not yet '
                       'know, and we will say when we do.'],
              ['Mazen', 'Nobody senior says anything different?'],
              ['Nour', 'Nobody. Two answers in one bank is a second '
                       'story.'],
              ['Mazen', 'Who takes the press, if a journalist walks in?'],
              ['Nour', 'Nobody in the branch. One name, and it is on the '
                       'card.'],
              ['Mazen', 'The deputy general manager.'],
              ['Nour', 'The deputy general manager, and her number is on '
                       'the card as well.'],
              ['Mazen', 'One question of my own, and it is not about the '
                        'script.'],
              ['Nour', 'Ask it.'],
              ['Mazen', 'My tellers will be asked how a bank does this '
                        'twice.'],
              ['Nour', 'They will, and they may say they do not know and '
                       'that they asked.'],
              ['Mazen', 'May they say they asked?'],
              ['Nour', 'They may say they asked, because it is true and '
                       'because you did.'],
              ['Mazen', 'What about the ones who closed the account last '
                        'month?'],
              ['Nour', 'They are on the same list, and their letter asks '
                       'where to send the money.'],
              ['Mazen', 'That letter will be late.'],
              ['Nour', 'It will, by a week, and the letter says so and '
                       'says why.'],
              ['Mazen', 'And the ones who come in angry?'],
              ['Nour', 'Four sentences, then the manager, and the manager '
                       'is never an exception.'],
              ['Mazen', 'Meaning what?'],
              ['Nour', 'Meaning everybody gets the manager who asks for '
                       'one, so nobody has to shout for it.'],
              ['Mazen', 'That will be a long week.'],
              ['Nour', 'Thirty times a morning, and it is the same thirty '
                       'sentences every time.']],
      pre=dict(rubric='Before you listen, answer from the first '
                      'recording.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['What would you let a teller add in their own words?',
                 'What should a teller never do?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say what it '
                 'protects.',
          example='A ____________ at the counter is repeated outside it.  '
                  '→  no',
          pairs=[['A ____________ at the counter is repeated outside it.',
                  'no'],
                 ['That they are sorry, in their own ____________ .',
                  'words'],
                 ['Never guess a ____________ .', 'figure'],
                 ['Two answers in one bank is a second ____________ .',
                  'story'],
                 ['From Monday, on one screen, by account '
                  '____________ .', 'number'],
                 ['They may say they ____________ , because it is true.',
                  'asked']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why do the letters start on Monday?  (so the counter '
                  'can check)',
          pairs=[['Why do the letters start on Monday rather than Friday?',
                  'the counter screen is available from Monday, saving a '
                  'thousand calls'],
                 ['Why is the goodwill payment not mentioned at the '
                  'counter?',
                  'it needs the figure beside it, which is in the letter'],
                 ['What are the three things the counter must never do?',
                  'name an individual, guess a figure, or promise a date '
                  'not on the card'],
                 ['What may a teller say about how it happened?',
                  'that they do not know, and that they asked']])}),

 dict(title='The same answer, twice', genre='coaching rehearsal',
      speakers=['Araxi Boghossian', 'Delal Osman'],
      what='two rehearsals of the same answer to the same customer '
           'question, the first with an apology and the second with an '
           'excuse, and the four words that make the difference',
      point='The facts are identical in both versions; the difference is '
            'whether the first clause is about the customer or about the '
            'bank’s difficulties.',
      conv_lines=[['L', 'Say it the first way.'],
                  ['R', 'We are sorry. We took the charge twice and we are '
                        'giving it back by 30 June.'],
                  ['L', 'Now the second way.'],
                  ['R', 'Unfortunately, owing to a system change, charges '
                        'were applied twice.'],
                  ['L', 'Which of those two has an actor in it?'],
                  ['R', 'Only the first. The second has a system.']],
      conv_note='Same facts, same remedy, same date. One version leaves '
                'somebody responsible in the sentence and one does not.',
      conv_cap='The second version is not a lie. It is a sentence with '
               'nobody in it.',
      fig=F.contrast('THE SAME ANSWER, TWO OPENINGS',
          'the apology', ['we are sorry',
                         'we took the charge twice',
                         'you will have it back by 30 June',
                         'we do not yet know how, and we will tell you'],
          'the excuse', ['unfortunately, owing to a system change',
                        'charges were applied twice',
                        'refunds will be processed in due course',
                        'investigations are continuing'],
          'four clauses with the bank in them',
          'four clauses with nobody in them'),
      fig_cap='Eight clauses, one incident. The left-hand four can be read '
              'aloud to the customer who lost the money.',
      script=[['Araxi', 'One question, twice. The customer asks what '
                        'happened.'],
              ['Delal', 'Starting how?'],
              ['Araxi', 'First the way I want it. Then the way it usually '
                        'comes out.'],
              ['Delal', 'We are sorry. We took the charge twice.'],
              ['Araxi', 'Go on.'],
              ['Delal', 'You will have both amounts back, with interest, '
                        'by 30 June.'],
              ['Araxi', 'And the part you do not know?'],
              ['Delal', 'We do not yet know how it happened, and we will '
                        'write to you when we do.'],
              ['Araxi', 'Good. Now the usual way.'],
              ['Delal', 'Unfortunately, owing to a change in our systems, '
                        'charges were applied twice.'],
              ['Araxi', 'Keep going.'],
              ['Delal', 'Refunds will be processed in due course and we '
                        'apologise for any inconvenience.'],
              ['Araxi', 'Stop there. Which version has a person in it?'],
              ['Delal', 'The first. The second has a system and a '
                        'process.'],
              ['Araxi', 'What else is missing from the second?'],
              ['Delal', 'A date. In due course is not a date.'],
              ['Araxi', 'And what is wrong with any inconvenience?'],
              ['Delal', 'It makes the customer’s loss hypothetical.'],
              ['Araxi', 'Their money went. There is nothing hypothetical '
                        'about it.'],
              ['Delal', 'The second version apologises for a possibility.'],
              ['Araxi', 'Which is why it reads as insincere even though '
                        'every word is true.'],
              ['Delal', 'Owing to a change in our systems is true.'],
              ['Araxi', 'It is true and it is first, which makes it the '
                        'subject of the sentence.'],
              ['Delal', 'And the customer is not in the sentence at all.'],
              ['Araxi', 'Say the first version again, and watch the order.'],
              ['Delal', 'We are sorry. We took the charge twice. You will '
                        'have it back by 30 June.'],
              ['Araxi', 'Three clauses. Us, us, you.'],
              ['Delal', 'And the system?'],
              ['Araxi', 'Comes later, if they ask, and it is not an '
                        'apology.'],
              ['Delal', 'May I say it was a system change if they ask?'],
              ['Araxi', 'Say what you know. Today you do not know that, '
                        'and we have said so publicly.'],
              ['Delal', 'So I do not know, and I say so.'],
              ['Araxi', 'You say so, and you say when they will be told.'],
              ['Delal', 'One thing that worries me.'],
              ['Araxi', 'Go on.'],
              ['Delal', 'We are sorry, said thirty times a day, stops '
                        'meaning anything.'],
              ['Araxi', 'It does, which is why the words are yours and not '
                        'mine.'],
              ['Delal', 'I may say it however I would say it.'],
              ['Araxi', 'However you would say it to somebody in your own '
                        'family.'],
              ['Delal', 'And the rest of it word for word.'],
              ['Araxi', 'The rest word for word, because the rest is '
                        'facts.'],
              ['Delal', 'Facts fixed, apology mine.'],
              ['Araxi', 'Facts fixed, apology yours. That is the whole '
                        'card.'],
              ['Delal', 'May I say I am sorry twice?'],
              ['Araxi', 'Once. The second one sounds like a man selling '
                        'something.'],
              ['Delal', 'And if they are still angry after the four?'],
              ['Araxi', 'Then they are entitled to be, and you say that '
                        'too.'],
              ['Delal', 'In those words?'],
              ['Araxi', 'In any words that are yours. I would be annoyed '
                        'as well is the best sentence on the card.'],
              ['Delal', 'It is not on the card.'],
              ['Araxi', 'It is in the second column, which is the column '
                        'nobody drafts for you.'],
              ['Delal', 'Then let me try the whole thing once more.'],
              ['Araxi', 'Go on, and this time start with the yes.']],
      pre=dict(rubric='Before you listen, answer from the second '
                      'recording.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['Which part of an answer should be in your own words?',
                 'What is wrong with apologising for any inconvenience?']),
      **{'while': dict(kind='short',
          rubric='Listen, then answer in a few words, using the words of '
                 'the recording.',
          example='Which version has a person in it?  (the first)',
          pairs=[['Which version has a person in it?',
                  'the first; the second has a system and a process'],
                 ['What is missing from the second version?',
                  'a date, because in due course is not a date'],
                 ['What is wrong with apologising for any '
                  'inconvenience?',
                  'it makes the customer’s loss hypothetical'],
                 ['What are the three clauses of the first version?',
                  'us, us, you'],
                 ['Where does the system explanation belong?',
                  'later, if they ask, and it is not an apology'],
                 ['What is fixed and what is the teller’s own?',
                  'the facts are fixed and the apology is theirs']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why is the second version insincere?  (it apologises '
                  'for a possibility)',
          pairs=[['Why does the second version read as insincere even '
                  'though it is true?',
                  'it apologises for a possibility and puts the system '
                  'first'],
                 ['Why are the apology words left to the teller?',
                  'said thirty times a day in one wording, they stop '
                  'meaning anything'],
                 ['May the teller say it was a system change?',
                  'no, because the bank has said publicly that it does '
                  'not yet know'],
                 ['How should the teller say sorry?',
                  'however they would say it to somebody in their own '
                  'family']])}),
],
read_intro='Three texts. The first is two statements about one incident, '
           'one of which promises more than the bank can deliver. The '
           'second is a customer letter with the redress named and dated. '
           'The third is the published outcome six months later, with the '
           'lessons written as actions.',
reading=[
 dict(title='Two statements, one incident', genre='public statement',
      source='Barada Bank, draft statements A and B, 11 June',
      source_tier='internal',
      point='The difference between the two drafts is four promises, and '
            'every one of the four will have to be withdrawn.',
      fig=F.contrast('TWO DRAFTS, FOUR PROMISES APART',
          'draft A', ['every account we have identified',
                     'in full, by 30 June',
                     'we do not yet know how',
                     'we will say more on Friday'],
          'draft B', ['no customer will be left out of pocket',
                     'as quickly as possible',
                     'a system change has been identified',
                     'we will keep customers updated'],
          'four statements that hold',
          'four statements that will be quoted back'),
      fig_cap='The same incident, drafted twice on the same morning. Draft '
              'B is warmer and every clause in it is a hostage.',
      text=['Draft A. We are sorry. We applied a monthly account charge '
            'twice, in March and again in April, to about eleven hundred '
            'accounts on the figures available this morning. Every account '
            'we have identified will be refunded in full, with interest at '
            'our own deposit rate for the period we held the money, by 30 '
            'June. Affected customers will receive a letter by 14 June '
            'with their own figures in it, and a goodwill payment is '
            'offered in addition to the refund. We do not yet know how the '
            'charge came to be applied twice. We have notified the '
            'regulator. We will say more on Friday, whether or not we have '
            'the answer by then.',
            'Draft B. We are sorry for any inconvenience caused to our '
            'valued customers by an issue with account charges. No '
            'customer will be left out of pocket. Refunds will be made as '
            'quickly as possible and we are confident that all affected '
            'accounts will be put right. A system change has been '
            'identified as the cause and steps have been taken to ensure '
            'that this cannot happen again. We will keep customers updated '
            'and we thank them for their patience.',
            'Draft B was not written to deceive anybody. It was written by '
            'somebody who wanted the statement to sound as sorry as the '
            'bank actually was, and every change they made moved it '
            'further from something the bank can stand behind on Friday. '
            'There are four specific problems and each of them is a '
            'promise.',
            'No customer will be left out of pocket is the most dangerous '
            'sentence in the draft. The bank has identified eleven hundred '
            'accounts. If a twelve hundredth emerges in September and has '
            'closed their account in July, that sentence has already been '
            'broken, and it will be quoted in the article about the second '
            'wave. Draft A says every account we have identified, which is '
            'true today and will still be true in September, and which '
            'says nothing at all about accounts the bank has not found.',
            'As quickly as possible is not a date, and a reader supplies '
            'their own. Some will supply a week. In full by 30 June is '
            'checkable, which is exactly why it is worth saying: a promise '
            'that can be tested is the only kind that earns anything when '
            'it is kept.',
            'A system change has been identified as the cause is the '
            'sentence the bank does not yet know. The investigation began '
            'on Monday. If it turns out that the change was correctly made '
            'and the fault lay in a manual step afterwards, the bank will '
            'have to correct its own public account of the cause, which is '
            'the one correction that is read as an attempt to shift blame, '
            'however honestly it is made.',
            'Steps have been taken to ensure that this cannot happen again '
            'fails twice over. It is in the passive with no actor, and it '
            'promises the one thing nobody can promise. The honest version '
            'names the control: the check that failed is now performed '
            'daily and signed, from 1 June. That sentence can be tested, '
            'and a bank that publishes a testable sentence has given '
            'something away deliberately, which is what being believed '
            'costs.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Which sounds sorrier, and which is safer?',
                 'What is wrong with saying this cannot happen again?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='Every account we have ____________ will be refunded.  '
                  '→  identified',
          pairs=[['Every account we have ____________ will be refunded in '
                  'full.', 'identified'],
                 ['As quickly as possible is not a ____________ .',
                  'date'],
                 ['A promise that can be ____________ is the only kind '
                  'that earns anything.', 'tested'],
                 ['The check that failed is now performed daily and '
                  '____________ .', 'signed'],
                 ['It is in the passive with no ____________ .', 'actor'],
                 ['Draft B was not written to ____________ anybody.',
                  'deceive']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Why is no customer will be left out of pocket '
                  'dangerous?  (a twelve hundredth account)',
          pairs=[['Why is no customer will be left out of pocket the most '
                  'dangerous sentence?',
                  'one account found later and already closed breaks it'],
                 ['Why does draft A give a date?',
                  'a promise that can be tested is the only kind that '
                  'earns anything'],
                 ['What is the risk of naming the cause this week?',
                  'the bank may have to correct its own account of the '
                  'cause'],
                 ['What is the honest version of this cannot happen '
                  'again?',
                  'the check that failed is now performed daily and '
                  'signed, from 1 June']])}),

 dict(title='A letter with the money and the date in it',
      genre='customer letter',
      source='Barada Bank, letter to affected customers, 13 June',
      source_tier='internal',
      point='A customer letter contains that customer’s own figures, one '
            'apology, three sums and two dates, and nothing that is also '
            'in the statement.',
      fig=F.form_annotated('THE LETTER, LINE BY LINE',
          'To: the account holder · 13 June',
          [('Line 1', 'We are sorry. We took a charge from your account '
                      'twice.'),
           ('Your figures', 'the two dates, the two amounts, the total'),
           ('The refund', 'the total, with interest, in your account by '
                          '30 June'),
           ('Goodwill', 'a separate payment, named, for the trouble'),
           ('What we do not know', 'how it happened; we will write again '
                                   'by 31 July'),
           ('If you disagree', 'one name, one telephone number, one '
                               'address')],
          callouts=[(0, 'the apology is the first line and appears once'),
                    (1, 'their figures, not the eleven hundred'),
                    (3, 'named separately so nothing is confused'),
                    (5, 'a person, not a department')],
          note='Six lines. A letter longer than this is a statement with '
               'a name typed at the top.'),
      fig_cap='Six lines and three sums. The customer can check every one '
              'of them against their own statement.',
      text=['Dear Mr Sabbagh. We are sorry. We took a charge from your '
            'account twice, and we are writing to tell you what we took, '
            'what we are giving back, and when.',
            'Your own figures. The account charge was taken on 4 March and '
            'again on 6 March, and on 2 April and again on 4 April. The '
            'two duplicate amounts come to the figure shown in the table '
            'below. Interest at our own deposit rate for the period we '
            'held the money is shown beside it, and the total of the two '
            'is the amount that will be credited to your account.',
            'When. The total will be in your account by 30 June. You do '
            'not need to do anything, and you do not need to telephone us '
            'for it to happen. If it is not there on 30 June, the number '
            'at the foot of this letter reaches a named person who can see '
            'this letter on their screen.',
            'In addition. We are also crediting a goodwill payment of the '
            'amount shown in the third line of the table. It is for the '
            'trouble this has caused you and it is separate from the money '
            'we are returning. It is not a condition of anything and it '
            'does not affect any right you have to complain.',
            'What we do not yet know. We do not yet know how the charge '
            'came to be taken twice. An investigation is under way. We '
            'will write to you again by 31 July to tell you what we found '
            'and what we have changed, and we will write even if the '
            'answer is that we are still looking.',
            'If you think this letter is wrong. If your own records show a '
            'different amount, or if you were charged in a month we have '
            'not listed, please telephone the number below. You will reach '
            'a named person rather than a general line, and they will have '
            'the authority to correct the figure without referring it '
            'anywhere else.',
            'Two things are deliberately not in this letter. There is '
            'nothing about the number of other customers affected, because '
            'that is not this customer’s business and because a customer '
            'who reads that eleven hundred people were affected is being '
            'told that they are a category rather than a person. And there '
            'is no second apology. The letter says sorry in its first line '
            'and then tells the customer what is happening, which is what '
            'the apology is for.',
            'The shape is worth learning because it is the shape of every '
            'letter a bank writes when it has taken money it should not '
            'have taken. The apology is first, and it is one sentence. '
            'The figures are the reader’s own, and they are set out so '
            'that the reader can check them against a statement they '
            'already have. The money has a date. The goodwill payment is '
            'named separately, so that nobody can confuse it with the '
            'refund and nobody can be told later that the refund included '
            'it. What is not yet known is admitted, with the day on which '
            'the bank will write again, and the bank writes on that day '
            'whether or not it has the answer. Last comes a name and a '
            'telephone number, because a letter that ends with a '
            'department ends by telling the reader that no particular '
            'person is answerable for it.'],
      pre=dict(rubric='Before you read, answer from the first text.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What should be in a letter that is not in the '
                 'statement?',
                 'How many times should a letter apologise?']),
      **{'while': dict(kind='short',
          rubric='Read, then answer in a few words, using the words of '
                 'the text.',
          example='When will the total be in the account?  (by 30 June)',
          pairs=[['When will the total be in the account?', 'by 30 June'],
                 ['What three sums are in the table?',
                  'the duplicate amounts, the interest, and the goodwill '
                  'payment'],
                 ['What must the customer do to receive the refund?',
                  'nothing, and they need not telephone'],
                 ['When will the bank write again, and about what?',
                  'by 31 July, about what it found and what it changed'],
                 ['Who answers the number at the foot of the letter?',
                  'a named person who can see the letter on their '
                  'screen'],
                 ['What two things are deliberately left out?',
                  'the number of other customers, and a second apology']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Why leave out the eleven hundred?  (it makes the '
                  'customer a category)',
          pairs=[['Why is the number of other affected customers left '
                  'out?',
                  'it tells the customer they are a category rather than a '
                  'person'],
                 ['Why is the goodwill payment named separately?',
                  'so that being compensated is not confused with being '
                  'apologised to'],
                 ['Why does the bank promise to write again even with no '
                  'answer?',
                  'the promise is to write by 31 July, not to have '
                  'solved it'],
                 ['What authority does the named person have?',
                  'to correct the figure without referring it '
                  'anywhere']])}),

 dict(title='Six months later, published', genre='published outcome',
      source='Barada Bank, published outcome, 12 December',
      source_tier='internal',
      point='A published outcome is read by people deciding whether to '
            'believe the bank next time, so its lessons are actions with '
            'owners and dates, and it says what it got wrong in public.',
      fig=F.mini_table('THE OUTCOME, IN FIVE BLOCKS',
          ['Block', 'What it contains'],
          [['what happened', 'the cause, now known, in two sentences'],
           ['what it affected', 'the final number, and how it changed'],
           ['what was paid', 'refunds, interest and goodwill, in total'],
           ['what we said wrongly', 'the one figure we corrected, and '
                                    'when'],
           ['what we changed', 'four actions, each with an owner and a '
                               'date']],
          highlight=[3]),
      fig_cap='Five blocks. The fourth is the one that makes a reader '
              'believe the other four.',
      text=['What happened. A change to the charging table in February '
            'was made correctly. A manual step that should have removed '
            'the previous month’s instruction was not performed, in March '
            'and again in April, because the officer who performed it was '
            'on leave and the step was not on the handover note. The cause '
            'was therefore not the system change, and in June we said '
            'publicly that we did not yet know the cause rather than '
            'naming the change, which was the right decision for the '
            'reason set out below.',
            'What it affected. One thousand one hundred and forty-two '
            'accounts, which is forty-two more than the figure we gave on '
            '11 June. The additional accounts were found on 19 June, when '
            'we extended the search to accounts closed between March and '
            'June. We corrected the figure publicly on 20 June, the day '
            'after we had it, and we said why it had changed.',
            'What was paid. Every one of the one thousand one hundred and '
            'forty-two accounts was refunded in full with interest, the '
            'last of them on 2 July, two days after the date we promised, '
            'because eleven of the closed accounts needed a payment '
            'instruction from the former holder. We wrote to those eleven '
            'on 26 June explaining the delay. A goodwill payment was made '
            'to every affected account, including the closed ones.',
            'What we said that was wrong. One figure: the number of '
            'accounts, which we gave as about eleven hundred on 11 June '
            'and corrected to one thousand one hundred and forty-two on 20 '
            'June. Nothing else in our statements of 11 and 14 June '
            'required correction. We note that the word about in the first '
            'statement did some of the work, and that it would not have '
            'been enough to cover a change of forty-two if we had not also '
            'said that the number might move and that we would say why.',
            'What we changed. Four actions. The handover note now carries '
            'every monthly manual step, with the step owner named: owned '
            'by the head of operations, in place from 1 June. The charging '
            'instruction is now reconciled against the previous month '
            'automatically, and a difference holds the charge until it is '
            'approved: owned by the head of operations, in place from 1 '
            'August. A duplicate-charge report runs weekly and goes to the '
            'credit committee quarterly: owned by the head of operations, '
            'from 1 July. And any public figure we give is now recorded '
            'with the date it was counted and the search that produced it, '
            'so that a change can be explained rather than defended: owned '
            'by the deputy general manager, from 20 June.',
            'What we would do differently. We would extend the search to '
            'closed accounts before publishing a number, which would have '
            'avoided the correction entirely. We would not have promised '
            '30 June without allowing for accounts needing an instruction '
            'from a former holder; the right promise was 30 June for open '
            'accounts and 7 July for closed ones. Both of those are now in '
            'the procedure, with the officer who drafts a statement '
            'required to ask the two questions in writing before a figure '
            'or a date is published.'],
      pre=dict(rubric='Before you read, answer from the second text.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What would make you believe a bank’s published '
                 'outcome?',
                 'What would a reader look for first?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='We corrected the figure publicly on 20 June, the day '
                  'after we ____________ it.  →  had',
          pairs=[['We corrected the figure publicly on 20 June, the day '
                  'after we ____________ it.', 'had'],
                 ['The cause was therefore not the system '
                  '____________ .', 'change'],
                 ['The step was not on the ____________ note.',
                  'handover'],
                 ['A difference holds the charge until it is '
                  '____________ .', 'approved'],
                 ['We would extend the search to ____________ accounts '
                  'before publishing a number.', 'closed'],
                 ['Any public figure is now recorded with the date it was '
                  '____________ .', 'counted']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='What was the cause?  (a manual step not performed)',
          pairs=[['What was the actual cause?',
                  'a manual step that was not performed, and was not on '
                  'the handover note'],
                 ['Why was the June decision not to name a cause the '
                  'right one?',
                  'the system change was not the cause, and naming it '
                  'would have needed correcting'],
                 ['Why were eleven refunds two days late?',
                  'the closed accounts needed a payment instruction from '
                  'the former holder'],
                 ['What two questions must now be asked before publishing '
                  'a figure or date?',
                  'whether closed accounts are in the search, and whether '
                  'any account needs an instruction']])}),
],
speaking=[
 dict(title='Three questions, under a clock',
      genre='press role-play',
      point='Two answers and one honest I do not yet know, each with the '
            'day attached, said to somebody who is not hostile and is not '
            'your friend.',
      rubric='In pairs. One is a journalist with six questions and a '
             'deadline; the other is the spokesperson. Four minutes, then '
             'swap. The journalist must ask at least two questions that '
             'cannot be answered today.',
      how='Every number carries the day it was counted. Every remedy '
          'carries a date. Nothing you say may need withdrawing on '
          'Friday.',
      prompts=['how many accounts are affected?',
               'when is the money back, and does that include interest?',
               'how did it happen?',
               'is anybody losing their job?',
               'can you promise it will not happen again?',
               'will the number go up?'],
      model=[['Rateb', 'How many accounts?'],
             ['Lina', 'About eleven hundred, on the figures we have '
                      'today.'],
             ['Rateb', 'Will that go up?'],
             ['Lina', 'It may. If it does I will tell you, and tell you '
                      'why it changed.'],
             ['Rateb', 'Can you promise it will not happen again?'],
             ['Lina', 'No. I can tell you what we have changed, and you '
                      'can judge it.'],
             ['Rateb', 'Which is?'],
             ['Lina', 'The check that failed is now performed daily and '
                      'signed.']],
      fig=F.icon_cards('FOUR THINGS EVERY ANSWER CARRIES',
          [('a number with its day', 'calendar'),
           ('a remedy with a date', 'notepair'),
           ('what is not yet known', 'balance'),
           ('when more will be said', 'speech')], cols=4,
          note='If an answer carries none of the four, it is a sentence '
               'that will be quoted on its own on Friday.'),
      fig_cap='Four cards. The third is the one that makes the others '
              'believed.',
      ask='Which question did you most want to answer with a reassurance?',
      checklist=['Every number carried the day it was counted.',
                 'Every remedy carried a date.',
                 'I said what I did not know, in its own sentence.',
                 'I refused the question about an individual without '
                 'refusing the questioner.',
                 'Nothing I said will need withdrawing on Friday.']),

 dict(title='Thirty times in a morning', genre='counter rehearsal',
      point='Four fixed sentences and one in your own words, said to '
            'somebody who has lost money and is standing in front of you.',
      rubric='In threes. One is the customer, one the teller, one holds '
             'the card and marks which of the four sentences was missed '
             'and whether the apology was the teller’s own. Six turns '
             'each, then swap.',
      how='The four sentences word for word. The apology in your own '
          'words, different every time. Never name an individual, guess a '
          'figure or promise a date not on the card.',
      prompts=['a customer who has read about it in the news',
               'a customer who has not heard and is simply paying a bill',
               'a customer who wants to know whose fault it is',
               'a customer who has already closed the account',
               'a customer who is angry and wants a manager',
               'a journalist who walks in and asks the teller'],
      model=[['Mr Sabbagh', 'Is it true you charged people twice?'],
             ['Delal', 'Yes. The bank has made an error with a charge, and '
                       'I am sorry it has happened to you.'],
             ['Mr Sabbagh', 'Is my account one of them?'],
             ['Delal', 'I can check now, by your account number.'],
             ['Mr Sabbagh', 'And if it is?'],
             ['Delal', 'You will have a letter by 14 June, and the money '
                       'and interest back in full by 30 June.'],
             ['Mr Sabbagh', 'How did a bank do this twice?'],
             ['Delal', 'We do not yet know, and we will say when we do. I '
                       'asked the same question this morning.']],
      fig=F.contrast('WHAT IS FIXED AND WHAT IS YOURS',
          'fixed, word for word', ['yes, the bank has made an error with a '
                                  'charge',
                                  'you will have a letter by 14 June',
                                  'the money and interest in full by 30 '
                                  'June',
                                  'we do not yet know how, and we will say '
                                  'when we do'],
          'yours, every time',
          ['I am sorry this has happened to you',
           'I would be annoyed as well',
           'I asked the same question this morning',
           'let me check it with you now'],
          'four sentences the bank stands behind',
          'four sentences only you can say'),
      fig_cap='The left column is the same in every branch. The right '
              'column is the reason anybody believes the left.',
      ask='Say in your own words the sentence you would use with somebody '
          'in your own family.',
      checklist=['I started with yes.',
                 'All four fixed sentences were word for word.',
                 'The apology was mine and different each time.',
                 'I named no individual and guessed no figure.',
                 'I offered the manager without making it an exception.']),

 dict(title='Correcting a figure in public', genre='correction briefing',
      point='A figure that has changed is corrected the day after you have '
            'the new one, with the reason it changed, and never defended.',
      rubric='In pairs. One is the spokesperson correcting the number from '
             'eleven hundred to one thousand one hundred and forty-two; '
             'the other is a journalist who asks four times whether the '
             'bank knew earlier. Three minutes each.',
      how='Correct first, explain second, and never say that the original '
          'figure was right at the time unless you also say what has '
          'changed since.',
      prompts=['the new figure, and the date it was counted',
               'why it changed: the search was extended to closed accounts',
               'when the bank had the new figure, and when it published it',
               'what has changed so that a figure can be explained rather '
               'than defended'],
      model=[['Lina', 'The number is one thousand one hundred and '
                      'forty-two, not about eleven hundred.'],
             ['Rateb', 'When did you know?'],
             ['Lina', 'Yesterday afternoon. We are telling you the next '
                      'morning.'],
             ['Rateb', 'Should you not have known in June?'],
             ['Lina', 'Yes. The search should have included closed '
                      'accounts from the start.'],
             ['Rateb', 'So the first figure was wrong.'],
             ['Lina', 'The first figure was incomplete, and that is our '
                      'fault, not the search’s.'],
             ['Rateb', 'What stops it next time?'],
             ['Lina', 'Any figure we publish now records the search that '
                      'produced it.']],
      fig=F.step_sequence('CORRECTING A FIGURE',
          ['give the new figure first, in full',
           'say the old figure, so nobody has to look it up',
           'say why it changed, in one sentence',
           'say when you had the new figure and when you published it',
           'say whether the original search was adequate, and answer '
           'honestly',
           'say what has changed so that it does not recur',
           'do not say the old figure was right at the time'],
          stop_points=[5],
          note='The fifth step is where corrections are lost. A bank that '
               'defends its first figure spends the week on the figure '
               'instead of the fix.'),
      fig_cap='Seven steps. The last is a prohibition, and it is the '
              'hardest of the seven.',
      ask='In your own practice, who would have to approve a public '
          'correction?',
      checklist=['The new figure came first and in full.',
                 'I gave the old figure so nobody had to look it up.',
                 'I said why it changed in one sentence.',
                 'I said when we had it and when we published it.',
                 'I did not defend the original figure.']),
],
writing=[
 dict(title='The statement, in eight sentences',
      genre='public statement',
      point='What happened, what we are doing, what we do not yet know, '
            'and when we will say more, with every number carrying the day '
            'it was counted.',
      rubric='Write the statement for the incident in the first reading, '
             'in no more than eight sentences, and then mark it against '
             'the four promises that draft B made.',
      how='Active where the bank acted. One apology, in the first '
          'sentence. Every number with its day, every remedy with its '
          'date. No sentence that could not be quoted on its own.',
      prompts=['the apology, in one sentence',
               'what the bank did, in the active',
               'the scale, with the day it was counted',
               'the remedy, in full, with a date',
               'the letter and the goodwill payment',
               'what is not yet known',
               'the regulator',
               'when more will be said'],
      scaffold=['We are sorry. We ____________ .',
                'This affected ____________ , on the figures available '
                '____________ .',
                'Every account we have identified will be ____________ by '
                '____________ .',
                'Affected customers will receive ____________ by '
                '____________ .',
                'We do not yet know ____________ .',
                'We will say more on ____________ , whether or not '
                '____________ .'],
      model=['We are sorry.',
             'We applied a monthly account charge twice, in March and '
             'again in April.',
             'This affected about eleven hundred accounts, on the figures '
             'available this morning; the number may change and we will '
             'say so and say why if it does.',
             'Every account we have identified will be refunded in full, '
             'with interest at our own deposit rate for the period we held '
             'the money, by 30 June.',
             'Affected customers will receive a letter by 14 June with '
             'their own figures in it, and a goodwill payment is offered '
             'in addition to the refund.',
             'We do not yet know how the charge came to be applied twice.',
             'We have notified the regulator.',
             'We will say more on Friday, whether or not we have the '
             'answer by then.'],
      fig=F.mini_table('EIGHT SENTENCES, EIGHT TESTS',
          ['The sentence', 'The test it must pass'],
          [['the apology', 'is it one sentence, and only one?'],
           ['what we did', 'is the bank the subject?'],
           ['the scale', 'does the number carry its day?'],
           ['the remedy', 'is there a date, and does in full mean '
                          'something?'],
           ['what we do not know', 'is it in its own sentence?'],
           ['when more will be said',
            'is it a day, and will we speak on it?']],
          highlight=[2]),
      fig_cap='Six tests for eight sentences. A statement that fails one '
              'of them fails it in public.',
      checklist=['The apology is the first sentence and appears once.',
                 'The bank is the subject of what happened.',
                 'Every number carries the day it was counted.',
                 'The remedy has a date and says what in full includes.',
                 'What is not yet known has its own sentence.',
                 'A day is named for the next statement.']),

 dict(title='The customer letter', genre='customer letter',
      point='One customer’s own figures, one apology, three sums, two '
            'dates and a named person, and nothing that belongs in the '
            'statement.',
      rubric='Write the letter to one affected customer, using the shape '
             'of the second reading, for a customer who has already closed '
             'their account.',
      how='Six short paragraphs. The apology first and once. Their own '
          'figures, not the bank’s total. A named person at the foot. '
          'Nothing about other customers.',
      prompts=['the apology, and what was taken',
               'their own figures: the dates, the amounts, the total',
               'the refund, with interest, and when',
               'the goodwill payment, named separately',
               'what the bank does not yet know, and when it will write '
               'again',
               'what to do if they think the letter is wrong, with a '
               'person’s name'],
      scaffold=['We are sorry. We ____________ from your account '
                '____________ .',
                'The charge was taken on ____________ and again on '
                '____________ .',
                'The total, with interest, will ____________ by '
                '____________ .',
                'In addition we are ____________ , which is separate from '
                '____________ .',
                'We do not yet know ____________ . We will write again by '
                '____________ .',
                'If your own records show ____________ , please telephone '
                '____________ .'],
      model=['We are sorry. We took a charge from your account twice, and '
             'we are writing to tell you what we took, what we are giving '
             'back, and when.',
             'The charge was taken on 4 March and again on 6 March, and on '
             '2 April and again on 4 April. The two duplicate amounts, and '
             'the interest at our own deposit rate for the period we held '
             'the money, are shown in the table below.',
             'Because your account is closed, we cannot credit the money '
             'to it. We need one instruction from you telling us where to '
             'send it, and the form is enclosed. Once we have it we will '
             'pay within five working days, and in any event by 7 July.',
             'In addition we are paying a goodwill payment of the amount '
             'in the third line of the table. It is for the trouble this '
             'has caused you, it is separate from the money we are '
             'returning, and it is not a condition of anything.',
             'We do not yet know how the charge came to be taken twice. We '
             'will write to you again by 31 July with what we found and '
             'what we have changed, and we will write even if we are still '
             'looking.',
             'If your own records show a different amount, or a month we '
             'have not listed, please telephone the number below. You will '
             'reach a named person who can see this letter, and who can '
             'correct the figure without referring it anywhere else.'],
      fig=F.contrast('A LETTER, AND A STATEMENT WITH A NAME ON IT',
          'the letter', ['your charge, on 4 and 6 March',
                        'your total, with interest',
                        'by 7 July, once we have your instruction',
                        'a named person, with a telephone number'],
          'the statement with a name typed on it',
          ['about eleven hundred accounts',
           'refunds will be made in full',
           'as quickly as possible',
           'our customer service team'],
          'four lines a customer can check',
          'four lines a customer has read already'),
      fig_cap='The same incident. One of these two tells a customer what '
              'happens to their own money.',
      checklist=['The apology is the first line and appears once.',
                 'Only this customer’s figures appear.',
                 'The closed account is dealt with honestly, with a date.',
                 'The goodwill payment is named separately.',
                 'A named person and a telephone number close the '
                 'letter.']),

 dict(title='The published outcome, with the correction in it',
      genre='published outcome',
      point='Five blocks, including the one that says what the bank said '
            'wrongly, and lessons written as actions with owners and '
            'dates.',
      rubric='Write the published outcome for the incident, six months '
             'later, including the correction of the figure and what the '
             'bank would do differently.',
      how='Five short blocks and a sixth on what you would do differently. '
          'Every lesson is an action with an owner and a date. The '
          'correction block is not an apology; it is a record.',
      prompts=['what happened: the cause, now known',
               'what it affected: the final number, and how it changed',
               'what was paid, and anything that was late, with the reason',
               'what the bank said that was wrong, and when it corrected '
               'it',
               'what changed: four actions, each with an owner and a date',
               'what the bank would do differently, in two sentences'],
      scaffold=['What happened. ____________ .',
                'What it affected. ____________ , which is ____________ '
                'more than the figure we gave on ____________ .',
                'What was paid. ____________ . ____________ were late, '
                'because ____________ .',
                'What we said that was wrong. ____________ , corrected on '
                '____________ .',
                'What we changed. ____________ (owner ____________ , from '
                '____________ ).',
                'What we would do differently. ____________ .'],
      model=['What happened. A change to the charging table in February '
             'was made correctly, but a manual step that should have '
             'removed the previous instruction was not performed, in March '
             'and again in April, because it was not on the handover note. '
             'The cause was not the system change.',
             'What it affected. One thousand one hundred and forty-two '
             'accounts, which is forty-two more than the figure we gave on '
             '11 June; the additional accounts were closed accounts, found '
             'when we extended the search on 19 June.',
             'What was paid. Every affected account was refunded in full '
             'with interest, and a goodwill payment was made to each. '
             'Eleven closed accounts were paid on 2 July, two days later '
             'than promised, because they needed an instruction from the '
             'former holder; we wrote to those eleven on 26 June '
             'explaining the delay.',
             'What we said that was wrong. One figure: about eleven '
             'hundred, given on 11 June, corrected to one thousand one '
             'hundred and forty-two on 20 June, the day after we had the '
             'new number.',
             'What we changed. The handover note carries every monthly '
             'manual step with its owner named (owner: head of operations, '
             'from 1 June). The charging instruction is reconciled against '
             'the previous month automatically, and a difference holds the '
             'charge until approved (owner: head of operations, from 1 '
             'August). A duplicate-charge report runs weekly and goes to '
             'the credit committee quarterly (owner: head of operations, '
             'from 1 July). Every public figure records the date it was '
             'counted and the search that produced it (owner: deputy '
             'general manager, from 20 June).',
             'What we would do differently. We would extend the search to '
             'closed accounts before publishing any number, which would '
             'have avoided the correction. We would have promised 30 June '
             'for open accounts and 7 July for closed ones, and both dates '
             'are now required before a date is published.'],
      fig=F.mini_table('WHAT A READER CHECKS, SIX MONTHS LATER',
          ['The reader', 'What they look for'],
          [['a customer who was affected',
            'whether everybody was paid, and when'],
           ['the regulator', 'whether the cause is named and the actions '
                             'dated'],
           ['a journalist', 'whether the bank admits the correction'],
           ['another bank', 'what changed, so they can copy it'],
           ['the officer who drafts the next statement',
            'the two questions now required before publishing']],
          highlight=[2]),
      fig_cap='Five readers, five first questions. The third reader is the '
              'reason the fourth block exists.',
      checklist=['The cause is named, and the June decision is explained.',
                 'The final number and how it changed are both given.',
                 'Anything late is named, with its reason and its letter.',
                 'The correction has its own block, with both dates.',
                 'Every lesson is an action with an owner and a date.']),
],
cases_intro='Three mornings from one bad fortnight. Work in threes: two '
            'argue it out and one holds the statement from the first '
            'reading and reads aloud, word for word, any sentence that '
            'would have to be withdrawn. Twelve minutes each for the '
            'first two, eighteen for the third.',
cases=[
 dict(title='The question whose honest answer is we do not yet know',
      tier='B',
      who=['Lina Haffar', 'Mr Rateb Haddad'],
      point='An answer that is probably right is worth less than an '
            'answer that is certainly true, because the first one may '
            'have to be withdrawn and the second one never will.',
      situation=['It is ten in the morning. The statement went out '
                 'yesterday and the investigation is three days old. A '
                 'journalist telephones and asks the one question the '
                 'bank cannot answer: how did a monthly charge come to be '
                 'applied twice? He has until four in the afternoon and '
                 'he is not hostile.',
                 'Two explanations are still open. If the first is right, '
                 'the same thing could have happened in two other charge '
                 'types and nobody has checked them yet. If the second is '
                 'right, it could not have happened anywhere else. An '
                 'officer in the room suggests saying that it was a '
                 'one-off system error, because on the evidence so far '
                 'that is probably what it was.'],
      facts=['The journalist asks how the charge came to be applied '
             'twice.',
             'Two explanations are still open after three days.',
             'One of them would put two other charge types in doubt.',
             'Nobody has checked those two charge types yet.',
             'The journalist files at four this afternoon.',
             'A colleague proposes saying it was a one-off system '
             'error.'],
      question='What does Lina say, and what does she refuse to say?',
      questions=['Write the three sentences Lina says: what is not yet '
                 'known, what the bank is doing meanwhile, and when more '
                 'will be said.',
                 'Say why probably true is a worse answer here than we do '
                 'not yet know, although it is more likely to be right.',
                 'Say in your own words what the bank would have to do in '
                 'October if the one-off sentence turned out to be '
                 'wrong.'],
      how='In threes. Twelve minutes. One is the spokesperson, one the '
          'journalist, and one holds yesterday’s statement and reads any '
          'sentence aloud that the new answer would contradict.',
      ask='Say the one sentence you would be content to see quoted on its '
          'own in October.',
      words=['the statement', 'the holding line', 'the spokesperson',
             'to correct the record'],
      icons=['speech', 'clock', 'balance', 'badge'],
      language=[['Saying what is not yet known',
                 ['We do not yet know how it happened, and I am not going '
                  'to guess at it in public.',
                  'Two explanations are still open and both are being '
                  'tested.']],
                ['Saying what is happening meanwhile',
                 ['We are checking every other charge type, and we will '
                  'publish what that shows.',
                  'So far we have found no other affected charge.']],
                ['Naming the next day',
                 ['I will say more on Friday, whether or not we have the '
                  'answer by then.',
                  'If the figure changes before Friday I will tell you, '
                  'and tell you why it changed.']]]),

 dict(title='The apology the lawyer would prefer you did not make',
      tier='B',
      who=['Nour Tannous', 'Ghassan Mourad'],
      point='An apology that concedes a fact is not an apology that '
            'concedes a liability, and a bank that cannot tell the two '
            'apart ends up saying nothing a customer believes.',
      situation=['Eight in the morning, over a draft statement with one '
                 'sentence circled in pencil. The sentence reads: we are '
                 'sorry; this should not have happened and we should have '
                 'found it in March. The lawyer wants the second half of '
                 'it removed, because a complaint may follow and the '
                 'sentence concedes a point that nobody has yet put to '
                 'the bank.',
                 'The bank did have a report in March that would have '
                 'shown the duplicate, and nobody read it. The regulator '
                 'has the same report. Eleven affected customers have '
                 'already written in. The head of retail says the circled '
                 'sentence is the only line in the whole draft that a '
                 'customer will believe, and that removing it buys a '
                 'fortnight and costs a year.'],
      facts=['The circled sentence says the bank should have found it in '
             'March.',
             'A March report would have shown the duplicate.',
             'Nobody read that report.',
             'The regulator holds the same report.',
             'Eleven affected customers have already written in.',
             'The lawyer wants the second half of the sentence removed.'],
      question='What goes in the statement, and who decides it?',
      questions=['Rewrite the circled sentence in your own words so that '
                 'the fact is admitted plainly and nothing is conceded '
                 'that the facts do not support.',
                 'Say why the regulator holding the same report changes '
                 'what the bank should say rather than what it may say.',
                 'Say which of the two officers should have the last word '
                 'here, and what the other one is owed.'],
      how='In threes. Twelve minutes. One is the head of retail, one the '
          'lawyer, and one reads the circled sentence aloud each time a '
          'new version is proposed, so the group hears what has gone.',
      ask='Read your version of the circled sentence aloud, and say what '
          'it admits.',
      words=['the apology', 'the statement', 'the redress',
             'the lessons learned'],
      icons=['hand', 'speech', 'balance', 'tick'],
      language=[['Admitting the fact',
                 ['A report in March would have shown this and it was not '
                  'read.',
                  'We should have found it sooner, and we are saying so '
                  'before we are asked.']],
                ['Keeping the conclusion where it belongs',
                 ['What follows from that is for the regulator and for '
                  'the complaints process.',
                  'I am describing what happened, not settling what is '
                  'owed.']],
                ['Disagreeing with a colleague who is also right',
                 ['Your worry is a real one and I am not dismissing it.',
                  'What I cannot do is publish a statement with nothing '
                  'in it a customer will believe.']]]),

 dict(title='A figure that will be wrong by Friday',
      tier='B',
      who=['Araxi Boghossian', 'Lina Haffar'],
      point='A figure published with the day it was counted is a '
            'measurement, and may be updated. A figure published without '
            'one is a claim, and has to be corrected.',
      situation=['Half past eleven, in a corridor. The statement goes out '
                 'at noon. The count this morning is one thousand and '
                 'ninety-six accounts, and the search has not yet covered '
                 'accounts closed since January, which will take until '
                 'Thursday. Nobody can say whether that will add ten '
                 'accounts or two hundred.',
                 'Publishing no figure at all will be reported as the '
                 'bank refusing to say how many. Publishing this one and '
                 'correcting it in a fortnight is a second story on top '
                 'of the first. Whatever the number is, it has to be in '
                 'the letters that go out on 14 June, and the letters are '
                 'being printed on the twelfth.'],
      facts=['The count at eleven this morning is one thousand and '
             'ninety-six.',
             'Closed accounts since January are not yet searched.',
             'That search finishes on Thursday.',
             'Nobody can say whether it adds ten accounts or two '
             'hundred.',
             'Letters go out on 14 June and print on the twelfth.',
             'The statement goes out at noon today.'],
      question='What number goes out at noon, and what goes with it?',
      questions=['Write the sentence that gives the figure and the '
                 'sentence that protects it, in your own words.',
                 'Say why publishing a figure with its day attached costs '
                 'the bank less than publishing no figure at all.',
                 'Say what the bank must do on Thursday under each of the '
                 'two possible outcomes, and who does it.'],
      how='In threes. Eighteen minutes. One is the operations officer who '
          'owns the count, one the deputy general manager who signs the '
          'statement, and one is the printer with a deadline on the '
          'twelfth who must be told what to set.',
      ask='Say your figure sentence aloud, and then say what makes it '
          'still true on Friday.',
      words=['the statement', 'to correct the record', 'the redress',
             'the goodwill payment'],
      icons=['calendar', 'openform', 'balance', 'notepair'],
      language=[['Giving a figure with its day',
                 ['One thousand and ninety-six accounts, on the count '
                  'taken at eleven this morning.',
                  'That is what the search has reached, and the search is '
                  'not finished.']],
                ['Protecting the figure honestly',
                 ['The number may rise, because accounts closed since '
                  'January are still being checked.',
                  'If it rises we will say so, and say why it changed.']],
                ['Committing to the correction',
                 ['The search completes on Thursday and we will publish '
                  'the new figure on Friday.',
                  'No letter will carry a number the public has not seen '
                  'first.']]]),
],
review_intro='Everything this unit asked of you, in one morning: a '
             'statement, a letter, a correction, and the sentence that '
             'says what you do not yet know.',
review=[
 dict(title='The eight terms, in sentences you have not seen',
      skill='vocabulary', kind='gap',
      rubric='Write the missing term, and say why the nearest other term '
             'would have been wrong.',
      how='None of these sentences appeared earlier in the unit. Each '
          'term is used once.',
      example='The named person who may speak for the bank is the '
              '____________ .  →  spokesperson',
      bank=['the statement', 'the holding line', 'the apology',
            'the redress', 'the goodwill payment', 'the spokesperson',
            'to correct the record', 'the lessons learned'],
      bank_head='The eight terms',
      pics=['speech', 'clock', 'hand', 'openform'],
      pairs=[['What the bank says in public, quotable in full, is the '
              '____________ .', 'statement'],
             ['The one answer you can give before the facts are in is the '
              '____________ .', 'holding line'],
             ['The sentence that must be first and must appear once is '
              'the ____________ .', 'apology'],
             ['Putting the customer back where they were before is the '
              '____________ .', 'redress'],
             ['The sum offered for the trouble, over and above what was '
              'owed, is the ____________ .', 'goodwill payment'],
             ['The named person who may speak for the bank is the '
              '____________ .', 'spokesperson'],
             ['To publish a new figure the day after you have it is to '
              '____________ .', 'correct the record'],
             ['Actions with owners and dates, published, are the '
              '____________ .', 'lessons learned']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the statement', 'speech'), ('the holding line', 'clock'),
           ('the apology', 'hand'), ('the redress', 'balance'),
           ('the goodwill payment', 'notepair'),
           ('the spokesperson', 'badge'),
           ('to correct the record', 'openform'),
           ('the lessons learned', 'tick')], cols=4,
          note='Cover the words and say them from the pictures, with the '
               'article.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase.'),

 dict(title='Four answers, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the '
             'answer that will still be true on Friday, and say why the '
             'other one may have to be withdrawn.',
      how='Your teacher reads each pair twice, at normal speed. Do not '
          'look at the page while you listen.',
      example='a) The cause has been identified.   b) Two explanations '
              'are still open.  →  b',
      bank=['still true on Friday', 'may have to be withdrawn'],
      bank_head='Which one',
      pics=['speech', 'clock', 'balance', 'cross'],
      pairs=[['a) The cause has been found and the matter is closed.   b) '
              'Two explanations are still open and both are being '
              'tested.', 'b'],
             ['a) No other charge type is affected.   b) We are checking '
              'every other charge type and will publish what it shows.',
              'b'],
             ['a) About eleven hundred accounts, on the count taken this '
              'morning.   b) About eleven hundred accounts.', 'a'],
             ['a) Everybody will be paid as quickly as possible.   b) '
              'Everybody we have found will be paid in full by 30 June.',
              'b']],
      fig=F.contrast('WHAT A SENTENCE CARRIES',
          'carries its day or its date',
          ['on the count taken this morning',
           'in full by 30 June',
           'we are checking, and will publish what it shows',
           'two explanations are still open'],
          'carries nothing at all',
          ['about eleven hundred accounts',
           'as quickly as possible',
           'no other charge is affected',
           'the matter is closed'],
          'four answers you can stand behind',
          'four answers that may be read back to you'),
      fig_cap='Eight answers to four questions. The left column costs '
              'nothing on Friday.'),

 dict(title='Hedge, or evasion?', skill='reading', kind='match',
      rubric='Match each phrase with what it does to the claim, and say '
             'why a hedge is more precise than the plain sentence it '
             'replaces.',
      how='Read the eight phrases in silence first, then match them. Two '
          'of the eight remove the person who acted.',
      example='steps are being taken  →  evasion: nobody is taking them',
      bank=['hedge: it names the limit of the evidence',
            'hedge: it admits the search is open',
            'hedge: it marks a provisional finding',
            'hedge: it separates two sums honestly',
            'evasion: it doubts whether harm occurred',
            'evasion: it removes the person who acted',
            'evasion: it turns a fact into a feeling',
            'evasion: it promises nothing that can be checked'],
      bank_head='What it does to the claim',
      pics=['balance', 'openform', 'cross', 'tick'],
      pairs=[['on the evidence available this morning',
              'hedge: it names the limit of the evidence'],
             ['so far we have found no other affected charge',
              'hedge: it admits the search is open'],
             ['the records indicate that the duplicate arose in March',
              'hedge: it marks a provisional finding'],
             ['a goodwill payment, in addition to the refund',
              'hedge: it separates two sums honestly'],
             ['any inconvenience that may have been caused',
              'evasion: it doubts whether harm occurred'],
             ['an error was made in the application of the charge',
              'evasion: it removes the person who acted'],
             ['we regret the concern this has given rise to',
              'evasion: it turns a fact into a feeling'],
             ['we will keep customers updated',
              'evasion: it promises nothing that can be checked']],
      fig=F.mini_table('EIGHT PHRASES, TWO JOBS',
          ['The phrase', 'What it is doing'],
          [['on the evidence available this morning',
            'limiting the claim to what is known'],
           ['so far we have found no other',
            'saying the search is not finished'],
           ['the records indicate',
            'marking a finding as provisional'],
           ['any inconvenience that may have been caused',
            'doubting that anybody was harmed'],
           ['an error was made',
            'leaving out whoever made it'],
           ['we will keep customers updated',
            'promising nothing a reader can check']],
          highlight=[3]),
      fig_cap='Six of the eight. The first three limit a claim; the last '
              'three remove the claimant or the claim.'),

 dict(title='Four sentences, said honestly', skill='grammar',
      kind='short',
      rubric='Rewrite each sentence so that the bank is the subject where '
             'the bank acted, and say why the original version would not '
             'survive the week.',
      how='One sentence each, in writing. Keep every fact. Add the day or '
          'the date where the original leaves it out.',
      example='An error was made in the application of the charge.  →  We '
              'applied the charge twice.',
      bank=['we', 'applied', 'did not read', 'extended'],
      bank_head='Useful words',
      pics=['hand', 'calendar', 'openform', 'tick'],
      pairs=[['An error was made in the application of the charge.',
              'We applied the charge twice, in March and again in '
              'April.'],
             ['A report that would have shown the duplicate was not '
              'actioned in March.',
              'We had a report in March that would have shown it, and we '
              'did not read it.'],
             ['The number of affected accounts has been revised upwards.',
              'We extended the search to closed accounts and found '
              'forty-two more.'],
             ['Refunds will be processed in due course.',
              'We will refund every account we have found, in full with '
              'interest, by 30 June.']],
      fig=F.contrast('WHO DID IT, AND WHEN',
          'the bank is the subject',
          ['we applied the charge twice',
           'we did not read the report',
           'we extended the search',
           'we will refund by 30 June'],
          'nobody is the subject',
          ['an error was made',
           'a report was not actioned',
           'the number has been revised',
           'refunds will be processed'],
          'four sentences with a day and a doer',
          'four sentences a reader cannot check'),
      fig_cap='The passive is not dishonest. The passive used to lose the '
              'bank is.'),

 dict(title='The statement, and then four questions', skill='speaking',
      rubric='Give the whole statement aloud in eight sentences, then '
             'take four questions, at least two of which cannot be '
             'answered today.',
      how='Three minutes for the statement and three for the questions, '
          'timed. Your partner marks only the four things every answer '
          'carries, and says why any sentence would need withdrawing.',
      model=[['Lina', 'We are sorry. We applied a monthly account charge '
                      'twice, in March and again in April.'],
             ['Lina', 'This affected about eleven hundred accounts, on '
                      'the figures available this morning, and the number '
                      'may rise.'],
             ['Lina', 'Every account we have found will be refunded in '
                      'full with interest by 30 June, and a letter goes '
                      'out by 14 June.'],
             ['Lina', 'We do not yet know how the charge came to be '
                      'applied twice, and we will say more on Friday '
                      'whether or not we have the answer.'],
             ['Rateb', 'Is anybody losing their job over this?'],
             ['Lina', 'I am not going to talk about an individual. I will '
                      'talk about the check that failed.'],
             ['Rateb', 'Can you promise it will not happen again?'],
             ['Lina', 'No. I can tell you that the check is now performed '
                      'daily and signed, and you can judge that.']],
      fig=F.step_sequence('EIGHT SENTENCES, THEN FOUR QUESTIONS',
          ['apologise, once, and first',
           'say what the bank did, with the bank as the subject',
           'give the scale, with the day it was counted',
           'give the remedy, in full, with its date',
           'say what is not yet known',
           'name the day you will speak again',
           'refuse a question about an individual, not the questioner'],
          stop_points=[5, 7],
          note='The fifth step is the one a drafting committee removes. '
               'The seventh is the one that is hardest under a clock.'),
      fig_cap='Seven rules for six minutes. The fifth buys more credit '
              'than any answer you could invent.',
      checklist=['One apology, first, and only one.',
                 'Every number carried the day it was counted.',
                 'Every remedy carried a date.',
                 'What is not yet known had its own sentence.',
                 'A day was named for the next statement.',
                 'No sentence I said will need withdrawing on Friday.']),

 dict(title='Tuesday, and then Wednesday', skill='writing',
      rubric='Write the holding line for Tuesday, when little is known, '
             'and the correction for Wednesday, when the figure has '
             'changed.',
      how='Twenty minutes, three sentences each morning. Then exchange, '
          'and mark each other by asking what a customer could do on '
          'Tuesday and why the figure changed on Wednesday.',
      model=['Tuesday. We are aware of a problem with a monthly account '
             'charge and we are sorry. We are establishing how many '
             'accounts are affected and expect to be able to say by '
             'tomorrow afternoon. Any customer who believes they are '
             'affected should telephone the number below and will be '
             'called back the same day.',
             'Wednesday. The figure is one thousand one hundred and '
             'forty-two accounts, counted yesterday evening, and not the '
             'approximate eleven hundred we gave on Tuesday. It changed '
             'because we extended the search to accounts closed since '
             'January, which we should have done at the outset. Open '
             'accounts will be refunded in full with interest by 30 June '
             'and closed accounts by 7 July, because those need an '
             'instruction from the former holder.'],
      fig=F.mini_table('TWO MORNINGS, FIVE ROWS',
          ['What each morning carries', 'Tuesday  ·  Wednesday'],
          [['a number', 'none yet  ·  the full new figure'],
           ['the old figure', 'nothing to correct  ·  given, so nobody '
                              'searches for it'],
           ['why it changed', 'not applicable  ·  one sentence, no '
                              'defence'],
           ['something to do today', 'telephone and be called back  ·  '
                                     'nothing needed'],
           ['a next day', 'tomorrow afternoon  ·  the two refund dates']],
          highlight=[2]),
      fig_cap='Two mornings. The third row is the one the bank is judged '
              'on in October.',
      checklist=['Tuesday says what is known, what is not, and when more '
                 'comes.',
                 'Tuesday gives a customer something to do today.',
                 'Wednesday gives the new figure first and in full.',
                 'Wednesday gives the old figure so nobody looks it up.',
                 'Wednesday says why it changed and does not defend the '
                 'first figure.',
                 'Both refund dates are named, with the reason for the '
                 'second.']),
],
phrase_note='Four groups. The first two are the statement and the '
            'answer; the last two are what you say when you cannot answer '
            'and when the figure you gave has changed.',
phrases=[['The four frames',
          ['We are sorry. We applied a monthly account charge twice, in '
           'March and again in April.',
           'About eleven hundred accounts, on the figures available this '
           'morning.',
           'Every account we have found will be refunded in full with '
           'interest by 30 June.',
           'We do not yet know how it happened, and we will say more on '
           'Friday.']],
         ['The four things every answer carries',
          ['The number may rise, and we will say so and say why.',
           'A letter goes out by 14 June with each customer’s own figures '
           'in it.',
           'The check that failed is now performed daily and signed.']],
         ['When you cannot answer',
          ['I do not know today, and I will know by Thursday.',
           'The records indicate that it arose in March, and that is as '
           'far as I will go.',
           'I am not going to talk about an individual. I will talk about '
           'the check that failed.',
           'No. I can tell you what we have changed, and you can judge '
           'it.']],
         ['When the figure has changed',
          ['The figure is one thousand one hundred and forty-two, not '
           'about eleven hundred.',
           'We had the new figure yesterday afternoon and we are telling '
           'you this morning.',
           'It changed because we extended the search, which we should '
           'have done at the outset.']]],
phrase_fig_title='FOURTEEN SENTENCES',
phrase_fig_cap='Fourteen sentences. The third group is the one that decides '
               'whether anybody believes the first.',

fluency=dict(title='The worst week in sixty seconds',
    rubric='Say the whole discipline aloud: what a statement carries, '
           'what a number carries, what an answer carries when you cannot '
           'answer, how a correction is made, and the difference between '
           'a hedge and an evasion.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All four frames every time, '
        'and say why the third frame comes before the fourth.',
    point='You can state the whole discipline at the speed of a telephone '
          'call taken standing up, which is how it is always taken.',
    content=['A statement carries four frames: what happened, what we are '
             'doing, what we do not yet know, and when we will say more.',
             'A number carries the day it was counted, and a remedy '
             'carries the date it is due.',
             'When you cannot answer, say so, say what you are doing '
             'meanwhile, and name the day you will speak again.',
             'A correction gives the new figure first, the old figure '
             'second, the reason third, and defends nothing.',
             'A hedge names the limit of the evidence; an evasion removes '
             'the person who acted.',
             'Redress puts the customer back where they were; a goodwill '
             'payment is named separately or it is not believed.'],
    words=['the statement', 'the holding line', 'the apology',
           'the redress', 'the goodwill payment', 'the spokesperson',
           'to correct the record', 'the lessons learned'],
    icons=['speech', 'clock', 'hand', 'openform'],
    ask='Which of the six lines fell out first when you had only sixty '
        'seconds, and why?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='ONE INCIDENT, FROM THE FIRST CALL TO THE PUBLISHED OUTCOME',
end_fig_steps=['the complaint, and then eleven more: something is wrong',
               'the holding line: what is known, what is not, a next day',
               'the statement: four frames, one apology, every number '
               'with its day',
               'the letters: each customer’s own figures, a named person, '
               'two dates',
               'the correction: the new figure the day after you have it',
               'the remedy completed, including the eleven that were '
               'late',
               'the published outcome: the cause named, four actions '
               'owned and dated'],
end_fig_cap='Seven stages across six months. The fifth is the one a bank '
            'is remembered for, and it takes a morning.',
end_fig_note='The institution that comes out of this week better than it '
             'went in is not the one that said least. It is the one whose '
             'every sentence was still true in October.',
p10_ask='Which of the seven stages would your own institution find '
        'hardest, and why?',
p10_recap=['A statement carries four frames: what happened, what we are '
           'doing, what we do not yet know, and when we will say more.',
           'A number carries the day it was counted; a remedy carries a '
           'date; a correction gives the new figure first and does not '
           'defend the old one.',
           'A hedge names the limit of the evidence; an evasion removes '
           'the person who acted, and the difference is visible in one '
           'sentence.'],
)
