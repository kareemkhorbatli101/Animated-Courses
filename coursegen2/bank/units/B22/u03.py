# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=3,
level='B2.2',
allow=['quorum', 'abstention', 'dissent', 'recusal', 'resolution'],
title='The Decision Nobody Makes Alone',
strap='CEFR B2.2  ·  Grammar: advisory modals, and it is recommended '
      'that  ·  Proposing, recording and deciding are three different '
      'jobs, and one person must not do two of them',
threads={'domain': ['the committee', 'the quorum', 'the resolution'],
         'function': ['recommending something a committee can vote on',
                      'recording a decision with its owner and date',
                      'recording a dissent without making it personal']},
can_do=['write a recommendation a committee can vote on without amending it',
        'declare an interest and withdraw, in one sentence',
        'record a decision with the thing, the owner and the date',
        'record a dissent in terms the dissenter would accept',
        'say in writing what a committee has not decided'],
recycles='Unit 2, where you agreed something across a table. Everything you '
         'agreed there now has to be approved by people who were not in the '
         'room.',
prepares='Unit 4, where the limits a committee sets become the daily limits '
         'a dealing room works inside.',

warm=['Three jobs happen at every committee: proposing, recording and '
      'deciding. What goes wrong when one person does two of them?',
      'A chair has already decided and wants the paper rewritten to say so. '
      'What exactly is being asked of the author?',
      'A minute records a decision differently from what the room heard. '
      'Whose job was it to notice, and by when?'],
warm_fig=F.step_sequence('ONE DECISION, FROM PAPER TO MINUTE',
    ['an officer writes a paper with one recommendation on its first page',
     'interests are declared, and anybody conflicted withdraws',
     'the quorum is checked and the agenda item is reached',
     'the recommendation is proposed, seconded and discussed',
     'the resolution is put, and the votes and abstentions are counted',
     'the decision is minuted with its owner and its date',
     'any dissent is minuted in the dissenter’s own terms'],
    stop_points=[2, 6],
    note='Two stop points: the declaration at the start, and the minute at '
         'the end. Both protect people who are not in the room.'),
warm_fig_cap='Seven steps. The two that get skipped are the two that exist '
             'to protect somebody.',
warm_fig_alt='A committee is not a slower way of making one person’s '
             'decision. It is a different kind of decision.',
warm_fig2=F.icon_cards('FIVE WORDS OF A COMMITTEE',
    [('the committee', 'orgchart'), ('the quorum', 'person'),
     ('the agenda item', 'openform'), ('the resolution', 'tick'),
     ('the dissent', 'balance')], cols=5,
    note='Five words. By the end of this unit you can write a '
         'recommendation, record a decision and record a disagreement.'),
warm_fig2_cap='The words of a decision nobody makes alone.',

preview_intro='Eight terms carry this unit. Read each one aloud and then '
              'the example. Three of them are things that happen to a vote '
              'and one of them is a thing that happens to a person.',
set=[
 dict(term='the committee', pos='noun', thread='domain',
      definition='a body with written terms of reference that takes '
                 'decisions no individual in it may take alone',
      example='A committee is defined by its terms of reference, and a '
              'decision outside them is not a decision at all.',
      collocation='the credit committee  ·  to go to committee',
      recycle=[5, 6]),
 dict(term='the quorum', pos='noun', thread='domain',
      definition='the smallest number of members who must be present for a '
                 'decision to be valid',
      example='Without a quorum the meeting may still talk, but nothing it '
              'says is a decision.',
      collocation='to be quorate  ·  the quorum is three', recycle=[6]),
 dict(term='the agenda item', pos='noun', thread='domain',
      definition='one numbered matter the committee will take, with its '
                 'paper and its author',
      example='An agenda item with no paper behind it is a conversation '
              'somebody has scheduled.',
      collocation='agenda item 4  ·  a standing item', recycle=[6, 10]),
 dict(term='the minute', pos='noun', thread='function',
      definition='the written record of what the committee decided, who '
                 'owns it and by when',
      example='A minute is not a report of the discussion; it is the record '
              'of the decision and the work that follows it.',
      collocation='to minute a decision  ·  the draft minute',
      recycle=[7, 10]),
 dict(term='to second', pos='verb', thread='function',
      definition='to support a proposal formally so that it can be voted on',
      example='Seconding is not agreeing; it is saying the committee should '
              'be allowed to decide this.',
      collocation='to second a proposal  ·  proposed and seconded',
      recycle=[6]),
 dict(term='the abstention', pos='noun', thread='function',
      definition='a recorded decision not to vote either way',
      example='An abstention is recorded with the member’s name, because it '
              'means something a year later.',
      collocation='two abstentions  ·  to abstain', recycle=[9]),
 dict(term='the resolution', pos='noun', thread='domain',
      definition='the exact words the committee votes on, and which the '
                 'minute reproduces',
      example='The resolution is read out before the vote, so that nobody '
              'votes for a different sentence from the one minuted.',
      collocation='to put a resolution  ·  the resolution carried',
      recycle=[6, 10]),
 dict(term='the dissent', pos='noun', thread='function',
      definition='a member’s recorded disagreement with a decision the '
                 'committee has taken',
      example='A dissent protects the committee as much as the dissenter, '
              'because it shows the risk was seen and weighed.',
      collocation='to record a dissent  ·  a dissenting view',
      recycle=[7, 9]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A COMMITTEE',
    [('the committee', 'a body with written terms of reference'),
     ('the quorum', 'the number below which nothing is decided'),
     ('the agenda item', 'a numbered matter, with a paper'),
     ('the minute', 'the decision, its owner and its date'),
     ('to second', 'to let the committee decide it'),
     ('the abstention', 'a refusal to vote, recorded by name'),
     ('the resolution', 'the exact words voted on'),
     ('the dissent', 'a disagreement that protects everybody')]),
set_fig_title='THE EIGHT WORDS OF A COMMITTEE',
set_fig_cap='One paper, one resolution, one minute, and three jobs that may '
            'not be done by the same person.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud, with the article.',
    pairs=[['the committee', 'a body with written terms of reference'],
           ['the quorum', 'the number below which nothing is decided'],
           ['the minute', 'the decision, its owner and its date'],
           ['to second', 'to let the committee decide it'],
           ['the resolution', 'the exact words voted on'],
           ['the dissent', 'a recorded disagreement with a decision']]),
p1_ask='Which of the eight is the only one that belongs to one named '
       'person?',
p1_icons=['orgchart', 'person', 'tick', 'balance'],
p1_recap=['Three things happen to a vote: it is seconded, it is put as a '
          'resolution, and it carries or does not.',
          'Two things are recorded by name: an abstention and a dissent. '
          'Both mean something a year later.'],

receptive=[
 dict(term='the chair', definition='the member who runs the meeting and '
                                   'does not propose the papers',
      example='A chair who also writes the papers has quietly taken two of '
              'the three jobs.'),
 dict(term='the secretary', definition='the person who issues the papers '
                                       'and writes the minute',
      example='The secretary is not a note-taker; the minute is the output '
              'of the meeting.'),
 dict(term='the pre-read', definition='the papers circulated before the '
                                      'meeting so that time is not spent '
                                      'reading them in it',
      example='A pre-read sent the night before is a paper nobody has '
              'read.'),
 dict(term='the tabled paper',
      definition='a paper produced at the meeting itself rather than '
                 'circulated in advance',
      example='A tabled paper on a large decision should normally be '
              'deferred, and good committees say so.'),
 dict(term='the conflict declaration',
      definition='a member stating an interest that might affect their '
                 'judgement on an item',
      example='A conflict declaration is made at the start and minuted, '
              'whether or not the member then withdraws.'),
 dict(term='the recusal',
      definition='a member withdrawing from an item because of a declared '
                 'interest',
      example='After a recusal the member leaves the room, and the minute '
              'records that they did.'),
 dict(term='the casting vote',
      definition='the chair’s extra vote where the committee is evenly '
                 'divided',
      example='A casting vote is used rarely, and a chair who needs it '
              'often has an agenda problem.'),
 dict(term='the action point',
      definition='one thing to be done, with a named owner and a date',
      example='An action point without an owner is a wish with a number '
              'beside it.'),
 dict(term='the standing item',
      definition='a matter that appears on every agenda whether or not '
                 'there is anything new',
      example='A standing item with nothing to report is answered in one '
              'line, not skipped.'),
 dict(term='the terms of reference',
      definition='the written statement of what a committee may decide, and '
                 'to whom it reports',
      example='Read the terms of reference before the papers; half of what '
              'arrives is somebody else’s decision.'),
],
p2_ask='Which three of these ten protect somebody who is not in the room?',
p2_recap=['Eight terms you can now use, from the committee to the dissent.',
          'Ten more you can recognise, from the chair to the terms of '
          'reference.'],

g_point='advisory modals, and it is recommended that',
g_source='Barada Bank, committee secretariat note, section 1',
g_rule=['A paper recommends; it does not decide. Write it is recommended '
        'that the committee approve the facility, and then say why.',
        'After it is recommended that, the verb has no -s: that the '
        'committee approve, that the limit be raised. This is the '
        'subjunctive, and it is the register of every minute in banking.',
        'The committee may wish to is an invitation, not a hedge: the '
        'committee may wish to note the three risks at annex 2.',
        'Should carries the writer’s advice; must carries an obligation '
        'from somewhere else. Keep them apart: the limit should be '
        'reviewed annually, but the return must be filed by 31 March.',
        'Record a decision in the past and the active: the committee '
        'approved the facility, subject to the two conditions at '
        'paragraph 7.'],
g_fig=('A PAPER, AND A MINUTE', 'THE PAPER RECOMMENDS',
       ['It is recommended that the committee approve the facility.',
        'The committee may wish to note the three risks at annex 2.',
        'The limit should be reviewed annually.',
        'It is recommended that the second release be tied to test two.'],
       'THE MINUTE RECORDS',
       ['The committee approved the facility, subject to paragraph 7.',
        'The committee noted the three risks at annex 2.',
        'The committee agreed an annual review, owned by treasury.',
        'The committee declined to tie the second release to test two.'],
       'four sentences before the meeting',
       'four sentences after it'),
g_fig_cap='The left column is advice and the right is history. Mixing the '
          'two tenses is how a paper ends up pretending to be a decision.',
g_mnemonic_title='IT IS RECOMMENDED THAT · MAY WISH TO · SHOULD · THE '
                 'COMMITTEE APPROVED',
g_mnemonic=[('It is recommended that … approve',
             'the one thing you are asking for',
             'It is recommended that the committee approve the facility.',
             'openform'),
            ('The committee may wish to …', 'an invitation to notice',
             'The committee may wish to note the three risks at annex 2.',
             'speech'),
            ('… should …', 'your advice, which they may refuse',
             'The limit should be reviewed annually.', 'balance'),
            ('The committee approved …', 'the record, in the past and the '
                                         'active',
             'The committee approved the facility, subject to paragraph 7.',
             'tick')],
g_mnemonic_cap='Four frames. The first three belong in a paper and the '
               'fourth belongs in a minute, and never the other way round.',
g_mnemonic_note='Propose, record, decide. The subjunctive after it is '
                'recommended that drops the -s, and it is the one piece of '
                'old grammar that every committee paper still uses.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing frame, and say whether the line '
                         'belongs in a paper or in a minute.',
      example='____________ the committee approve the facility.  →  It is '
              'recommended that',
      how='Ask whether the sentence is asking for something or recording '
          'something.',
      pairs=[['____________ the committee approve the facility.',
              'It is recommended that'],
             ['____________ note the three risks at annex 2.',
              'The committee may wish to'],
             ['The limit ____________ be reviewed annually.', 'should'],
             ['____________ the facility, subject to paragraph 7.',
              'The committee approved'],
             ['____________ the second release be tied to test two.',
              'It is recommended that'],
             ['____________ to tie the second release to test two.',
              'The committee declined']]),
 dict(kind='short', rubric='Turn each decision into the sentence a paper '
                           'would have used, and say what you had to add.',
      example='The committee approved the facility.  →  It is recommended '
              'that the committee approve the facility.',
      how='Move from the past to the recommendation, drop the -s after '
          'that, and add the reason the paper would have carried.',
      pairs=[['The committee approved the facility.',
              'It is recommended that the committee approve the facility'],
             ['The committee raised the limit to the new level.',
              'It is recommended that the limit be raised to the new '
              'level'],
             ['The committee noted the three risks.',
              'The committee may wish to note the three risks'],
             ['The committee agreed an annual review.',
              'It is recommended that the limit be reviewed annually']]),
 dict(kind='choice', rubric='Choose the line a committee could vote on '
                            'without amending it, and say what is wrong '
                            'with the other.',
      example='a) It is recommended that something be done about the '
              'limit.   b) It is recommended that the limit be raised to '
              'the new level.  →  b',
      pairs=[['a) It is recommended that something be done about the '
              'limit.   b) It is recommended that the limit be raised to '
              'the new level.', 'b'],
             ['a) The committee may wish to consider the position.   b) The '
              'committee may wish to note the three risks at annex 2.',
              'b'],
             ['a) It is recommended that the committee approves the '
              'facility.   b) It is recommended that the committee approve '
              'the facility.', 'b'],
             ['a) The committee approved the facility, subject to '
              'paragraph 7.   b) The committee was broadly supportive of '
              'the facility.', 'a']]),
 dict(kind='gap', rubric='Write should or must, and say where the force of '
                         'it comes from.',
      example='The return ____________ be filed by 31 March.  →  must',
      pairs=[['The return ____________ be filed by 31 March.', 'must'],
             ['The limit ____________ be reviewed annually.', 'should'],
             ['A conflict ____________ be declared before the item is '
              'taken.', 'must'],
             ['The paper ____________ reach members three days in '
              'advance.', 'should'],
             ['A decision taken without a quorum ____________ not be '
              'recorded as a decision.', 'must'],
             ['The chair ____________ ask whether anybody wishes to '
              'dissent.', 'should']]),
],
p3_ask='Which of the four frames does your own committee paper use '
       'wrongly?',
p3_icons=['openform', 'speech', 'balance', 'tick'],
p3_recap=['Three frames belong in a paper: it is recommended that, the '
          'committee may wish to, and should.',
          'One frame belongs in a minute: the committee approved, in the '
          'past and the active, with its conditions.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The exact words voted on are the ____________ .  →  '
              'resolution',
      how='The eight terms are on the preview page.',
      pairs=[['A body with written terms of reference is a ____________ .',
              'committee'],
             ['The number below which nothing is decided is the '
              '____________ .', 'quorum'],
             ['A numbered matter with a paper behind it is an '
              '____________ .', 'agenda item'],
             ['The record of the decision, its owner and its date is the '
              '____________ .', 'minute'],
             ['To support a proposal so it can be voted on is to '
              '____________ it.', 'second'],
             ['A recorded refusal to vote either way is an ____________ .',
              'abstention'],
             ['The exact words put to the vote are the ____________ .',
              'resolution'],
             ['A member’s recorded disagreement is a ____________ .',
              'dissent']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='the chair / the secretary / the quorum / the member  —  a '
              'quorum is a number, not a person',
      pairs=[['the chair / the secretary / the quorum / the member',
              'the quorum'],
             ['the abstention / the dissent / the casting vote / the '
              'pre-read', 'the pre-read'],
             ['the conflict declaration / the recusal / the terms of '
              'reference / the standing item', 'the terms of reference'],
             ['to second / to abstain / to dissent / the minute',
              'the minute']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to ____________ a proposal  →  second',
      pairs=[['to ____________ a proposal', 'second'],
             ['to ____________ a resolution', 'put'],
             ['to be ____________ ', 'quorate'],
             ['to ____________ a decision', 'minute'],
             ['to record a ____________ ', 'dissent'],
             ['the ____________ of reference', 'terms']]),
 dict(kind='short', rubric='Answer about your own bank, in a few words, and '
                           'say what you would change in your own words.',
      example='Who writes the minute where you work?  (your own answer)',
      how='Answer about committees your own bank actually runs. Nobody '
          'marks this one.',
      pairs=[['Which committee in your bank has the clearest terms of '
              'reference?', 'your own answer'],
             ['Who writes the papers, and who writes the minute?',
              'your own answer'],
             ['When did you last see an interest declared out loud?',
              'your own answer'],
             ['Has a dissent ever been recorded where you work?',
              'your own answer']]),
 dict(kind='match', rubric='Match each practice with the person it exists '
                           'to protect.',
      how='Say the whole sentence, not only the word.',
      example='the conflict declaration  —  the members who would '
              'otherwise be asked to trust one',
      pairs=[['the conflict declaration',
              'the members who would otherwise be asked to trust one'],
             ['the quorum', 'everybody whose decision this is supposed to '
                            'be'],
             ['the recorded dissent',
              'the dissenter, and the committee that weighed the risk'],
             ['the owner and date in a minute',
              'the officer who inherits the work'],
             ['the resolution read out before the vote',
              'the members, who must vote on the sentence that is '
              'minuted'],
             ['the terms of reference',
              'whoever would otherwise be bound by a decision not the '
              'committee’s']]),
],
p4_ask='Which of these six practices is weakest in your own bank, and what '
       'does that cost?',
p4_recap=['Five drills on the eight terms, including whom each committee '
          'practice exists to protect.',
          'Every practice on this page protects somebody who is not in the '
          'room, which is why none of them is a formality.'],
listen_intro='Three recordings. The first is a committee taking a decision '
             'properly in six minutes. The second is the same decision '
             'taken badly in three. The third is a chair stopping a member '
             'from deciding something that is not the committee’s.',
listening=[
 dict(title='Six minutes, done properly', genre='committee meeting',
      speakers=['Dr Samar Kheir', 'Delal Osman'],
      what='Dr Samar Kheir in the chair taking one agenda item through '
           'declaration, quorum, proposal, discussion, vote and minute, '
           'with Delal Osman as the officer who wrote the paper',
      point='A decision taken properly takes about six minutes and leaves '
            'nothing for anybody to reconstruct afterwards.',
      conv_lines=[['L', 'Item four. Any interests before we start?'],
                  ['R', 'None from me. Mazen has declared one and '
                        'withdrawn.'],
                  ['L', 'Minuted. We are four, so we are quorate.'],
                  ['R', 'The recommendation is on the first page.'],
                  ['L', 'Read the resolution as you want it minuted.'],
                  ['R', 'That the committee approve the facility, subject '
                        'to paragraph 7.']],
      conv_note='Four moves before anybody discusses anything: interests, '
                'quorum, the recommendation, the exact words.',
      conv_cap='Six minutes, and every one of the seven steps from the '
               'warm-up has happened.',
      fig=F.step_sequence('SIX MINUTES, STEP BY STEP',
          ['interests are asked for, declared and minuted',
           'the quorum is stated out loud, not assumed',
           'the officer reads the recommendation from the first page',
           'the resolution is read in the words it will be minuted in',
           'it is proposed, seconded, and then discussed',
           'the vote is taken and the abstention is recorded by name',
           'the owner and the date go into the minute before the next item'],
          stop_points=[4, 7],
          note='The two stop points are the words and the owner. Both are '
               'what somebody will read in a year.'),
      fig_cap='Seven steps in six minutes. The seventh is the one that is '
              'skipped when the agenda is long.',
      script=[['Samar', 'Item four. Before anything else: any interests?'],
              ['Delal', 'None from me. Mazen declared one and has '
                        'withdrawn.'],
              ['Samar', 'Thank you. That is minuted, with the time he '
                        'left.'],
              ['Delal', 'He left at ten past.'],
              ['Samar', 'Ten past. We are four of six, so we are quorate.'],
              ['Delal', 'The quorum is three.'],
              ['Samar', 'It is. I say it aloud because next month it may '
                        'be two.'],
              ['Delal', 'Shall I take you through the paper?'],
              ['Samar', 'Read me the recommendation first. Only that.'],
              ['Delal', 'It is recommended that the committee approve the '
                        'facility.'],
              ['Samar', 'Subject to anything?'],
              ['Delal', 'Subject to the two conditions at paragraph '
                        'seven.'],
              ['Samar', 'Good. Now read the resolution as you want it '
                        'minuted.'],
              ['Delal', 'That the committee approve the facility, subject '
                        'to paragraph seven.'],
              ['Samar', 'Everybody has the words. Who proposes?'],
              ['Delal', 'I am the author. I cannot propose it.'],
              ['Samar', 'Quite right. Ghassan proposes. Who seconds?'],
              ['Delal', 'Fadi seconds, he says.'],
              ['Samar', 'Seconded. Now we discuss it, and not before.'],
              ['Delal', 'May I say one thing about the second condition?'],
              ['Samar', 'You may. You wrote it, so say it plainly.'],
              ['Delal', 'It ties the second release to a test not yet '
                        'defined.'],
              ['Samar', 'Then the committee is approving something '
                        'undefined.'],
              ['Delal', 'It is. I would rather you knew that than not.'],
              ['Samar', 'That is the most useful sentence in the paper.'],
              ['Delal', 'Should I have written it on the first page?'],
              ['Samar', 'You should. A risk in paragraph nineteen is '
                        'hidden.'],
              ['Samar', 'Does anybody want the resolution amended?'],
              ['Delal', 'Ghassan suggests adding the words to be defined by '
                        'treasury.'],
              ['Samar', 'With a date, or it is the same problem in '
                        'different words.'],
              ['Delal', 'By the end of March, he says.'],
              ['Samar', 'Then read the amended resolution back to me.'],
              ['Delal', 'That the committee approve the facility, subject '
                        'to paragraph seven, the second test to be defined '
                        'by treasury by 31 March.'],
              ['Samar', 'Those in favour. Three. Against, none.'],
              ['Delal', 'One abstention.'],
              ['Samar', 'Name, and whether a reason is offered.'],
              ['Delal', 'Dr Kheir abstains. No reason offered.'],
              ['Samar', 'Minute it with my name. An abstention without a '
                        'name is useless.'],
              ['Delal', 'Carried, then, three to nil with one '
                        'abstention.'],
              ['Samar', 'Now the owner and the date, before we move on.'],
              ['Delal', 'Treasury owns the test definition, by 31 March.'],
              ['Samar', 'And who chases treasury on 1 April?'],
              ['Delal', 'The secretary, from the action list.'],
              ['Samar', 'One more thing before item five, for the '
                        'record.'],
              ['Delal', 'The background paragraph?'],
              ['Samar', 'The background paragraph. It says the '
                        'committee looked at this borrower in June.'],
              ['Delal', 'It did, and declined a smaller facility.'],
              ['Samar', 'Then say so, with the minute reference. Not '
                        'looked at. Declined.'],
              ['Delal', 'I thought it read as arguing against the '
                        'paper.'],
              ['Samar', 'It reads as a committee that remembers what it '
                        'decided.'],
              ['Delal', 'And if a member asks why we are approving it '
                        'now?'],
              ['Samar', 'Then the paper has already told them what '
                        'changed, in one line.'],
              ['Delal', 'The sponsor put in more of its own money.'],
              ['Samar', 'That line belongs on the first page, beside '
                        'the recommendation.'],
              ['Delal', 'I will move it tonight and reissue the '
                        'paper.'],
              ['Samar', 'No. The paper stands as the committee saw it. '
                        'Put it in the minute.'],
              ['Delal', 'Understood. Background, the June decision, and '
                        'what changed.'],
              ['Samar', 'Then item four is finished. Six minutes. Item '
                        'five.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['What should happen before anybody discusses an item?',
                 'Why would a chair say the quorum out loud when everybody '
                 'knows it?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say why the chair '
                 'insists on it.',
          example='An abstention without a ____________ is useless.  →  '
                  'name',
          pairs=[['An abstention without a ____________ is useless.',
                  'name'],
                 ['We are four of six, so we are ____________ .',
                  'quorate'],
                 ['I am the author. I cannot ____________ it.', 'propose'],
                 ['A risk in paragraph nineteen is ____________ .',
                  'hidden'],
                 ['With a ____________ , or it is the same problem in '
                  'different words.', 'date'],
                 ['Treasury owns the test ____________ , by 31 March.',
                  'definition']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which line of the '
                 'recording settles it.',
          example='Why can the author not propose it?  (she wrote it)',
          pairs=[['Why can the author not propose her own paper?',
                  'proposing and writing are two of the three jobs'],
                 ['What was wrong with the second condition?',
                  'it tied a release to a test not yet defined'],
                 ['What did the amendment have to include?',
                  'a date, or it was the same problem reworded'],
                 ['What happens before the committee moves on?',
                  'the owner and the date go into the minute']])}),

 dict(title='Three minutes, done badly', genre='chaired discussion',
      speakers=['Mazen Dib', 'Delal Osman'],
      what='Mazen Dib in the chair taking the same item in three minutes, '
           'and the four things that are missing afterwards',
      point='A decision taken in three minutes is not faster; it is the '
            'same decision with the record left out.',
      conv_lines=[['L', 'Item four. We all know this one. Agreed?'],
                  ['R', 'May I read the recommendation?'],
                  ['L', 'No need. Everybody has read the paper.'],
                  ['R', 'Nobody has said what we are approving.'],
                  ['L', 'The facility. Agreed. Next item.'],
                  ['R', 'Subject to paragraph seven, or not?']],
      conv_note='Nothing here is dishonest. Four things are simply absent, '
                'and each of them will be needed.',
      conv_cap='Three minutes saved, and four questions created that nobody '
               'in the room can answer in April.',
      fig=F.contrast('WHAT WAS SAVED, AND WHAT WAS LOST',
          'saved', ['three minutes of the agenda',
                    'the author reading one sentence aloud',
                    'the chair asking about interests',
                    'counting four people'],
          'lost', ['what exactly was approved',
                   'whether paragraph seven applies',
                   'whether Mazen should have withdrawn',
                   'whether the meeting was quorate at all'],
          'four small economies',
          'four questions with no answer in April'),
      fig_cap='The column on the right is what somebody has to reconstruct, '
              'from memory, after the officer has left.',
      script=[['Mazen', 'Item four. The facility. We all know this one.'],
              ['Delal', 'May I read the recommendation out?'],
              ['Mazen', 'There is no need. Everybody has the paper.'],
              ['Delal', 'Three members had it last night.'],
              ['Mazen', 'It is four pages. Are we agreed?'],
              ['Delal', 'Agreed to what, exactly?'],
              ['Mazen', 'To the facility. What else would it be?'],
              ['Delal', 'The paper recommends it subject to two '
                        'conditions.'],
              ['Mazen', 'Then subject to the conditions. Next item.'],
              ['Delal', 'Which conditions? There are four in the paper.'],
              ['Mazen', 'The ones in your recommendation.'],
              ['Delal', 'Those are paragraph seven. Shall I say so?'],
              ['Mazen', 'Say what you like. We are agreed in substance.'],
              ['Delal', 'May I ask about interests before we close it?'],
              ['Mazen', 'Nobody has any.'],
              ['Delal', 'Your brother-in-law is a director of the '
                        'borrower.'],
              ['Mazen', 'That is not an interest. I have no shareholding.'],
              ['Delal', 'It may not be. It still has to be declared.'],
              ['Mazen', 'Declare it, then. Write it in the minute.'],
              ['Delal', 'Declared, and do you withdraw?'],
              ['Mazen', 'I am the chair. There would be no meeting.'],
              ['Delal', 'There would be three others, which is the '
                        'quorum.'],
              ['Mazen', 'We are only three today. Fadi is travelling.'],
              ['Delal', 'Then if you withdraw we are two, and not '
                        'quorate.'],
              ['Mazen', 'So the item waits a fortnight.'],
              ['Delal', 'Or it waits until Thursday, when Fadi is back.'],
              ['Mazen', 'The borrower wants an answer this week.'],
              ['Delal', 'The borrower is not the reason the quorum '
                        'exists.'],
              ['Mazen', 'That is a very easy thing to say from your side of '
                        'the table.'],
              ['Delal', 'It is. It is also what I would have to write in '
                        'the minute.'],
              ['Mazen', 'What exactly would you write?'],
              ['Delal', 'That the chair declared an interest and did not '
                        'withdraw.'],
              ['Mazen', 'And in April somebody reads that.'],
              ['Delal', 'In April, or in two years, by somebody with a '
                        'reason to look.'],
              ['Mazen', 'Put it to Thursday. Same paper, same '
                        'recommendation.'],
              ['Delal', 'And on Thursday you declare it again and '
                        'withdraw.'],
              ['Mazen', 'I withdraw, and Dr Kheir takes the chair for item '
                        'four.'],
              ['Delal', 'I will write the minute for today as deferred.'],
              ['Mazen', 'Deferred for quorum, not for anything else.'],
              ['Delal', 'Deferred for quorum following a declaration. Both '
                        'facts.'],
              ['Mazen', 'Both facts. You are going to be difficult to work '
                        'with.'],
              ['Mazen', 'Name them, and I will stop arguing about '
                        'them.'],
              ['Delal', 'What we are approving, in the words that get '
                        'minuted.'],
              ['Mazen', 'Second.'],
              ['Delal', 'Whether anybody in the room has an interest in '
                        'it.'],
              ['Mazen', 'Third.'],
              ['Delal', 'Whether there are enough of us for it to be a '
                        'decision.'],
              ['Mazen', 'And the fourth, which I can guess.'],
              ['Delal', 'Who does the work afterwards, and by when.'],
              ['Mazen', 'None of those four is about trusting me.'],
              ['Delal', 'None of them. That is rather the point of '
                        'them.'],
              ['Mazen', 'A committee that only works when its members '
                        'are honest.'],
              ['Delal', 'Is a committee nobody outside it can rely '
                        'on.'],
              ['Mazen', 'Then read me the four on Thursday, before item '
                        'one.'],
              ['Delal', 'I will put them at the top of the agenda '
                        'paper.'],
              ['Mazen', 'Not at the top. In the terms of reference, '
                        'where they already are.'],
              ['Delal', 'Only on Tuesdays, and only about four things.']],
      pre=dict(rubric='Before you listen, answer from the first recording.',
          how='Two sentences each, in pairs. Then listen and compare.',
          items=['What four things can be left out to save three minutes?',
                 'Who is the quorum there for?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say what it '
                 'changes.',
          example='The borrower is not the reason the ____________ exists.  '
                  '→  quorum',
          pairs=[['The borrower is not the reason the ____________ '
                  'exists.', 'quorum'],
                 ['It may not be an interest. It still has to be '
                  '____________ .', 'declared'],
                 ['Then if you withdraw we are two, and not '
                  '____________ .', 'quorate'],
                 ['Deferred for quorum following a ____________ .',
                  'declaration'],
                 ['Those are paragraph ____________ .', 'seven'],
                 ['In April, or in two ____________ , by somebody with a '
                  'reason to look.', 'years']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which line of the '
                 'recording settles it.',
          example='Why was the item deferred?  (for quorum, after a '
                  'declaration)',
          pairs=[['Why was the item deferred in the end?',
                  'for quorum, following a declaration'],
                 ['Why does Delal insist the minute carry both facts?',
                  'somebody will read it with a reason to look'],
                 ['What was the chair’s argument for not withdrawing?',
                  'that he is the chair and there would be no meeting'],
                 ['What was wrong with that argument?',
                  'three others are the quorum, and only two were '
                  'present']])}),

 dict(title='That is not ours to decide', genre='colleague exchange',
      speakers=['Dr Samar Kheir', 'Ghassan Mourad'],
      what='Dr Samar Kheir stopping Ghassan Mourad from taking a decision '
           'that belongs to another body, and the two of them reading the '
           'terms of reference to find out whose it is',
      point='Half of what arrives at a committee is somebody else’s '
            'decision, and the terms of reference are read before the '
            'papers, not after the argument.',
      conv_lines=[['L', 'Stop. Is this ours at all?'],
                  ['R', 'It is on our agenda, so somebody thought so.'],
                  ['L', 'Read me what our terms of reference cover.'],
                  ['R', 'Credit exposures above the branch limit.'],
                  ['L', 'This is a change to the limit itself.'],
                  ['R', 'Which belongs to the board, not to us.']],
      conv_note='Being on the agenda is not the same as being within the '
                'terms of reference, and the secretary who put it there is '
                'not the one who decides.',
      conv_cap='Four minutes with the terms of reference, and a decision '
               'that would have been void goes where it belongs.',
      fig=F.mini_table('WHOSE DECISION IS THIS?',
          ['The question', 'Where it belongs'],
          [['a single exposure above the branch limit',
            'the credit committee: this one'],
           ['a change to the branch limit itself', 'the board'],
           ['the concentration of a funding source',
            'the assets and liabilities committee'],
           ['whether a structure is permissible',
            'the Shariah supervisory board, where one applies']],
          highlight=[1]),
      fig_cap='Four questions that all look like credit. Only the first one '
              'is this committee’s.',
      script=[['Samar', 'Before we start on item six. Is this ours?'],
              ['Ghassan', 'It is on the agenda.'],
              ['Samar', 'So was a car park in 2019. Read me the terms of '
                        'reference.'],
              ['Ghassan', 'Credit exposures above the branch limit, and '
                          'their conditions.'],
              ['Samar', 'And what is item six asking us to do?'],
              ['Ghassan', 'To raise the branch limit from its current '
                          'level.'],
              ['Samar', 'Which is not an exposure. It is the limit '
                        'itself.'],
              ['Ghassan', 'The paper says the committee is asked to '
                          'approve.'],
              ['Samar', 'The paper is wrong, and the person who wrote it is not at '
                        'fault.'],
              ['Ghassan', 'Whose, then?'],
              ['Samar', 'Whoever read it and put it on this agenda.'],
              ['Ghassan', 'So we send it to the board.'],
              ['Samar', 'We do. And we do one more thing.'],
              ['Ghassan', 'Which is?'],
              ['Samar', 'We minute that we considered it outside our terms '
                        'of reference.'],
              ['Ghassan', 'Why minute it? We are not deciding anything.'],
              ['Samar', 'Because in a year somebody will ask why we '
                        'didn’t.'],
              ['Ghassan', 'And the minute answers them in one line.'],
              ['Samar', 'In one line, with the paragraph of the terms of '
                        'reference.'],
              ['Ghassan', 'May I say something uncomfortable?'],
              ['Samar', 'Please.'],
              ['Ghassan', 'If we send it up, it will not be decided for six '
                          'weeks.'],
              ['Samar', 'That is true and it is not a reason.'],
              ['Ghassan', 'It is a reason for asking the board to take it '
                          'sooner.'],
              ['Samar', 'That is a different sentence, and a good one.'],
              ['Ghassan', 'So the minute says it goes up, and asks for an '
                          'early sitting.'],
              ['Samar', 'With the reason: the branch is turning business '
                        'away.'],
              ['Ghassan', 'Which is a fact we can evidence.'],
              ['Samar', 'Then evidence it, in two lines, as an annex.'],
              ['Ghassan', 'How often does this happen, in your '
                          'experience?'],
              ['Samar', 'On perhaps one item in six, across the '
                        'committees I sit on.'],
              ['Ghassan', 'That is a great deal of misdirected paper.'],
              ['Samar', 'It is. The remedy is dull and it works.'],
              ['Ghassan', 'The secretary checks the terms of reference '
                          'before issuing the agenda.'],
              ['Samar', 'And writes the paragraph number beside each '
                        'item.'],
              ['Ghassan', 'Beside each item. Nobody could argue with '
                          'that.'],
              ['Samar', 'Nobody will. They will simply forget, so it goes '
                        'in the standing instructions.'],
              ['Ghassan', 'I will draft that this afternoon.'],
              ['Samar', 'And one last thing, which is the real point.'],
              ['Ghassan', 'Go on.'],
              ['Samar', 'A decision outside our terms of reference is not a '
                        'bad decision.'],
              ['Ghassan', 'It is not a decision at all.'],
              ['Ghassan', 'And then it is found by somebody with a '
                          'reason to look.'],
              ['Samar', 'An auditor, or a lawyer, or the officer who '
                        'inherits the file.'],
              ['Ghassan', 'What happens to the facility in the '
                          'meantime?'],
              ['Samar', 'It has been drawn, repaid and forgotten. That '
                        'is not the problem.'],
              ['Ghassan', 'The problem is the next one, decided the same '
                          'way.'],
              ['Samar', 'The problem is that nobody can say who owns the '
                        'limit any more.'],
              ['Ghassan', 'Because the committee has been setting it, '
                          'item by item.'],
              ['Samar', 'Quietly, and in good faith, and without ever '
                        'deciding to.'],
              ['Ghassan', 'I will put the paragraph numbers on the '
                          'agenda from next month.'],
              ['Samar', 'It is not a decision at all, and nobody notices '
                        'for two years.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['Does being on the agenda make something a committee’s '
                 'decision?',
                 'What would you read first when the papers arrive?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say why the chair '
                 'returns to it.',
          example='A decision outside our terms of reference is not a '
                  'decision at ____________ .  →  all',
          pairs=[['A decision outside our terms of reference is not a '
                  'decision at ____________ .', 'all'],
                 ['Which is not an exposure. It is the ____________ '
                  'itself.', 'limit'],
                 ['Because in a year somebody will ask why we '
                  '____________ .', 'didn’t'],
                 ['The branch is turning business ____________ .', 'away'],
                 ['On perhaps one item in ____________ .', 'six'],
                 ['It goes in the standing ____________ .', 'instructions']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which line of the '
                 'recording settles it.',
          example='Whose decision is the branch limit?  (the board’s)',
          pairs=[['Whose decision is a change to the branch limit?',
                  'the board’s'],
                 ['Why minute a decision the committee is not taking?',
                  'somebody will ask in a year why it did not'],
                 ['What is the good version of the six-week argument?',
                  'asking the board to take it sooner, with the reason'],
                 ['What is the dull remedy?',
                  'the secretary checks the terms of reference before '
                  'issuing the agenda']])}),
],
read_intro='Three texts. The first is a committee paper with its '
           'recommendation on the first page. The second is a minute that '
           'records a dissent, and why that protects everybody. The third '
           'is the terms of reference of a credit committee, read closely.',
reading=[
 dict(title='A paper with its recommendation on page one',
      genre='committee paper',
      source='Barada Bank, credit committee, paper 4 of 11',
      source_tier='internal',
      point='A paper is read by people with thirty files that afternoon, so '
            'the ask and the worst fact both belong on the first page.',
      fig=F.mini_table('A FOUR-PAGE PAPER, IN ORDER',
          ['Page', 'What is on it'],
          [['page 1', 'the recommendation, the three risks, and the ask'],
           ['page 2', 'the borrower, the facility and the security'],
           ['page 3', 'the figures, and what they assume'],
           ['page 4', 'the conditions, numbered, at paragraph 7']],
          highlight=[0]),
      fig_cap='Four pages. A member who reads only the first one should '
              'still be able to vote.',
      text=['A committee paper is not an essay and it is not a defence. It '
            'is a document written for people who will read it for four '
            'minutes each, between two other papers, and who then have to '
            'vote on a sentence. Everything about its shape follows from '
            'that.',
            'The recommendation goes on the first page, in the words the '
            'resolution will use. It is recommended that the committee '
            'approve the facility, subject to the two conditions at '
            'paragraph 7. A member who reads nothing else knows what is '
            'being asked. A paper that saves its recommendation for page '
            'four is asking its readers to find the ask, and some of them '
            'will not.',
            'Under the recommendation come the three risks, in the order '
            'the paper judges most serious first, each in one sentence. This is the '
            'part new officers resist, because it reads like arguing '
            'against yourself. It is the opposite: a risk the author names '
            'is a risk the committee weighed, and a risk the committee '
            'weighed cannot be held against the author later. A risk left '
            'in paragraph nineteen is hidden, whatever the author intended.',
            'The second page describes the borrower, the facility and the '
            'security, and contains nothing the first page needed. The '
            'third page gives the figures, and beside each one the '
            'assumption it rests on, because a figure with no assumption '
            'beside it will be read as a fact and quoted as one for three '
            'years. The fourth page carries the conditions, numbered, so '
            'that the resolution can point at them instead of repeating '
            'them.',
            'There is a discipline about the recommendation itself that is '
            'easy to state and hard to follow. It must be a thing the '
            'committee can vote on without amending it. It is recommended '
            'that something be done about the limit is not a '
            'recommendation; it is an invitation to hold a discussion. It '
            'is recommended that the limit be raised to the new level, with '
            'effect from 1 April, is a recommendation, and a committee can '
            'approve it, refuse it, or change the date and approve it.',
            'One more habit separates a paper that is useful from a paper '
            'that is merely complete. Where the author believes a risk '
            'can be removed by the committee itself, she says so under '
            'the risk, in one line, as a possible amendment. The '
            'committee may wish to make the definition of the second '
            'completion test a condition of this approval. The chair '
            'then has the amendment in front of him in words that can be '
            'voted on, and the discussion lasts ninety seconds instead '
            'of ten minutes. An author who leaves the committee to '
            'invent its own wording at the table has given up the one '
            'piece of influence the paper legitimately carries.',
            'The last rule concerns what the paper does not do. It does not '
            'record anything. If the author knows what the committee '
            'decided last time, that belongs in one line of background with '
            'the minute reference beside it, and never in the private '
            'account of the discussion. The paper proposes. The minute '
            'records. The committee decides. An author who blurs those '
            'three has made the committee’s work harder and her own '
            'position worse.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What does a member who reads only the first page need?',
                 'Why would an author name the risks against her own '
                 'recommendation?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='A risk left in paragraph nineteen is ____________ .  →  '
                  'hidden',
          pairs=[['A risk left in paragraph nineteen is ____________ .',
                  'hidden'],
                 ['A risk the author names is a risk the committee '
                  '____________ .', 'weighed'],
                 ['A figure with no assumption beside it will be read as a '
                  '____________ .', 'fact'],
                 ['It must be a thing the committee can vote on without '
                  '____________ it.', 'amending'],
                 ['The paper proposes. The minute ____________ .',
                  'records'],
                 ['They read it for four ____________ each.', 'minutes']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the text '
                 'settles it.',
          example='What goes on page one?  (the recommendation, the three '
                  'risks and the ask)',
          pairs=[['What belongs on the first page?',
                  'the recommendation, the three risks and the ask'],
                 ['Why does each figure carry its assumption?',
                  'otherwise it is quoted as a fact for three years'],
                 ['What makes a recommendation votable?',
                  'that it can be approved without being amended'],
                 ['What must a paper never do?',
                  'record anything; the minute does that']])}),

 dict(title='A minute that records a dissent', genre='minute',
      source='Barada Bank, assets and liabilities committee, minute '
             'extract',
      source_tier='internal',
      point='A recorded dissent protects the dissenter, the committee and '
            'the institution, and it is written in terms the dissenter '
            'would accept.',
      fig=F.contrast('TWO WAYS TO MINUTE A DISAGREEMENT',
          'the version that protects nobody',
          ['after some discussion the committee agreed',
           'one member was not entirely comfortable',
           'concerns were expressed about concentration',
           'it was felt that the risk was manageable'],
          'the version that protects everybody',
          ['the resolution carried, three to one',
           'Mr Mourad dissented, and asked that his reasons be recorded',
           'he considered the funding too concentrated to support '
           'five-year lending',
           'the committee accepted the concentration against the funding '
           'gain, and recorded both'],
          'four sentences nobody can act on',
          'four sentences a supervisor can follow'),
      fig_cap='The left column is kinder to read and useless. The right '
              'column is what a dissent is for.',
      text=['Most minutes in most banks record agreement, because most '
            'decisions are agreed. The minute that matters is the one where '
            'somebody did not agree, and the practice there is worth '
            'setting out exactly, because it is almost always done badly '
            'and the cost of doing it badly falls years later on people who '
            'were not in the room.',
            'The extract records a deposit decision taken by four members. '
            'The resolution carried three to one. The member who voted '
            'against asked for his reasons to be recorded, which he is '
            'entitled to do, and the minute gives them in two sentences: '
            'that in his view the funding was too concentrated in one '
            'counterparty, and that the ninety-day callability was not '
            'consistent with five-year lending. Nothing in those two '
            'sentences is softened and nothing is argued with.',
            'What the minute then does is the part people forget. It '
            'records what the majority weighed against those reasons. The '
            'committee accepted the concentration in view of the funding '
            'gain, noted the callability, and set a review at ninety days '
            'with treasury as owner. That sentence is the whole value of '
            'the dissent: it establishes that the risk was not missed. A '
            'committee that overruled a stated risk, knowingly, with a '
            'review in place, has behaved properly. A committee that never '
            'heard the risk has not, and a minute saying concerns were '
            'expressed cannot tell the two apart.',
            'The dissent is written in the dissenter’s own terms, and the '
            'draft minute goes to him before it is issued. This is not '
            'politeness. A dissent paraphrased by the majority is worth '
            'nothing, because the one person who could confirm it is the '
            'one whose words were changed. Where he and the secretary '
            'cannot agree on the wording, the practice in this bank is to '
            'record his sentence in quotation marks and the committee’s '
            'summary beside it.',
            'There is a tone to all this that is worth naming. A dissent is '
            'not a complaint and it is not a prediction of disaster. The '
            'member is not saying the decision is improper; he is saying '
            'that on the facts he would have decided otherwise, and he '
            'wants that on the record. Minuted in those terms it costs the '
            'committee nothing and it leaves the member able to sit in the '
            'next meeting without rancour, which is the practical test of '
            'whether a committee works.',
            'Finally, the abstention. An abstention is minuted by name, '
            'with a reason where one is offered and the words no reason '
            'offered where one is not. Members sometimes ask why. The '
            'answer is that in two years the pattern of who abstained on '
            'what is read by somebody asking whether a committee was '
            'functioning, and a run of unexplained abstentions by one '
            'member is a question worth asking. An abstention recorded '
            'without a name answers nothing and protects nobody, including '
            'the member who abstained.'],
      pre=dict(rubric='Before you read, answer from the first text.',
          how='Two sentences each, in pairs. Then read and compare.',
          items=['Who is protected by a recorded dissent?',
                 'What can a minute saying concerns were expressed not '
                 'tell you?']),
      **{'while': dict(kind='short',
          rubric='Read, then answer in the words of the text, and say which '
                 'paragraph settles it.',
          example='How did the resolution carry?  →  three to one',
          pairs=[['How did the resolution carry?', 'three to one'],
                 ['What does the dissent establish?',
                  'that the risk was not missed'],
                 ['Why does the draft minute go to the dissenter?',
                  'a dissent paraphrased by the majority is worth '
                  'nothing'],
                 ['What words are used where no reason is offered for an '
                  'abstention?', 'no reason offered']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which line of the text '
                 'settles it.',
          example='What is the practical test of a working committee?  (the '
                  'dissenter can sit in the next meeting)',
          pairs=[['What did the committee weigh against the dissent?',
                  'the funding gain, with a ninety-day review'],
                 ['What is done when the wording cannot be agreed?',
                  'his sentence in quotation marks, the committee’s '
                  'summary beside it'],
                 ['Why is an abstention minuted by name?',
                  'in two years the pattern is read by somebody'],
                 ['What is a dissent not?',
                  'a complaint, or a prediction of disaster']])}),

 dict(title='Terms of reference, read closely',
      genre='argued explanation',
      source='the Institute of Banking Studies, governance handbook',
      source_tier='published',
      point='A committee can only decide what its terms of reference give '
            'it, and about one item in six that reaches a committee belongs '
            'somewhere else.',
      fig=F.step_sequence('WHAT HAPPENS TO A DECISION TAKEN OUTSIDE THE '
                          'TERMS OF REFERENCE',
          ['the item is put on an agenda by somebody reading the subject, '
           'not the terms',
           'the committee takes it, in good faith, and minutes a decision',
           'the decision is acted on, and nothing goes wrong for two years',
           'an examiner or an auditor reads the terms of reference and the '
           'minute together',
           'the decision is found to be void, and so is everything resting '
           'on it',
           'the body that should have decided it is asked to ratify it, '
           'retrospectively'],
          stop_points=[1, 5],
          note='Two stop points: the agenda, where it costs four minutes to '
               'prevent, and the finding, where it costs a year to repair.'),
      fig_cap='Six steps. Everybody in the first three behaved perfectly '
              'reasonably.',
      text=['A committee is a creature of its terms of reference. That '
            'phrase sounds like something a lawyer says to end a '
            'conversation, and it has a plain practical meaning: a '
            'committee may decide what its terms of reference give it to '
            'decide, and nothing else. A decision outside them is not a bad '
            'decision or a brave decision. It is void, and so is anything '
            'built on it.',
            'The handbook sets out the terms of reference of a typical '
            'credit committee and then reads them against four questions '
            'that arrive on its agenda. The first is a single exposure '
            'above the branch limit. That is squarely within the terms, and '
            'the committee decides it. The second is a proposal to raise '
            'the branch limit itself, which is not an exposure at all; it '
            'is the framework inside which exposures are decided, and it '
            'belongs to the board.',
            'The third question is harder and is the one that catches good '
            'committees. A large deposit is offered from a single '
            'counterparty on terms that are attractive and highly '
            'concentrated. It arrives at the credit committee because it '
            'involves a counterparty, and credit committees are where '
            'counterparties are discussed. But the decision is not about '
            'the creditworthiness of anybody; it is about the shape of the '
            'bank’s funding, which belongs to the assets and liabilities '
            'committee. The handbook notes drily that the question is '
            'almost always decided in the wrong room, and that the reason '
            'is the word counterparty.',
            'The fourth question is whether a particular structure is '
            'permissible under the bank’s Shariah governance. No credit '
            'committee anywhere may decide that, and the handbook is '
            'emphatic that a credit committee which forms a view on it has '
            'done something worse than exceeding its terms of reference: it '
            'has created a record that appears to answer a question only '
            'the Shariah supervisory board may answer. The committee’s own '
            'minute should say that the question was referred, with the '
            'date it was referred and to whom.',
            'The remedy the handbook proposes is dull and effective. The '
            'secretary writes beside each agenda item the paragraph of the '
            'terms of reference under which it is taken. Where no paragraph '
            'can be written, the item does not go on the agenda; it goes '
            'back to its author with the name of the body that should have '
            'it. Four minutes a week of somebody’s time, and the first stop '
            'point in the figure above never arrives.',
            'The handbook ends with the observation that matters most to '
            'anybody sitting on a committee. The members are not expected '
            'to know the boundaries of every body in the institution. They '
            'are expected to ask one question, out loud, when something '
            'feels large: is this ours? A chair who asks it on one item in '
            'six, and is wrong five of those six times, is doing the job '
            'properly.'],
      pre=dict(rubric='Before you read, answer from the second text.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What is a decision taken outside the terms of reference '
                 'worth?',
                 'Which word sends a funding question to the wrong '
                 'committee?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why it is the '
                 'turning point.',
          example='A decision outside them is ____________ .  →  void',
          pairs=[['A decision outside them is ____________ .', 'void'],
                 ['A committee is a creature of its terms of '
                  '____________ .', 'reference'],
                 ['The reason is the word ____________ .', 'counterparty'],
                 ['The committee’s own minute should say the question was '
                  '____________ .', 'referred'],
                 ['Where no paragraph can be written, the item does not go '
                  'on the ____________ .', 'agenda'],
                 ['They are expected to ask one question: is this '
                  '____________ ?', 'ours']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say which paragraph settles '
                 'it.',
          example='Whose is a large concentrated deposit?  (the assets and '
                  'liabilities committee)',
          pairs=[['Which of the four questions is squarely the credit '
                  'committee’s?',
                  'a single exposure above the branch limit'],
                 ['Why does the deposit question arrive in the wrong room?',
                  'because of the word counterparty'],
                 ['What should the minute say about a question of '
                  'permissibility?',
                  'that it was referred, with the date and to whom'],
                 ['What is the dull remedy?',
                  'the paragraph of the terms of reference beside each '
                  'agenda item']])}),
],
speaking=[
 dict(title='Proposing, seconding, and the words that get minuted',
      genre='committee role-play',
      point='The resolution is read out in the words it will be minuted in, '
            'before anybody votes on it.',
      rubric='In threes. One is the author and reads the recommendation. '
             'One is the chair and asks for the resolution in the words it '
             'will be minuted in. One proposes or seconds, and says what '
             'they are doing.',
      how='Use it is recommended that with no -s on the verb. Change roles '
          'after every item, so that each of you chairs once.',
      ask='In your own words, say what your committee votes on when nobody '
          'reads a resolution out.',
      icons=['openform', 'speech', 'tick'],
      conv=['Dr Samar Kheir', 'Delal Osman'],
      conv_lines=[['L', 'Read me the recommendation. Only that.'],
                  ['R', 'It is recommended that the committee approve the '
                        'facility.'],
                  ['L', 'Subject to anything?'],
                  ['R', 'Subject to the two conditions at paragraph '
                        'seven.'],
                  ['L', 'Now the resolution, in the words it will be '
                        'minuted in.'],
                  ['R', 'That the committee approve the facility, subject '
                        'to paragraph seven.']],
      conv_note='Three moves: the recommendation, what it is subject to, '
                'and the exact minuted words. Nothing is discussed yet.',
      model=[['Samar', 'Item four. Read the recommendation.'],
             ['Delal', 'It is recommended that the limit be raised to the '
                       'new level.'],
             ['Samar', 'With effect from when?'],
             ['Delal', 'With effect from 1 April.'],
             ['Samar', 'Then the resolution, as it will be minuted.'],
             ['Delal', 'That the limit be raised to the new level with '
                       'effect from 1 April.'],
             ['Samar', 'Who proposes? Not you; you wrote it.'],
             ['Delal', 'Mr Mourad proposes and Mr Khadra seconds.']],
      frame=[['Change this', 'to this'],
             ['the recommendation', 'it is recommended that … (no -s)'],
             ['what it is subject to', 'a numbered paragraph, not a '
                                       'summary'],
             ['the resolution', 'the exact words the minute will carry'],
             ['the proposer', 'anybody except the author']],
      fig=F.icon_cards('THREE THINGS BEFORE ANY DISCUSSION',
          [('the recommendation, read aloud', 'openform'),
           ('what it is subject to, by paragraph', 'attachment'),
           ('the resolution, in minuted words', 'tick')], cols=3,
          note='Then, and only then, the committee discusses it.'),
      fig_cap='Three cards. Skip the third and the room votes on one '
              'sentence while the minute carries another.',
      checklist=['I read the recommendation before anything was '
                 'discussed.',
                 'I used it is recommended that with no -s on the verb.',
                 'I named the paragraph it was subject to.',
                 'I read the resolution in the words it would be minuted '
                 'in.',
                 'I did not propose my own paper.']),

 dict(title='Declaring an interest, and leaving',
      genre='senior review',
      point='An interest is declared in one sentence, at the start, and the '
            'decision to withdraw is the chair’s to confirm and the '
            'minute’s to record.',
      rubric='In pairs. One declares an interest of a kind that is not '
             'obviously disqualifying. One chairs, and decides whether a '
             'withdrawal is needed, saying why.',
      how='Declare in one sentence: what the interest is and in which item. '
          'Then let the chair decide. Swap, with a different kind of '
          'interest.',
      ask='Say in your own words what stops people declaring interests '
          'where you work.',
      icons=['person', 'door', 'signature'],
      conv=['Mazen Dib', 'Dr Samar Kheir'],
      conv_lines=[['L', 'On item four, my brother-in-law is a director of '
                        'the borrower.'],
                  ['R', 'Thank you. Do you have any financial interest?'],
                  ['L', 'None. No shareholding and no payment.'],
                  ['R', 'Declared and minuted. I think you should '
                        'withdraw.'],
                  ['L', 'We would be two, and not quorate.'],
                  ['R', 'Then item four waits until Thursday.']],
      conv_note='The declaration is one sentence. Whether it disqualifies '
                'is not the declarer’s decision, and that is the point of '
                'declaring.',
      model=[['Mazen', 'Before item six: I sat on the board of this '
                       'borrower until 2022.'],
             ['Samar', 'Any continuing interest of any kind?'],
             ['Mazen', 'None. No fee, no shareholding, no pension.'],
             ['Samar', 'How recently did you last speak to them about '
                       'business?'],
             ['Mazen', 'In 2022, before I left.'],
             ['Samar', 'Then I am content for you to take part.'],
             ['Mazen', 'Should it still be minuted?'],
             ['Samar', 'Every declaration is minuted, including the ones '
                       'that change nothing.']],
      frame=[['Change this', 'to this'],
             ['the item', 'the numbered item the interest touches'],
             ['the interest', 'what it is, in one sentence'],
             ['the extent', 'financial, recent, or neither'],
             ['the decision', 'the chair’s, and minuted either way']],
      fig=F.mini_table('WHAT A DECLARATION LOOKS LIKE',
          ['Weak', 'An officer’s declaration'],
          [['I probably should mention something.',
            'On item four, my brother-in-law is a director of the '
            'borrower.'],
           ['It is not really an interest.',
            'I have no shareholding and receive no payment.'],
           ['I will stay unless anybody minds.',
            'Whether I should withdraw is for you to say.'],
           ['There is no need to minute it.',
            'Minute the declaration whichever way you decide.']],
          highlight=[2]),
      fig_cap='Four pairs. In the right column the declarer has decided '
              'nothing, which is the whole idea.',
      checklist=['I named the item by number.',
                 'I described the interest in one sentence.',
                 'I said whether it was financial and how recent.',
                 'I left the decision to the chair.',
                 'I asked for the declaration to be minuted either way.']),

 dict(title='Reading the minute back before it is issued',
      genre='drafting review',
      point='A minute is read back against three things: the resolution as '
            'voted, the owner of each action, and the dissenter’s own '
            'words.',
      rubric='In pairs. One is the secretary and reads a draft minute '
             'aloud. One checks it against the resolution, the owners and '
             'the dissent, and stops at anything that does not match.',
      how='Read it in three passes: the words voted on, then every action '
          'and owner, then the dissent. Swap and use a different item.',
      ask='Who reads the draft minute in your bank before it is issued?',
      icons=['openform', 'balance', 'clock'],
      conv=['Delal Osman', 'Ghassan Mourad'],
      conv_lines=[['L', 'The committee approved the facility subject to '
                        'paragraph seven.'],
                  ['R', 'Stop. The vote added a date to the second test.'],
                  ['L', 'It did. By 31 March, owned by treasury.'],
                  ['R', 'Then the minute has to carry both.'],
                  ['L', 'And the abstention, with the name.'],
                  ['R', 'Dr Kheir, no reason offered. In those words.']],
      conv_note='Three passes, three kinds of error: the words, the owner '
                'and the name. Each one costs a year if it is wrong.',
      model=[['Delal', 'First pass. The resolution as voted.'],
             ['Ghassan', 'Read it exactly as you have written it.'],
             ['Delal', 'That the committee approve the facility, subject to '
                       'paragraph seven.'],
             ['Ghassan', 'Incomplete. The amendment is missing.'],
             ['Delal', 'The second test to be defined by treasury by 31 '
                       'March.'],
             ['Ghassan', 'Now the second pass. Every action, with an '
                         'owner.'],
             ['Delal', 'One action. Treasury defines the test by 31 '
                       'March.'],
             ['Ghassan', 'And who chases it on 1 April? That is an action '
                         'too.']],
      frame=[['Change this', 'to this'],
             ['pass one', 'the resolution, word for word as voted'],
             ['pass two', 'every action, with an owner and a date'],
             ['pass three', 'the dissent, in the dissenter’s own words'],
             ['the issue', 'nothing goes out until all three pass']],
      fig=F.step_sequence('THREE PASSES OVER A DRAFT MINUTE',
          ['the resolution is read against what was actually voted on',
           'any amendment made in the room is checked into the words',
           'every action is read, and each one is given an owner',
           'every owner is given a date, and a chaser for the day after',
           'the dissent is read against the dissenter’s own sentence',
           'abstentions are checked for names and for reason offered or not'],
          stop_points=[2, 5],
          note='The two stop points are the amendment and the dissent. '
               'Both are where a minute quietly becomes a different '
               'decision.'),
      fig_cap='Six checks before a minute is issued. None of them takes a '
              'minute and all of them are skipped on a busy Thursday.',
      checklist=['I read the resolution against what was voted, including '
                 'the amendment.',
                 'Every action has an owner and a date.',
                 'Somebody is named to chase each action the day after.',
                 'The dissent is in the dissenter’s own words.',
                 'Every abstention has a name and either a reason or the '
                 'words no reason offered.']),
],
writing=[
 dict(title='The first page of a committee paper',
      genre='committee paper',
      point='One page: the recommendation in minuted words, the three risks '
            'in order of seriousness, and the ask.',
      rubric='Write the first page of the paper for the facility in the '
             'first recording: the recommendation, what it is subject to, '
             'the three risks in one sentence each, and the ask.',
      how='The recommendation uses it is recommended that with no -s. Each '
          'risk is one sentence and names itself as a risk. The ask is the '
          'last line and repeats the recommendation.',
      prompts=['the recommendation, in the words the resolution will use',
               'the paragraph it is subject to',
               'risk one, the most serious, in one sentence',
               'risk two, in one sentence',
               'risk three, in one sentence',
               'the ask, repeating the recommendation'],
      scaffold=['Recommendation: it is recommended that the committee '
                '____________ , subject to ____________ .',
                'Risk 1: ____________ .',
                'Risk 2: ____________ .',
                'Risk 3: ____________ .',
                'The committee may wish to note ____________ .',
                'The committee is asked to ____________ .'],
      model=['Recommendation: it is recommended that the committee approve '
             'the facility, subject to the two conditions at paragraph 7.',
             'Risk 1: the second security release is tied to a completion '
             'test that has not yet been defined.',
             'Risk 2: the project earns nothing before year four, so the '
             'first two years are serviced from the sponsor’s other '
             'business.',
             'Risk 3: the account bank for project receipts is not yet '
             'agreed, so the bank cannot yet see the receipts it is '
             'lending against.',
             'The committee may wish to note that risk 1 can be removed by '
             'defining the test as a condition of this approval.',
             'The committee is asked to approve the facility, subject to '
             'the two conditions at paragraph 7.'],
      fig=F.mini_table('WHAT EACH LINE OF PAGE ONE DOES',
          ['The line', 'What it saves the committee'],
          [['the recommendation', 'finding the ask on page four'],
           ['the three risks', 'discovering one of them in the '
                               'discussion'],
           ['may wish to note',
            'the chair having to invent the amendment'],
           ['the ask, repeated',
            'a member who read only the first paragraph']],
          highlight=[1]),
      fig_cap='Six lines. A member who reads nothing else can vote from '
              'this page.',
      checklist=['The recommendation uses it is recommended that with no '
                 '-s.',
                 'It is subject to a numbered paragraph, not a summary.',
                 'Each risk is one sentence and is named as a risk.',
                 'The risks are in my own order of seriousness.',
                 'The last line repeats the recommendation as the ask.']),

 dict(title='The minute of a decision, with a dissent',
      genre='minute',
      point='The resolution as voted, the vote and abstentions by name, the '
            'actions with owners and dates, and the dissent in the '
            'dissenter’s own words.',
      rubric='Write the minute of the deposit decision in the second '
             'reading: carried three to one, with the dissent and what the '
             'majority weighed against it.',
      how='Past tense and active. The resolution first, then the vote, then '
          'the actions, then the dissent. Nothing about the discussion that '
          'is not one of those four.',
      prompts=['the resolution as voted, word for word',
               'the vote, with abstentions by name',
               'what the majority weighed, in one sentence',
               'the action, its owner and its date',
               'the dissent, in the dissenter’s own terms'],
      scaffold=['Resolved: that ____________ .',
                'Carried ____________ . Abstentions: ____________ .',
                'The committee accepted ____________ in view of '
                '____________ .',
                'Action: ____________ . Owner: ____________ . By: '
                '____________ .',
                'Mr ____________ dissented and asked that his reasons be '
                'recorded: ____________ .'],
      model=['Resolved: that the deposit be accepted on the terms at annex '
             '1, with a review at ninety days.',
             'Carried three to one. Abstentions: none.',
             'The committee accepted the concentration of the funding in '
             'one counterparty in view of the funding gain, and noted the '
             'ninety-day callability.',
             'Action: review the deposit and the funding position at ninety '
             'days. Owner: the head of treasury. By: 14 June.',
             'Mr Mourad dissented and asked that his reasons be recorded: '
             'that in his view the funding is too concentrated in one '
             'counterparty, and that ninety-day callability is not '
             'consistent with five-year lending.'],
      fig=F.contrast('A MINUTE THAT WORKS, AND ONE THAT DOES NOT',
          'the one that works', ['resolved: that …, word for word',
                                 'carried three to one',
                                 'the majority’s reason, in one sentence',
                                 'the dissent, in his own terms'],
          'the one that does not', ['after discussion it was agreed',
                                    'there was broad support',
                                    'the risk was felt to be manageable',
                                    'one member was not comfortable'],
          'five sentences a supervisor can follow',
          'five sentences nobody can act on'),
      fig_cap='The same meeting, minuted two ways. Only one of them shows '
              'that the risk was seen.',
      checklist=['The resolution is the words that were voted on.',
                 'The vote is given, and abstentions by name.',
                 'What the majority weighed is in one sentence.',
                 'Every action has an owner and a date.',
                 'The dissent is in the dissenter’s own terms.']),

 dict(title='The one line that says it is not ours',
      genre='referral note',
      point='A committee that declines an item records that it declined, '
            'under which paragraph, and where the item has gone.',
      rubric='Write the minute entry and the covering line for the item in '
             'the third recording: a change to the branch limit, which '
             'belongs to the board.',
      how='Two short paragraphs. The minute entry states the referral and '
          'the paragraph. The covering line asks the receiving body for a '
          'date, with the reason.',
      prompts=['what the item asked for',
               'why it is outside the terms of reference, by paragraph',
               'where it has gone, and on what date',
               'the reason for asking that body to take it early',
               'the evidence for that reason, and where it is'],
      scaffold=['Item ____________ : the committee considered that the '
                'matter falls outside its terms of reference at paragraph '
                '____________ .',
                'The item asked the committee to ____________ , which is '
                '____________ rather than ____________ .',
                'The item was referred to ____________ on ____________ .',
                'The committee asked that it be taken ____________ , '
                'because ____________ .',
                'Evidence: ____________ , at annex ____________ .'],
      model=['Item 6: the committee considered that the matter falls '
             'outside its terms of reference at paragraph 3.2.',
             'The item asked the committee to raise the branch lending '
             'limit, which is the framework within which exposures are '
             'decided rather than an exposure itself.',
             'The item was referred to the board on 12 February, with the '
             'paper unchanged and this minute attached.',
             'The committee asked that it be taken at the earliest '
             'sitting, because two branches are currently declining '
             'business that falls just above the limit.',
             'Evidence: eleven applications declined on limit grounds in '
             'the last quarter, at annex 2.'],
      fig=F.step_sequence('DECLINING AN ITEM PROPERLY',
          ['the chair asks whether the item is within the terms of '
           'reference',
           'the paragraph that would cover it is looked for, and not found',
           'the minute records that the committee considered it outside, '
           'and why',
           'the item is referred to the body that owns it, with the paper '
           'unchanged',
           'an early sitting is asked for, with the reason and its evidence',
           'the secretary writes the paragraph beside the item on the next '
           'agenda'],
          stop_points=[3],
          note='The stop point is the minute. Without it, the committee '
               'looks in a year as though it simply did not deal with the '
               'item.'),
      fig_cap='Six steps. The third exists entirely for a reader two years '
              'from now.',
      checklist=['The minute names the paragraph of the terms of '
                 'reference.',
                 'It says what the item asked for and why that is outside.',
                 'It names the body the item went to, and the date.',
                 'It asks for an early sitting with a reason.',
                 'The reason is evidenced, and the evidence is at an '
                 'annex.']),
],
cases_intro='Three situations from one committee’s year. Work in threes: '
            'two argue it out and one holds the terms of reference and '
            'reads back, word for word, what the committee may decide. '
            'Twelve minutes each for the first two, eighteen for the third.',
cases=[
 dict(title='Three members, one of them conflicted', tier='B',
      who=['Dr Samar Kheir', 'Mazen Dib'],
      point='A quorum of three with one member conflicted is not a quorum '
            'of three, and no amount of commercial pressure changes the '
            'arithmetic.',
      situation=['The quorum is three. Three members are present: the '
                 'chair, one other executive member and one non-executive. '
                 'On the second item the chair declares that his '
                 'brother-in-law is a director of the borrower. He has no '
                 'shareholding, receives no payment and has had no contact '
                 'with the company on business.',
                 'If he withdraws the meeting is two and not quorate. The '
                 'borrower has asked for an answer this week and has '
                 'another bank waiting. The fourth member is travelling and '
                 'is back on Thursday. Nobody in the room believes the '
                 'chair would decide this dishonestly, including the '
                 'borrower.'],
      facts=['The quorum is three and three are present.',
             'The chair has declared a family connection.',
             'He has no financial interest of any kind.',
             'The fourth member is back on Thursday.'],
      question='What happens to the item this week, and what goes in the '
               'minute today?',
      questions=['Write the minute entry for today, in two sentences.',
                 'Say in your own words what the quorum is protecting here, '
                 'given that nobody doubts the chair’s honesty.',
                 'The borrower has another bank waiting. Set out what you '
                 'say to the borrower, and what you do not say.'],
      how='In threes. Twelve minutes. One is the chair, one the '
          'non-executive, one holds the terms of reference and the quorum '
          'and reads them out each time they are reached.',
      ask='Say the first sentence of the minute out loud.',
      words=['the quorum', 'the committee', 'the minute', 'the agenda item'],
      language=[['Declaring, and leaving the decision to others',
                 ['On item two, my brother-in-law is a director of the '
                  'borrower.',
                  'Whether I should withdraw is for the committee to say, '
                  'not for me.']],
                ['Doing the arithmetic out loud',
                 ['If the chair withdraws we are two, and the quorum is '
                  'three.',
                  'Nothing we decided today would be a decision.']],
                ['Telling the customer without telling them why',
                 ['We will have an answer for you on Thursday afternoon.',
                  'The committee could not take it today for reasons of '
                  'procedure.']]]),

 dict(title='The paper the chair wants rewritten', tier='B',
      who=['Delal Osman', 'Mazen Dib'],
      point='A chair who asks for a paper to be rewritten to recommend what '
            'he has already decided is asking the author to do two of the '
            'three jobs, and the refusal is about the jobs, not about the '
            'decision.',
      situation=['You have written a paper recommending that a facility be '
                 'declined, with three reasons. The chair has read it and '
                 'telephoned. He disagrees with your reading of the second '
                 'reason, which is a matter of judgement on which he has '
                 'twenty years more experience than you, and he may well be '
                 'right.',
                 'He has asked you to rewrite the paper to recommend '
                 'approval, with the three reasons moved to a paragraph '
                 'headed risks. He has not asked you to change a single '
                 'fact. He has pointed out, correctly, that the committee '
                 'can decide either way whatever the paper says, and that '
                 'his way saves an argument in the meeting.'],
      facts=['Your paper recommends declining, with three reasons.',
             'The chair wants a recommendation to approve.',
             'No fact is to be changed.',
             'The committee can decide either way regardless.'],
      question='What do you do with the paper, and what do you say to the '
               'chair?',
      questions=['Write the two sentences you say to the chair on the '
                 'telephone.',
                 'He may be right about the second reason. Set out what you '
                 'do about that, separately from what you do about the '
                 'recommendation.',
                 'Say in your own words what is lost when a paper’s '
                 'recommendation is whatever the chair would prefer.'],
      how='In threes. Twelve minutes. One is the author, one the chair who '
          'is reasonable and persistent, one holds the three jobs on a '
          'piece of paper and names which job is being asked of whom.',
      ask='Say the sentence you would not be willing to write.',
      words=['the resolution', 'the committee', 'the dissent',
             'the agenda item'],
      language=[['Separating the judgement from the authorship',
                 ['You may well be right about the second reason, and I '
                  'will say so in the paper.',
                  'What I cannot do is sign a recommendation I do not '
                  'hold.']],
                ['Offering what you can offer',
                 ['I will put your view in the paper, in your words, '
                  'beside mine.',
                  'Then the committee has both, and decides on both.']],
                ['Naming the mechanism, not the motive',
                 ['If the author recommends whatever the chair prefers, the '
                  'paper stops being evidence.',
                  'The committee would be voting on your view with my name '
                  'on it.']]]),

 dict(title='The minute that does not match the room', tier='C',
      who=['Delal Osman', 'Ghassan Mourad'],
      point='When the minute records a decision differently from what the '
            'room heard, the question is not who is right but what the '
            'record will be, and there are only two honest ways to settle '
            'it.',
      situation=['The committee approved a facility on Tuesday. You were '
                 'the secretary. Your draft minute records approval subject '
                 'to two conditions, including a date for defining the '
                 'second completion test. The chair has returned the draft '
                 'with the date removed, on the ground that no date was '
                 'agreed in the room and that the amendment was only a '
                 'suggestion.',
                 'Your own note, written at the time, records the amendment '
                 'and the date. One other member remembers the date; a '
                 'second does not remember either way; the member who '
                 'proposed the amendment has since gone on leave for three '
                 'weeks. The minute has to be issued before the next '
                 'meeting, which is on Thursday.'],
      facts=['Your note records the amendment and the date.',
             'The chair says no date was agreed.',
             'One member remembers it; one does not.',
             'The proposer is on leave for three weeks.'],
      question='What do you issue on Thursday, and what do you do about the '
               'disagreement?',
      questions=['Set out the two honest ways to settle this, and choose '
                 'one, with your reason.',
                 'Say in your own words what the secretary’s duty is here, '
                 'and to whom it is owed.',
                 'The proposer is away for three weeks and the facility '
                 'will be documented in that time. Set out what you do '
                 'about the documentation in the meantime.'],
      how='In threes. Eighteen minutes. One is the secretary, one the '
          'chair, one holds both the draft and the secretary’s own note and '
          'reads out the difference whenever it is needed. The note holder '
          'decides at the end and says why.',
      ask='Name the one thing you would not do, whatever Thursday '
          'requires.',
      words=['the minute', 'the resolution', 'the committee',
             'the abstention'],
      language=[['Stating the difference without accusing anybody',
                 ['My note of the meeting records the amendment and the '
                  'date.',
                  'I may have heard it wrongly, and I cannot issue a minute '
                  'I believe to be incomplete.']],
                ['The two honest settlements',
                 ['The item goes back to Thursday’s meeting for the record '
                  'to be settled.',
                  'Or the minute records that the committee is to confirm '
                  'the wording.']],
                ['Protecting the work in the meantime',
                 ['The documentation proceeds on the approval, not on the '
                  'disputed condition.',
                  'I will tell the lawyers that one condition is to be '
                  'confirmed on Thursday.']]]),
],
review_intro='Six items. Four are drills and two are the work itself. The '
             'committee held in eight minutes and the minute written from '
             'it are what this unit is for, so give them the time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say why the nearest other term '
             'would have been wrong.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='What the secretary writes afterwards is the ____________ .  '
              '→  minute',
      bank=['the committee', 'the quorum', 'the agenda item', 'the minute',
            'to second', 'the abstention', 'the resolution',
            'the dissent'],
      bank_head='The eight terms',
      pics=['desk', 'balance', 'openform', 'speech'],
      pairs=[['The body that may decide this, and nothing else, is the '
              '____________ .', 'committee'],
             ['Count the people before you count the votes: that number is '
              'the ____________ .', 'quorum'],
             ['Number six on Tuesday’s paper is an ____________ .',
              'agenda item'],
             ['What the officer who inherits the file will read in two '
              'years is the ____________ .', 'minute'],
             ['Nothing is voted on until somebody is willing to '
              '____________ it.', 'second'],
             ['A member who will not vote either way, and wants that '
              'known, records an ____________ .', 'abstention'],
             ['The sentence read out before the hands go up is the '
              '____________ .', 'resolution'],
             ['A recorded disagreement that survives the meeting is a '
              '____________ .', 'dissent']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the committee', 'desk'), ('the quorum', 'balance'),
           ('the agenda item', 'openform'), ('the minute', 'notepair'),
           ('to second', 'hand'), ('the abstention', 'clock'),
           ('the resolution', 'speech'), ('the dissent', 'signcard')],
          cols=4,
          note='Cover the words and say them from the pictures, with the '
               'article.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase.'),

 dict(title='Four lines, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the line '
             'a secretary could minute without asking what it meant, and '
             'say what is missing from the other.',
      how='Your teacher reads each pair twice, at normal speed. Do not '
          'look at the page while you listen.',
      example='a) There was broad support.   b) Carried three to one.  →  '
              'b',
      bank=['can be minuted as it stands', 'cannot be minuted'],
      bank_head='Which one',
      pics=['notepair', 'balance', 'speech', 'clock'],
      pairs=[['a) There was broad support.   b) Carried three to one.',
              'b'],
             ['a) Somebody will look at the test.   b) Action: define the '
              'completion test. Owner: the head of credit. By: 30 April.',
              'b'],
             ['a) One member was not entirely comfortable.   b) Mr Mourad '
              'dissented and asked that his reasons be recorded.', 'b'],
             ['a) We took it on the papers.   b) The item was deferred to '
              'Thursday for want of a quorum.', 'b']],
      fig=F.contrast('TWO WAYS TO SAY THE SAME THING',
          'what can be minuted', ['carried three to one',
                                  'action, owner, date',
                                  'Mr Mourad dissented, and why',
                                  'deferred for want of a quorum'],
          'what cannot', ['there was broad support',
                          'somebody will look at the test',
                          'one member was not comfortable',
                          'we took it on the papers'],
          'four lines a supervisor can follow',
          'four lines that record nothing at all'),
      fig_cap='Eight lines about the same four moments. Four of them leave '
              'no record that anything was decided.'),

 dict(title='Whose decision is it?', skill='reading', kind='match',
      rubric='Match each matter with the body that owns it, and say which '
             'paragraph of the terms of reference you would cite.',
      how='Work from the third reading. Say the whole sentence.',
      bank=['the credit committee', 'the board',
            'the committee, but only with the board’s framework',
            'the management of the bank'],
      bank_head='Who owns it',
      pics=['desk', 'signcard', 'openform', 'hand'],
      example='a single exposure inside the branch limit  —  the credit '
              'committee',
      pairs=[['a single exposure inside the branch limit',
              'the credit committee'],
             ['a change to the branch lending limit itself', 'the board'],
             ['an exposure above the limit, as a one-off',
              'the committee, but only with the board’s framework'],
             ['who sits on the committee next year', 'the board'],
             ['the form the credit paper takes',
              'the management of the bank'],
             ['whether to accept a deposit on the terms at annex 1',
              'the credit committee']],
      fig=F.mini_table('INSIDE THE TERMS, AND OUTSIDE',
          ['Inside the committee’s terms', 'Outside them'],
          [['exposures within the limits', 'the limits themselves'],
           ['the terms of a single facility', 'who sits on the committee'],
           ['deferring an item for a quorum', 'widening its own remit'],
           ['asking the board to sit early', 'deciding in the board’s '
                                             'place']],
          highlight=[3]),
      fig_cap='Two columns. The right-hand one is the whole reason the '
              'left-hand one is trusted.'),

 dict(title='Four decisions, written twice', skill='grammar', kind='short',
      rubric='Write each decision once as a paper would ask for it and '
             'once as a minute would record it, and name the frame you '
             'used each time.',
      how='Two sentences for each. The paper asks; the minute records. '
          'Watch the -s after that.',
      example='raise the branch limit  →  It is recommended that the '
              'branch limit be raised. / The committee raised the branch '
              'limit.',
      bank=['it is recommended that …', 'the committee may wish to …',
            'should', 'the committee approved …'],
      bank_head='The four frames',
      pics=['openform', 'notepair', 'balance', 'speech'],
      pairs=[['tie the second security release to test two',
              'It is recommended that the second release be tied to test '
              'two. / The committee tied the second release to test two'],
             ['note the three risks at annex 2',
              'The committee may wish to note the three risks at annex 2. '
              '/ The committee noted the three risks at annex 2'],
             ['review the deposit at ninety days',
              'It is recommended that the deposit be reviewed at ninety '
              'days. / The committee approved a review at ninety days'],
             ['refer the limit change to the board',
              'It is recommended that the matter be referred to the board. '
              '/ The committee referred the matter to the board']],
      fig=F.grammar_mnemonic('ASKING, AND RECORDING',
          [('It is recommended that the limit be raised.', 'the paper',
            'asks, and leaves the committee free', 'tick'),
           ('It is recommended that the committee raises the limit.',
            'the paper, wrongly', 'the -s has crept back after that',
            'cross'),
           ('The committee raised the limit to the new level.',
            'the minute', 'records, with the thing that was raised',
            'tick'),
           ('The committee was broadly supportive of raising the limit.',
            'the minute, wrongly', 'records a feeling, not a decision',
            'cross')],
          note='Two pairs. In each pair the difference is one letter or '
               'one noun.'),
      fig_cap='Four sentences. Two of them would be sent back by any '
              'secretary who has been asked to act on a minute.'),

 dict(title='Eight minutes, one item, three members', skill='speaking',
      rubric='In threes, take the item you wrote the paper for in 7.1. '
             'Hold eight minutes of committee on it: the chair takes it, '
             'the author speaks to it, the third member declares an '
             'interest halfway through and leaves.',
      how='Eight minutes, timed. The chair must read the resolution back '
          'before the vote. The member who leaves must say why, and the '
          'chair must do the arithmetic out loud. Swap roles and run it '
          'again.',
      model=[['Dr Kheir', 'Item four. Delal, you wrote it. Two minutes.'],
             ['Delal', 'It is recommended that the facility be approved, '
                       'subject to the two conditions at paragraph 7.'],
             ['Dr Kheir', 'Risks?'],
             ['Delal', 'Three, at annex 2. The first is the one I would '
                       'fix in this room.'],
             ['Mazen', 'Before we go further: the sponsor’s finance '
                       'director is my cousin. No interest, no contact.'],
             ['Dr Kheir', 'Thank you. Then you withdraw, and we are two, '
                          'and the quorum is three.'],
             ['Mazen', 'I withdraw.'],
             ['Dr Kheir', 'Minuted. The item is deferred to Thursday, when '
                          'Mr Khadra is back.']],
      fig=F.icon_cards('FOUR THINGS THE CHAIR MUST DO',
          [('take the item by its number', 'openform'),
           ('ask for the risks, not the view', 'balance'),
           ('read the resolution back', 'speech'),
           ('do the quorum out loud', 'notepair')], cols=4,
          note='If the chair does none of these, nothing that happens in '
               'the eight minutes is a decision.'),
      fig_cap='Four cards. The fourth is the one everybody forgets until a '
              'supervisor asks.',
      checklist=['The chair took the item by its number.',
                 'The author gave the recommendation in the words of the '
                 'paper.',
                 'The interest was declared before the item went further.',
                 'The chair counted the quorum out loud.',
                 'What happened to the item was minuted, not just '
                 'agreed.']),

 dict(title='The minute, in fifteen minutes', skill='writing',
      rubric='Write the minute of the committee you just held: the item, '
             'the resolution or the deferral, the vote, the declaration '
             'and withdrawal, and the actions with owners and dates.',
      how='Fifteen minutes. Past tense, active, nothing about the '
          'discussion that is not a decision, a declaration or an action. '
          'Then exchange, and mark each other against the checklist.',
      model=['Item 4: the facility at annex 1.',
             'Mr Dib declared that the sponsor’s finance director is a '
             'relative, with no financial interest and no business '
             'contact, and withdrew.',
             'The committee was then not quorate for the item.',
             'Resolved: that the item be deferred to the meeting of 14 '
             'March, when a third member is available.',
             'Action: confirm with the sponsor that a decision follows on '
             '14 March. Owner: the senior relationship officer. By: 7 '
             'March.',
             'Action: define the completion test for the second security '
             'release before the item is retaken. Owner: the head of '
             'credit. By: 12 March.'],
      fig=F.mini_table('WHAT EACH LINE OF THE MINUTE IS FOR',
          ['The line', 'Who needs it'],
          [['the item and its number', 'anybody reading the file later'],
           ['the declaration and withdrawal',
            'the supervisor, and the member who declared'],
           ['not quorate, and so deferred',
            'anybody who would otherwise read silence as a refusal'],
           ['the resolution, word for word',
            'the members, who voted on those words'],
           ['each action, owner and date',
            'the officer who has to do the work']],
          highlight=[2]),
      fig_cap='Six lines, five readers. Leave one line out and one of them '
              'is not served.',
      checklist=['The item is named by its number.',
                 'The declaration and the withdrawal are both recorded.',
                 'The reason for the deferral is given, not implied.',
                 'The resolution is the words that were put.',
                 'Every action has an owner and a date.']),
],
phrase_note='Four groups. The first two are the unit; the last two are '
            'what you say when an interest has to be declared and when an '
            'item is not the committee’s to decide.',
phrases=[['The four frames',
          ['It is recommended that the committee approve the facility.',
           'The committee may wish to note the three risks at annex 2.',
           'The limit should be reviewed annually.',
           'The committee approved the facility, subject to paragraph 7.'],
          ],
         ['Chairing, and voting',
          ['May I read the resolution back before we vote?',
           'Is there a seconder for that?',
           'Carried three to one, with one abstention, recorded.']],
         ['Declaring an interest',
          ['Before we take item four, I should declare a connection.',
           'My brother-in-law is a director of the borrower. I have no '
           'interest of any kind.',
           'Whether I should withdraw is for the committee, not for me.']],
         ['When it is not the committee’s to decide',
          ['I think that falls outside our terms of reference at '
           'paragraph 3.2.',
           'The limit itself is the board’s, and this paper asks us to '
           'change it.',
           'Then the minute records that we considered it outside, and '
           'where it has gone.']]],
phrase_fig_title='THIRTEEN SENTENCES',
phrase_fig_cap='Thirteen sentences. The third group is the one to learn by '
               'heart, because you will need it with no notice at all.',

fluency=dict(title='A committee in sixty seconds',
    rubric='Say the whole discipline aloud: what a quorum is for, the four '
           'frames, what a minute must carry, and what a committee does '
           'with an item that is not its own.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All four frames every time.',
    point='You can state the whole discipline at the speed of a briefing '
          'given on the stairs on the way up to the meeting.',
    content=['A paper asks: it is recommended that, with the risks named '
             'and the ask repeated on page one.',
             'A quorum is a number, and a member who has withdrawn is not '
             'in it.',
             'An interest is declared before the item is taken, and '
             'whether to withdraw is the committee’s to say.',
             'The resolution is read back before the vote, because those '
             'are the words that get minuted.',
             'A minute carries the resolution, the vote, the actions with '
             'owners and dates, and any dissent in the dissenter’s own '
             'terms.',
             'An item outside the terms of reference is minuted as outside '
             'and referred, with a date asked for and a reason given.'],
    words=['the committee', 'the quorum', 'the resolution', 'the minute',
           'the abstention', 'the dissent'],
    icons=['desk', 'balance', 'speech', 'notepair'],
    ask='Which of the six lines fell out first when you had only sixty '
        'seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='THE DECISION NOBODY MAKES ALONE, ON ONE PAGE',
end_fig_steps=['The paper does three jobs: it recommends, it names the '
               'risks in order, and it repeats the ask. Page one is '
               'enough to vote from.',
               'It is recommended that takes no -s after that. The '
               'committee may wish to note is how a paper offers an '
               'amendment.',
               'Should is the bank’s own rule; must comes from outside the '
               'bank. Do not swap them to sound firmer.',
               'An interest is declared before the item is taken, and the '
               'committee, not the member, decides on withdrawal.',
               'A quorum is counted out loud. A member who has withdrawn '
               'is not in it, and what two people decide is not a '
               'decision.',
               'The resolution is read back before the vote, and the '
               'minute carries it word for word, with the vote, the '
               'actions and any dissent.',
               'An item outside the terms of reference is minuted as '
               'outside and referred, with the paragraph cited and a '
               'sitting asked for.'],
end_fig_cap='The whole of Unit 3 on one page.',
end_fig_note='Seven lines. The fifth ends meetings that should not have '
             'started and the last protects the committee that declines.',
p10_ask='Which of the seven lines is weakest in the committee you know '
        'best?',
p10_recap=['You can write a committee paper whose first page carries the '
           'recommendation, the risks and the ask.',
           'You can chair or speak to an item: declare an interest, count '
           'a quorum out loud, and read a resolution back before the '
           'vote.',
           'You can minute a decision, a deferral or a dissent so that it '
           'can be acted on by somebody who was not in the room.'],
)
