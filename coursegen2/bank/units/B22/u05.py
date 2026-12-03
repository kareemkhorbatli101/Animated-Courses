# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=5,
level='B2.2',
allow=['remediation', 'concede', 'closure', 'thematic', 'overdue',
       'factual'],
title='The Visit, and the Finding',
strap='CEFR B2.2  ·  Grammar: concession  ·  Accepting a finding costs one '
      'sentence; arguing about it costs a year, and the fix is the same fix '
      'either way',
threads={'domain': ['the inspection', 'the observation',
                    'the remediation plan'],
         'function': ['accepting a finding and moving to the fix',
                      'contesting a point of fact without contesting the '
                      'finding',
                      'writing an action with an owner and a date']},
can_do=['accept a finding in one sentence and move to the fix',
        'contest a point of fact without contesting the finding',
        'write an action with a thing, an owner and a day',
        'explain a slipped target date before it slips',
        'ask for a finding to be closed, with the evidence'],
recycles='Unit 4, where limits were set and breaches were reported. The '
         'inspection now asks to see every breach, and what was done about '
         'each one.',
prepares='Unit 6, where the remediation plan from this unit becomes a '
         'programme that has to be explained to a board in ten minutes.',

warm=['An inspector says a control is not working. What are the two '
      'different things you might disagree with?',
      'A finding is right about the control and wrong about why it failed. '
      'What do you accept, and what do you correct?',
      'A target date is going to slip by three weeks. When is the best '
      'moment to say so, and to whom?'],
warm_fig=F.step_sequence('AN INSPECTION, FROM NOTICE TO CLOSURE',
    ['a scope note arrives, naming what will be looked at and when',
     'an entry meeting fixes who provides what, and by which day',
     'the team tests the controls and raises observations as it goes',
     'a factual accuracy check lets the bank correct facts, not findings',
     'an exit meeting records what the bank accepts and what it contests',
     'a remediation plan gives each action an owner and a target date',
     'each action is closed on evidence, and the file says who closed it'],
    stop_points=[4, 7],
    note='Two stop points: the accuracy check, which is about facts, and '
         'the closure, which is about evidence. Neither is about opinion.'),
warm_fig_cap='Seven steps. The fourth is the only one where a fact can '
             'still be changed, and most banks waste it arguing.',
warm_fig_alt='An inspection is not an argument you can win. It is a list '
             'you can finish.',
warm_fig2=F.icon_cards('FIVE WORDS OF A VISIT',
    [('the inspection', 'door'), ('the observation', 'openform'),
     ('the remediation plan', 'notepair'), ('the action owner', 'person'),
     ('the target date', 'calendar')], cols=5,
    note='Five words. By the end of this unit you can accept a finding, '
         'correct a fact and write an action somebody can close.'),
warm_fig2_cap='The words of a visit that ends in a finished list.',

preview_intro='Eight terms carry this unit. Read each one aloud and then '
              'the example. Six of them are things on paper; one is a '
              'person, and one is something you do in a sentence.',
set=[
 dict(term='the inspection', pos='noun', thread='domain',
      definition='a visit by a supervisor or by internal audit to test '
                 'whether stated controls actually work',
      example='An inspection tests what the bank does, not what the bank’s '
              'manual says it does.',
      collocation='an on-site inspection  ·  to be inspected',
      recycle=[5, 7]),
 dict(term='the scope note', pos='noun', thread='domain',
      definition='the document that says what will be examined, for which '
                 'period, and what the bank must provide',
      example='Read the scope note twice: half the panic in an inspection '
              'is about things outside it.',
      collocation='to agree the scope  ·  outside the scope', recycle=[6]),
 dict(term='the observation', pos='noun', thread='domain',
      definition='something the team has found, written as a fact before it '
                 'becomes a formal finding',
      example='An observation is the moment to correct a fact, because '
              'after the report it is a finding and the process is '
              'different.',
      collocation='to raise an observation  ·  to respond to it',
      recycle=[6, 10]),
 dict(term='the remediation plan', pos='noun', thread='function',
      definition='the list of actions the bank will take to fix what was '
                 'found, each with an owner and a date',
      example='A remediation plan is judged on whether its actions are '
              'closeable, not on how contrite it sounds.',
      collocation='to submit a plan  ·  the agreed plan', recycle=[6, 10]),
 dict(term='the action owner', pos='noun', thread='function',
      definition='the one named person accountable for an action being done',
      example='An action owner is a person, never a department, because a '
              'department cannot be telephoned in August.',
      collocation='the named owner  ·  to own an action', recycle=[7]),
 dict(term='the target date', pos='noun', thread='function',
      definition='the day by which an action is to be completed, as agreed '
                 'in the plan',
      example='A target date is a promise to a third party, so it is moved '
              'before it is missed and never afterwards.',
      collocation='to agree a target date  ·  to revise it', recycle=[7, 9]),
 dict(term='to concede', pos='verb', thread='function',
      definition='to accept a point that is against you, deliberately and '
                 'in one sentence',
      example='Conceding early is not weakness; it is what buys you the '
              'right to contest the one point that matters.',
      collocation='to concede a point  ·  readily conceded', recycle=[9]),
 dict(term='the closure', pos='noun', thread='domain',
      definition='the formal ending of an action or a finding, on evidence '
                 'that it has been done',
      example='Closure is granted against evidence, so the evidence is '
              'gathered while the work is done and not looked for '
              'afterwards.',
      collocation='to close a finding  ·  to request closure',
      recycle=[10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A VISIT',
    [('the inspection', 'a test of what the bank actually does'),
     ('the scope note', 'what will be looked at, and for when'),
     ('the observation', 'a fact found, before it is a finding'),
     ('the remediation plan', 'the list of fixes, owned and dated'),
     ('the action owner', 'one named person, never a department'),
     ('the target date', 'a promise to somebody outside the bank'),
     ('to concede', 'to accept a point in one sentence'),
     ('the closure', 'the end of a finding, on evidence')]),
set_fig_title='THE EIGHT WORDS OF A VISIT',
set_fig_cap='One scope, some observations, one plan, and a list that gets '
            'shorter every month or does not.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud, with the article.',
    pairs=[['the inspection', 'a test of what the bank actually does'],
           ['the scope note', 'what will be looked at, and for when'],
           ['the observation', 'a fact found, before it is a finding'],
           ['the action owner', 'one named person, never a department'],
           ['to concede', 'to accept a point in one sentence'],
           ['the closure', 'the end of a finding, on evidence']]),
p1_ask='Which of the eight is a promise made to somebody outside the bank?',
p1_icons=['door', 'openform', 'person', 'calendar'],
p1_recap=['An inspection moves from scope to observation to finding to '
          'plan to closure, and each stage has its own kind of argument.',
          'Two things make a plan work: one named owner for each action, '
          'and a date that is moved before it is missed.'],

receptive=[
 dict(term='the entry meeting',
      definition='the meeting at the start of a visit that fixes logistics, '
                 'contacts and what will be provided when',
      example='Half the friction in an inspection is decided at the entry '
              'meeting, by whoever is clearest about dates.'),
 dict(term='the exit meeting',
      definition='the meeting at the end where the team says what it found '
                 'and the bank says what it accepts',
      example='An exit meeting is not the place to hear a finding for the '
              'first time, and a good team makes sure it is not.'),
 dict(term='the draft report',
      definition='the report sent to the bank before it is issued, so that '
                 'facts can be corrected',
      example='The draft report is the last moment a fact can be changed '
              'without a formal process.'),
 dict(term='the factual accuracy check',
      definition='the stage at which the bank may correct facts in the '
                 'draft, but not the conclusions drawn from them',
      example='Use the accuracy check for facts and dates, and the '
              'management response for everything else.'),
 dict(term='the management letter',
      definition='a letter to management setting out matters that are not '
                 'formal findings but are expected to be dealt with',
      example='A management letter is not a lesser report; it is the one '
              'that nobody tracks unless somebody decides to.'),
 dict(term='the repeat finding',
      definition='a finding raised again because the previous fix did not '
                 'hold',
      example='A repeat finding is read as a governance failure rather than '
              'a control failure, and it is reported higher.'),
 dict(term='the overdue action',
      definition='an action whose target date has passed without closure',
      example='One overdue action is an operational matter; six of them is '
              'a conversation with the board.'),
 dict(term='the follow-up visit',
      definition='a later visit that tests only whether the agreed actions '
                 'were in fact done',
      example='A follow-up visit reads the plan you wrote and nothing '
              'else, which is a good reason to write it carefully.'),
 dict(term='the thematic review',
      definition='an examination of one subject across several banks at the '
                 'same time',
      example='In a thematic review your answers are read beside other '
              'banks’ answers, which changes what counts as adequate.'),
 dict(term='the escalation to the board',
      definition='the point at which a finding or an overdue action is '
                 'reported to the board rather than to management',
      example='Escalation is a mechanism and not a punishment, and a bank '
              'that escalates its own slippage is read differently from '
              'one that is caught.'),
],
p2_ask='Which three of these ten are about something that did not get '
       'fixed?',
p2_recap=['Eight terms you can now use, from the inspection to the '
          'closure.',
          'Ten more you can recognise, from the entry meeting to the '
          'escalation to the board.'],

g_point='concession: while, although, and we accept that … we would add '
        'that',
g_source='Barada Bank, internal audit manual, section 9 (responses)',
g_rule=['Accept first, in one short sentence, and then move: we accept the '
        'finding. The control was not operating as described.',
        'While and although carry a concession and a qualification in one '
        'sentence: while the control was not operating in March, it was '
        'reinstated on 2 April.',
        'We accept that … we would add that … is the formal pair. The first '
        'half gives the point away; the second half adds a fact, not a '
        'feeling.',
        'Correct a fact plainly and separately: the date in paragraph 14 is '
        '12 February, not 12 January. That is an accuracy point, and not a '
        'disagreement with the finding.',
        'Never concede with however in the middle: we accept the finding, '
        'however the circumstances were difficult, concedes nothing and '
        'reads as a complaint.'],
g_fig=('TWO WAYS TO ANSWER A FINDING', 'ACCEPT, THEN ADD',
       ['We accept the finding.',
        'While the control failed in March, it was reinstated on 2 April.',
        'We accept that the check was not evidenced; we would add that it '
        'was performed.',
        'The date in paragraph 14 is 12 February, not 12 January.'],
       'ARGUE, THEN CONCEDE',
       ['The finding does not reflect the pressure the team was under.',
        'The control failed, however the system was changed without '
        'notice.',
        'We do not accept that the check was not performed.',
        'Much of the detail in the report is inaccurate.'],
       'four sentences that shorten the list',
       'four sentences that lengthen the visit'),
g_fig_cap='The left column accepts and adds. The right column argues and '
          'then has to accept anyway, four weeks later, in writing.',
g_mnemonic_title='WE ACCEPT THAT · WHILE · WE WOULD ADD THAT · BY',
g_mnemonic=[('We accept the finding.', 'the whole concession, in four words',
             'We accept the finding. The control was not evidenced.',
             'tick'),
            ('While …', 'the concession and the qualification together',
             'While the control failed in March, it was reinstated on 2 '
             'April.', 'balance'),
            ('We would add that …', 'a fact, not a feeling',
             'We would add that the transactions were reviewed, though not '
             'recorded.', 'speech'),
            ('… by 30 June.', 'the part that makes it an action',
             'The checklist will be in use by 30 June. Owner: the head of '
             'operations.', 'calendar')],
g_mnemonic_cap='Four frames. The first three are the answer and the fourth '
               'is the only part anybody will look at again.',
g_mnemonic_note='Accept it, own it, date it. Concede in the first sentence, '
                'qualify in the second with while or although, and put a '
                'name and a day on the fix.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing word, and say why the sentence '
                         'needs that one and not another.',
      example='____________ the control failed in March, it was reinstated '
              'on 2 April.  →  While',
      how='Ask whether the sentence is conceding, qualifying, adding or '
          'dating.',
      pairs=[['____________ the control failed in March, it was reinstated '
              'on 2 April.', 'While'],
             ['We accept ____________ the check was not evidenced.',
              'that'],
             ['We would ____________ that the transactions were '
              'reviewed.', 'add'],
             ['____________ the sample was small, the pattern was clear.',
              'Although'],
             ['The checklist will be in use ____________ 30 June.', 'by'],
             ['We accept the finding ____________ full.', 'in']]),
 dict(kind='short', rubric='Rewrite each answer so that it concedes first, '
                           'and say what you removed.',
      example='The finding ignores the pressure we were under.  →  We '
              'accept the finding. While the team was short-staffed in '
              'March, the control was not operating.',
      how='One short concession, then while or although, then a fact. '
          'Nothing about how it felt.',
      pairs=[['The finding ignores the pressure we were under.',
              'We accept the finding. While the team was short-staffed in '
              'March, the control was not operating'],
             ['We do not accept that the check was not performed.',
              'We accept that the check was not evidenced; we would add '
              'that it was performed'],
             ['The control failed, however the system was changed without '
              'notice.',
              'We accept the finding. Although the system was changed '
              'without notice, the control was ours to maintain'],
             ['Much of the detail in the report is inaccurate.',
              'We accept the finding. The date in paragraph 14 is 12 '
              'February, not 12 January']]),
 dict(kind='choice', rubric='Choose the answer that concedes, and say what '
                            'the other one actually does.',
      example='a) We accept the finding.   b) The finding is unfair in '
              'tone.  →  a',
      pairs=[['a) We accept the finding.   b) The finding is unfair in '
              'tone.', 'a'],
             ['a) We accept the finding, however the circumstances were '
              'difficult.   b) We accept the finding. While the team was '
              'short-staffed, the control was not operating.', 'b'],
             ['a) The date in paragraph 14 is 12 February, not 12 January.  '
              ' b) Much of the report is inaccurate.', 'a'],
             ['a) A checklist is being considered.   b) The checklist will '
              'be in use by 30 June. Owner: the head of operations.',
              'b']]),
 dict(kind='gap', rubric='Write the missing part of the action, and say what '
                         'the action would be worth without it.',
      example='The checklist will be in use by 30 June. ____________ : the '
              'head of operations.  →  Owner',
      pairs=[['An action is owned by one named ____________ , never by a '
              'department.', 'person'],
             ['The reconciliation will be performed daily ____________ 1 '
              'May.', 'from'],
             ['Evidence of closure: the signed ____________ for one '
              'complete month.', 'sheet'],
             ['The revised target is 31 August, agreed with the team on '
              '____________ July.', '14'],
             ['This action is ____________ on the vendor releasing the new '
              'version.', 'dependent'],
             ['An action given a quarter instead of a single '
              '____________ cannot be closed.', 'day']]),
],
p3_ask='Which of the four frames does your own bank use least, and what '
       'does it use instead?',
p3_icons=['tick', 'balance', 'speech', 'calendar'],
p3_recap=['Concede in one sentence, qualify with while or although, add a '
          'fact with we would add that.',
          'An action is a thing, an owner and a day. Two of the three is a '
          'wish with a name on it.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The end of a finding, on evidence, is the ____________ .  →  '
              'closure',
      how='The eight terms are on the preview page.',
      pairs=[['A visit that tests what the bank actually does is an '
              '____________ .', 'inspection'],
             ['The document that says what will be examined is the '
              '____________ .', 'scope note'],
             ['A fact the team has found, before it is a finding, is an '
              '____________ .', 'observation'],
             ['The list of fixes, each owned and dated, is the '
              '____________ .', 'remediation plan'],
             ['The one named person accountable for a fix is the '
              '____________ .', 'action owner'],
             ['The day by which the fix is promised is the ____________ .',
              'target date'],
             ['To accept a point against you, in one sentence, is to '
              '____________ .', 'concede'],
             ['The formal ending of a finding, on evidence, is the '
              '____________ .', 'closure']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='the entry meeting / the exit meeting / the draft report / '
              'the target date  —  a target date is not a stage of the '
              'visit',
      pairs=[['the entry meeting / the exit meeting / the draft report / '
              'the target date', 'the target date'],
             ['the observation / the finding / the management letter / the '
              'action owner', 'the action owner'],
             ['the repeat finding / the overdue action / the follow-up '
              'visit / the scope note', 'the scope note'],
             ['to concede / to contest / to close / the thematic review',
              'the thematic review']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to ____________ a finding  →  close',
      pairs=[['to ____________ a finding', 'close'],
             ['to ____________ an observation', 'raise'],
             ['to ____________ a point', 'concede'],
             ['to ____________ a target date', 'revise'],
             ['to request ____________ ', 'closure'],
             ['____________ the scope', 'outside']]),
 dict(kind='short', rubric='Answer about your own bank, in a few words, and '
                           'say in your own words what you would change.',
      example='Who owns the remediation plan where you work?  (your own '
              'answer)',
      how='Answer about inspections your own bank has actually had. Nobody '
          'marks this one.',
      pairs=[['When was the last inspection or audit where you work?',
              'your own answer'],
             ['Who writes the management response, and who signs it?',
              'your own answer'],
             ['How many actions are currently overdue, as far as you know?',
              'your own answer'],
             ['Has a finding ever been raised twice where you work?',
              'your own answer']]),
 dict(kind='match', rubric='Match each stage with the kind of argument that '
                           'belongs in it.',
      how='Say the whole sentence, not only the word.',
      example='the factual accuracy check  —  dates, names and figures, and '
              'nothing else',
      pairs=[['the factual accuracy check',
              'dates, names and figures, and nothing else'],
             ['the management response',
              'whether the cause is rightly described, and what you will do'],
             ['the exit meeting',
              'what you accept now, so that it need not be argued later'],
             ['the remediation plan',
              'who will do what, and by when, and nothing about blame'],
             ['the closure request',
              'the evidence, and only the evidence'],
             ['the escalation to the board',
              'why the date moved, said before it moves']]),
],
p4_ask='Which of these six arguments does your own bank put in the wrong '
       'stage?',
p4_recap=['Eight terms you can use in a response, and ten you can recognise '
          'when the report arrives.',
          'Every stage of a visit has one kind of argument in it. Put an '
          'argument in the wrong stage and it is heard as a complaint.'],
listen_intro='Three recordings. The first is an exit meeting where a bank '
             'accepts two findings in four words each and contests one on '
             'the facts. The second is the same meeting argued the other '
             'way. The third is a head of department telling her own team '
             'what was found.',
listening=[
 dict(title='Two accepted, one contested', genre='exit meeting',
      speakers=['Ms Rihab Ajami', 'Nour Tannous'],
      what='the inspection team leader taking three findings at an exit '
           'meeting, and a head of compliance who concedes two of them in '
           'one sentence each and contests the third on a date',
      point='Conceding the two findings that are right buys the standing to '
            'contest the one that is wrong about a fact.',
      conv_lines=[['L', 'Finding one: the periodic review was not '
                        'performed on eleven files.'],
                  ['R', 'We accept the finding.'],
                  ['L', 'Nothing further?'],
                  ['R', 'Nothing further. It was not performed.'],
                  ['L', 'Finding three: the screening was switched off in '
                        'January.'],
                  ['R', 'The date is February, and I can show you the '
                        'change record.']],
      conv_note='Four words of concession twice, and then one correction '
                'with evidence behind it. Nobody has raised their voice.',
      conv_cap='Two findings accepted in four words each. The third '
               'correction is believed because of the first two.',
      fig=F.mini_table('THREE FINDINGS, THREE ANSWERS',
          ['The finding', 'The bank’s answer'],
          [['periodic review not performed on eleven files',
            'accepted, in one sentence'],
           ['the check performed but not evidenced',
            'accepted that it was not evidenced; added that it was done'],
           ['screening switched off in January',
            'February, with the change record as evidence'],
           ['all three', 'one plan, three actions, three owners']],
          highlight=[2]),
      fig_cap='Three findings and three different kinds of answer. Only the '
              'third is a disagreement, and it is about a date.',
      script=[['Rihab', 'Finding one. The periodic review was not '
                        'performed on eleven files.'],
              ['Nour', 'We accept the finding.'],
              ['Rihab', 'That is all?'],
              ['Nour', 'It was not performed. There is nothing to add.'],
              ['Rihab', 'Most banks add something.'],
              ['Nour', 'Most banks spend the morning on finding one.'],
              ['Rihab', 'Finding two. The transaction check was performed '
                        'but not evidenced.'],
              ['Nour', 'We accept that it was not evidenced.'],
              ['Rihab', 'And?'],
              ['Nour', 'We would add that it was performed, and we can '
                       'show how we know.'],
              ['Rihab', 'Show me, briefly.'],
              ['Nour', 'The officer’s notebook, dated, for the same eleven '
                       'days.'],
              ['Rihab', 'A notebook is not a control record.'],
              ['Nour', 'It is not. The finding stands as written.'],
              ['Rihab', 'Then why show me the notebook?'],
              ['Nour', 'So the report says not evidenced, and not not '
                       'performed.'],
              ['Rihab', 'That is a fair distinction and I will make it.'],
              ['Nour', 'Thank you. The fix is the same either way.'],
              ['Rihab', 'Which is?'],
              ['Nour', 'A signed sheet beside the screen, from the first of '
                       'next month.'],
              ['Rihab', 'Finding three. The screening was switched off for '
                        'six weeks from January.'],
              ['Nour', 'The finding is right. The date is wrong.'],
              ['Rihab', 'Go on.'],
              ['Nour', 'It was switched off on 4 February, not 4 January.'],
              ['Rihab', 'My note says January.'],
              ['Nour', 'Your note has the right day and the wrong month.'],
              ['Rihab', 'What have you got?'],
              ['Nour', 'The change record, signed by the vendor, and the '
                       'ticket number.'],
              ['Rihab', 'That is an accuracy point, then, not a '
                        'disagreement.'],
              ['Nour', 'It is. I am not contesting the finding.'],
              ['Rihab', 'It matters, because January crosses the year end.'],
              ['Nour', 'It does. That is the only reason I raised it.'],
              ['Rihab', 'I will put it in the accuracy check. Send me the '
                        'ticket.'],
              ['Nour', 'Today, with the change record attached.'],
              ['Rihab', 'Now the plan. Three findings, how many actions?'],
              ['Nour', 'Four. Finding three needs two.'],
              ['Rihab', 'Why two?'],
              ['Nour', 'One to put the screening back, which is done, and '
                       'one to stop it being switched off without an '
                       'approval.'],
              ['Rihab', 'The second one is the useful one.'],
              ['Nour', 'It is. The first was done the day we found it.'],
              ['Rihab', 'Owners?'],
              ['Nour', 'Three named people. Not three departments.'],
              ['Rihab', 'Dates?'],
              ['Nour', 'The first of next month, 30 June, 31 July and 31 '
                       'July.'],
              ['Rihab', 'Two on the same day is usually a sign of '
                        'guessing.'],
              ['Nour', 'They are the same vendor release. I will say so in '
                       'the plan.'],
              ['Rihab', 'Say so. A dependency on a third party is a reason, '
                        'not an excuse.'],
              ['Nour', 'And if the release slips?'],
              ['Rihab', 'Then you tell me in June, and not on 1 August.'],
              ['Nour', 'Agreed. One question before we finish.'],
              ['Rihab', 'Ask it.'],
              ['Nour', 'Is any of this going to the board?'],
              ['Rihab', 'Finding three is, because of the year end. I '
                        'would send it there myself if I were you.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['What are the two different things you can disagree with '
                 'in a finding?',
                 'What does conceding the first finding quickly buy you?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say why the '
                 'speaker chose it.',
          example='We accept that it was not ____________ .  →  evidenced',
          pairs=[['We accept that it was not ____________ .', 'evidenced'],
                 ['So the report says not evidenced, and not not '
                  '____________ .', 'performed'],
                 ['Most banks spend the morning on finding '
                  '____________ .', 'one'],
                 ['It was switched off on 4 ____________ .', 'February'],
                 ['Three named people. Not three ____________ .',
                  'departments'],
                 ['A dependency on a third party is a reason, not an '
                  '____________ .', 'excuse']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why show the notebook at all?  (so the report says not '
                  'evidenced)',
          pairs=[['Why does she show the notebook if it is not a control '
                  'record?',
                  'so the report says not evidenced rather than not '
                  'performed'],
                 ['Why does the month matter in finding three?',
                  'January crosses the year end'],
                 ['Why does finding three need two actions?',
                  'one to restore the screening and one to stop it being '
                  'switched off again'],
                 ['When must a slipped vendor release be reported?',
                  'in June, not on 1 August']])}),

 dict(title='The same meeting, argued', genre='contested meeting',
      speakers=['Ms Rihab Ajami', 'Mazen Dib'],
      what='the same three findings put to a regional manager who contests '
           'all of them, and the four things the bank loses by the end of '
           'the hour',
      point='Arguing with a finding that is right costs the meeting, the '
            'accuracy point you were owed, and the benefit of every doubt '
            'in the next visit.',
      conv_lines=[['L', 'Finding one: the periodic review was not '
                        'performed on eleven files.'],
                  ['R', 'The team was two people short all spring.'],
                  ['L', 'That is a reason. Is the finding wrong?'],
                  ['R', 'The finding does not reflect what the branch was '
                        'dealing with.'],
                  ['L', 'Then I will record it as not accepted.'],
                  ['R', 'No, we accept it. I am explaining the '
                        'circumstances.']],
      conv_note='Five minutes to arrive where the other meeting started, '
                'and the accuracy point on finding three is never reached.',
      conv_cap='Nothing said here is untrue. All of it is in the wrong '
               'stage of the process.',
      fig=F.contrast('WHAT EACH MEETING ENDED WITH',
          'the first meeting', ['two findings accepted in one sentence',
                               'one date corrected, with evidence',
                               'four actions, three owners, four dates',
                               'an offer to escalate it himself'],
          'this meeting', ['three findings accepted, slowly',
                           'the date never reached',
                           'the plan to be submitted later',
                           'a note that the bank was defensive'],
          'forty minutes, and a finished list',
          'an hour, and the same list plus a tone'),
      fig_cap='The same three findings. The difference is where the '
              'explanations were put.',
      script=[['Rihab', 'Finding one. The periodic review was not '
                        'performed on eleven files.'],
              ['Mazen', 'I should explain what the spring was like at that '
                        'branch.'],
              ['Rihab', 'In a moment. Was the review performed?'],
              ['Mazen', 'Not in the way the manual describes it.'],
              ['Rihab', 'Was it performed?'],
              ['Mazen', 'The officer looked at the files. She did not fill '
                        'in the sheet.'],
              ['Rihab', 'So it was not performed as described.'],
              ['Mazen', 'The finding makes it sound like nobody looked.'],
              ['Rihab', 'The finding says it was not performed. Do you '
                        'accept it?'],
              ['Mazen', 'With the context, yes.'],
              ['Rihab', 'I will record accepted. The context goes in your '
                        'response.'],
              ['Mazen', 'It should go in the finding.'],
              ['Rihab', 'The finding is what we found. Your response is '
                        'where you explain it.'],
              ['Mazen', 'Then nobody reading the report will see the '
                        'staffing.'],
              ['Rihab', 'They will, in your response, on the same page.'],
              ['Mazen', 'In smaller type.'],
              ['Rihab', 'In the same type. Finding two. The check was '
                        'performed but not evidenced.'],
              ['Mazen', 'That one I do not accept at all.'],
              ['Rihab', 'Which part of it?'],
              ['Mazen', 'The suggestion that we did not do the work.'],
              ['Rihab', 'The finding says it was not evidenced. It says the '
                        'work was done.'],
              ['Mazen', 'It reads as though it was not.'],
              ['Rihab', 'Read it again, aloud, and tell me what it says.'],
              ['Mazen', 'The check was performed but not evidenced.'],
              ['Rihab', 'That is your own position, written by me.'],
              ['Mazen', 'Then I accept finding two.'],
              ['Rihab', 'Finding three. The screening was switched off for '
                        'six weeks from January.'],
              ['Mazen', 'The vendor switched it off. We did not.'],
              ['Rihab', 'Whose system is it?'],
              ['Mazen', 'Ours. Operated by them.'],
              ['Rihab', 'Then the control is yours. Do you accept it?'],
              ['Mazen', 'Under protest.'],
              ['Rihab', 'There is no such entry. Accepted or not accepted.'],
              ['Mazen', 'Accepted.'],
              ['Rihab', 'Anything on the dates in finding three?'],
              ['Mazen', 'I would have to check with compliance.'],
              ['Rihab', 'Check now, if you like. We have ten minutes.'],
              ['Mazen', 'She is not in the building this afternoon.'],
              ['Rihab', 'Then the dates stand as written.'],
              ['Mazen', 'If she finds something, can we correct it?'],
              ['Rihab', 'In the accuracy check, within ten working days.'],
              ['Mazen', 'That is a short window.'],
              ['Rihab', 'It is the same window every bank gets. Now the '
                        'plan.'],
              ['Mazen', 'We will submit it next week.'],
              ['Rihab', 'The first meeting I had this month gave me four '
                        'actions and three names in the room.'],
              ['Mazen', 'We will need to agree the owners internally.'],
              ['Rihab', 'Then I will write that the plan is to follow, '
                        'which is a sentence you would rather I did not '
                        'write.'],
              ['Mazen', 'I understand that.'],
              ['Rihab', 'One last thing, and I say it to help you.'],
              ['Mazen', 'Go on.'],
              ['Rihab', 'Everything you said today was true and none of it '
                        'was in the right place.']],
      pre=dict(rubric='Before you listen, answer from the first recording.',
          how='Two sentences each, in pairs. Then listen and compare.',
          items=['Where does the staffing explanation belong?',
                 'What did the first meeting get that this one will not?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say what it '
                 'costs the bank.',
          example='There is no such entry. Accepted or not ____________ .  '
                  '→  accepted',
          pairs=[['There is no such entry. Accepted or not ____________ .',
                  'accepted'],
                 ['The finding is what we found. Your ____________ is '
                  'where you explain it.', 'response'],
                 ['That is your own position, written by ____________ .',
                  'me'],
                 ['Whose system is it? Ours. Operated by ____________ .',
                  'them'],
                 ['Then I will write that the plan is to ____________ .',
                  'follow'],
                 ['Everything you said today was ____________ and none of '
                  'it was in the right place.', 'true']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why does the staffing go in the response?  (the finding '
                  'is what was found)',
          pairs=[['Where does the staffing explanation belong, and why?',
                  'in the management response, because the finding records '
                  'what was found'],
                 ['What did he never get round to in finding three?',
                  'the date, which compliance could have corrected'],
                 ['What does the report now say about the plan?',
                  'that it is to follow'],
                 ['Why does the team leader read finding two aloud to '
                  'him?',
                  'because the finding already says the work was done']])}),

 dict(title='Telling your own team what was found', genre='team briefing',
      speakers=['Araxi Boghossian', 'Delal Osman'],
      what='a head of operations telling her own team the three findings '
           'without blaming anybody in the room, and giving each action a '
           'name and a day before the meeting ends',
      point='A team told the finding plainly, with the fix and the owner, '
            'does the work; a team told that somebody is angry does the '
            'opposite.',
      conv_lines=[['L', 'Three findings. None of them is about anybody '
                        'here personally.'],
                  ['R', 'The review sheets are mine.'],
                  ['L', 'The sheets are the finding. The reason there was '
                        'nobody to sign them is mine.'],
                  ['R', 'What do we have to do?'],
                  ['L', 'Four things, and each one has a name beside it '
                        'before we leave this room.'],
                  ['R', 'Then say my name and my day.']],
      conv_note='Six lines and the room knows what happened, whose it is, '
                'and that it is finishable.',
      conv_cap='The point of the briefing is the fourth line. Everything '
               'before it exists to make that line hearable.',
      fig=F.step_sequence('BRIEFING YOUR OWN TEAM',
          ['say what was found, in the words of the report',
           'say what was not found, because the room will assume worse',
           'take the part of it that is yours, out loud and first',
           'give each action a thing, a name and a day',
           'say what you need from each owner, and what you do not',
           'say what happens if a date is going to slip',
           'say when the team will hear about it again'],
          stop_points=[3, 6],
          note='Two stop points: taking your own part first, and the rule '
               'about a slipping date. Both decide whether anybody tells '
               'you anything in July.'),
      fig_cap='Seven steps. The third is the one that makes the other six '
              'possible.',
      script=[['Araxi', 'Three findings. I will read them as written.'],
              ['Delal', 'All three about us?'],
              ['Araxi', 'Two about operations, one about the screening '
                        'system.'],
              ['Delal', 'Go on.'],
              ['Araxi', 'One: the periodic review was not performed on '
                        'eleven files.'],
              ['Delal', 'That is my sheet.'],
              ['Araxi', 'The sheet is the finding. Let me finish and then '
                        'you can have it.'],
              ['Delal', 'Sorry.'],
              ['Araxi', 'Two: the transaction check was performed but not '
                        'evidenced.'],
              ['Delal', 'Which we knew.'],
              ['Araxi', 'Which we knew and did not fix, which is the part '
                        'that is mine.'],
              ['Delal', 'And the third?'],
              ['Araxi', 'The screening was off for six weeks. Not ours, but '
                        'our control.'],
              ['Delal', 'What is not in the report?'],
              ['Araxi', 'A good question, and the reason I am reading it '
                        'out.'],
              ['Delal', 'Tell us.'],
              ['Araxi', 'Nothing about any individual. No customer harmed. '
                        'No money lost.'],
              ['Delal', 'People will assume all three of those.'],
              ['Araxi', 'They will, by Thursday, from somebody in the '
                        'corridor.'],
              ['Delal', 'So you say it first.'],
              ['Araxi', 'I say it first. Now the part that is mine.'],
              ['Delal', 'You do not have to do that.'],
              ['Araxi', 'I do, and here it is. You asked me in January for '
                        'a second signatory.'],
              ['Delal', 'Twice.'],
              ['Araxi', 'Twice, and I did not take it anywhere. That is '
                        'why eleven sheets are unsigned.'],
              ['Delal', 'It is not the whole reason.'],
              ['Araxi', 'It is the part of the reason that was mine. Now '
                        'the actions.'],
              ['Delal', 'Four, you said.'],
              ['Araxi', 'Four. A signed sheet beside the screen, from the '
                        'first of next month.'],
              ['Delal', 'Mine.'],
              ['Araxi', 'Yours, and the day is the first, not the first '
                        'week.'],
              ['Delal', 'The first.'],
              ['Araxi', 'Second: the eleven files reviewed and signed, by '
                        '30 June.'],
              ['Delal', 'Also mine, and I will need two afternoons.'],
              ['Araxi', 'Take them from the Thursday rota. I will tell the '
                        'branch.'],
              ['Delal', 'Third and fourth are the screening?'],
              ['Araxi', 'Both. One is done. The other waits on the vendor '
                        'release.'],
              ['Delal', 'Whose name goes on the one that waits?'],
              ['Araxi', 'Mine. You cannot own something you cannot make '
                        'happen.'],
              ['Delal', 'And if the release slips?'],
              ['Araxi', 'Then I tell the inspection team in June, not in '
                        'August.'],
              ['Delal', 'What if one of mine is going to slip?'],
              ['Araxi', 'You tell me the week you know, and we move it '
                        'together, in writing.'],
              ['Delal', 'Not the week it is due.'],
              ['Araxi', 'Not the week it is due. A date moved early is '
                        'management. A date moved late is a finding.'],
              ['Delal', 'When do we hear about this again?'],
              ['Araxi', 'Every second Tuesday, four minutes, until the list '
                        'is empty.'],
              ['Delal', 'And if it is still not empty in September?'],
              ['Araxi', 'Then it goes to the board with my name on it, '
                        'which is as it should be.']],
      pre=dict(rubric='Before you listen, answer from the second '
                      'recording.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['What would your own team assume if you said nothing?',
                 'Who should own an action that waits on a supplier?']),
      **{'while': dict(kind='short',
          rubric='Listen, then answer in a few words, using the words of '
                 'the recording.',
          example='What is not in the report?  (nothing about any '
                  'individual, no customer harmed, no money lost)',
          pairs=[['What three things are not in the report?',
                  'nothing about any individual, no customer harmed, no '
                  'money lost'],
                 ['What part does she say is hers?',
                  'that she did not take the request for a second '
                  'signatory anywhere'],
                 ['Who owns the action that waits on the vendor?',
                  'she does, because you cannot own what you cannot make '
                  'happen'],
                 ['When must a slipping date be reported?',
                  'the week you know, not the week it is due'],
                 ['How often will the team hear about the list?',
                  'every second Tuesday, four minutes, until it is empty'],
                 ['What happens if the list is not empty in September?',
                  'it goes to the board with her name on it']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why read the findings aloud?  (so the room does not '
                  'invent worse)',
          pairs=[['Why does she read the findings out as written?',
                  'so the room does not invent a worse version by '
                  'Thursday'],
                 ['Why does she take her own part first?',
                  'it makes the rest of the briefing hearable'],
                 ['Why is the day the first and not the first week?',
                  'an action with a week instead of a day cannot be '
                  'closed'],
                 ['What is the difference between a date moved early and '
                  'one moved late?',
                  'one is management and the other is a finding']])}),
],
read_intro='Three texts. The first is three findings with the management '
           'response printed beside each. The second is a remediation plan '
           'in which two actions have no owner. The third is a short note '
           'on the difference between contesting a fact and resenting a '
           'finding.',
reading=[
 dict(title='Three findings, three responses', genre='inspection extract',
      source='Barada Bank, draft inspection report, findings 1 to 3',
      source_tier='internal',
      point='A management response is read beside the finding, so it is '
            'written to be read beside the finding: concede, add the one '
            'fact, name the fix.',
      fig=F.mini_table('FINDING AND RESPONSE, SIDE BY SIDE',
          ['The finding', 'The response, in one line'],
          [['review not performed on eleven files',
            'accepted; eleven files reviewed by 30 June'],
           ['check performed but not evidenced',
            'accepted as to evidence; signed sheet from 1 June'],
           ['screening off for six weeks',
            'accepted; dates corrected; approval now required']],
          highlight=[1]),
      fig_cap='Three findings and three responses, each shorter than the '
              'finding it answers.',
      text=['Finding 1. For eleven customer files in a sample of forty, the '
            'periodic review due during the first quarter was not '
            'performed. The review is required by the bank’s own policy at '
            'intervals set by customer risk rating. No review sheet was '
            'present on the file and no alternative record of review was '
            'produced during the visit.',
            'Management response to finding 1. We accept the finding. The '
            'eleven reviews were not performed. All eleven files will be '
            'reviewed and the sheets signed by 30 June, owned by the '
            'senior relationship officer. From 1 June the review calendar '
            'is produced centrally rather than by each branch, so that an '
            'overdue review is visible to operations and not only to the '
            'officer who owes it.',
            'Finding 2. The transaction monitoring check recorded in the '
            'procedure as a daily control was performed during the period '
            'under review but was not evidenced. No record was retained of '
            'who performed the check, on what day, or what was examined. '
            'The absence of a record means the operation of the control '
            'cannot be demonstrated for any day in the quarter.',
            'Management response to finding 2. We accept that the control '
            'was not evidenced. We would add that the check was performed, '
            'and the officer’s dated notebook for the same period was made '
            'available to the team; we accept that a notebook is not a '
            'control record. A signed daily sheet is in use beside the '
            'screen from 1 June, owned by the head of operations, and the '
            'first complete month of sheets will be offered as evidence of '
            'closure.',
            'Finding 3. Automated screening of outgoing payments was not '
            'operating for a period of six weeks. The screening was '
            'disabled by the system vendor during a change and was not '
            'restored until the bank noticed its absence. No approval for '
            'the change was sought from or given by the bank, and no '
            'compensating manual check was introduced in the interval.',
            'Management response to finding 3. We accept the finding. We '
            'would correct one fact: the screening was disabled on 4 '
            'February and not 4 January, as shown by the vendor’s change '
            'record and ticket, attached. The screening was restored on 19 '
            'March, the day it was noticed. Two actions follow. The first, '
            'complete, is the restoration itself. The second requires the '
            'bank’s written approval before any change to screening '
            'configuration, and is dependent on the vendor’s next release, '
            'expected in July; it is owned by the head of operations, with '
            'a target date of 31 July, and any slippage in the release '
            'will be reported when it is known rather than at the target '
            'date.',
            'A reader comparing the three responses will notice what none '
            'of them contains. None of them describes the circumstances of '
            'the quarter, although the circumstances were real and are '
            'known to both sides. None of them uses however. None of them '
            'says that the bank takes the matter seriously, which every '
            'reader assumes and no reader believes. What each one contains '
            'is a concession, at most one added fact, and a fix with a name '
            'and a day attached to it.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What should a management response contain?',
                 'Why would a response be shorter than the finding?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='We accept that the control was not ____________ .  →  '
                  'evidenced',
          pairs=[['We accept that the control was not ____________ .',
                  'evidenced'],
                 ['We accept that a notebook is not a control '
                  '____________ .', 'record'],
                 ['The screening was disabled on 4 ____________ .',
                  'February'],
                 ['The review calendar is produced ____________ rather '
                  'than by each branch.', 'centrally'],
                 ['None of them uses ____________ .', 'however'],
                 ['Any slippage in the release will be reported when it is '
                  '____________ .', 'known']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='What is offered as evidence of closure on finding 2?  '
                  '(the first complete month of sheets)',
          pairs=[['What is offered as evidence of closure on finding 2?',
                  'the first complete month of signed daily sheets'],
                 ['Why is the review calendar moved to the centre?',
                  'so an overdue review is visible to operations, not only '
                  'to the officer'],
                 ['Which of the two actions on finding 3 is the useful '
                  'one?',
                  'the one requiring written approval before a '
                  'configuration change'],
                 ['What do all three responses leave out?',
                  'the circumstances, however, and saying the matter is '
                  'taken seriously']])}),

 dict(title='A plan with two actions nobody owns',
      genre='remediation plan',
      source='Barada Bank, remediation plan submitted 2 April',
      source_tier='internal',
      point='An action with no named owner is not an action, and the two '
            'in this plan are the two that will still be open in '
            'September.',
      fig=F.mini_table('SIX ACTIONS, AS SUBMITTED',
          ['Action', 'Owner', 'Target'],
          [['review eleven files and sign the sheets',
            'senior relationship officer', '30 Jun'],
           ['signed daily sheet beside the screen', 'head of operations',
            '1 Jun'],
           ['restore screening', 'head of operations', 'done'],
           ['approval required before configuration change', 'IT',
            '31 Jul'],
           ['refresher training on the review policy', 'HR', '30 Sep'],
           ['quarterly report of overdue reviews to the committee',
            'head of operations', '31 Jul']],
          highlight=[3]),
      fig_cap='Six actions. Two of the owners are departments, and a '
              'department has never answered a telephone.',
      text=['This plan was submitted on 2 April and accepted on 11 April '
            'with two queries. Four of its six actions are written in the '
            'form the bank’s own manual requires: a thing to be done, one '
            'named person accountable for doing it, a single day by which '
            'it will be done, and a statement of what will be offered as '
            'evidence that it was. Two of them are not.',
            'Action 4 is owned by IT. There is no person called IT. The '
            'department has a head, who may well be the right owner, and '
            'four people who could each reasonably believe one of the '
            'others has it. When the follow-up visit asks in November who '
            'owns action 4, somebody will look for an electronic message '
            'from April and find three, none of them conclusive. The fix '
            'is not organisational; it is one name, typed once, in the '
            'owner column.',
            'Action 5 is owned by HR, and carries an additional problem '
            'that the owner column hides. Refresher training on the review '
            'policy is not a control. It is a sensible thing to do and it '
            'will not close finding 1, because the finding was not that '
            'the officers did not know the policy. They knew it. There was '
            'no second signatory available to counter-sign the sheets, '
            'which is a staffing decision and not a knowledge gap. An '
            'action that does not address the cause will be done, '
            'honestly, and the finding will be raised again.',
            'The two queries on acceptance were therefore these. First, '
            'name a person for action 4 by return. Second, say what '
            'evidence will be offered for action 5, because the bank will '
            'find that the only available evidence is an attendance list, '
            'and an attendance list does not demonstrate that reviews are '
            'now performed.',
            'There is a third feature of the plan worth noticing, and it is '
            'a good one. Action 4 is dated 31 July and the plan says why: '
            'the vendor release. A target date with a stated dependency is '
            'stronger than one without, because it tells the reader in '
            'advance which action is at risk and from what. The bank has '
            'also undertaken to report a slip in the release when the slip '
            'becomes known. That sentence, once written into a plan, is '
            'what distinguishes a bank that manages its own remediation '
            'from a bank that discovers in August that it has missed a '
            'date in July.',
            'Action 6 deserves a closing word, because it is the only one '
            'of the six that is designed to prevent a repeat rather than '
            'to correct the past. A quarterly report of overdue reviews to '
            'the credit committee makes the thing visible to a body that '
            'can act on it. A plan made entirely of catching up is a plan '
            'to be inspected again on the same subject; one action in six '
            'that changes what the bank sees is worth the other five.'],
      pre=dict(rubric='Before you read, answer from the first text.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What are the four parts of a written action?',
                 'Could training close a finding about a missing '
                 'signature?']),
      **{'while': dict(kind='short',
          rubric='Read, then answer in a few words, using the words of the '
                 'text.',
          example='Who owns action 4?  (IT, which is not a person)',
          pairs=[['What is wrong with the owner of action 4?',
                  'there is no person called IT'],
                 ['Why will action 5 not close finding 1?',
                  'the finding was not that the officers did not know the '
                  'policy'],
                 ['What was the real cause of finding 1?',
                  'there was no second signatory to counter-sign the '
                  'sheets'],
                 ['What evidence would action 5 produce?',
                  'an attendance list'],
                 ['Why is a stated dependency a strength?',
                  'it tells the reader in advance which action is at risk'],
                 ['Which action prevents a repeat?',
                  'action 6, the quarterly report of overdue reviews']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='What were the two queries?  (name a person; say what '
                  'evidence)',
          pairs=[['What two queries were raised on acceptance?',
                  'name a person for action 4; state the evidence for '
                  'action 5'],
                 ['What will happen in November when the follow-up asks '
                  'who owns action 4?',
                  'three inconclusive messages from April will be found'],
                 ['What is a plan made entirely of catching up?',
                  'a plan to be inspected again on the same subject'],
                 ['What does the undertaking about the release '
                  'distinguish?',
                  'a bank that manages its remediation from one that '
                  'discovers a missed date']])}),

 dict(title='Contesting a fact, and resenting a finding',
      genre='argued explanation',
      source='English for Syrian Banking Professionals, author’s note to '
             'Unit 5',
      source_tier='series',
      point='Two things get called disagreeing with the inspection, and '
            'only one of them is a professional act with a procedure '
            'attached.',
      fig=F.contrast('TWO THINGS THAT LOOK ALIKE',
          'contesting a fact', ['the date is February, not January',
                               'the sample was forty files, not thirty',
                               'the officer was on leave that week',
                               'here is the change record'],
          'resenting a finding', ['the report does not reflect the '
                                  'pressure',
                                  'the tone is unfair',
                                  'other banks are worse',
                                  'this is not what we expected of you'],
          'goes in the accuracy check, with evidence',
          'goes nowhere, and is remembered'),
      fig_cap='The left column has a procedure, a window and a form. The '
              'right column has only an audience.',
      text=['Two quite different things are called disagreeing with the '
            'inspection, and a great deal of avoidable damage comes from '
            'treating them as one. The first is contesting a fact. The '
            'second is resenting a finding. The first is a professional '
            'act with a window, a form and a burden of proof. The second '
            'is a feeling, which is permitted, and which should not be '
            'written down.',
            'Contesting a fact is narrow and it is powerful. The date was '
            'February, not January. The sample was forty files, not '
            'thirty. The payment went on the 14th, and here is the '
            'acknowledgement. Facts of this kind are corrected in the '
            'factual accuracy check, which exists for exactly this and is '
            'usually open for ten working days. The correction is made '
            'against evidence, it does not require anybody to change their '
            'conclusion, and a bank that uses the window well is read as '
            'careful rather than defensive.',
            'Resenting a finding sounds similar in a meeting and is not '
            'similar at all. The report does not reflect what the branch '
            'was dealing with. The tone is unfair. Other banks are worse. '
            'Each of these may be true, and none of them is a fact about '
            'the control that was tested. There is no stage of the process '
            'at which they are considered, because the process has nothing '
            'to do with them, and the only effect of putting them into a '
            'response is to use up the reader’s attention before the '
            'reader reaches your fix.',
            'The practical difficulty is that the circumstances are often '
            'genuinely relevant, and a bank that never mentions them feels '
            'as though it is accepting blame it does not deserve. There is '
            'a place for them, and it is not the response to the finding. '
            'It is the cause analysis inside the action. If there was no '
            'second signatory because two posts were unfilled, that '
            'sentence belongs in the action that creates a signatory, '
            'where it explains why the action will work. In that position '
            'it is evidence. In the response to the finding it is a '
            'complaint with the same words in it.',
            'There is one further distinction, and it is the one most '
            'often missed by able people. A finding can be right about the '
            'control and wrong about the cause. That is not a fact to be '
            'corrected in the accuracy check, because the cause is a '
            'conclusion. It is a matter for the management response, where '
            'the right sentence is: we accept the finding; we would add '
            'that the cause was the absence of a second signatory rather '
            'than a lack of awareness of the policy, and the action '
            'addresses that cause. That response accepts everything it '
            'should and corrects the only thing that would otherwise '
            'produce the wrong fix.',
            'The whole discipline reduces to one question, asked before '
            'any sentence is written in answer to a finding: is this a '
            'fact, a cause, or a feeling? Facts go to the accuracy check '
            'with evidence. Causes go to the management response, conceded '
            'first and corrected second. Feelings go home with you, and '
            'the one thing they must never do is reach the page where '
            'somebody is looking for your fix.'],
      pre=dict(rubric='Before you read, answer from the second text.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Which of your objections to a report has evidence behind '
                 'it?',
                 'Where should the circumstances of a bad quarter go?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='Is this a fact, a cause, or a ____________ ?  →  '
                  'feeling',
          pairs=[['Is this a fact, a cause, or a ____________ ?',
                  'feeling'],
                 ['The accuracy check is usually open for ten '
                  '____________ days.', 'working'],
                 ['In that position it is ____________ .', 'evidence'],
                 ['A finding can be right about the control and wrong '
                  'about the ____________ .', 'cause'],
                 ['Causes go to the management ____________ .',
                  'response'],
                 ['A bank that uses the window well is read as '
                  '____________ .', 'careful']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Where does a fact go?  (the accuracy check, with '
                  'evidence)',
          pairs=[['Where does a disputed fact go, and with what?',
                  'the factual accuracy check, with evidence'],
                 ['Where do the circumstances of a bad quarter belong?',
                  'inside the action, as the cause the action addresses'],
                 ['Why is a wrong cause not an accuracy point?',
                  'the cause is a conclusion, not a fact'],
                 ['What is the cost of putting a feeling in a response?',
                  'it uses up the reader’s attention before they reach '
                  'the fix']])}),
],
speaking=[
 dict(title='Three findings, forty seconds each',
      genre='exit-meeting role-play',
      point='Concede in one sentence, add at most one fact, name the fix '
            'with an owner and a day, and stop.',
      rubric='In pairs. One reads a finding from a card; the other answers '
             'it in forty seconds. Six cards each, then swap. The reader '
             'times it and stops you at forty.',
      how='Concede first. Use while or although for the qualification. One '
          'added fact only. Finish with the fix, its owner and its day.',
      prompts=['the periodic review was not performed on eleven files',
               'the daily check was performed but not evidenced',
               'the screening was off for six weeks from January',
               'the limit breach in March was not reported to the committee',
               'two actions from the last visit are overdue',
               'the branch has no record of who holds the second key'],
      model=[['Rihab', 'The daily check was performed but not evidenced.'],
             ['Nour', 'We accept that it was not evidenced.'],
             ['Rihab', 'Anything to add?'],
             ['Nour', 'We would add that it was performed, and the '
                      'officer’s dated notebook was available to your '
                      'team.'],
             ['Rihab', 'A notebook is not a control record.'],
             ['Nour', 'It is not, and the finding stands as written.'],
             ['Rihab', 'And the fix?'],
             ['Nour', 'A signed sheet beside the screen from 1 June. Owner: '
                      'the head of operations.']],
      fig=F.icon_cards('FORTY SECONDS, FOUR MOVES',
          [('concede', 'tick'), ('qualify with while', 'balance'),
           ('add one fact', 'speech'), ('name the fix and the day',
                                        'calendar')], cols=4,
          note='Point at the four cards as you answer. Anything that is not '
               'one of the four is costing you the forty seconds.'),
      fig_cap='Four moves, forty seconds. Most first attempts spend thirty '
              'of them on the circumstances.',
      ask='Which of the four moves did you leave out when the clock was '
          'running?',
      checklist=['I conceded in the first sentence.',
                 'I used while or although, not however.',
                 'I added at most one fact.',
                 'The fix had a thing, a name and a day.',
                 'I stopped when the four moves were done.']),

 dict(title='Telling your own team', genre='team briefing',
      point='Say what was found, say what was not found, take your own part '
            'first, then give each action a name and a day in the room.',
      rubric='In threes. One briefs a team of two on three findings from '
             'the first reading. The team may ask anything. Six minutes, '
             'then swap.',
      how='Read the findings as written. Say the three things the report '
          'does not say. Take your own part out loud before you hand '
          'anything out. Every action leaves the room with a name and a '
          'day.',
      prompts=['the three findings, in the words of the report',
               'the three things the report does not say',
               'the part of it that is yours',
               'each action, with a name and a day',
               'the rule about a date that is going to slip'],
      model=[['Araxi', 'Three findings. I will read them as written.'],
             ['Delal', 'All three about us?'],
             ['Araxi', 'Two about operations, one about the screening '
                       'system.'],
             ['Delal', 'What is not in the report?'],
             ['Araxi', 'Nothing about any individual. No customer harmed. '
                       'No money lost.'],
             ['Delal', 'And the part that is yours?'],
             ['Araxi', 'You asked me twice for a second signatory and I did '
                       'not take it anywhere.'],
             ['Delal', 'Then say my name and my day.']],
      fig=F.contrast('TWO BRIEFINGS, SAME FINDINGS',
          'the one that gets the work done',
          ['the findings, read as written',
           'what the report does not say',
           'my own part, first',
           'a name and a day for each action'],
          'the one that does not',
          ['the inspectors were difficult',
           'somebody has let us down',
           'we must all be more careful',
           'we will circulate the actions'],
          'a team that tells you in July',
          'a team that tells you in September'),
      fig_cap='The difference is not tone. It is whether anybody in the '
              'room now owns anything.',
      ask='Say in your own words what your team would assume if you said '
          'nothing at all.',
      checklist=['I read the findings in the words of the report.',
                 'I said the three things the report does not say.',
                 'I took my own part before handing out anybody else’s.',
                 'Every action left the room with a name and a day.',
                 'I said the rule about a date that is going to slip.']),

 dict(title='Asking for a finding to be closed',
      genre='closure request',
      point='A closure request is the evidence and nothing else, offered in '
            'the order the reader will check it.',
      rubric='In pairs. One asks for a finding to be closed; the other is '
             'the inspection team and refuses once, for a reason, before '
             'accepting. Three minutes each.',
      how='Name the finding and the action. Say what was done. Offer the '
          'evidence in order. Say what the evidence does not cover. Do not '
          'describe how hard it was.',
      prompts=['finding 1: eleven files reviewed and signed',
               'finding 2: one complete month of signed daily sheets',
               'finding 3: approval now required before a configuration '
               'change',
               'an action closed late, with the revised date and why it '
               'moved'],
      model=[['Araxi', 'Finding 2, action 2. We are asking for closure.'],
             ['Rihab', 'On what evidence?'],
             ['Araxi', 'The signed daily sheet for every working day in '
                       'June, thirty days.'],
             ['Rihab', 'Thirty of thirty?'],
             ['Araxi', 'Twenty-nine signed, and one day the branch was '
                       'closed for the holiday.'],
             ['Rihab', 'Say that in the request, before I find it.'],
             ['Araxi', 'It is in the request, at the second line.'],
             ['Rihab', 'Then I will close it. That is the right order to '
                       'have told me in.']],
      fig=F.step_sequence('A CLOSURE REQUEST',
          ['name the finding and the action number',
           'say in one sentence what was done',
           'list the evidence, in the order the reader will check it',
           'say what the evidence does not cover, before they find it',
           'say who performed the work and who checked it',
           'ask for closure in one sentence',
           'say what will keep it closed'],
          stop_points=[4],
          note='The fourth step is the whole request. A gap you name '
               'yourself is a gap; a gap they find is a second finding.'),
      fig_cap='Seven steps. The fourth is the one that decides whether you '
              'are believed on the other six.',
      ask='In your own practice, who would gather the evidence for a '
          'closure request?',
      checklist=['I named the finding and the action number.',
                 'The evidence came in the order a reader checks it.',
                 'I named the gap in the evidence myself.',
                 'I said who did the work and who checked it.',
                 'I said nothing about how difficult it was.']),
],
writing=[
 dict(title='The management response to three findings',
      genre='management response',
      point='Three responses, each shorter than its finding: a concession, '
            'at most one added fact, and a fix with an owner and a day.',
      rubric='Write the management response to the three findings in the '
             'first reading, in the order they appear.',
      how='One paragraph each. Concede in the first sentence. Use while or '
          'although once at most. No however, and nothing about the '
          'circumstances of the quarter.',
      prompts=['finding 1: the concession, the catch-up, the change that '
               'prevents a repeat',
               'finding 2: the concession on evidence, the one added fact, '
               'the fix',
               'finding 3: the concession, the corrected fact with its '
               'evidence, two actions',
               'for each: an owner who is a person and a day that is a day'],
      scaffold=['Response to finding 1. We accept the finding. '
                '____________ by ____________ , owned by ____________ . '
                'From ____________ , ____________ .',
                'Response to finding 2. We accept that ____________ . We '
                'would add that ____________ . ____________ from '
                '____________ , owned by ____________ .',
                'Response to finding 3. We accept the finding. We would '
                'correct one fact: ____________ , as shown by '
                '____________ . Two actions follow: ____________ and '
                '____________ .'],
      model=['Response to finding 1. We accept the finding. The eleven '
             'reviews were not performed. All eleven files will be '
             'reviewed and the sheets signed by 30 June, owned by the '
             'senior relationship officer. From 1 June the review calendar '
             'is produced centrally, so that an overdue review is visible '
             'to operations and not only to the officer who owes it.',
             'Response to finding 2. We accept that the control was not '
             'evidenced. We would add that the check was performed, and '
             'the officer’s dated notebook was made available during the '
             'visit; we accept that a notebook is not a control record. A '
             'signed daily sheet is in use beside the screen from 1 June, '
             'owned by the head of operations, and the first complete '
             'month of sheets will be offered as evidence of closure.',
             'Response to finding 3. We accept the finding. We would '
             'correct one fact: the screening was disabled on 4 February '
             'and not 4 January, as shown by the vendor’s change record '
             'and ticket, attached. Two actions follow: the restoration '
             'itself, complete on 19 March, and a requirement for the '
             'bank’s written approval before any change to screening '
             'configuration, owned by the head of operations, target date '
             '31 July, dependent on the vendor’s July release, any '
             'slippage in which will be reported when it is known.'],
      fig=F.mini_table('WHAT GOES IN, AND WHAT DOES NOT',
          ['In the response', 'Not in the response'],
          [['we accept the finding', 'however'],
           ['one added fact, with its evidence',
            'the circumstances of the quarter'],
           ['the fix, its owner and its day',
            'we take this matter seriously'],
           ['what prevents a repeat', 'what other banks do']],
          highlight=[1]),
      fig_cap='Four things in and four things out. The right-hand column is '
              'what most first drafts are made of.',
      checklist=['Each response concedes in its first sentence.',
                 'No response uses however.',
                 'At most one added fact appears in each.',
                 'Every owner is a person and every date is a single day.',
                 'At least one response says what prevents a repeat.']),

 dict(title='The plan, with the two missing owners fixed',
      genre='remediation plan',
      point='Six actions, each a thing, a person, a day and a statement of '
            'the evidence, with any dependency named.',
      rubric='Rewrite the plan in the second reading so that every action '
             'can be closed: fix the two owners, and replace the action '
             'that does not address its cause.',
      how='A table of six rows, then three lines underneath: the '
          'dependency, the evidence for each action, and the rule about a '
          'slipping date.',
      prompts=['the four actions that already work, unchanged',
               'action 4 with a named person instead of a department',
               'action 5 replaced by something that addresses the real '
               'cause',
               'the dependency, stated once',
               'the evidence each action will offer',
               'what happens when a date is going to move'],
      scaffold=['1  ____________  ·  owner ____________  ·  by '
                '____________  ·  evidence ____________',
                '4  ____________  ·  owner ____________  ·  by '
                '____________  ·  dependent on ____________',
                '5  ____________  ·  owner ____________  ·  by '
                '____________  ·  evidence ____________',
                'Any date that is going to move will be ____________ .'],
      model=['1  Review eleven files and sign the sheets  ·  owner: the '
             'senior relationship officer  ·  by 30 June  ·  evidence: the '
             'eleven signed sheets.',
             '2  Signed daily sheet beside the screen  ·  owner: the head '
             'of operations  ·  from 1 June  ·  evidence: one complete '
             'month of sheets.',
             '3  Screening restored  ·  owner: the head of operations  ·  '
             'complete 19 March  ·  evidence: the vendor’s ticket.',
             '4  Written bank approval required before any screening '
             'configuration change  ·  owner: the head of operations  ·  '
             'by 31 July  ·  dependent on the vendor’s July release.',
             '5  A second signatory appointed and rostered for every '
             'working day, the absence of which caused finding 1  ·  '
             'owner: the head of operations  ·  by 1 June  ·  evidence: '
             'the rota, and four weeks of counter-signed sheets.',
             '6  Quarterly report of overdue reviews to the credit '
             'committee  ·  owner: the head of operations  ·  from 31 '
             'July  ·  evidence: the first report, in the committee '
             'minutes.',
             'Any date that is going to move will be reported in the week '
             'the bank knows, with the revised date and the reason, and '
             'never at the target date itself.'],
      fig=F.contrast('TWO ACTIONS, REWRITTEN',
          'as submitted', ['owner: IT',
                           'refresher training on the review policy',
                           'evidence: not stated',
                           'target: 30 September'],
          'as it must read', ['owner: the head of operations',
                              'a second signatory, rostered daily',
                              'evidence: the rota and four weeks of '
                              'sheets',
                              'target: 1 June'],
          'two actions nobody can close',
          'two actions a follow-up visit can tick'),
      fig_cap='The same two rows of the same table. One version will be '
              'open in September and one will not.',
      checklist=['Every owner is one named person or post, never a '
                 'department.',
                 'Every action states the evidence it will offer.',
                 'The replaced action addresses the cause of finding 1.',
                 'The dependency on the vendor is stated once, in the '
                 'row.',
                 'The rule about a moving date is written into the plan.']),

 dict(title='The letter that moves a date before it slips',
      genre='letter to the inspection team',
      point='A date is moved by a short letter, in the week the bank knows, '
            'with the new date, the reason, and what has already been done.',
      rubric='Write the letter moving action 4 from 31 July to 30 '
             'September, sent in June, when the vendor announces that its '
             'release has slipped.',
      how='Five short paragraphs. The new date in the first line. No '
          'apology longer than one clause, and no request for '
          'understanding.',
      prompts=['which action, and the new date',
               'why the date has moved, in one sentence',
               'when the bank learned of it',
               'what has been put in place in the meantime',
               'what will be offered as evidence, and when'],
      scaffold=['Action ____________ : the target date is revised from '
                '____________ to ____________ .',
                'The action is dependent on ____________ , which has moved '
                'to ____________ .',
                'We were notified on ____________ and are writing in the '
                'same week.',
                'In the meantime, ____________ .',
                'Evidence of closure will be ____________ , offered by '
                '____________ .'],
      model=['Action 4: the target date is revised from 31 July to 30 '
             'September 2026.',
             'The action is dependent on the vendor’s release, which the '
             'vendor has moved from July to September. No part of the '
             'action can be completed before the release.',
             'We were notified on 11 June and are writing in the same '
             'week.',
             'In the meantime a manual approval step is in place: no '
             'change to screening configuration is made without the '
             'written approval of the head of operations, recorded in the '
             'change log. This has operated since 2 April and the log is '
             'available.',
             'Evidence of closure will be the configured approval '
             'requirement in the new release, together with one month of '
             'change-log entries showing it in use, offered by 31 October.'],
      fig=F.form_annotated('MOVING A DATE, IN JUNE',
          'Action 4 · revised target date',
          [('New date', '30 September 2026'),
           ('Reason', 'the vendor release has moved from July'),
           ('Notified', '11 June; this letter sent the same week'),
           ('Meanwhile', 'manual written approval, in the change log, '
                         'since 2 April'),
           ('Evidence', 'the configured requirement plus one month of '
                        'log entries, by 31 October')],
          callouts=[(0, 'the new date in the first line, not the fourth '
                        'paragraph'),
                    (2, 'the week the bank knew, which is the whole '
                        'point'),
                    (3, 'what is protecting the control until the release '
                        'arrives')],
          note='Five lines. A letter like this in June is management; the '
               'same five lines in August are a finding.'),
      fig_cap='The same facts arrive twice in most banks: once as this '
              'letter, or once as an overdue action.',
      checklist=['The new date is in the first line.',
                 'The reason is one sentence and names the dependency.',
                 'The date the bank learned of the slip is given.',
                 'A compensating measure is described, with its start '
                 'date.',
                 'The evidence of closure and its date are stated.']),
],
cases_intro='Three situations from one bank’s inspection year. Work in '
            'threes: two argue it out and one holds the three questions '
            'from the third reading — fact, cause or feeling — and names '
            'which one each sentence is. Twelve minutes each for the first '
            'two, eighteen for the third.',
cases=[
 dict(title='Right about the control, wrong about the cause', tier='B',
      who=['Nour Tannous', 'Araxi Boghossian'],
      point='A cause wrongly described produces the wrong action, so it has '
            'to be corrected, and it is corrected in the response and not '
            'in the accuracy check.',
      situation=['A finding says that the periodic review was not performed '
                 'on eleven files, and attributes it to insufficient '
                 'awareness of the review policy among branch staff. The '
                 'control part is exactly right: the reviews were not '
                 'performed and the sheets are blank.',
                 'The cause is wrong. The officers knew the policy, had '
                 'asked twice in writing for a second signatory, and could '
                 'not complete the sheets without one. The team has '
                 'proposed refresher training as the action, which the bank '
                 'can deliver easily, cheaply and by September, and which '
                 'will not prevent the finding from recurring in the '
                 'following quarter.'],
      facts=['The reviews were not performed and the sheets are blank.',
             'The finding attributes this to insufficient awareness.',
             'Two written requests for a second signatory exist.',
             'Training is the proposed action and is easy to deliver.'],
      question='What do you write, and in which part of the process does it '
               'go?',
      questions=['Write the two sentences of the management response that '
                 'correct the cause.',
                 'Say in your own words why this is not a matter for the '
                 'factual accuracy check.',
                 'Set out what you do about the training, which the team '
                 'has asked for and which is not useless.'],
      how='In threes. Twelve minutes. One is compliance, one operations, '
          'one holds fact, cause and feeling on a card and names which one '
          'each sentence is as it is said.',
      ask='Say the first sentence of the response out loud.',
      words=['the observation', 'the remediation plan', 'the action owner',
             'to concede'],
      language=[['Conceding the control without conceding the cause',
                 ['We accept the finding. The eleven reviews were not '
                  'performed.',
                  'We would add that the cause was the absence of a second '
                  'signatory rather than a lack of awareness.']],
                ['Showing the cause rather than asserting it',
                 ['The officers requested a second signatory in writing in '
                  'January and again in February.',
                  'Both requests are attached, and neither was answered by '
                  'me.']],
                ['Keeping the training without pretending it is the fix',
                 ['The refresher training will be delivered by 30 '
                  'September.',
                  'It is not the action that closes this finding, and the '
                  'plan says so.']]]),

 dict(title='An action nobody in the bank can own', tier='B',
      who=['Araxi Boghossian', 'Fadi Khadra'],
      point='An action that depends entirely on a third party is still '
            'owned by somebody in the bank, and what that owner owns is '
            'the chasing, the compensating control and the early warning.',
      situation=['One agreed action requires a change to the screening '
                 'system so that configuration cannot be altered without '
                 'the bank’s written approval. The change can only be made '
                 'by the vendor, in a release the vendor controls, and the '
                 'vendor has already moved the release once.',
                 'Nobody in the bank wants the action in their name, and '
                 'the argument against owning it is a good one: an owner '
                 'who cannot make the thing happen will be held to a date '
                 'they cannot keep. The inspection team has said it will '
                 'not accept a plan in which an action has no owner, and '
                 'the plan is due on Friday.'],
      facts=['Only the vendor can make the change.',
             'The release has already moved once.',
             'The inspection team will not accept an unowned action.',
             'The plan is due on Friday.'],
      question='Whose name goes on the action, and what exactly does that '
               'person own?',
      questions=['Write the row of the plan, with the owner, the date and '
                 'the dependency.',
                 'Set out the three things the owner of this action can '
                 'actually be held to.',
                 'Say in your own words what the bank should put in place '
                 'until the release arrives.'],
      how='In threes. Twelve minutes. One is operations, one treasury, one '
          'holds the plan and refuses any row that has no name, no date or '
          'no evidence line.',
      ask='Name the one thing the owner of this action cannot be held to.',
      words=['the action owner', 'the target date', 'the closure',
             'the remediation plan'],
      language=[['Owning what can be owned',
                 ['The action is mine, and the dependency is stated in the '
                  'row.',
                  'What I own is the chasing, the interim control and '
                  'telling you early.']],
                ['Putting something in place meanwhile',
                 ['Until the release, no configuration change is made '
                  'without my written approval.',
                  'That approval is recorded in the change log, which is '
                  'available to you.']],
                ['Promising the warning rather than the date',
                 ['If the release moves again, you will hear in the week we '
                  'hear.',
                  'I cannot promise July. I can promise that you will '
                  'never learn of a slip from the target date.']]]),

 dict(title='The third time the same finding is raised', tier='C',
      who=['Nour Tannous', 'Ms Rihab Ajami'],
      point='A finding raised for the third time is no longer about the '
            'control; it is about whether anything the bank writes in a '
            'plan is worth reading, and only one kind of answer meets that.',
      situation=['The same finding has now been raised three times: two '
                 'years ago, last year and this year. On both earlier '
                 'occasions it was accepted, an action was agreed, the '
                 'action was closed on evidence, and the control '
                 'subsequently stopped operating again within six months.',
                 'Each closure was honest. In the first year the fix was a '
                 'new form, which was used until the officer who designed '
                 'it moved branch. In the second year it was a monthly '
                 'check by a supervisor who was later given three more '
                 'duties. The team leader has said, politely, that she will '
                 'not accept a third action of the same kind, and that the '
                 'matter is going to the board this time whatever the plan '
                 'says.'],
      facts=['The finding has been raised three times.',
             'Both earlier actions were closed on genuine evidence.',
             'Both fixes depended on one person continuing to do them.',
             'The matter goes to the board this time either way.'],
      question='What do you put in the plan, and what do you say to the '
               'board?',
      questions=['Set out why the two earlier fixes failed, in one sentence '
                 'each, without blaming either person.',
                 'Say in your own words what a fix has to be, if it is to '
                 'survive the person who built it leaving.',
                 'Write the two sentences you say to the board about the '
                 'two closures that were honest and did not hold.'],
      how='In threes. Eighteen minutes. One is compliance, one the '
          'inspection team leader, one holds the two earlier plans and '
          'reads out the closure evidence whenever either side claims '
          'something was never done. The plan holder decides at the end '
          'whether the new action would survive a transfer, and says why.',
      ask='Name the feature that makes a fix independent of one person.',
      words=['the repeat finding', 'the closure', 'the remediation plan',
             'the escalation to the board'],
      language=[['Saying why a fix did not hold, without blame',
                 ['The first fix was a form that was used while its '
                  'designer was in the branch.',
                  'The second was a monthly check by a supervisor who was '
                  'later given three other duties.']],
                ['Describing a fix that survives a transfer',
                 ['The control is now a step in the system that cannot be '
                  'skipped, not a habit of one officer.',
                  'If nobody does it, the next transaction does not '
                  'proceed, and that is the evidence.']],
                ['Reporting honestly to the board',
                 ['Both earlier closures were properly evidenced and both '
                  'controls lapsed within six months.',
                  'That is a governance point, and it is mine rather than '
                  'theirs.']]]),
],
review_intro='Six items. Four are drills and two are the work itself. The '
             'three findings answered in forty seconds each and the plan '
             'rewritten so that it can be closed are what this unit is '
             'for, so give them the time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say why the nearest other term '
             'would have been wrong.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='The thing that tests what the bank does rather than what '
              'its manual says is the ____________ .  →  inspection',
      bank=['the inspection', 'the scope note', 'the observation',
            'the remediation plan', 'the action owner', 'the target date',
            'to concede', 'the closure'],
      bank_head='The eight terms',
      pics=['door', 'openform', 'person', 'calendar'],
      pairs=[['The thing that tests what the bank does rather than what '
              'its manual says is the ____________ .', 'inspection'],
             ['The page that tells you which half of the panic is '
              'unnecessary is the ____________ .', 'scope note'],
             ['The last moment at which a fact can be corrected without a '
              'form is the ____________ .', 'observation'],
             ['The document a follow-up visit reads and nothing else is '
              'the ____________ .', 'remediation plan'],
             ['The person who can be telephoned in August is the '
              '____________ .', 'action owner'],
             ['The promise that is moved early or broken late is the '
              '____________ .', 'target date'],
             ['To buy the right to contest one point, in one sentence, is '
              'to ____________ .', 'concede'],
             ['What is granted against evidence and never against effort '
              'is the ____________ .', 'closure']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the inspection', 'door'), ('the scope note', 'openform'),
           ('the observation', 'speech'), ('the remediation plan',
                                           'notepair'),
           ('the action owner', 'person'), ('the target date', 'calendar'),
           ('to concede', 'balance'), ('the closure', 'tick')], cols=4,
          note='Cover the words and say them from the pictures, with the '
               'article.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase.'),

 dict(title='Four answers, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the one '
             'that concedes, and say what the other one is actually doing.',
      how='Your teacher reads each pair twice, at normal speed. Do not '
          'look at the page while you listen.',
      example='a) We accept the finding.   b) The report is unfair in '
              'tone.  →  a',
      bank=['concedes', 'does something else'],
      bank_head='Which one',
      pics=['tick', 'balance', 'speech', 'calendar'],
      pairs=[['a) We accept the finding. The control was not operating.   '
              'b) The report does not reflect the pressure the team was '
              'under.', 'a'],
             ['a) We accept the finding, however the system was changed '
              'without notice.   b) We accept the finding. Although the '
              'system was changed without notice, the control was ours.',
              'b'],
             ['a) Much of the detail is inaccurate.   b) The date in '
              'paragraph 14 is 12 February, not 12 January.', 'b'],
             ['a) A checklist is being considered.   b) The checklist is '
              'in use from 1 June. Owner: the head of operations.', 'b']],
      fig=F.contrast('CONCEDING, AND NOT CONCEDING',
          'concedes', ['we accept the finding',
                       'although the system changed, the control was '
                       'ours',
                       'the date is 12 February, not 12 January',
                       'in use from 1 June, owner named'],
          'does not', ['the report is unfair in tone',
                       'we accept the finding, however …',
                       'much of the detail is inaccurate',
                       'a checklist is being considered'],
          'four sentences that shorten the list',
          'four sentences that keep it open'),
      fig_cap='Eight sentences about the same four findings. Four of them '
              'take a line off the list.'),

 dict(title='Fact, cause or feeling?', skill='reading', kind='match',
      rubric='Match each sentence with where it belongs, and say what '
             'happens to it if it is put anywhere else.',
      how='Work from the third reading. Say the whole sentence.',
      bank=['the factual accuracy check', 'the management response',
            'inside the action, as the cause', 'nowhere'],
      bank_head='Where it belongs',
      pics=['openform', 'notepair', 'person', 'door'],
      example='the date is February, not January  —  the factual accuracy '
              'check',
      pairs=[['the date is February, not January',
              'the factual accuracy check'],
             ['the sample was forty files, not thirty',
              'the factual accuracy check'],
             ['the cause was the absence of a second signatory',
              'the management response'],
             ['two posts were unfilled from January',
              'inside the action, as the cause'],
             ['the tone of the report is unfair', 'nowhere'],
             ['other banks have the same problem', 'nowhere']],
      fig=F.mini_table('THREE QUESTIONS, ASKED BEFORE YOU WRITE',
          ['Ask', 'Then'],
          [['is it a fact?', 'accuracy check, with the evidence'],
           ['is it a cause?', 'management response, conceded first'],
           ['is it a feeling?', 'it goes home with you'],
           ['is it the circumstances?',
            'inside the action, where it is evidence']],
          highlight=[2]),
      fig_cap='Four questions and four destinations. The third destination '
              'is the one that saves the most time.'),

 dict(title='Four actions, made closeable', skill='grammar', kind='short',
      rubric='Rewrite each action so that it has a thing, a person and a '
             'day, and say which part was missing.',
      how='One line each. Owners are people or posts, never departments. '
          'Days are days, not weeks or months.',
      example='refresher training, HR, Q3  →  Refresher training on the '
              'review policy. Owner: the head of human resources. By 30 '
              'September.',
      bank=['the thing', 'the owner', 'the day', 'the evidence'],
      bank_head='The four parts',
      pics=['openform', 'person', 'calendar', 'tick'],
      pairs=[['a checklist to be introduced, operations, in the second '
              'quarter',
              'A signed daily checklist beside the screen. Owner: the head '
              'of operations. From 1 June'],
             ['approval before configuration changes, IT, July',
              'Written bank approval required before a configuration '
              'change. Owner: the head of operations. By 31 July'],
             ['the eleven files to be looked at, the branch, soon',
              'The eleven files reviewed and the sheets signed. Owner: the '
              'senior relationship officer. By 30 June'],
             ['overdue reviews to be reported, management, regularly',
              'Quarterly report of overdue reviews to the credit '
              'committee. Owner: the head of operations. From 31 July']],
      fig=F.mini_table('FOUR ROWS, BEFORE AND AFTER',
          ['As it arrives', 'What is missing'],
          [['a checklist to be introduced, operations, Q2',
            'a person, and a single day'],
           ['approval before changes, IT, July',
            'a person; IT is nobody'],
           ['the eleven files to be looked at, the branch, soon',
            'a person, a day, and what looked at means'],
           ['overdue reviews reported, management, regularly',
            'a person, a day, and to whom']],
          highlight=[1]),
      fig_cap='Four rows as they usually arrive. In each one the same two '
              'columns are empty.'),

 dict(title='Forty seconds, three findings', skill='speaking',
      rubric='In pairs, answer the three findings from the second case in '
             'forty seconds each: concede, qualify, add one fact, name the '
             'fix with its owner and day.',
      how='Forty seconds each, timed. Your partner stops you at forty and '
          'says which of the four moves was missing. Swap.',
      model=[['Rihab', 'The periodic review was not performed on eleven '
                       'files, through insufficient awareness of the '
                       'policy.'],
             ['Nour', 'We accept the finding. The eleven reviews were not '
                      'performed.'],
             ['Rihab', 'And on the cause?'],
             ['Nour', 'We would add that the cause was the absence of a '
                      'second signatory rather than a lack of awareness.'],
             ['Rihab', 'Evidence for that?'],
             ['Nour', 'Two written requests, January and February, '
                      'attached.'],
             ['Rihab', 'The fix?'],
             ['Nour', 'A second signatory rostered daily from 1 June. '
                      'Owner: the head of operations.']],
      fig=F.step_sequence('FORTY SECONDS, IN ORDER',
          ['concede the finding in one sentence',
           'qualify with while or although, if you need to',
           'add one fact, and say what evidences it',
           'correct the cause, if the cause is wrong',
           'name the fix, its owner and its day',
           'say what prevents a repeat',
           'stop'],
          stop_points=[1, 7],
          note='Two stop points: the concession, which must come first, '
               'and the stopping, which most people never reach.'),
      fig_cap='Seven steps in forty seconds. The last one is a skill in '
              'itself.',
      checklist=['I conceded in the first sentence.',
                 'I corrected the cause and not the finding.',
                 'I named the evidence for my added fact.',
                 'The fix had a thing, a person and a day.',
                 'I stopped when the moves were done.']),

 dict(title='The plan, in twenty minutes', skill='writing',
      rubric='Write a six-action remediation plan for three findings of '
             'your own: each action a thing, a person, a day and an '
             'evidence line, with any dependency named and the rule about '
             'a moving date at the foot.',
      how='Twenty minutes. Then exchange, and mark each other by asking of '
          'every row: could a stranger close this in November without '
          'telephoning anybody?',
      model=['1  The eleven files reviewed and the sheets signed  ·  '
             'owner: the senior relationship officer  ·  by 30 June  ·  '
             'evidence: the eleven signed sheets.',
             '2  A second signatory appointed and rostered daily  ·  '
             'owner: the head of operations  ·  by 1 June  ·  evidence: '
             'the rota and four weeks of counter-signed sheets.',
             '3  Signed daily sheet beside the screening terminal  ·  '
             'owner: the head of operations  ·  from 1 June  ·  evidence: '
             'one complete month of sheets.',
             '4  Written bank approval before any configuration change  ·  '
             'owner: the head of operations  ·  by 31 July  ·  dependent '
             'on the vendor’s July release  ·  evidence: the configured '
             'requirement and one month of log entries.',
             '5  Review calendar produced centrally  ·  owner: the head of '
             'operations  ·  from 1 June  ·  evidence: the first central '
             'calendar and the overdue list it produces.',
             '6  Quarterly report of overdue reviews to the credit '
             'committee  ·  owner: the head of operations  ·  from 31 '
             'July  ·  evidence: the report in the committee minutes.',
             'Any date that is going to move will be reported in the week '
             'the bank knows, with the revised date and the reason.'],
      fig=F.mini_table('WHAT A STRANGER IN NOVEMBER NEEDS',
          ['They read', 'They need to find'],
          [['the thing', 'something that either happened or did not'],
           ['the owner', 'a person they can telephone'],
           ['the day', 'one date, not a quarter'],
           ['the evidence line', 'the document they should ask for'],
           ['the dependency', 'why this one was always the risky one']],
          highlight=[3]),
      fig_cap='Five columns, one reader, and they have never met you.',
      checklist=['Every row has a thing, a person, a day and an evidence '
                 'line.',
                 'No owner is a department.',
                 'No date is a week, a quarter or a month.',
                 'At least one action prevents a repeat rather than '
                 'correcting the past.',
                 'The rule about a moving date is written at the foot.']),
],
phrase_note='Four groups. The first two are the unit; the last two are '
            'what you say when a cause is wrongly described and when a '
            'date is going to move.',
phrases=[['Conceding, and adding',
          ['We accept the finding.',
           'We accept that the control was not evidenced; we would add '
           'that it was performed.',
           'While the control failed in March, it was reinstated on 2 '
           'April.',
           'Although the system was changed without notice, the control '
           'was ours to maintain.']],
         ['Correcting a fact',
          ['The date in paragraph 14 is 12 February, not 12 January.',
           'That is an accuracy point rather than a disagreement with the '
           'finding.',
           'The change record and the ticket are attached.']],
         ['When the cause is wrong',
          ['We accept the finding. The eleven reviews were not performed.',
           'We would add that the cause was the absence of a second '
           'signatory rather than a lack of awareness of the policy.',
           'The action addresses that cause, and the training is '
           'additional to it.']],
         ['When a date is going to move',
          ['The target date is revised from 31 July to 30 September.',
           'We were notified on 11 June and are writing in the same week.',
           'In the meantime a manual approval step is in place, recorded '
           'in the change log.']]],
phrase_fig_title='THIRTEEN SENTENCES',
phrase_fig_cap='Thirteen sentences. The last group is the one that decides '
               'whether anybody believes the other twelve.',

fluency=dict(title='An inspection in sixty seconds',
    rubric='Say the whole discipline aloud: what an inspection tests, what '
           'a response contains, the three destinations of an objection, '
           'and what an action must have.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All four frames every time.',
    point='You can state the whole discipline at the speed of a briefing '
          'given on the way into an exit meeting.',
    content=['An inspection tests what the bank does, not what its manual '
             'says it does.',
             'Concede in the first sentence, qualify with while or '
             'although, and add at most one fact.',
             'A fact goes to the accuracy check with evidence; a cause '
             'goes to the response; a feeling goes home with you.',
             'An action is a thing, one named person, a single day and the '
             'evidence it will offer.',
             'A date is moved in the week you know, with the reason, and '
             'never at the target date itself.',
             'Closure is granted against evidence, so the evidence is '
             'gathered while the work is done.'],
    words=['the inspection', 'the observation', 'the remediation plan',
           'the action owner', 'the target date', 'the closure'],
    icons=['door', 'notepair', 'person', 'calendar'],
    ask='Which of the six lines fell out first when you had only sixty '
        'seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='THE VISIT, AND THE FINDING, ON ONE PAGE',
end_fig_steps=['Read the scope note twice. Half the panic in an inspection '
               'is about things that are outside it.',
               'Concede in one sentence. The two findings you accept at '
               'once buy the standing to contest the third.',
               'Qualify with while or although, never with however. Add at '
               'most one fact, and say what evidences it.',
               'A fact goes to the accuracy check. A cause goes to the '
               'response. The circumstances go inside the action. A '
               'feeling goes home.',
               'An action is a thing, one named person, a single day and '
               'the evidence it will offer. Two of the four is a wish.',
               'A date is moved in the week you know. Early is management; '
               'late is a finding.',
               'One action in six should prevent a repeat rather than '
               'correct the past, or you will be inspected on the same '
               'subject.'],
end_fig_cap='The whole of Unit 5 on one page.',
end_fig_note='Seven lines. The second shortens the meeting and the sixth '
             'decides how the next three years of your plans are read.',
p10_ask='Which of the seven lines would change the next report your own '
        'bank answers?',
p10_recap=['You can accept a finding in one sentence and move straight to '
           'the fix.',
           'You can correct a fact in the accuracy check and a cause in '
           'the response, and tell the two apart before you write.',
           'You can write an action somebody can close, move a date before '
           'it slips, and ask for closure on evidence alone.'],
)
