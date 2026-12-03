# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=6,
level='B2.2',
allow=['milestone', 'dependency', 'resourcing', 'workstream', 'slippage',
       'cleft'],
title='The Programme, to the Board',
strap='CEFR B2.2  ·  Grammar: cleft sentences and emphasis  ·  Ten minutes '
      'with a board is not a short meeting; it is a different document, '
      'and the ask goes first and last',
threads={'domain': ['the programme', 'the milestone', 'the dependency'],
         'function': ['opening and closing with the ask',
                      'naming a dependency and whose it is',
                      'answering what happens if we do nothing']},
can_do=['open with the ask and close with the ask',
        'name a dependency and say whose it is',
        'present five milestones in ninety seconds',
        'answer the question what happens if we do nothing',
        'distinguish what the board approved from what it only noted'],
recycles='Unit 5, where an inspection produced a remediation plan. Several '
         'of those actions are now one programme, and the board has ten '
         'minutes for it.',
prepares='Unit 7, where the same programme is explained to people outside '
         'the bank, after something has gone wrong.',

warm=['A board has ten minutes for your programme. What is the first '
      'sentence?',
      'A milestone depends on another department that has not agreed to '
      'anything. Whose problem is that, on the page?',
      'A board notes something rather than approving it. What exactly is '
      'the difference, six months later?'],
warm_fig=F.step_sequence('TEN MINUTES, IN ORDER',
    ['the ask, in one sentence, before anything else',
     'where the programme is now, in two sentences',
     'five milestones, with the one that is at risk named',
     'three dependencies, each with the body that owns it',
     'what happens if the board does nothing today',
     'the ask again, in the same words as the first sentence',
     'questions, with the pack open at the page that answers each'],
    stop_points=[1, 6],
    note='Two stop points, and they are the same sentence. A board that '
         'hears the ask first can listen to the middle; a board that waits '
         'for it cannot.'),
warm_fig_cap='Seven steps in ten minutes. The first and the sixth are '
             'identical, and that is deliberate.',
warm_fig_alt='A board briefing is not a shorter version of the programme '
             'report. It is a decision, with just enough around it.',
warm_fig2=F.icon_cards('FIVE WORDS OF A PROGRAMME',
    [('the programme', 'orgchart'), ('the milestone', 'calendar'),
     ('the dependency', 'escalladder'), ('the one-pager', 'openform'),
     ('the ask', 'speech')], cols=5,
    note='Five words. By the end of this unit you can write a one-pager '
         'and present it to people who will interrupt you.'),
warm_fig2_cap='The words of ten minutes that decide eighteen months.',

preview_intro='Eight terms carry this unit. Read each one aloud and then '
              'the example. Seven of them are nouns, and the eighth is the '
              'verb everything else exists to make possible.',
set=[
 dict(term='the programme', pos='noun', thread='domain',
      definition='a set of related projects run together towards one '
                 'outcome, with one governance and one sponsor',
      example='A programme is not a large project; it is several projects '
              'that would fail separately.',
      collocation='to run a programme  ·  the programme board',
      recycle=[6, 10]),
 dict(term='the milestone', pos='noun', thread='domain',
      definition='a dated point at which something is either finished or '
                 'visibly not finished',
      example='A milestone that cannot be failed is not a milestone; it is '
              'a date in a diary.',
      collocation='to hit a milestone  ·  to miss one', recycle=[7]),
 dict(term='the dependency', pos='noun', thread='domain',
      definition='something the programme needs that the programme does '
                 'not control',
      example='Every dependency has an owner outside the programme, and '
              'naming that owner is half the work.',
      collocation='an external dependency  ·  to clear a dependency',
      recycle=[7, 9]),
 dict(term='the resourcing', pos='noun', thread='domain',
      definition='the people and money the programme has been given, as '
                 'distinct from what it asked for',
      example='Resourcing is stated as what was given, because a programme '
              'reporting what it asked for is reporting a grievance.',
      collocation='the agreed resourcing  ·  to re-resource',
      recycle=[9]),
 dict(term='the governance', pos='noun', thread='function',
      definition='who decides what about the programme, and at which '
                 'meeting',
      example='Good governance is boring and short: four names, three '
              'meetings, and one body that may change the scope.',
      collocation='the governance structure  ·  light governance',
      recycle=[10]),
 dict(term='to brief', pos='verb', thread='function',
      definition='to give somebody exactly what they need to decide, and '
                 'nothing else',
      example='To brief is not to inform: a briefing is shaped by the '
              'decision at the end of it.',
      collocation='to brief the board  ·  a verbal briefing',
      recycle=[9, 10]),
 dict(term='the one-pager', pos='noun', thread='function',
      definition='one page carrying the ask, the milestones, the '
                 'dependencies and the risk',
      example='A one-pager is one page: the discipline is the page, and the '
              'page is the discipline.',
      collocation='to write a one-pager  ·  the one-pager behind the pack',
      recycle=[10]),
 dict(term='the ask', pos='noun', thread='function',
      definition='the single decision the programme wants from this '
                 'meeting, in the words of the resolution',
      example='The ask is written before the briefing is written, because '
              'everything else is chosen to support it.',
      collocation='the ask of the board  ·  to restate the ask',
      recycle=[7, 10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A PROGRAMME',
    [('the programme', 'projects that would fail separately'),
     ('the milestone', 'a date something can be failed on'),
     ('the dependency', 'what you need and do not control'),
     ('the resourcing', 'what you were given, not what you asked for'),
     ('the governance', 'who decides what, at which meeting'),
     ('to brief', 'to give exactly what is needed to decide'),
     ('the one-pager', 'the ask, the milestones, the risk, one page'),
     ('the ask', 'the one decision wanted from this meeting')]),
set_fig_title='THE EIGHT WORDS OF A PROGRAMME',
set_fig_cap='One programme, five milestones, three dependencies, one ask. '
            'Everything on the page is there to serve the last of those.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud, with the article.',
    pairs=[['the programme', 'projects that would fail separately'],
           ['the milestone', 'a date something can be failed on'],
           ['the dependency', 'what you need and do not control'],
           ['the governance', 'who decides what, at which meeting'],
           ['the one-pager', 'the ask, the milestones and the risk, on one '
                             'page'],
           ['the ask', 'the one decision wanted from this meeting']]),
p1_ask='Which of the eight is written first, although it is heard last?',
p1_icons=['orgchart', 'calendar', 'escalladder', 'speech'],
p1_recap=['A programme has milestones it can fail on and dependencies it '
          'does not control, and both are named on the page.',
          'The ask is the one decision wanted today. It is written first, '
          'said first, and said again at the end in the same words.'],

receptive=[
 dict(term='the steering group',
      definition='the body that meets monthly to unblock the programme and '
                 'hold its sponsor to account',
      example='A steering group that only receives reports is a meeting; '
              'one that clears dependencies is governance.'),
 dict(term='the workstream',
      definition='one strand of a programme, with its own lead and its own '
                 'milestones',
      example='Three workstreams and a lead for each is usually enough; '
              'nine is a sign that nobody has chosen.'),
 dict(term='the critical path',
      definition='the chain of tasks whose delay delays the whole '
                 'programme',
      example='If you cannot say what is on the critical path, every '
              'slippage will come as a surprise.'),
 dict(term='the slippage',
      definition='the amount by which something is later than its plan',
      example='Slippage is reported in weeks against a named milestone, '
              'never as behind schedule.'),
 dict(term='the contingency',
      definition='time or money set aside for what has not yet gone wrong',
      example='Contingency spent in the first quarter was not contingency; '
              'it was an underestimate.'),
 dict(term='the sponsor',
      definition='the senior person accountable for the programme '
                 'delivering its benefit',
      example='A sponsor who cannot clear a dependency is not a sponsor; '
              'they are an interested spectator.'),
 dict(term='the pack',
      definition='the set of papers sent to a board or committee for one '
                 'meeting',
      example='A pack of ninety pages will be read by nobody; a pack of '
              'twelve will be read by everybody.'),
 dict(term='the pre-read',
      definition='the papers circulated in advance so that the meeting is '
                 'spent deciding',
      example='A pre-read sent the night before has been circulated and '
              'not read, which is not the same thing.'),
 dict(term='the decision log',
      definition='the running record of what each meeting approved, noted '
                 'or deferred',
      example='The decision log is the only document that can tell you, in '
              'a year, what the board actually agreed to.'),
 dict(term='the sign-off gate',
      definition='a point at which the programme may not proceed without a '
                 'named approval',
      example='A gate with no named approver is a milestone wearing a '
              'different word.'),
],
p2_ask='Which three of these ten tell you whether a programme is in '
       'trouble?',
p2_recap=['Eight terms you can now use, from the programme to the ask.',
          'Ten more you can recognise, from the steering group to the '
          'sign-off gate.'],

g_point='cleft sentences and emphasis: what the board is being asked to '
        'approve is …',
g_source='Barada Bank, board secretariat, guidance on briefings',
g_rule=['A cleft sentence moves the important part of a sentence to the '
        'end, where a listener keeps it: what the board is being asked to '
        'approve is the funding for phase two.',
        'Use it for the ask, where it stops the sentence drifting: not we '
        'would like to discuss funding, but what we are asking for today '
        'is one decision on funding.',
        'It is … that … puts the weight on one element: it is the '
        'dependency on the core system team that puts milestone three at '
        'risk.',
        'All that is decided today is … limits the decision deliberately, '
        'which boards trust: all that is decided today is whether phase '
        'two begins in April.',
        'What a cleft must never do is hide an actor. What went wrong was '
        'the scheduling tells a board nothing; what we got wrong was the '
        'sequence of the two releases tells them something.'],
g_fig=('THE SAME ASK, TWICE', 'WITH THE WEIGHT AT THE END',
       ['What the board is being asked to approve is the funding for phase '
        'two.',
        'All that is decided today is whether phase two begins in April.',
        'It is the core system release that puts milestone three at risk.',
        'What we got wrong was the order of the two releases.'],
       'WITH THE WEIGHT NOWHERE',
       ['We would like to discuss the funding position for phase two.',
        'There are a number of matters for the board to consider today.',
        'Milestone three is at risk for a variety of reasons.',
        'Some sequencing issues have been experienced.'],
       'four sentences a board can vote on',
       'four sentences a board will ask you to repeat'),
g_fig_cap='The left column ends on the thing that matters. The right '
          'column ends on nothing, and has to be said again.',
g_mnemonic_title='WHAT WE ARE ASKING IS · IT IS … THAT · ALL THAT IS '
                 'DECIDED IS · WHAT WE GOT WRONG WAS',
g_mnemonic=[('What the board is asked to approve is …',
             'the ask, with the weight at the end',
             'What the board is asked to approve is the funding for phase '
             'two.', 'speech'),
            ('It is … that …', 'one element, singled out',
             'It is the core system release that puts milestone three at '
             'risk.', 'escalladder'),
            ('All that is decided today is …', 'the decision, deliberately '
                                               'narrowed',
             'All that is decided today is whether phase two begins in '
             'April.', 'balance'),
            ('What we got wrong was …', 'a cleft with an actor still in it',
             'What we got wrong was the order of the two releases.',
             'tick')],
g_mnemonic_cap='Four frames. The first is the ask, the second is the risk, '
               'the third is the scope of today, and the fourth is how a '
               'cleft stays honest.',
g_mnemonic_note='The ask, first and last. A cleft puts the weight at the '
                'end of the sentence, and the one thing it must never do '
                'is lose the person who did it.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing words, and say why the weight '
                         'belongs where the cleft puts it.',
      example='____________ the board is being asked to approve is the '
              'funding.  →  What',
      how='Ask what the sentence is for: the ask, the risk, the limit of '
          'today, or an admission.',
      pairs=[['____________ the board is being asked to approve is the '
              'funding.', 'What'],
             ['____________ is the core system release that puts milestone '
              'three at risk.', 'It'],
             ['____________ that is decided today is whether phase two '
              'begins in April.', 'All'],
             ['____________ we got wrong was the order of the two '
              'releases.', 'What'],
             ['What we need from the board ____________ one decision, not '
              'a discussion.', 'is'],
             ['It is the resourcing, and not the plan, ____________ has '
              'changed.', 'that']]),
 dict(kind='short', rubric='Rewrite each sentence so that the important '
                           'part arrives at the end, and say what you '
                           'moved.',
      example='We would like to discuss the funding for phase two.  →  '
              'What the board is being asked to approve is the funding for '
              'phase two.',
      how='Use one of the four frames. Keep the actor in the sentence '
          'wherever there is one.',
      pairs=[['We would like to discuss the funding for phase two.',
              'What the board is being asked to approve is the funding for '
              'phase two'],
             ['Milestone three is at risk for a variety of reasons.',
              'It is the core system release that puts milestone three at '
              'risk'],
             ['There are several matters for the board today.',
              'All that is decided today is whether phase two begins in '
              'April'],
             ['Some sequencing issues have been experienced.',
              'What we got wrong was the order of the two releases']]),
 dict(kind='choice', rubric='Choose the sentence a board can act on, and '
                            'say what the other one leaves out.',
      example='a) What we are asking for is one decision on funding.   b) '
              'We would like to raise the funding question.  →  a',
      pairs=[['a) What we are asking for is one decision on funding.   b) '
              'We would like to raise the funding question.', 'a'],
             ['a) Delays have occurred in the second workstream.   b) What '
              'has slipped is the second workstream, by four weeks.',
              'b'],
             ['a) It is the core system team whose agreement we do not yet '
              'have.   b) There are some dependencies outstanding.', 'a'],
             ['a) Mistakes were made in the sequencing.   b) What we got '
              'wrong was the order of the two releases.', 'b']]),
 dict(kind='gap', rubric='Write the missing word, and say what the sentence '
                         'would conceal without it.',
      example='What we got wrong was the ____________ of the two '
              'releases.  →  order',
      pairs=[['What we got wrong was the ____________ of the two '
              'releases.', 'order'],
             ['It is the core system ____________ whose agreement we do '
              'not have.', 'team'],
             ['What has slipped is the second workstream, by four '
              '____________ .', 'weeks'],
             ['All that is decided today is ____________ phase two begins '
              'in April.', 'whether'],
             ['What the board approved was the funding; what it '
              '____________ was the revised date.', 'noted'],
             ['It is the resourcing that has changed, and not the '
              '____________ .', 'plan']]),
],
p3_ask='Which of the four frames would most change the last briefing you '
       'gave or heard?',
p3_icons=['speech', 'escalladder', 'balance', 'tick'],
p3_recap=['A cleft puts the weight at the end of the sentence, where a '
          'listener keeps it.',
          'Four frames: what we are asking is, it is … that, all that is '
          'decided today is, and what we got wrong was.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The one decision wanted from this meeting is the '
              '____________ .  →  ask',
      how='The eight terms are on the preview page.',
      pairs=[['Projects that would fail separately, run together, are a '
              '____________ .', 'programme'],
             ['A dated point at which something is either done or visibly '
              'not done is a ____________ .', 'milestone'],
             ['Something you need and do not control is a ____________ .',
              'dependency'],
             ['What you were given, rather than what you asked for, is the '
              '____________ .', 'resourcing'],
             ['Who decides what, and at which meeting, is the '
              '____________ .', 'governance'],
             ['To give somebody exactly what they need to decide is to '
              '____________ .', 'brief'],
             ['The ask, the milestones and the risk on a single page make '
              'the ____________ .', 'one-pager'],
             ['The one decision wanted from this meeting is the '
              '____________ .', 'ask']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='the steering group / the sponsor / the board / the critical '
              'path  —  the critical path is not a body',
      pairs=[['the steering group / the sponsor / the board / the critical '
              'path', 'the critical path'],
             ['the milestone / the sign-off gate / the slippage / the '
              'decision log', 'the decision log'],
             ['the pack / the pre-read / the one-pager / the contingency',
              'the contingency'],
             ['the workstream / the dependency / the critical path / the '
              'uptake', 'the uptake']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to ____________ a milestone  →  hit',
      pairs=[['to ____________ a milestone', 'hit'],
             ['to ____________ a dependency', 'clear'],
             ['to ____________ the board', 'brief'],
             ['to ____________ the ask', 'restate'],
             ['____________ the critical path', 'on'],
             ['to ____________ scope', 'change']]),
 dict(kind='short', rubric='Answer about your own bank, in a few words, and '
                           'say in your own words what you would change.',
      example='Who sponsors the largest programme where you work?  (your '
              'own answer)',
      how='Answer about a programme your own bank is actually running. '
          'Nobody marks this one.',
      pairs=[['What is the largest programme running where you work?',
              'your own answer'],
             ['Who is its sponsor, and when did they last clear a '
              'dependency?', 'your own answer'],
             ['How long is the pack for your board or committee?',
              'your own answer'],
             ['When did a board last tell you what it had only noted?',
              'your own answer']]),
 dict(kind='match', rubric='Match each item on the one-pager with the '
                           'question it answers.',
      how='Say the whole sentence, not only the word.',
      example='the ask  —  what do you want from us today',
      pairs=[['the ask', 'what do you want from us today'],
             ['the five milestones', 'when will we know whether this is '
                                     'working'],
             ['the three dependencies', 'what could stop it that you do '
                                        'not control'],
             ['the resourcing', 'what have we already given you'],
             ['the do-nothing line', 'what happens if we decide nothing'],
             ['the governance', 'who will tell us when it goes wrong']]),
],
p4_ask='Which of these six questions does your own pack answer worst?',
p4_recap=['Eight terms you can use on a one-pager, and ten you can '
          'recognise in somebody else’s pack.',
          'Every line of a one-pager answers a question a board would '
          'otherwise have to ask out loud.'],
listen_intro='Three recordings. The first is ten minutes with a board, '
             'done to time. The second is the same material with the ask '
             'arriving at minute nine. The third is a non-executive asking '
             'the one question the pack does not answer.',
listening=[
 dict(title='Ten minutes, to time', genre='board briefing',
      speakers=['Lina Haffar', 'Dr Samar Kheir'],
      what='a deputy general manager briefing the board on a programme in '
           'ten minutes, with the ask in the first sentence and the same '
           'words again at the end',
      point='A board that hears the ask first can listen to the middle; '
            'everything in the ten minutes is chosen to support one '
            'sentence.',
      conv_lines=[['L', 'What the board is being asked to approve is the '
                        'funding for phase two.'],
                  ['R', 'Thank you. Where are we now?'],
                  ['L', 'Three milestones hit, one at risk, one not yet '
                        'due.'],
                  ['R', 'Which one is at risk, and from what?'],
                  ['L', 'Milestone three, from the core system release, '
                        'which is not ours.'],
                  ['R', 'And if we decide nothing today?']],
      conv_note='Five sentences and the board knows the ask, the state, '
                'the risk, whose the risk is and what inaction costs.',
      conv_cap='Ten minutes is enough for a decision. It is not enough for '
               'a history of the programme.',
      fig=F.step_sequence('TEN MINUTES, AS IT HAPPENED',
          ['the ask, in one sentence, at the start',
           'where the programme is, in two sentences',
           'five milestones, with the one at risk named',
           'three dependencies, each with the body that owns it',
           'what happens if the board decides nothing today',
           'the ask again, word for word',
           'questions, answered from the page that carries the answer'],
          stop_points=[1, 6],
          note='Two stop points, and they are the same sentence twice. '
               'Between them the board is listening rather than waiting.'),
      fig_cap='Seven steps, ten minutes, one sentence said twice.',
      script=[['Lina', 'What the board is being asked to approve is the '
                       'funding for phase two.'],
              ['Samar', 'How much, and until when?'],
              ['Lina', 'The figure at paragraph 4, to the end of next '
                       'year.'],
              ['Samar', 'Good. Where is the programme now?'],
              ['Lina', 'Three milestones hit on time, one at risk, one not '
                       'yet due.'],
              ['Samar', 'Name the five.'],
              ['Lina', 'Customer data cleaned; branch pilot live; staff '
                       'trained; screening integrated; reporting '
                       'automated.'],
              ['Samar', 'Which is at risk?'],
              ['Lina', 'The fourth. Screening integration, in October.'],
              ['Samar', 'At risk from what?'],
              ['Lina', 'It is the core system release that puts it at '
                       'risk.'],
              ['Samar', 'Whose release?'],
              ['Lina', 'Not ours. The vendor’s, scheduled for July.'],
              ['Samar', 'Scheduled once, or twice?'],
              ['Lina', 'Twice. It was March.'],
              ['Samar', 'Then say so in the pack next time, with both '
                        'dates.'],
              ['Lina', 'It is in the dependency table. I should have said '
                       'it aloud.'],
              ['Samar', 'The other dependencies?'],
              ['Lina', 'Two. The core system team, and the branch rota for '
                       'the pilot.'],
              ['Samar', 'Who owns each?'],
              ['Lina', 'The head of information technology, and the '
                       'regional manager.'],
              ['Samar', 'Have they agreed?'],
              ['Lina', 'The rota yes, in writing. The system team has not '
                       'answered.'],
              ['Samar', 'Since when?'],
              ['Lina', 'Since 11 May.'],
              ['Samar', 'That is six weeks. What have you done about it?'],
              ['Lina', 'Asked twice, and raised it at the steering group.'],
              ['Samar', 'Then the board should clear it today, not you.'],
              ['Lina', 'I would be grateful. It is the one thing I cannot '
                       'do.'],
              ['Samar', 'Resourcing?'],
              ['Lina', 'Four people and the budget you approved in '
                       'January. Unchanged.'],
              ['Samar', 'And what happens if we decide nothing today?'],
              ['Lina', 'Phase two does not begin in April and the pilot '
                       'branches go back to the old process.'],
              ['Samar', 'For how long?'],
              ['Lina', 'Until the next board, which is September.'],
              ['Samar', 'What does that cost?'],
              ['Lina', 'Five months of two processes in eleven branches.'],
              ['Samar', 'Say that sentence in the pack. It is the strongest '
                        'one you have.'],
              ['Lina', 'It is at paragraph 9. It should be at paragraph 1.'],
              ['Samar', 'It should. Anything the board needs to note '
                        'rather than approve?'],
              ['Lina', 'One. The October milestone may move to December.'],
              ['Samar', 'Noted, and minuted as noted, not approved.'],
              ['Lina', 'Understood. Then the ask again.'],
              ['Samar', 'Please.'],
              ['Lina', 'What the board is being asked to approve is the '
                       'funding for phase two, at paragraph 4, to the end '
                       'of next year.'],
              ['Samar', 'One moment. Is the resolution on the agenda in '
                        'those words?'],
              ['Lina', 'It is. I drafted it from the ask and not from the '
                       'programme.'],
              ['Samar', 'Good. The last three packs did the opposite.'],
              ['Lina', 'I know. Two of them came back.'],
              ['Samar', 'What else are you not asking for?'],
              ['Lina', 'The revised plan, the October date, and the annex '
                       '2 choice.'],
              ['Samar', 'Say that on the page as well.'],
              ['Lina', 'It is on the page, under what the board is not '
                       'being asked for.'],
              ['Samar', 'I missed it. Which paragraph?'],
              ['Lina', 'Between the dependencies and the resourcing.'],
              ['Samar', 'Move it above the milestones next time.'],
              ['Lina', 'Above the milestones. Noted.'],
              ['Samar', 'Nine minutes. Does anybody want the resolution '
                        'amended?']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['What should the first sentence of a board briefing be?',
                 'Why would a board want to hear the ask twice?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say why the '
                 'speaker chose it.',
          example='It is the core system ____________ that puts it at '
                  'risk.  →  release',
          pairs=[['It is the core system ____________ that puts it at '
                  'risk.', 'release'],
                 ['The system team has not ____________ .', 'answered'],
                 ['Then the board should ____________ it today, not you.',
                  'clear'],
                 ['Five months of two processes in ____________ branches.',
                  'eleven'],
                 ['Noted, and minuted as noted, not ____________ .',
                  'approved'],
                 ['It is at paragraph 9. It should be at paragraph '
                  '____________ .', '1']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='What is the ask?  (the funding for phase two)',
          pairs=[['What is the ask, and until when?',
                  'the funding for phase two, to the end of next year'],
                 ['Which dependency has the board been asked to clear?',
                  'the core system team, which has not answered since 11 '
                  'May'],
                 ['What happens if the board decides nothing?',
                  'phase two does not begin in April and eleven branches '
                  'run two processes'],
                 ['What was noted rather than approved?',
                  'that the October milestone may move to December']])}),

 dict(title='The same material, the ask at minute nine',
      genre='mistimed briefing',
      speakers=['Mazen Dib', 'Dr Samar Kheir'],
      what='the same programme briefed from the beginning of the story '
           'instead of the end, with the ask arriving when the board has '
           'already decided what the meeting is about',
      point='A board that does not know what it is being asked spends the '
            'briefing guessing, and by the time the ask arrives it has '
            'formed a view of something else.',
      conv_lines=[['L', 'If I may, a little background on how we got '
                        'here.'],
                  ['R', 'How long is the background?'],
                  ['L', 'Two minutes. It explains the sequencing.'],
                  ['R', 'What are you asking us to decide?'],
                  ['L', 'I will come to that.'],
                  ['R', 'Come to it now, and then give me the '
                        'background.']],
      conv_note='Nothing here is untrue or badly meant. The order alone '
                'costs the programme its decision.',
      conv_cap='The same ten minutes, in the wrong order, and the board '
               'leaves having noted something instead of approving it.',
      fig=F.contrast('TWO BRIEFINGS, SAME PROGRAMME',
          'ask first', ['the board knows what it is for',
                        'the middle is evidence',
                        'questions arrive at the risk',
                        'a decision is taken'],
          'ask at minute nine', ['the board guesses what it is for',
                                 'the middle sounds like justification',
                                 'questions arrive at the history',
                                 'the item is noted and comes back'],
          'nine minutes and an approval',
          'eleven minutes and a date in September'),
      fig_cap='The difference is not the content. It is which sentence '
              'arrives first.',
      script=[['Mazen', 'If I may, some background on how the programme '
                        'reached this point.'],
              ['Samar', 'How long?'],
              ['Mazen', 'Two or three minutes. The sequencing matters.'],
              ['Samar', 'What are you asking the board to decide?'],
              ['Mazen', 'I will come to that at the end.'],
              ['Samar', 'Give me one sentence now.'],
              ['Mazen', 'It is about the funding position, broadly.'],
              ['Samar', 'Broadly is not a decision. Carry on.'],
              ['Mazen', 'In January the original plan had four '
                        'workstreams.'],
              ['Samar', 'How many has it now?'],
              ['Mazen', 'Three. We merged two of them.'],
              ['Samar', 'Was that the board’s decision or yours?'],
              ['Mazen', 'The steering group’s, in February.'],
              ['Samar', 'Then that is governance, and we will come back to '
                        'it.'],
              ['Mazen', 'The merger created a dependency on the core '
                        'system team.'],
              ['Samar', 'Created, or revealed?'],
              ['Mazen', 'Revealed, I think, in fairness.'],
              ['Samar', 'Which milestone does it threaten?'],
              ['Mazen', 'The October one. The screening integration.'],
              ['Samar', 'By how much?'],
              ['Mazen', 'Possibly to December. It depends on the release.'],
              ['Samar', 'Whose release?'],
              ['Mazen', 'The vendor’s. It has moved once already.'],
              ['Samar', 'We are six minutes in. What is the ask?'],
              ['Mazen', 'There are really two things we would like to '
                        'discuss.'],
              ['Samar', 'A discussion is not an ask.'],
              ['Mazen', 'The funding for phase two, and the dependency.'],
              ['Samar', 'Which of them needs a decision today?'],
              ['Mazen', 'The funding, strictly.'],
              ['Samar', 'How much, and until when?'],
              ['Mazen', 'The figure is in the pack. Page six, I think.'],
              ['Samar', 'Find it for me.'],
              ['Mazen', 'Page six, paragraph 14.'],
              ['Samar', 'Does the resolution on the agenda match that '
                        'paragraph?'],
              ['Mazen', 'The resolution says the board approves the '
                        'programme’s continuation.'],
              ['Samar', 'That is not the same thing at all.'],
              ['Mazen', 'No. It is wider.'],
              ['Samar', 'It is much wider, and I will not vote for it as '
                        'written.'],
              ['Mazen', 'Could we amend it in the room?'],
              ['Samar', 'We could. Read me what you would like it to say.'],
              ['Mazen', 'I would need a moment to draft it.'],
              ['Samar', 'Then the item is noted today and taken properly '
                        'next time.'],
              ['Mazen', 'That puts phase two back to September.'],
              ['Samar', 'It does, and you have just told me what the cost '
                        'of that is.'],
              ['Mazen', 'Two processes in eleven branches for five '
                        'months.'],
              ['Mazen', 'May I ask what I should have done?'],
              ['Samar', 'Opened with the funding ask, in the words of the '
                        'resolution.'],
              ['Mazen', 'And the background?'],
              ['Samar', 'Offered at the end, if anybody wanted it. Nobody '
                        'ever does.'],
              ['Mazen', 'The sequencing genuinely explains the delay.'],
              ['Samar', 'It genuinely does, and it is not the decision.'],
              ['Mazen', 'So the board does not need to understand it.'],
              ['Samar', 'The board needs it to be in the pack and not in '
                        'the ten minutes.'],
              ['Mazen', 'Then what are the ten minutes for?'],
              ['Samar', 'For the four things only we can give you.'],
              ['Mazen', 'Which are?'],
              ['Samar', 'A decision, a dependency cleared, a choice '
                        'brought forward, and a date.'],
              ['Mazen', 'None of which I asked for today.'],
              ['Samar', 'None of which you asked for today.'],
              ['Mazen', 'I will redraft the resolution and come back in '
                        'September.'],
              ['Samar', 'Come back in August. September costs you the '
                        'April start.'],
              ['Mazen', 'There is no August meeting.'],
              ['Samar', 'There is if the chair calls one, and he will for '
                        'a one-page ask.'],
              ['Samar', 'That sentence, nine minutes ago, would have '
                        'bought you the decision.']],
      pre=dict(rubric='Before you listen, answer from the first '
                      'recording.',
          how='Two sentences each, in pairs. Then listen and compare.',
          items=['What does a board do while it waits for the ask?',
                 'Which sentence would you have moved to the front?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say what it '
                 'costs the programme.',
          example='____________ is not a decision.  →  Broadly',
          pairs=[['____________ is not a decision. Carry on.', 'Broadly'],
                 ['A discussion is not an ____________ .', 'ask'],
                 ['Created, or ____________ ?', 'revealed'],
                 ['The resolution says the board approves the programme’s '
                  '____________ .', 'continuation'],
                 ['It is much wider, and I will not ____________ for it as '
                  'written.', 'vote'],
                 ['That sentence, nine minutes ago, would have bought you '
                  'the ____________ .', 'decision']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why will she not vote for the resolution?  (it is '
                  'wider than the ask)',
          pairs=[['Why will the non-executive not vote for the resolution '
                  'as written?',
                  'it approves the programme’s continuation, which is '
                  'wider than the funding ask'],
                 ['What does the board do with the item instead?',
                  'notes it today and takes it properly next time'],
                 ['Which single sentence would have bought the decision?',
                  'two processes in eleven branches for five months'],
                 ['Who merged the two workstreams, and when?',
                  'the steering group, in February']])}),

 dict(title='The question the pack does not answer',
      genre='senior questioning',
      speakers=['Dr Samar Kheir', 'Nour Tannous'],
      what='a non-executive director asking what the programme would have '
           'to stop doing to absorb a three-month slip, which is the one '
           'question twelve pages of pack do not address',
      point='A board’s most useful question is usually about what the pack '
            'has not chosen between, and the only wrong answer is a '
            'reassurance.',
      conv_lines=[['L', 'Your pack is good. It does not answer one '
                        'question.'],
                  ['R', 'Ask it.'],
                  ['L', 'If the release slips to December, what stops?'],
                  ['R', 'Nothing stops. We would re-plan.'],
                  ['L', 'Something always stops. I am asking you to name '
                        'it.'],
                  ['R', 'Then give me until Thursday and I will name it.']],
      conv_note='The honest answer arrives in the sixth line, and it is '
                'not an answer: it is a date by which there will be one.',
      conv_cap='The question is not hostile. It is the question the '
               'programme has been avoiding asking itself.',
      fig=F.mini_table('FOUR ANSWERS TO ONE QUESTION',
          ['The answer', 'What a board hears'],
          [['nothing would stop; we would re-plan',
            'you have not thought about it'],
           ['we are confident the release will hold',
            'you are managing us, not the risk'],
           ['the reporting workstream would pause until March',
            'you have chosen, and told us'],
           ['I will name it by Thursday',
            'you will choose, and tell us']],
          highlight=[2]),
      fig_cap='Four answers to the same question. Two of them are '
              'acceptable and they are the bottom two.',
      script=[['Samar', 'Your pack is clear and I have one question it '
                        'does not answer.'],
              ['Nour', 'Please.'],
              ['Samar', 'If the vendor release slips to December, what in '
                        'this programme stops?'],
              ['Nour', 'Nothing would have to stop. We would re-plan '
                       'around it.'],
              ['Samar', 'Four people and a fixed budget. Something stops.'],
              ['Nour', 'The reporting workstream could slow.'],
              ['Samar', 'Could slow, or would stop?'],
              ['Nour', 'I do not know which, today.'],
              ['Samar', 'Thank you. That is a better answer than the first '
                        'one.'],
              ['Nour', 'The first one was a reflex.'],
              ['Samar', 'It is the commonest reflex in this room. Why do '
                        'you think I ask?'],
              ['Nour', 'Because the choice will be made either way.'],
              ['Samar', 'It will be made by somebody. The question is '
                        'whether it is made or discovered.'],
              ['Nour', 'Discovered in January, usually.'],
              ['Samar', 'By whom?'],
              ['Nour', 'By whichever workstream lead loses their two '
                       'people first.'],
              ['Samar', 'Which is a decision taken by a rota.'],
              ['Nour', 'Put that way, yes.'],
              ['Samar', 'So name it before January. What do you need?'],
              ['Nour', 'Until Thursday, and a conversation with the two '
                       'leads.'],
              ['Samar', 'Have the conversation. Bring me one page.'],
              ['Nour', 'What should be on it?'],
              ['Samar', 'Two scenarios. July release, and December '
                        'release.'],
              ['Nour', 'And under each, what stops.'],
              ['Samar', 'What stops, what slips, and what the board would '
                        'have to decide.'],
              ['Nour', 'The last one is the part we never write.'],
              ['Samar', 'It is the only part that is ours.'],
              ['Nour', 'May I ask you something in return?'],
              ['Samar', 'Of course.'],
              ['Nour', 'How did you know the pack did not answer it?'],
              ['Samar', 'Because the risk table said amber and the plan '
                        'said unchanged.'],
              ['Nour', 'Those two cannot both be true.'],
              ['Samar', 'They can for one month. Not for four.'],
              ['Nour', 'I will put the two scenarios in the risk table '
                       'itself.'],
              ['Samar', 'Better. One more thing, and it is not a '
                        'criticism.'],
              ['Nour', 'Go on.'],
              ['Samar', 'Your first answer cost you nothing today because '
                        'I pressed.'],
              ['Nour', 'And if you had not?'],
              ['Samar', 'The minute would record that the board was '
                        'satisfied no re-planning was required.'],
              ['Nour', 'Which nobody said.'],
              ['Samar', 'Which you very nearly said, and I would have let '
                        'it stand.'],
              ['Nour', 'Thursday, then. One page, two scenarios.'],
              ['Nour', 'Should I put a recommendation on it?'],
              ['Samar', 'Put one if you hold one. Do not invent one to '
                        'look decisive.'],
              ['Nour', 'I think I would recommend the two people.'],
              ['Samar', 'Then say so, and say what the two people cost.'],
              ['Nour', 'And if the board prefers the pause?'],
              ['Samar', 'Then the pause is a board decision and not your '
                        'failure.'],
              ['Nour', 'That is the part I had not understood.'],
              ['Samar', 'It is the part most programmes never find out.'],
              ['Nour', 'Because they never bring the choice.'],
              ['Samar', 'Because they bring a reassurance instead, and '
                        'then carry the consequence alone.'],
              ['Nour', 'One page, two scenarios, a recommendation and a '
                       'cost.'],
              ['Samar', 'And a date by which it has to be decided.'],
              ['Nour', 'The September board, because of the recruitment.'],
              ['Samar', 'Say that too. A deadline with a reason is never '
                        'argued with.'],
              ['Samar', 'And in the covering line, what you are asking the '
                        'board to decide under each.']],
      pre=dict(rubric='Before you listen, answer from the second '
                      'recording.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['What question does your own pack avoid?',
                 'What is wrong with answering nothing would have to '
                 'stop?']),
      **{'while': dict(kind='short',
          rubric='Listen, then answer in a few words, using the words of '
                 'the recording.',
          example='What was the first answer?  (nothing would have to '
                  'stop)',
          pairs=[['What was the first answer to the question?',
                  'nothing would have to stop; we would re-plan around '
                  'it'],
                 ['What does she call that first answer?', 'a reflex'],
                 ['Who usually makes the choice, and when?',
                  'whichever workstream lead loses their two people '
                  'first, in January'],
                 ['What three things go on the one page?',
                  'what stops, what slips, and what the board would have '
                  'to decide'],
                 ['What two things in the pack could not both be true?',
                  'the risk table said amber and the plan said unchanged'],
                 ['What would the minute have recorded?',
                  'that the board was satisfied no re-planning was '
                  'required']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why is the first answer worse than I do not know?  (it '
                  'manages the board)',
          pairs=[['Why is I do not know a better answer than nothing '
                  'would stop?',
                  'the second manages the board; the first can be acted '
                  'on'],
                 ['How did the director know the pack had a gap?',
                  'amber in the risk table and unchanged in the plan'],
                 ['What is the part programmes never write?',
                  'what the board would have to decide under each '
                  'scenario'],
                 ['What would the reflex have cost if nobody had '
                  'pressed?',
                  'a minute recording a reassurance nobody had actually '
                  'given']])}),
],
read_intro='Three texts. The first is a programme one-pager: five '
           'milestones, three dependencies, one ask. The second is the '
           'same programme in a pack that puts its ask on page six. The '
           'third is a decision log, which is the only document that can '
           'tell you in a year what a board actually agreed to.',
reading=[
 dict(title='One page, five milestones, one ask',
      genre='programme one-pager',
      source='Barada Bank, customer records programme, one-pager for the '
             'board of 24 June',
      source_tier='internal',
      point='A one-pager is one page because the page forces the choices '
            'that a report lets an author avoid.',
      fig=F.mini_table('THE ONE-PAGER, IN BLOCKS',
          ['Block', 'What is in it'],
          [['the ask', 'one sentence, in the words of the resolution'],
           ['five milestones', 'three hit, one at risk, one not yet due'],
           ['three dependencies', 'each with the body that owns it'],
           ['resourcing', 'what was given, and whether it has changed'],
           ['if nothing is decided', 'what happens, and until when']],
          highlight=[0]),
      fig_cap='Five blocks on one page, and the first and last are about '
              'the same decision.',
      text=['The ask. What the board is being asked to approve is the '
            'funding for phase two of the customer records programme, at '
            'the figure in paragraph 4, to the end of next year. Nothing '
            'else is asked for today.',
            'Where the programme is. Three of five milestones have been '
            'met on their original dates. One is at risk and is described '
            'below. One is not yet due. The pilot has run in eleven '
            'branches since March and the old process has been withdrawn '
            'in all eleven.',
            'The five milestones. Customer data cleaned, complete in '
            'January. Branch pilot live, complete in March. Staff trained '
            'in the eleven pilot branches, complete in May. Screening '
            'integrated, due in October, at risk. Reporting automated, due '
            'next February, not yet due.',
            'The three dependencies, with their owners. The vendor’s core '
            'system release, owned outside the bank, originally March and '
            'now scheduled for July. The core system team’s configuration '
            'work, owned by the head of information technology, requested '
            'on 11 May and not yet agreed. The branch rota for the second '
            'wave of training, owned by the regional manager, agreed in '
            'writing on 2 June.',
            'The risk, in one paragraph. It is the vendor release that '
            'puts the October milestone at risk. The release has moved '
            'once. If it moves again, screening integration moves to '
            'December, and under a December release the reporting '
            'workstream pauses from November to February, because the same '
            'two people do both. The board would then have to decide '
            'whether to accept a four-month pause in reporting or to fund '
            'two additional people for that period. That choice is set out '
            'at annex 2 and is not asked for today.',
            'What the board is not being asked for. The programme is '
            'not asking the board to approve the revised plan, the '
            'October date, or any part of the choice at annex 2. It is '
            'worth saying so on the page, because a board that is told '
            'what it is not deciding can give its whole attention to the '
            'one thing it is. Three of the last four packs on this '
            'programme asked, in their resolutions, for more than their '
            'authors intended, and twice the item came back.',
            'Resourcing. Four people and the budget approved in January, '
            'unchanged. No contingency has been drawn, and none is '
            'expected to be drawn before the October milestone.',
            'If the board decides nothing today. Phase two does not begin '
            'in April. The eleven pilot branches continue on the new '
            'process and the remaining branches on the old one, so the '
            'bank runs two processes until the September board at the '
            'earliest, which is five months. The governance is unchanged: '
            'the steering group meets monthly, the sponsor is the deputy '
            'general manager, and only this board may change the scope. '
            'What the board is being asked to approve is the funding for '
            'phase two, at the figure in paragraph 4, to the end of next '
            'year.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What would you put in the first block of a one-pager?',
                 'Why would the same sentence appear in the first and last '
                 'blocks?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the page '
                 'needs it.',
          example='It is the vendor ____________ that puts the October '
                  'milestone at risk.  →  release',
          pairs=[['It is the vendor ____________ that puts the October '
                  'milestone at risk.', 'release'],
                 ['Requested on 11 May and not yet ____________ .',
                  'agreed'],
                 ['No ____________ has been drawn.', 'contingency'],
                 ['The bank runs two processes until the September board '
                  'at the ____________ .', 'earliest'],
                 ['Only this board may change the ____________ .',
                  'scope'],
                 ['That choice is set out at annex 2 and is not asked for '
                  '____________ .', 'today']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Which milestone is at risk?  (screening integrated, '
                  'October)',
          pairs=[['Which milestone is at risk, and from what?',
                  'screening integration in October, from the vendor '
                  'release'],
                 ['What would pause under a December release, and why?',
                  'the reporting workstream, because the same two people '
                  'do both'],
                 ['Which dependency has not been agreed?',
                  'the core system team’s configuration work'],
                 ['What does the page say is not being asked for today?',
                  'the choice at annex 2 between a reporting pause and two '
                  'extra people']])}),

 dict(title='The same programme, ask on page six',
      genre='board pack extract',
      source='Barada Bank, board pack, items 14 to 19 of 19',
      source_tier='internal',
      point='A pack that buries its ask does not merely delay it; it '
            'changes what the board thinks the item is about before the '
            'ask arrives.',
      fig=F.contrast('TWO DOCUMENTS, ONE PROGRAMME',
          'the one-pager', ['the ask, sentence one',
                           'milestones, with the risk named',
                           'dependencies, with owners',
                           'what inaction costs, in months and branches'],
          'the twelve-page pack', ['history from January, page one',
                                  'achievements, pages two and three',
                                  'risk table, page five, amber',
                                  'the ask, page six, paragraph 14'],
          'nine minutes and a decision',
          'eleven minutes and an item noted'),
      fig_cap='The same programme, the same facts, two documents. Only one '
              'of them gets a decision.',
      text=['The pack extract below is the same programme as the one-pager '
            'and contains no false statement. It is reproduced because its '
            'faults are the ordinary faults, found in most packs in most '
            'banks, and because they are faults of order rather than of '
            'content.',
            'Page one opens with the programme’s origin: the board’s '
            'decision of last January, the four workstreams originally '
            'proposed, and the merger of two of them by the steering group '
            'in February. A board member reading page one learns what the '
            'programme used to be. Nothing on page one is wrong, and '
            'nothing on it bears on the decision the board will be asked '
            'to take on page six.',
            'Pages two and three describe what has been achieved. Three '
            'milestones met, the pilot live in eleven branches, staff '
            'trained. The tone is creditable and the content is accurate. '
            'A board member reading pages two and three forms the '
            'impression that the item is a progress report, and begins to '
            'allocate it the attention a progress report deserves.',
            'Page five carries the risk table. The vendor release is rated '
            'amber. In the same table the plan is described as unchanged. '
            'Those two entries cannot both be right for long, and a board '
            'member who notices the pair will ask the question the pack '
            'does not answer; a board member who does not notice will '
            'carry away an impression of a programme in reasonable order.',
            'Page six, paragraph 14, contains the ask: approval of funding '
            'for phase two to the end of next year. The resolution on the '
            'agenda, however, reads that the board approves the '
            'continuation of the programme, which is wider than paragraph '
            '14 and wider than the sponsor intends. A careful board will '
            'not vote for the resolution as drafted, and amending it in '
            'the room will take longer than the item has been allotted.',
            'Pages seven to twelve are annexes. Annex 2, which contains the '
            'only genuine choice in the pack, sits at page eleven under a '
            'heading that does not announce it. The choice is between a '
            'four-month pause in the reporting workstream and funding two '
            'additional people. It is the decision the board will have to '
            'take at some point, by this board or by a rota in January, '
            'and the pack neither asks for it nor says that it is coming.',
            'The remedy costs nothing and adds no page. The ask moves to '
            'paragraph 1. The resolution is redrafted to match it word for '
            'word. The amber entry and the unchanged plan are reconciled in '
            'one sentence that names the two scenarios. Annex 2 gets a '
            'heading that says what it is, and one line on page one says '
            'that a choice is coming and when the board will be asked to '
            'make it. The same twelve pages, reordered, become a document '
            'a board can act on.'],
      pre=dict(rubric='Before you read, answer from the first text.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What impression does a board form from three pages of '
                 'achievements?',
                 'What is wrong with a resolution wider than the ask?']),
      **{'while': dict(kind='short',
          rubric='Read, then answer in a few words, using the words of the '
                 'text.',
          example='Where is the ask?  (page six, paragraph 14)',
          pairs=[['Where in the pack is the ask?',
                  'page six, paragraph 14'],
                 ['What does the resolution on the agenda say instead?',
                  'that the board approves the continuation of the '
                  'programme'],
                 ['Which two entries in the risk table cannot both be '
                  'right?',
                  'the vendor release rated amber and the plan described '
                  'as unchanged'],
                 ['What is in annex 2, and on which page?',
                  'the only genuine choice in the pack, at page eleven'],
                 ['What are pages two and three about?',
                  'what has been achieved'],
                 ['What are the faults of the pack faults of?',
                  'order rather than content']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='What does the remedy cost?  (nothing, and no extra '
                  'page)',
          pairs=[['What five changes would make the same pages usable?',
                  'the ask to paragraph 1, the resolution redrafted, the '
                  'risk pair reconciled, annex 2 retitled, and a line on '
                  'page one about the coming choice'],
                 ['Who will take the annex 2 choice if the board does '
                  'not?',
                  'a rota in January'],
                 ['Why will a careful board not vote for the resolution?',
                  'it is wider than paragraph 14 and wider than the '
                  'sponsor intends'],
                 ['What does page one bear on?',
                  'nothing in the decision the board is asked to take']])}),

 dict(title='A decision log, read a year later', genre='decision log',
      source='Barada Bank, board decision log, extracts from four meetings',
      source_tier='internal',
      point='Approved, noted and deferred are three different things, and '
            'a year later the only place the difference survives is the '
            'log.',
      fig=F.mini_table('FOUR MEETINGS, ONE PROGRAMME',
          ['Meeting', 'What the board did'],
          [['January', 'approved the programme and the budget'],
           ['March', 'noted the merger of two workstreams'],
           ['June', 'approved phase two funding to end of next year'],
           ['June', 'noted that October may move to December'],
           ['September', 'deferred the annex 2 choice to December']],
          highlight=[1]),
      fig_cap='Five entries, three verbs. The second verb is the one '
              'people misremember.',
      text=['A decision log records, for each meeting, what the board '
            'approved, what it noted, and what it deferred, with the date '
            'and the minute reference. It is the shortest document in the '
            'governance of a programme and the only one anybody consults '
            'in an argument.',
            'January. Approved: the customer records programme, its '
            'budget, and four people. Approved: the governance, with the '
            'deputy general manager as sponsor and the steering group '
            'meeting monthly. Noted: the indicative plan, with five '
            'milestones. The distinction matters, and it was drawn '
            'deliberately. The budget was approved, so it may not be '
            'exceeded without coming back. The plan was noted, so a '
            'revised plan does not require a board decision.',
            'March. Noted: the merger of two workstreams into one, decided '
            'by the steering group in February. The board did not approve '
            'the merger, and the log says so. Six months later, when '
            'somebody asked whether the board had sanctioned the change in '
            'structure, the log answered the question in four words: the '
            'board noted it. That is neither an endorsement nor an '
            'objection, and recording it correctly protected both the '
            'steering group, which was acting within its own authority, '
            'and the board, which had not been asked.',
            'June. Approved: funding for phase two to the end of next '
            'year, in the terms of paragraph 4 of the one-pager. Noted: '
            'that the October milestone may move to December as a '
            'consequence of the vendor release. Nothing about the October '
            'milestone was approved, because nothing about it was asked '
            'for. If the milestone does move, no further board decision is '
            'needed on the date; a decision is needed only on what the '
            'move costs, which is the annex 2 choice.',
            'September. Deferred: the choice at annex 2, between a pause in '
            'the reporting workstream and funding two additional people, '
            'to the December meeting, with a paper setting out both '
            'scenarios and the cost of each. Deferral is a decision and it '
            'is logged as one, with the date it comes back and what must be '
            'in front of the board when it does. A deferral with no return '
            'date is not a deferral; it is a disappearance.',
            'One further entry deserves notice because of what it does '
            'not say. Nowhere in the log does the word discussed appear. '
            'Discussion is not a decision, and a log that records it '
            'fills up with sentences that commit nobody and settle '
            'nothing. The board of this bank discusses a great deal at '
            'every meeting, and none of that discussion is logged; what '
            'is logged is the three verbs, and what they were applied to.',
            'Three features of the log are worth copying. It uses three '
            'verbs and no others. Each entry carries the words of the '
            'resolution rather than a summary of the discussion. And every '
            'deferral has a meeting named against it, so that nothing '
            'leaves the log except by being decided.'],
      pre=dict(rubric='Before you read, answer from the second text.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What is the difference between approved and noted?',
                 'What should a deferral always carry with it?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the log '
                 'needs it.',
          example='A deferral with no return date is a ____________ .  →  '
                  'disappearance',
          pairs=[['A deferral with no return date is not a deferral; it is '
                  'a ____________ .', 'disappearance'],
                 ['The log answered the question in four words: the board '
                  '____________ it.', 'noted'],
                 ['The budget was approved, so it may not be '
                  '____________ without coming back.', 'exceeded'],
                 ['The plan was noted, so a revised plan does not require '
                  'a board ____________ .', 'decision'],
                 ['It uses three ____________ and no others.', 'verbs'],
                 ['Every deferral has a ____________ named against it.',
                  'meeting']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='What was noted in March?  (the merger of two '
                  'workstreams)',
          pairs=[['What did the board do about the merger, and whom did '
                  'that protect?',
                  'it noted it, which protected both the steering group '
                  'and the board'],
                 ['Why is no further decision needed if October moves?',
                  'the move was noted, and only its cost needs a '
                  'decision'],
                 ['What must accompany the December return of the annex 2 '
                  'choice?',
                  'a paper setting out both scenarios and the cost of '
                  'each'],
                 ['What three features of the log are worth copying?',
                  'three verbs only, the words of the resolution, and a '
                  'meeting against every deferral']])}),
],
speaking=[
 dict(title='Ninety seconds, five milestones',
      genre='briefing drill',
      point='Five milestones said in ninety seconds, with the one at risk '
            'named and the body that owns the risk named with it.',
      rubric='In pairs. One holds the one-pager from the first reading; the '
             'other gives the milestones in ninety seconds. Then swap, and '
             'the second time do it in sixty.',
      how='Name each milestone, say hit, at risk or not yet due, and for '
          'the one at risk say what puts it there and whose that is. '
          'Nothing else.',
      prompts=['customer data cleaned, January',
               'branch pilot live, March',
               'staff trained in eleven branches, May',
               'screening integrated, October, at risk',
               'reporting automated, next February, not yet due'],
      model=[['Lina', 'Five milestones. Three hit, one at risk, one not '
                      'yet due.'],
             ['Samar', 'Name them.'],
             ['Lina', 'Data cleaned in January, hit. Pilot live in March, '
                      'hit. Staff trained in May, hit.'],
             ['Samar', 'And the fourth?'],
             ['Lina', 'Screening integrated, due October, at risk.'],
             ['Samar', 'From what?'],
             ['Lina', 'It is the vendor release that puts it at risk, and '
                      'the release is not ours.'],
             ['Samar', 'The fifth?'],
             ['Lina', 'Reporting automated, next February, not yet due.']],
      fig=F.icon_cards('FOUR THINGS PER MILESTONE',
          [('what it is', 'openform'), ('its date', 'calendar'),
           ('hit, at risk, not yet due', 'balance'),
           ('whose the risk is', 'person')], cols=4,
          note='Four things each, five milestones, ninety seconds. Anything '
               'else and you will not finish.'),
      fig_cap='Twenty facts in ninety seconds. It is a drill, and it '
              'becomes easy in a week.',
      ask='Which milestone took you longest, and what did you add that you '
          'did not need?',
      checklist=['Every milestone had a name and a date.',
                 'Each was marked hit, at risk or not yet due.',
                 'For the one at risk I said what puts it there.',
                 'I named the body that owns the risk.',
                 'I said nothing about how hard the work had been.']),

 dict(title='Opening and closing with the ask',
      genre='board role-play',
      point='The ask in the first sentence and the same words at the end, '
            'with the middle chosen to support it.',
      rubric='In threes. One briefs, two are the board and may interrupt at '
             'any point. Ten minutes, timed, and the briefer is stopped at '
             'ten whether or not they have finished.',
      how='Use a cleft for the ask. Say what happens if nothing is decided. '
          'Distinguish what you want approved from what you want noted. '
          'Close with the ask in the same words.',
      prompts=['the ask, in the words of the resolution',
               'where the programme is, in two sentences',
               'five milestones, ninety seconds',
               'three dependencies, with owners, and which one the board '
               'must clear',
               'what happens if nothing is decided today',
               'what you want noted rather than approved',
               'the ask again, word for word'],
      model=[['Lina', 'What the board is being asked to approve is the '
                      'funding for phase two, to the end of next year.'],
             ['Samar', 'And what do you want us to note?'],
             ['Lina', 'That the October milestone may move to December.'],
             ['Samar', 'Not approve.'],
             ['Lina', 'Not approve. Nothing about the date is asked for.'],
             ['Samar', 'What happens if we decide nothing?'],
             ['Lina', 'Two processes in eleven branches for five months.'],
             ['Samar', 'Then put that sentence on page one and ask us '
                       'again.']],
      fig=F.step_sequence('TEN MINUTES, UNDER INTERRUPTION',
          ['the ask, before anything else',
           'two sentences on where the programme is',
           'five milestones in ninety seconds',
           'three dependencies, and the one the board must clear',
           'what happens if nothing is decided today',
           'what is for noting rather than approving',
           'the ask again, in the same words'],
          stop_points=[1, 7],
          note='When you are interrupted, answer in one sentence and '
               'return to the step you were on. Do not restart.'),
      fig_cap='Seven steps and two interruptions a minute. The discipline '
              'is returning to the step, not defending it.',
      ask='Say in your own words what the board was deciding, as though '
          'you were the one who had to minute it.',
      checklist=['My first sentence was the ask, as a cleft.',
                 'I answered interruptions in one sentence and went back.',
                 'I named which dependency the board had to clear.',
                 'I said what happens if nothing is decided.',
                 'My last sentence was the ask, in the same words.']),

 dict(title='Answering the question the pack does not answer',
      genre='senior questioning',
      point='When a board asks what would stop, the only two acceptable '
            'answers are the thing that would stop or a date by which you '
            'will name it.',
      rubric='In pairs. One is a non-executive who asks, four times in '
             'four ways, what would stop under a worse scenario; the other '
             'answers without reassuring. Four minutes each.',
      how='You may not say nothing would have to stop, we are confident, or '
          'we would re-plan. You may say I do not know, followed by when '
          'you will.',
      prompts=['if the release slips to December, what stops?',
               'if two of your four people are taken, what stops?',
               'if the pilot has to be extended by a quarter, what stops?',
               'if the board gives you half the funding, what stops?'],
      model=[['Samar', 'If the release slips to December, what in the '
                       'programme stops?'],
             ['Nour', 'Nothing would have to stop. We would re-plan.'],
             ['Samar', 'Four people and a fixed budget. Something stops.'],
             ['Nour', 'The reporting workstream would pause.'],
             ['Samar', 'Would pause, or could pause?'],
             ['Nour', 'I do not know which, today.'],
             ['Samar', 'When will you know?'],
             ['Nour', 'Thursday, after I have spoken to both leads. One '
                      'page, two scenarios.']],
      fig=F.contrast('FOUR ANSWERS, TWO OF THEM USABLE',
          'usable', ['the reporting workstream pauses from November',
                    'I do not know; I will know by Thursday',
                    'two scenarios, and what the board decides under '
                    'each',
                    'it would be decided by a rota unless you decide it'],
          'not usable', ['nothing would have to stop',
                        'we are confident the release will hold',
                        'we would re-plan around it',
                        'we will manage it within the team'],
          'four answers a board can act on',
          'four answers that become a reassurance in the minute'),
      fig_cap='The right-hand column is what everybody says first. The '
              'left-hand column is what gets a decision.',
      ask='In your own practice, which of the four unusable answers do you '
          'reach for first?',
      checklist=['I did not say nothing would have to stop.',
                 'I did not offer confidence in place of a choice.',
                 'Where I did not know, I said so and gave a date.',
                 'I named who would otherwise make the choice.',
                 'I said what the board would have to decide.']),
],
writing=[
 dict(title='The one-pager', genre='programme one-pager',
      point='One page, five blocks: the ask, the state, the milestones, the '
            'dependencies with owners, and what happens if nothing is '
            'decided, with the ask repeated at the foot.',
      rubric='Write the one-pager for a programme of your own, real or '
             'invented, for a board meeting in three weeks.',
      how='One page. The ask is sentence one and the last sentence, in the '
          'same words. Every dependency has a named owner. Nothing about '
          'the programme’s history.',
      prompts=['the ask, in the words the resolution will use',
               'where the programme is, in two sentences',
               'five milestones, each marked hit, at risk or not yet due',
               'three dependencies, each with the body that owns it',
               'the risk, in one paragraph, with the choice it will force',
               'resourcing: what was given, and whether it has changed',
               'what happens if the board decides nothing today',
               'the ask again, word for word'],
      scaffold=['What the board is being asked to approve is ____________ '
                '.',
                'Three of five milestones ____________ . One ____________ '
                '. One ____________ .',
                'It is ____________ that puts ____________ at risk.',
                'Dependencies: ____________ (owner ____________ ); '
                '____________ (owner ____________ ).',
                'If the board decides nothing today, ____________ until '
                '____________ .',
                'What the board is being asked to approve is ____________ '
                '.'],
      model=['What the board is being asked to approve is the funding for '
             'phase two, at the figure in paragraph 4, to the end of next '
             'year. Nothing else is asked for today.',
             'Three of five milestones have been met on their original '
             'dates. One is at risk. One is not yet due. The pilot has run '
             'in eleven branches since March.',
             'Milestones: data cleaned, January, hit; pilot live, March, '
             'hit; staff trained, May, hit; screening integrated, October, '
             'at risk; reporting automated, next February, not yet due.',
             'It is the vendor’s core system release that puts the October '
             'milestone at risk. The release has moved once, from March to '
             'July.',
             'Dependencies: the vendor release (owned outside the bank); '
             'the core system team’s configuration work (owner: the head '
             'of information technology, requested 11 May, not yet '
             'agreed); the branch rota for the second wave (owner: the '
             'regional manager, agreed in writing 2 June).',
             'Resourcing: four people and the budget approved in January, '
             'unchanged. No contingency drawn.',
             'If the board decides nothing today, phase two does not begin '
             'in April and the bank runs two processes in eleven branches '
             'until the September board, which is five months.',
             'What the board is being asked to approve is the funding for '
             'phase two, at the figure in paragraph 4, to the end of next '
             'year.'],
      fig=F.mini_table('WHAT EACH BLOCK SAVES THE BOARD',
          ['The block', 'The question it stops being asked'],
          [['the ask, first', 'what are we here for?'],
           ['the five milestones', 'is this actually moving?'],
           ['dependencies with owners', 'who do we have to telephone?'],
           ['the risk paragraph', 'what will we have to choose, and when?'],
           ['the do-nothing line', 'what if we simply wait?']],
          highlight=[0]),
      fig_cap='Five blocks, five questions. A board that has to ask any of '
              'them aloud has lost a minute of the ten.',
      checklist=['The first and last sentences are the ask, in the same '
                 'words.',
                 'Every milestone is marked hit, at risk or not yet due.',
                 'Every dependency has a named owner and a date.',
                 'The risk paragraph names the choice it will force.',
                 'The do-nothing line is in months and in branches.']),

 dict(title='The resolution, matched to the ask',
      genre='draft resolution',
      point='A resolution wider than the ask will be refused by a careful '
            'board, so it is drafted from the ask and not from the '
            'programme.',
      rubric='Write the resolution for the one-pager you have just '
             'written, and beside it the two resolutions a board would '
             'refuse, with the reason for each.',
      how='Three short paragraphs. The resolution uses the frames of Unit '
          '3. The two refusals are one sentence each.',
      prompts=['the resolution, in the words of the ask',
               'a resolution that is too wide, and why',
               'a resolution that is too narrow to be useful, and why',
               'what the board is separately asked to note'],
      scaffold=['Resolved: that ____________ , subject to ____________ .',
                'Too wide: ____________ . This would ____________ .',
                'Too narrow: ____________ . This would ____________ .',
                'The board is asked to note ____________ .'],
      model=['Resolved: that the board approve the funding for phase two '
             'of the customer records programme, at the figure in '
             'paragraph 4, to the end of next year.',
             'Too wide: that the board approve the continuation of the '
             'programme. This would commit the board to the plan, the '
             'scope and any later funding, none of which is in front of '
             'it, and a careful member will refuse it for that reason.',
             'Too narrow: that the board approve expenditure to 31 '
             'December of this year. This would bring the programme back '
             'for the same decision in five months and make the April '
             'start unfundable in practice.',
             'The board is asked to note that the October milestone may '
             'move to December, and that the choice at annex 2 will be '
             'brought to the board in September.'],
      fig=F.contrast('THE SAME PROGRAMME, THREE RESOLUTIONS',
          'the one that matches the ask',
          ['approve the funding for phase two',
           'at the figure in paragraph 4',
           'to the end of next year',
           'with October noted, not approved'],
          'the two that do not',
          ['approve the continuation of the programme',
           'approve the revised plan as attached',
           'approve expenditure to 31 December',
           'approve the programme’s milestones'],
          'one decision, cleanly bounded',
          'four decisions nobody asked for'),
      fig_cap='A resolution is drafted from the ask. Drafted from the '
              'programme, it always asks for more than anybody intended.',
      checklist=['The resolution repeats the words of the ask.',
                 'It names the paragraph that carries the figure.',
                 'It has an end date.',
                 'The too-wide version is shown with its reason.',
                 'What is for noting is separated from what is for '
                 'approving.']),

 dict(title='The two-scenario page', genre='scenario note',
      point='Two scenarios, and under each what stops, what slips and what '
            'the board would have to decide.',
      rubric='Write the one page the non-executive asked for in the third '
             'recording: a July release and a December release, with the '
             'consequences of each.',
      how='A short paragraph for each scenario and then a three-line table. '
          'No preference expressed. The decision the board would face must '
          'appear under both.',
      prompts=['scenario A, the July release: what holds',
               'scenario B, the December release: what stops and what '
               'slips',
               'under B, the two options and the cost of each',
               'what the board would have to decide, and by when',
               'who decides it if the board does not'],
      scaffold=['Scenario A: the release arrives in July. ____________ .',
                'Scenario B: the release arrives in December. '
                '____________ stops; ____________ slips.',
                'Under B the board chooses between ____________ and '
                '____________ .',
                'A decision is needed by ____________ , because '
                '____________ .',
                'If no decision is taken, ____________ .'],
      model=['Scenario A: the release arrives in July. Screening '
             'integration completes in October as planned, the reporting '
             'workstream runs continuously, and no further decision is '
             'needed.',
             'Scenario B: the release arrives in December. Screening '
             'integration moves to December. The reporting workstream '
             'pauses from November to February, because the two people on '
             'it are the two people who do the integration.',
             'Under B the board chooses between accepting a four-month '
             'pause in automated reporting, which means manual reporting '
             'for the January and February committee packs, and funding '
             'two additional people for four months at the cost at annex '
             '2.',
             'A decision is needed by the September board, because the two '
             'additional people would have to be recruited or seconded by '
             'the end of October to be useful.',
             'If no decision is taken by September, the pause happens by '
             'default, and the choice will in practice be made by whichever '
             'workstream lead loses their people first.'],
      fig=F.mini_table('TWO SCENARIOS, THREE ROWS',
          ['', 'July release', 'December release'],
          [['what stops', 'nothing', 'reporting, November to February'],
           ['what slips', 'nothing', 'screening integration, to December'],
           ['board decides', 'nothing', 'pause, or two more people'],
           ['decide by', '—', 'the September board']],
          highlight=[2]),
      fig_cap='Three rows and one column that is empty. The empty column '
              'is the reason the page is short.',
      checklist=['Both scenarios are described without a preference.',
                 'Under the worse scenario, what stops and what slips are '
                 'both named.',
                 'The two options carry their cost and their consequence.',
                 'The deadline for the decision has a reason attached.',
                 'The page says who decides it if the board does not.']),
],
cases_intro='Three situations from one programme’s year. Work in threes: '
            'two argue it out and one holds the one-pager from the first '
            'reading and reads the ask aloud, word for word, each time '
            'somebody proposes to change it. Twelve minutes each for the '
            'first two, eighteen for the third.',
cases=[
 dict(title='The ask the sponsor wants softened', tier='B',
      who=['Nour Tannous', 'Lina Haffar'],
      point='An ask softened before the board sees it does not become '
            'easier to grant; it becomes impossible to grant, because '
            'there is no longer a decision in it.',
      situation=['You have written a one-pager whose ask is approval of '
                 'phase two funding to the end of next year. The sponsor '
                 'has read it and would like the ask changed to a request '
                 'that the board support the programme’s direction, with '
                 'the funding to be confirmed at the September meeting.',
                 'Her reason is good and she has been on this board for '
                 'nine years. One member has asked difficult questions '
                 'about cost twice this year; a softer ask avoids a '
                 'refusal, keeps the item short, and leaves the funding to '
                 'be settled when the vendor release is clearer. She is '
                 'not asking you to hide anything, and every fact in the '
                 'pack stays as it is.'],
      facts=['The ask is phase two funding to the end of next year.',
             'The sponsor wants support for the direction instead.',
             'Funding would be confirmed in September.',
             'No fact in the pack changes.'],
      question='What do you say to the sponsor, and what goes in the pack?',
      questions=['Write the two sentences you say to the sponsor.',
                 'Set out what the programme actually loses between now '
                 'and September under the softer ask.',
                 'Say in your own words what a board is being asked for '
                 'when it is asked to support a direction.'],
      how='In threes. Twelve minutes. One is the author, one the sponsor, '
          'one holds the one-pager and reads the do-nothing line out loud '
          'whenever the softer ask is proposed.',
      ask='Say the do-nothing line out loud, as the pack has it.',
      words=['the ask', 'the one-pager', 'the programme', 'to brief'],
      language=[['Naming what the softer ask costs',
                 ['Support for the direction is not a decision, so nothing '
                  'is unlocked by it.',
                  'Phase two does not begin in April, and that is the '
                  'whole of what we lose.']],
                ['Offering the thing that answers her worry',
                 ['The cost question can be answered in the pack rather '
                  'than avoided in the ask.',
                  'I will put the five-month figure on page one, where he '
                  'will see it before he asks.']],
                ['Leaving the decision with the sponsor',
                 ['It is your ask and you may change it.',
                  'What I cannot do is write a one-pager that asks for '
                  'nothing and call it a decision paper.']]]),

 dict(title='A dependency nobody has agreed to', tier='B',
      who=['Lina Haffar', 'Fadi Khadra'],
      point='A dependency on a department that has not answered is not a '
            'risk to be reported; it is a thing to be cleared, by somebody '
            'senior enough, at a named meeting.',
      situation=['The programme needs four weeks of configuration work '
                 'from the core system team. It was requested in writing '
                 'on 11 May, raised at the steering group in June, and has '
                 'not been agreed or refused. The head of information '
                 'technology is not obstructive; his own team is three '
                 'people short and he has two other programmes asking for '
                 'the same four weeks.',
                 'The board meets in nine days. You could report the '
                 'dependency as amber and let it sit, which is what the '
                 'last two packs did. You could ask the board to direct '
                 'the work, which puts a colleague in a difficult position '
                 'in front of the board. Or you could go to him first, '
                 'knowing he may say no, which would make the dependency '
                 'red rather than amber in writing.'],
      facts=['Requested 11 May, raised in June, not answered.',
             'His team is three people short.',
             'Two other programmes want the same four weeks.',
             'The board meets in nine days.'],
      question='What do you do in the nine days, and what does the pack '
               'say?',
      questions=['Write the one sentence the pack uses about this '
                 'dependency.',
                 'Set out the order in which you do things in the nine '
                 'days, with the reason for the order.',
                 'Say in your own words why amber for a third pack is '
                 'worse than red for one.'],
      how='In threes. Twelve minutes. One is the programme, one the head of '
          'information technology, one holds a sheet with three words on '
          'it — agreed, refused, unanswered — and makes each side say which '
          'one they are proposing to write.',
      ask='Name the one thing you will not do before you have spoken to '
          'him.',
      words=['the dependency', 'the milestone', 'the governance',
             'the ask'],
      language=[['Asking so that no is possible',
                 ['I need four weeks of configuration between July and '
                  'September.',
                  'If you cannot give it, say so and I will put that in '
                  'the pack as a refusal, not as a delay.']],
                ['Saying what you will write either way',
                 ['The pack goes in on Friday with one of three words '
                  'against this line.',
                  'I would rather the word were yours than mine.']],
                ['Taking it up without taking it over',
                 ['If it is a choice between three programmes, that is the '
                  'board’s choice and not yours.',
                  'Then let us ask them to make it, with all three named '
                  'on the page.']]]),

 dict(title='A milestone that will slip, and nine days', tier='C',
      who=['Nour Tannous', 'Dr Samar Kheir'],
      point='A milestone that is going to slip is told to a board before it '
            'slips, in the same meeting as the ask, and the only question '
            'is whether the telling is a noting or an approval.',
      situation=['You learned on Monday that the vendor release has moved '
                 'again, from July to October. The October screening '
                 'milestone will therefore move to December or later. The '
                 'board meets on Thursday week, and the pack went to the '
                 'secretary on Monday morning, four hours before you '
                 'learned.',
                 'The ask in the pack is phase two funding, which is not '
                 'affected by the slip and which the programme genuinely '
                 'needs. The sponsor is abroad until the day before the '
                 'meeting. The secretary will accept one replacement page '
                 'up to Friday, or a verbal update at the meeting, or a '
                 'written note circulated to members with the chair’s '
                 'agreement. You also know that the slip forces the annex '
                 '2 choice, which the pack says will come to the board in '
                 'September.'],
      facts=['The release moved from July to October, learned Monday.',
             'The pack went in four hours earlier.',
             'One replacement page is possible until Friday.',
             'The slip forces the annex 2 choice earlier than September.'],
      question='What reaches the board, in what form, and by when?',
      questions=['Set out which of the three routes you use, and why that '
                 'one.',
                 'Write the replacement paragraph, with what is for noting '
                 'and what is for approving kept apart.',
                 'Say in your own words what happens to your credibility '
                 'if the board learns this in September instead.'],
      how='In threes. Eighteen minutes. One is the programme, one the '
          'non-executive, one is the board secretary and holds the three '
          'routes and their deadlines, refusing anything that misses one. '
          'The secretary decides at the end which route was right, and '
          'says why.',
      ask='Name the one thing that must reach the board before Thursday '
          'whatever route you choose.',
      words=['the milestone', 'the ask', 'the dependency',
             'the one-pager'],
      language=[['Telling them early, in one paragraph',
                 ['The vendor release has moved from July to October, '
                  'which the programme learned on Monday.',
                  'The October milestone will therefore move to December '
                  'at the earliest.']],
                ['Keeping the ask intact',
                 ['The funding ask is unaffected by the slip and is '
                  'unchanged.',
                  'What the board is being asked to approve is still the '
                  'funding for phase two.']],
                ['Bringing the choice forward honestly',
                 ['The choice at annex 2 can no longer wait until '
                  'September.',
                  'I am asking for it to be taken at the August meeting, '
                  'with both costs on one page.']]]),
],
review_intro='Six items. Four are drills and two are the work itself. The '
             'ten minutes under interruption and the one-pager written for '
             'a real programme are what this unit is for, so give them the '
             'time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say why the nearest other term '
             'would have been wrong.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='The sentence written before the briefing is written is the '
              '____________ .  →  ask',
      bank=['the programme', 'the milestone', 'the dependency',
            'the resourcing', 'the governance', 'to brief', 'the one-pager',
            'the ask'],
      bank_head='The eight terms',
      pics=['orgchart', 'calendar', 'escalladder', 'speech'],
      pairs=[['Several projects that would fail on their own are a '
              '____________ .', 'programme'],
             ['A date you can be seen to have missed is a ____________ .',
              'milestone'],
             ['The thing that will delay you and belongs to somebody else '
              'is a ____________ .', 'dependency'],
             ['What you were actually given, as opposed to what you asked '
              'for, is the ____________ .', 'resourcing'],
             ['Four names, three meetings and one body that may change the '
              'scope is the ____________ .', 'governance'],
             ['To give somebody only what the decision needs is to '
              '____________ .', 'brief'],
             ['The page that forces the choices a report lets you avoid is '
              'the ____________ .', 'one-pager'],
             ['The sentence everything else on the page was chosen to '
              'support is the ____________ .', 'ask']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the programme', 'orgchart'), ('the milestone', 'calendar'),
           ('the dependency', 'escalladder'), ('the resourcing', 'person'),
           ('the governance', 'balance'), ('to brief', 'desk'),
           ('the one-pager', 'openform'), ('the ask', 'speech')], cols=4,
          note='Cover the words and say them from the pictures, with the '
               'article.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase.'),

 dict(title='Four openings, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the '
             'opening a board can work with, and say what the other one '
             'makes the board do.',
      how='Your teacher reads each pair twice, at normal speed. Do not '
          'look at the page while you listen.',
      example='a) If I may, some background.   b) What the board is being '
              'asked to approve is the funding for phase two.  →  b',
      bank=['a board can work with it', 'the board has to wait'],
      bank_head='Which one',
      pics=['speech', 'escalladder', 'balance', 'calendar'],
      pairs=[['a) If I may, some background on how we reached this point.  '
              ' b) What the board is being asked to approve is the funding '
              'for phase two.', 'b'],
             ['a) All that is decided today is whether phase two begins in '
              'April.   b) There are a number of matters for the board to '
              'consider.', 'a'],
             ['a) Milestone three is at risk for a variety of reasons.   '
              'b) It is the vendor release that puts milestone three at '
              'risk.', 'b'],
             ['a) Some sequencing issues have been experienced.   b) What '
              'we got wrong was the order of the two releases.', 'b']],
      fig=F.contrast('WHERE THE WEIGHT FALLS',
          'at the end of the sentence',
          ['… is the funding for phase two',
           '… is whether phase two begins in April',
           '… that puts milestone three at risk',
           '… was the order of the two releases'],
          'nowhere at all',
          ['some background on how we reached this point',
           'a number of matters to consider',
           'at risk for a variety of reasons',
           'some sequencing issues have been experienced'],
          'four sentences that end on the thing itself',
          'four sentences that end on a noise'),
      fig_cap='Eight openings. Four of them tell a board what the next ten '
              'minutes are for.'),

 dict(title='Approved, noted or deferred?', skill='reading', kind='match',
      rubric='Match each entry with what the board actually did, and say '
             'what follows from it a year later.',
      how='Work from the third reading. Say the whole sentence.',
      bank=['approved', 'noted', 'deferred'],
      bank_head='What the board did',
      pics=['tick', 'speech', 'calendar', 'openform'],
      example='the budget, in January  —  approved',
      pairs=[['the budget and four people, in January', 'approved'],
             ['the indicative plan with five milestones, in January',
              'noted'],
             ['the merger of two workstreams, in March', 'noted'],
             ['phase two funding to the end of next year, in June',
              'approved'],
             ['that October may move to December, in June', 'noted'],
             ['the annex 2 choice, in September',
              'deferred, to December, with a paper']],
      fig=F.mini_table('THREE VERBS, THREE CONSEQUENCES',
          ['The verb', 'What follows'],
          [['approved', 'it may not be exceeded without coming back'],
           ['noted', 'a change needs no board decision'],
           ['deferred', 'it returns on a named date, with a named paper'],
           ['none of the three',
            'nobody can say in a year what happened']],
          highlight=[1]),
      fig_cap='Three verbs and no others. The second is the one everybody '
              'misremembers as the first.'),

 dict(title='Four sentences, with the weight at the end', skill='grammar',
      kind='short',
      rubric='Rewrite each sentence as a cleft so that the important part '
             'arrives last, and say which frame you used.',
      how='One sentence each. Keep the actor in it wherever there is one.',
      example='We would like to talk about resourcing.  →  What we are '
              'asking the board to decide is the resourcing for phase two.',
      bank=['what … is', 'it is … that', 'all that is decided is',
            'what we got wrong was'],
      bank_head='The four frames',
      pics=['speech', 'escalladder', 'balance', 'tick'],
      pairs=[['We would like to talk about resourcing.',
              'What we are asking the board to decide is the resourcing '
              'for phase two'],
             ['The timetable has been affected by the release.',
              'It is the vendor release that has moved the timetable'],
             ['The board has several things to decide today.',
              'All that is decided today is whether phase two begins in '
              'April'],
             ['Errors were made in planning the two releases.',
              'What we got wrong was the order of the two releases']],
      fig=F.grammar_mnemonic('WITH THE ACTOR, AND WITHOUT',
          [('What we got wrong was the order of the two releases.',
            'a cleft with an actor', 'the board knows who to ask', 'tick'),
           ('What went wrong was the scheduling.', 'a cleft with nobody in '
                                                   'it',
            'the board learns nothing it can act on', 'cross'),
           ('It is the vendor release that puts October at risk.',
            'one element singled out', 'the risk has an address', 'tick'),
           ('October is at risk for a variety of reasons.',
            'no element at all', 'the risk belongs to nobody', 'cross')],
          note='Two pairs. In each pair the difference is whether anybody '
               'is left in the sentence.'),
      fig_cap='Four sentences. The two that work can be followed up by '
              'somebody who was not in the room.'),

 dict(title='Ten minutes, interrupted', skill='speaking',
      rubric='In threes, brief a board on a programme of your own for ten '
             'minutes, with two partners interrupting at will. Ask first, '
             'ask last, and never restart a step.',
      how='Ten minutes, timed, and you are stopped at ten. Interrupters '
          'must ask at least one question that the one-pager does not '
          'answer. Swap and run it again.',
      model=[['Nour', 'What the board is being asked to approve is the '
                      'funding for phase two, to the end of next year.'],
             ['Samar', 'Before that: what has changed since March?'],
             ['Nour', 'The vendor release moved from March to July. I was '
                      'on milestones.'],
             ['Samar', 'Carry on.'],
             ['Nour', 'Three hit, one at risk, one not yet due.'],
             ['Samar', 'If the release slips again, what stops?'],
             ['Nour', 'I do not know today. I will know by Thursday, with '
                      'two scenarios on one page.'],
             ['Samar', 'Good. Finish the milestones.']],
      fig=F.step_sequence('UNDER INTERRUPTION',
          ['answer the question in one sentence',
           'say which step you were on',
           'return to that step and continue',
           'if you do not know, say so and give a date',
           'do not restart from the beginning',
           'keep the do-nothing line for the end',
           'close with the ask, in the same words'],
          stop_points=[4, 7],
          note='The fourth step is the one everybody fails first, and the '
               'seventh is the one everybody forgets when the clock '
               'runs.'),
      fig_cap='Seven rules for being interrupted. The fourth buys more '
              'credit than any answer you could invent.',
      checklist=['I opened with the ask as a cleft.',
                 'I answered each interruption in one sentence.',
                 'I said which step I was on and went back to it.',
                 'Where I did not know, I gave a date instead.',
                 'I closed with the ask in the same words.']),

 dict(title='The one-pager, in twenty minutes', skill='writing',
      rubric='Write a one-pager for a programme of your own: the ask, the '
             'state, five milestones, three dependencies with owners, the '
             'risk and the choice it forces, the resourcing, the '
             'do-nothing line, and the ask again.',
      how='Twenty minutes and one page. Then exchange, and mark each other '
          'by reading only the first and last sentences and saying what '
          'the meeting is for.',
      model=['What the board is being asked to approve is the funding for '
             'phase two, at the figure in paragraph 4, to the end of next '
             'year.',
             'Three of five milestones met on their original dates; one at '
             'risk; one not yet due.',
             'It is the vendor’s core system release, which has moved once '
             'already, that puts the October milestone at risk.',
             'Dependencies: the vendor release (outside the bank); the '
             'core system team’s configuration work (owner: head of '
             'information technology, requested 11 May, unanswered); the '
             'branch rota (owner: regional manager, agreed 2 June).',
             'Under a December release the reporting workstream pauses '
             'from November to February, and the board would choose '
             'between that pause and two additional people; that choice '
             'comes to the board in September.',
             'Resourcing: four people and the January budget, unchanged, '
             'no contingency drawn.',
             'If the board decides nothing today, phase two does not begin '
             'in April and eleven branches run two processes for five '
             'months.',
             'What the board is being asked to approve is the funding for '
             'phase two, at the figure in paragraph 4, to the end of next '
             'year.'],
      fig=F.mini_table('MARKED BY TWO SENTENCES',
          ['Read only', 'And ask'],
          [['the first sentence', 'do I know what I am deciding?'],
           ['the last sentence', 'is it the same decision?'],
           ['the dependency lines', 'can I telephone somebody?'],
           ['the do-nothing line', 'do I know the cost of waiting?']],
          highlight=[0]),
      fig_cap='Four questions, and a one-pager that fails any of them '
              'fails in the meeting as well.',
      checklist=['The first and last sentences are identical.',
                 'Five milestones, each marked and dated.',
                 'Three dependencies, each with a person and a date.',
                 'The risk names the choice it forces and when it comes.',
                 'The do-nothing line is in months and in branches.']),
],
phrase_note='Four groups. The first two are the unit; the last two are '
            'what you say when you are interrupted and when you are asked '
            'something the pack does not answer.',
phrases=[['The four frames',
          ['What the board is being asked to approve is the funding for '
           'phase two.',
           'It is the vendor release that puts the October milestone at '
           'risk.',
           'All that is decided today is whether phase two begins in '
           'April.',
           'What we got wrong was the order of the two releases.']],
         ['The four lines every board wants',
          ['Three of five milestones met; one at risk; one not yet due.',
           'The dependency is owned by the head of information technology '
           'and has not been answered since 11 May.',
           'If the board decides nothing today, eleven branches run two '
           'processes for five months.']],
         ['When you are interrupted',
          ['The release moved from March to July. I was on milestones.',
           'That is at paragraph 9, and I will come to it in two '
           'sentences.',
           'May I finish the milestones and then take that properly?']],
         ['When the pack does not answer it',
          ['I do not know today, and I will know by Thursday.',
           'If the release slips, the reporting workstream pauses from '
           'November.',
           'Otherwise that choice will be made in January by whoever '
           'loses their people first.']]],
phrase_fig_title='THIRTEEN SENTENCES',
phrase_fig_cap='Thirteen sentences. The last group is the one that decides '
               'whether a board trusts the other twelve.',

fluency=dict(title='A programme in sixty seconds',
    rubric='Say the whole discipline aloud: where the ask goes, what a '
           'milestone is, what a dependency needs, what a board does with '
           'a question you cannot answer, and the difference between '
           'approved and noted.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All four frames every time.',
    point='You can state the whole discipline at the speed of a briefing '
          'given in the corridor outside the board room.',
    content=['The ask goes first and last, in the same words, and '
             'everything between is chosen to support it.',
             'A milestone is a date something can be failed on; a date '
             'nothing can fail is a diary entry.',
             'Every dependency has an owner outside the programme, and the '
             'owner is named with the dependency.',
             'A cleft puts the weight at the end of the sentence, and must '
             'never lose the person who did the thing.',
             'When a board asks what would stop, name it, or name the day '
             'you will.',
             'Approved may not be exceeded; noted needs no further '
             'decision; deferred returns on a named date.'],
    words=['the programme', 'the milestone', 'the dependency', 'the ask',
           'the one-pager', 'the governance'],
    icons=['orgchart', 'calendar', 'escalladder', 'speech'],
    ask='Which of the six lines fell out first when you had only sixty '
        'seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='THE PROGRAMME, TO THE BOARD, ON ONE PAGE',
end_fig_steps=['The ask is written before the briefing is written, and it '
               'is the first sentence and the last, in the same words.',
               'A cleft puts the weight at the end: what the board is '
               'being asked to approve is … It must still contain whoever '
               'did the thing.',
               'Five milestones, each dated and marked hit, at risk or not '
               'yet due. A milestone you cannot fail is a diary entry.',
               'Every dependency is named with the body that owns it, the '
               'date it was asked for, and whether it has been agreed.',
               'Say what happens if the board decides nothing, in months '
               'and in branches. It is usually the strongest sentence you '
               'have.',
               'When asked what would stop, name the thing or name the '
               'day. Nothing would have to stop is heard as not having '
               'thought.',
               'Approved, noted, deferred. Three verbs, and a deferral '
               'with no return date is a disappearance.'],
end_fig_cap='The whole of Unit 6 on one page.',
end_fig_note='Seven lines. The fifth wins decisions and the seventh saves '
             'arguments a year later.',
p10_ask='Which of the seven lines would most change the next pack your own '
        'bank sends to its board?',
p10_recap=['You can write a one-pager whose first and last sentences are '
           'the same ask, and brief it in ten minutes under '
           'interruption.',
           'You can name a dependency with its owner and its date, and ask '
           'the board to clear the one you cannot.',
           'You can tell approved from noted from deferred, and draft a '
           'resolution that matches the ask and nothing wider.'],
)
