# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=9,
level='B2.2',
allow=['cascade', 'walkthrough', 'refresher', 'uptake', 'coach',
       'champion'],
title='The Branch Behind You',
strap='CEFR B2.2  ·  Grammar: instructional and persuasive language  ·  '
      'Imperatives that tell somebody what to do without telling them what '
      'they are — and a check that measures what they can do, not who '
      'attended',
threads={'domain': ['the cascade', 'the job aid', 'the competence check'],
         'function': ['briefing a team in four points',
                      'correcting one person without an audience',
                      'checking what somebody can do rather than who '
                      'came']},
can_do=['brief a team in four points',
        'write a job aid somebody can actually use at the counter',
        'coach one person without shaming them',
        'check competence rather than attendance',
        'say what would have to change for a new way of working to stick'],
recycles='Unit 8, where a long file held everything a later reader needed. '
         'What the file knows now has to reach twenty people in twenty '
         'minutes.',
prepares='Unit 10, where the institution writes down a position it can '
         'defend, and the whole book is reviewed through one paper.',

warm=['A branch has been trained three times on the same thing and still '
      'does it the old way. What is the most likely reason?',
      'You have to correct one person in front of a queue. What do you do '
      'first?',
      'What is the difference between knowing who attended and knowing who '
      'can do it?'],
warm_fig=F.step_sequence('FROM A DECISION TO A COUNTER',
    ['the decision is taken, and the reason for it is written down',
     'the cascade note goes out: what to say, and what not to say',
     'the branch manager briefs the team in four points',
     'the job aid goes on the counter, where the hand can reach it',
     'somebody walks the floor and watches the work being done',
     'one person is corrected, out of earshot of the queue',
     'competence is checked at the counter, not attendance in the room'],
    stop_points=[4, 7],
    note='Two stop points. The job aid is where a decision becomes '
         'reachable, and the competence check is the only step that tells '
         'you whether any of the other six worked.'),
warm_fig_cap='Seven steps from a decision to a counter. Most training '
             'stops at step three and is then surprised.',
warm_fig_alt='Training is not an event in a room. It is a chain that ends '
             'at a counter, and it is only as good as its last link.',
warm_fig2=F.icon_cards('FIVE WORDS OF A ROLL-OUT',
    [('the cascade', 'orgchart'), ('the job aid', 'signcard'),
     ('the walkthrough', 'desk'), ('to coach', 'speech'),
     ('the uptake', 'tick')], cols=5,
    note='Five words. By the end of this unit you can brief a team in four '
         'points, write a job aid and check competence rather than '
         'attendance.'),
warm_fig2_cap='The words of the week when something new has to reach '
              'eleven branches.',

preview_intro='Eight terms carry this unit. Read each one aloud and then '
              'the example. Three are things you give people, two are '
              'things you do with them, two are checks and one is the '
              'number that tells you whether any of it worked.',
set=[
 dict(term='the briefing', pos='noun', thread='domain',
      definition='the short meeting at which a team is told what is '
                 'changing and what to do differently tomorrow',
      example='A briefing that takes twenty minutes has four points in it '
              'and sixteen minutes of reasons; a briefing that works has '
              'the four points in the first three minutes.',
      collocation='to give a briefing  ·  the morning briefing',
      recycle=[9, 10]),
 dict(term='the cascade', pos='noun', thread='domain',
      definition='the passing of one message down through the layers of an '
                 'organisation, each layer telling the next',
      example='Every layer of a cascade adds its own emphasis, so the note '
              'must say what to say and what not to say, or the eleventh '
              'branch hears something nobody decided.',
      collocation='the cascade note  ·  to cascade a decision',
      recycle=[9]),
 dict(term='the job aid', pos='noun', thread='domain',
      definition='the short card or screen that tells somebody what to do '
                 'at the moment they are doing it',
      example='A job aid is read standing up, with a customer waiting, so '
              'it fits on one side of one card and has no reasons on it at '
              'all.',
      collocation='to write a job aid  ·  the job aid on the counter',
      recycle=[9, 10]),
 dict(term='the walkthrough', pos='noun', thread='function',
      definition='going through the new way of working step by step, with '
                 'the person doing it rather than watching it',
      example='In a walkthrough the person whose hands are on the keyboard '
              'is the person learning, and the person who knows the answer '
              'says nothing for the first attempt.',
      collocation='to do a walkthrough  ·  a walkthrough at the counter',
      recycle=[9]),
 dict(term='the refresher', pos='noun', thread='domain',
      definition='the short repeat of something already taught, given '
                 'because people forget and not because they failed',
      example='A refresher offered as a punishment is attended by nobody '
              'who needs it, which is the whole difficulty of calling it a '
              'refresher.',
      collocation='a refresher session  ·  the annual refresher',
      recycle=[10]),
 dict(term='to coach', pos='verb', thread='function',
      definition='to correct and improve one person by watching their work '
                 'and talking to them about it',
      example='To coach is to say what you saw, ask what they were doing, '
              'and agree one thing to change; anything longer is a '
              'lecture.',
      collocation='to coach somebody through  ·  coaching at the desk',
      recycle=[9, 10]),
 dict(term='the competence check', pos='noun', thread='function',
      definition='watching somebody actually do the thing, and recording '
                 'whether they can',
      example='A competence check is the only record that distinguishes a '
              'branch that has been trained from a branch that can do it.',
      collocation='to sign off a competence check  ·  the competence '
                  'record',
      recycle=[10]),
 dict(term='the uptake', pos='noun', thread='domain',
      definition='the proportion of the work that is actually being done '
                 'the new way, measured where the work happens',
      example='Uptake is counted at the counter and never in the room, '
              'because attendance measures a morning and uptake measures a '
              'month.',
      collocation='to measure uptake  ·  uptake at the counter',
      recycle=[10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A ROLL-OUT',
    [('the briefing', 'four points, in three minutes'),
     ('the cascade', 'one message down through the layers'),
     ('the job aid', 'one card, read standing up'),
     ('the walkthrough', 'their hands, not yours'),
     ('the refresher', 'a repeat, not a punishment'),
     ('to coach', 'one person, one thing, no audience'),
     ('the competence check', 'watching them do it, and recording it'),
     ('the uptake', 'what is really happening, at the counter')]),
set_fig_title='THE EIGHT WORDS OF A ROLL-OUT',
set_fig_cap='Eight words. Three are things you hand over, two are things '
            'you do beside somebody, two are checks, and one is the number '
            'that settles it.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud, with the '
        'article.',
    pairs=[['the briefing', 'four points, in three minutes'],
           ['the cascade', 'one message down through the layers'],
           ['the job aid', 'one card, read standing up'],
           ['the walkthrough', 'their hands, not yours'],
           ['to coach', 'one person, one thing, no audience'],
           ['the uptake',
            'what is really happening, at the counter']]),
p1_ask='Which two of the eight tell you whether the other six worked?',
p1_icons=['orgchart', 'signcard', 'speech', 'tick'],
p1_recap=['A decision reaches a counter through a cascade, a briefing, a '
          'job aid and a walkthrough, and each layer can lose it.',
          'A competence check watches somebody do the thing; uptake counts '
          'how much of the work is really being done the new way.'],

receptive=[
 dict(term='the training need',
      definition='the gap between what the work requires and what people '
                 'can currently do',
      example='A training need is written as a gap in what somebody can '
              'do, and never as a course somebody should attend.'),
 dict(term='the attendance sheet',
      definition='the list of who came, which is a record of a morning and '
                 'nothing else',
      example='The attendance sheet is the easiest thing to produce and '
              'the least useful thing to report.'),
 dict(term='the facilitator',
      definition='the person who runs the session, who may know less about '
                 'the work than the people in the room',
      example='A good facilitator gets the two people who already do it '
              'well to say so, and then stops talking.'),
 dict(term='the role play',
      definition='practising the real exchange with a colleague playing '
                 'the customer',
      example='A role play that everybody finds comfortable has been '
              'written too easy to be worth the twenty minutes.'),
 dict(term='the knowledge check',
      definition='a few questions testing whether somebody knows the rule, '
                 'as distinct from whether they can apply it',
      example='A knowledge check is passed by people who then do it the '
              'old way, which is why it is not a competence check.'),
 dict(term='the post-course survey',
      definition='the form asking people what they thought of the session',
      example='The post-course survey measures the facilitator and not the '
              'learning, and is reported as though it measured both.'),
 dict(term='the on-the-job sign-off',
      definition='a named person recording that they watched this person '
                 'do the work correctly',
      example='An on-the-job sign-off has two names on it, because '
              'somebody has to be answerable for the judgement.'),
 dict(term='the champion',
      definition='the person in the branch who holds the new way of '
                 'working when nobody from head office is there',
      example='A champion with no authority and no time is a name on a '
              'chart, and the roll-out fails quietly in that branch.'),
 dict(term='the help card',
      definition='the single card kept at the counter for the question '
                 'nobody can remember the answer to',
      example='The help card is written for the third Thursday, when the '
              'briefing has been forgotten and the queue is eleven '
              'people.'),
 dict(term='the floor walk',
      definition='a senior person spending an hour in the branch watching '
                 'the work, not inspecting the records',
      example='A floor walk tells you in an hour what six weeks of '
              'attendance sheets cannot.'),
],
p2_ask='Which three of these ten measure a morning rather than the work?',
p2_recap=['Eight terms you can use about a roll-out, from the briefing to '
          'the uptake.',
          'Ten more you can recognise, from the training need to the floor '
          'walk.'],

g_point='instructional and persuasive language: imperatives that tell '
        'somebody what to do without telling them what they are',
g_source='Barada Bank, branch operations standard, section 11',
g_rule=['Use the bare imperative for the step itself: check the signature '
        'against the card. Read the amount back. Stamp the counterfoil. It '
        'is the shortest form, it is not rude, and a job aid is made of '
        'nothing else.',
        'Never put the person inside the instruction. Write check the '
        'signature, not remember to check the signature and not do not '
        'forget again. The first instructs; the other two describe the '
        'reader.',
        'Put the condition before the imperative, so the reader knows '
        'whether this line is theirs before they read it: if the amount is '
        'over the counter limit, take it to the supervisor.',
        'For persuasion, give the reason once and at the end, not before '
        'each step. Check the signature against the card. Nine of the '
        'eleven disputed withdrawals last year were signatures nobody '
        'compared.',
        'When you coach, say what you saw, ask what they were doing, and '
        'agree one thing. I saw the amount go in before the card was read. '
        'What were you working from? Next one, read the card first.'],
g_fig=('TWO WAYS TO WRITE THE SAME STEP', 'INSTRUCTS',
       ['Check the signature against the card.',
        'If the amount is over the limit, take it to the supervisor.',
        'Read the amount back before you stamp.',
        'Next one, read the card first.'],
       'DESCRIBES THE READER',
       ['Please always remember to check signatures carefully.',
        'Staff should be aware that limits must be observed at all times.',
        'Do not forget to read amounts back, as discussed.',
        'You keep making the same mistake with the card.'],
       'four lines a hand can follow',
       'four lines about the person holding it'),
g_fig_cap='The left column tells somebody what to do. The right column '
          'tells them what they are, and is read as such.',
g_mnemonic_title='SHOW IT · TRY IT · CHECK IT · SAY WHY',
g_mnemonic=[('Show it', 'you do it once, slowly, saying each step',
             'Watch. Check the signature. Read the amount back. Stamp.',
             'hand'),
            ('Try it', 'their hands on it, and you say nothing',
             'Your turn. I will not speak until you are finished.',
             'desk'),
            ('Check it', 'watch them do it unaided, and record it',
             'Do the next three on your own and I will sign it off.',
             'tick'),
            ('Say why', 'the reason, once, at the end',
             'Nine of eleven disputes last year were signatures nobody '
             'compared.', 'balance')],
g_mnemonic_cap='Four steps in that order. Reversing the first and fourth '
               'turns a walkthrough into a talk, and a talk changes '
               'nothing at a counter.',
g_mnemonic_note='Show it, try it, check it, say why. The imperative is '
                'bare, the condition comes first, and the reason comes '
                'last and only once.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing word, and say why the bare '
                         'imperative is the right form here.',
      example='____________ the amount back before you stamp.  →  Read',
      how='Ask whether the line tells a hand what to do or tells a person '
          'what they are.',
      pairs=[['____________ the signature against the card.', 'Compare'],
             ['____________ the amount back before you stamp.', 'Read'],
             ['If the amount is over the limit, ____________ it to the '
              'supervisor.', 'take'],
             ['____________ . I will not speak until you are finished.',
              'Try'],
             ['Do the next three on your own and I will ____________ it '
              'off.', 'sign'],
             ['____________ one, read the card first.', 'Next']]),
 dict(kind='short', rubric='Rewrite each line so that it instructs rather '
                           'than describing the reader, and say what you '
                           'removed.',
      example='Please always remember to check signatures.  →  Check the '
              'signature against the card.',
      how='Bare imperative. Condition first if there is one. No adverbs of '
          'character and no reference to last time.',
      pairs=[['Please always remember to check signatures carefully.',
              'Check the signature against the card'],
             ['Staff should be aware that limits must be observed at all '
              'times.',
              'If the amount is over the limit, take it to the '
              'supervisor'],
             ['Do not forget to read amounts back, as discussed.',
              'Read the amount back before you stamp'],
             ['You keep making the same mistake with the card.',
              'Next one, read the card first']]),
 dict(kind='choice', rubric='Choose the line that belongs on a job aid, '
                            'and say what the other one belongs in.',
      example='a) Check the signature against the card.   b) Signature '
              'verification is an important control.  →  a',
      pairs=[['a) Check the signature against the card.   b) Signature '
              'verification is an important control for the bank.', 'a'],
             ['a) It is essential that cut-off times are respected.   b) '
              'After two in the afternoon, date it for tomorrow.', 'b'],
             ['a) Ask for the second document.   b) A second document '
              'should normally be requested where appropriate.', 'a'],
             ['a) Staff are reminded of the need for vigilance.   b) If '
              'the photograph does not match, call the supervisor before '
              'you hand anything back.', 'b']]),
 dict(kind='order', rubric='Put the four coaching moves in the order that '
                           'changes what happens at the counter.',
      example='say why / show it / try it / check it  →  show it, try it, '
              'check it, say why',
      pairs=[['check it / show it / say why / try it',
              'show it, try it, check it, say why'],
             ['agree one thing / say what you saw / ask what they were '
              'doing',
              'say what you saw, ask what they were doing, agree one '
              'thing'],
             ['the job aid on the counter / the cascade note / the '
              'briefing in four points',
              'the cascade note, the briefing in four points, the job aid '
              'on the counter'],
             ['measure uptake at the counter / check competence / walk '
              'the floor',
              'walk the floor, check competence, measure uptake at the '
              'counter']]),
],
p3_ask='Which of the four coaching moves does your own institution skip?',
p3_icons=['hand', 'desk', 'tick', 'balance'],
p3_recap=['The bare imperative instructs; anything that describes the '
          'reader is heard as a judgement and not as a step.',
          'Show it, try it, check it, say why. The reason comes last and '
          'only once.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='One card, read standing up, is a ____________ .  →  job '
              'aid',
      how='The eight terms are on the preview page.',
      pairs=[['The short meeting that says what to do differently '
              'tomorrow is the ____________ .', 'briefing'],
             ['One message passed down through the layers is the '
              '____________ .', 'cascade'],
             ['One card, read standing up with a customer waiting, is a '
              '____________ .', 'job aid'],
             ['Going through it step by step with their hands on it is a '
              '____________ .', 'walkthrough'],
             ['A short repeat given because people forget is a '
              '____________ .', 'refresher'],
             ['To watch one person work and agree one change with them is '
              'to ____________ .', 'coach'],
             ['Watching somebody do the thing and recording that they can '
              'is a ____________ .', 'competence check'],
             ['The proportion of the work really being done the new way '
              'is the ____________ .', 'uptake']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='the briefing / the cascade / the walkthrough / the uptake  '
              '—  uptake is a measurement, not a way of telling people',
      pairs=[['the briefing / the cascade / the walkthrough / the uptake',
              'the uptake'],
             ['the attendance sheet / the post-course survey / the '
              'knowledge check / the competence check',
              'the competence check'],
             ['the job aid / the help card / the champion / the counter '
              'screen', 'the champion'],
             ['the floor walk / the on-the-job sign-off / the walkthrough '
              '/ the training need', 'the training need']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to ____________ a briefing  →  give',
      pairs=[['to ____________ a briefing', 'give'],
             ['to ____________ a decision', 'cascade'],
             ['to ____________ a job aid', 'write'],
             ['to ____________ somebody through it', 'coach'],
             ['to ____________ off a competence check', 'sign'],
             ['to ____________ uptake', 'measure']]),
 dict(kind='short', rubric='Answer about your own practice, in a few '
                           'words, and say in your own words what you '
                           'would change.',
      example='What was the last thing you were trained on?  (your own '
              'answer)',
      how='Answer about your own institution as it actually is. Nobody '
          'marks this one.',
      pairs=[['What was the last thing you were trained on, and did it '
              'change what you do?', 'your own answer'],
             ['Is there a job aid anywhere you work that people actually '
              'use?', 'your own answer'],
             ['Who last watched you do your work, rather than reading '
              'about it?', 'your own answer'],
             ['Does anybody where you work count uptake, and where do '
              'they count it?', 'your own answer']]),
 dict(kind='match', rubric='Match each stage of the chain with the thing '
                           'that most often goes wrong at it.',
      how='Say the whole sentence, not only the word.',
      example='the cascade  —  a layer adds an emphasis nobody decided',
      pairs=[['the cascade', 'a layer adds an emphasis nobody decided'],
             ['the briefing', 'the four points become twenty minutes of '
                              'reasons'],
             ['the job aid', 'it is emailed and never printed'],
             ['the walkthrough', 'the person who knows the answer does '
                                 'it instead'],
             ['to coach', 'it happens in front of the queue'],
             ['the champion', 'a name on a chart with no hour behind '
                              'it']]),
],
p4_ask='Which of these six does your own institution report upwards, and '
       'which does it act on?',
p4_recap=['Eight terms you can use about a roll-out, and ten you can '
          'recognise in the paperwork around it.',
          'Six things you can measure, of which only the last two tell you '
          'whether the work changed.'],
listen_intro='Three recordings. The first is a twenty-minute cascade '
             'briefing cut to the four things that matter. The second is a '
             'coach correcting a teller with nobody else listening. The '
             'third is a colleague saying, without rancour, why last year '
             'did not change anything.',
listening=[
 dict(title='Twenty minutes, cut to four', genre='cascade briefing',
      speakers=['Mazen Dib', 'Delal Osman'],
      what='a regional manager and a senior relationship officer cutting a '
           'twenty-minute briefing pack down to the four things a branch '
           'must hear, and agreeing what not to say',
      point='A briefing is four points in three minutes and the reasons '
            'afterwards. Everything that is not one of the four points '
            'belongs on the job aid or nowhere.',
      conv_lines=[['M', 'Twenty minutes of pack. What are the four '
                        'points?'],
                  ['D', 'From Monday, ask for the second document on new '
                        'accounts.'],
                  ['M', 'Two.'],
                  ['D', 'If they have not got one, open it and flag it '
                        'for thirty days.'],
                  ['M', 'Three and four?'],
                  ['D', 'The card is on the counter. And tell them why '
                        'once, at the end.']],
      conv_note='Four points, one of which is where the card lives. The '
                'reasons are a single sentence and they come last.',
      conv_cap='Twenty minutes of pack reduced to four sentences a branch '
               'can act on tomorrow morning.',
      fig=F.mini_table('WHAT GOES WHERE',
          ['The content', 'Where it belongs'],
          [['what to do differently from Monday', 'the briefing, point '
                                                  'one'],
           ['what to do when the customer cannot comply',
            'the briefing, point two'],
           ['the exact steps, in order', 'the job aid on the counter'],
           ['the reason the bank has decided this',
            'one sentence, at the end of the briefing'],
           ['the policy text and the committee minute', 'nowhere near a '
                                                        'branch']],
          highlight=[3]),
      fig_cap='Five kinds of content, four destinations. The last row is '
              'most of the pack.',
      script=[['Mazen', 'You have twenty minutes of pack here and the '
                        'branches get fifteen minutes on Monday.'],
              ['Delal', 'Then it is four points. Tell me if you think it '
                        'is five.'],
              ['Mazen', 'Go on.'],
              ['Delal', 'One. From Monday, ask every new account for a '
                        'second document.'],
              ['Mazen', 'Which second documents count?'],
              ['Delal', 'That is on the card, not in the briefing. Six '
                        'are listed.'],
              ['Mazen', 'Good. Two.'],
              ['Delal', 'If the customer has not got one, open the '
                        'account and flag it for thirty days.'],
              ['Mazen', 'That is the one they will get wrong.'],
              ['Delal', 'It is. That is why it is point two and not a '
                        'footnote.'],
              ['Mazen', 'Three.'],
              ['Delal', 'The card is on the counter, to the left of the '
                        'screen, in every branch by Friday.'],
              ['Mazen', 'Is that a point?'],
              ['Delal', 'If nobody says where it is, half of them will be '
                        'in a drawer by Thursday.'],
              ['Mazen', 'Fair. Four.'],
              ['Delal', 'One sentence of reason. Nine of eleven disputed '
                        'accounts last year had one document only.'],
              ['Mazen', 'Why at the end?'],
              ['Delal', 'Because a reason first makes it a seminar. A '
                        'reason last makes it an instruction with a '
                        'ground under it.'],
              ['Mazen', 'And what do we not say?'],
              ['Delal', 'We do not say the regulator asked for this. The '
                        'regulator did not, and if we say so they will '
                        'treat it as somebody else policy.'],
              ['Mazen', 'It is nearly true.'],
              ['Delal', 'Nearly true travels badly through four layers. By '
                        'Aleppo it will be a rule we are being forced to '
                        'apply.'],
              ['Mazen', 'What else is out?'],
              ['Delal', 'Any mention of last year. Nobody in those '
                        'branches made the decision that went wrong, and '
                        'two of them were not there.'],
              ['Mazen', 'So no history.'],
              ['Delal', 'One sentence of history, as the reason, and no '
                        'blame in it. That is the whole of it.'],
              ['Mazen', 'The managers will ask what happens if a customer '
                        'walks out.'],
              ['Delal', 'Then the answer is on the card as well, and I '
                        'would rather they found it there than remembered '
                        'me saying it.'],
              ['Mazen', 'Why?'],
              ['Delal', 'Because on the third Thursday nobody remembers a '
                        'briefing and the card is still on the '
                        'counter.'],
              ['Mazen', 'Then let us rehearse it. Four points, three '
                        'minutes, and I am the branch manager in '
                        'Latakia.'],
              ['Delal', 'From Monday, every new account needs a second '
                        'document. Six count, and they are on the '
                        'card.'],
              ['Mazen', 'And if my customer has one document and a bus to '
                        'catch?'],
              ['Delal', 'Open it and flag it for thirty days. He has a '
                        'month to bring the second.'],
              ['Mazen', 'That I can do on Monday.'],
              ['Delal', 'That is the test. If a manager cannot do it on '
                        'Monday, the briefing was about something '
                        'else.']],
      pre=dict(rubric='Before you listen, answer in pairs.',
          how='Two sentences each. Then listen and check.',
          items=['What are the four things a branch briefing must '
                 'contain?',
                 'Why would you refuse to say that the regulator asked '
                 'for a change?']),
      **{'while': dict(kind='gap',
          rubric='Listen and write the missing word.',
          example='From Monday, ask every new account for a second '
                  '____________ .  (document)',
          pairs=[['From Monday, ask every new account for a second '
                  '____________ .', 'document'],
                 ['Open the account and flag it for ____________ days.',
                  'thirty'],
                 ['The card is on the counter, to the left of the '
                  '____________ .', 'screen'],
                 ['Nine of ____________ disputed accounts last year had '
                  'one document only.', 'eleven'],
                 ['A reason first makes it a ____________ .', 'seminar'],
                 ['Nearly true travels ____________ through four '
                  'layers.', 'badly'],
                 ['One sentence of history, as the reason, and no '
                  '____________ in it.', 'blame'],
                 ['If a manager cannot do it on ____________ , the '
                  'briefing was about something else.', 'Monday']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why is the location of the card a point?  (half of '
                  'them end in a drawer)',
          pairs=[['Why is where the card lives one of the four points?',
                  'without it half the cards are in a drawer by '
                  'Thursday'],
                 ['Why does the reason come last rather than first?',
                  'a reason first makes it a seminar rather than an '
                  'instruction'],
                 ['Why is the line about the regulator cut?',
                  'nearly true travels badly and becomes a rule being '
                  'forced on them'],
                 ['What is the test of whether the briefing worked?',
                  'whether a branch manager can do it on Monday']])}),

 dict(title='One person, one thing, no audience',
      genre='coaching at the desk',
      speakers=['Araxi Boghossian', 'Delal Osman'],
      what='an operations head coaching a senior officer on the new '
           'second-document step, out of earshot of the counter, in four '
           'moves and under three minutes',
      point='Coaching is: say what you saw, ask what they were working '
            'from, agree one thing, and watch the next one. Anything '
            'longer is a lecture and is remembered as one.',
      conv_lines=[['A', 'I watched three. On the second you opened '
                        'before the card.'],
                  ['D', 'I did.'],
                  ['A', 'What were you working from?'],
                  ['D', 'The old screen order. It still asks for the '
                        'account first.'],
                  ['A', 'Then one thing: card first, screen second.'],
                  ['D', 'Card first. Watch the next one.']],
      conv_note='Four moves and the screen order turns out to be the '
                'cause. A lecture would have found a person instead.',
      conv_cap='Two minutes at a desk. The fault was in the screen and '
               'the coaching found it.',
      fig=F.step_sequence('COACHING, IN FOUR MOVES',
          ['take them away from the counter, out of earshot',
           'say what you saw, with no adjective in it',
           'ask what they were working from, and wait',
           'agree one thing to change, and only one',
           'watch the next one and say nothing while they do it',
           'say it is right when it is right',
           'write down what the cause turned out to be'],
          stop_points=[3, 7],
          note='The third move is where a cause is found instead of a '
               'culprit. The seventh is what stops the same coaching '
               'happening in ten branches.'),
      fig_cap='Seven steps. The third is the one that finds a screen '
              'order rather than a careless person.',
      script=[['Araxi', 'Have you two minutes away from the counter?'],
              ['Delal', 'Yes. Is something wrong?'],
              ['Araxi', 'I watched you do three new accounts. On the '
                        'second you opened the account before you read '
                        'the card.'],
              ['Delal', 'I did, yes.'],
              ['Araxi', 'What were you working from?'],
              ['Delal', 'The screen. It still asks for the account '
                        'details first and the documents on the third '
                        'page.'],
              ['Araxi', 'So the screen order and the card order '
                        'disagree.'],
              ['Delal', 'They do. I had not thought about it until you '
                        'asked.'],
              ['Araxi', 'Then one thing, and only one. Card first, screen '
                        'second, whatever the screen asks.'],
              ['Delal', 'Card first. I can do that.'],
              ['Araxi', 'Do the next one and I will not say anything '
                        'while you do it.'],
              ['Delal', 'All right.'],
              ['Araxi', 'Good. That was right, and it took you no longer '
                        'than the other way.'],
              ['Delal', 'It felt slower.'],
              ['Araxi', 'It was eleven seconds longer and you will not '
                        'notice it by Wednesday.'],
              ['Delal', 'Are you doing this with everybody?'],
              ['Araxi', 'With everybody, one at a time, away from the '
                        'counter, and nobody hears anybody else.'],
              ['Delal', 'Some of them will think they are in trouble.'],
              ['Araxi', 'That is why I say what I saw and not what I '
                        'thought of it. There is no adjective in it.'],
              ['Delal', 'And if somebody argues?'],
              ['Araxi', 'Then I have found out something. You just taught '
                        'me that the screen is wrong, and I would not '
                        'have known.'],
              ['Delal', 'What will you do about the screen?'],
              ['Araxi', 'Write it down today and send it to the systems '
                        'team, because the same thing will be happening '
                        'in every branch.'],
              ['Delal', 'They will take months.'],
              ['Araxi', 'They will. Meanwhile the card says card first, '
                        'in bold, and I have added a line to the help '
                        'card about the screen.'],
              ['Delal', 'That will save the next person the '
                        'conversation.'],
              ['Araxi', 'It will save them the conversation and me the '
                        'walk. One more thing.'],
              ['Delal', 'Yes?'],
              ['Araxi', 'You will be asked to do this with the two newest '
                        'tellers next month. Four moves, nothing more.'],
              ['Delal', 'Say what I saw, ask what they were working from, '
                        'agree one thing, watch the next.'],
              ['Araxi', 'And away from the counter. That part is not '
                        'optional, and it is the part everybody '
                        'forgets.'],
              ['Delal', 'Why does it matter so much where we stand?'],
              ['Araxi', 'Because a correction heard by a colleague stops '
                        'being a correction and becomes a verdict.'],
              ['Delal', 'Even a gentle one?'],
              ['Araxi', 'Especially a gentle one. The queue hears the '
                        'tone and remembers who was told off.'],
              ['Delal', 'And if there is nowhere to go?'],
              ['Araxi', 'Then you wait. A correction on Thursday in '
                        'private beats one on Tuesday in public.'],
              ['Delal', 'Nobody told me any of this last year.'],
              ['Araxi', 'Nobody told me either. I learned it by doing it '
                        'badly in front of nine people in Tartous.'],
              ['Delal', 'What happened?'],
              ['Araxi', 'She was right and I was wrong, and I found out '
                        'in front of everybody, which was fair.'],
              ['Delal', 'I will take the two newest next month, then.'],
              ['Araxi', 'Four moves, away from the counter, and tell me '
                        'what the cause turns out to be.']],
      pre=dict(rubric='Before you listen, answer in pairs.',
          how='Two sentences each. Then listen and check.',
          items=['What are the four moves of coaching one person?',
                 'Why would you take somebody away from the counter '
                 'first?']),
      **{'while': dict(kind='gap',
          rubric='Listen and write the missing word.',
          example='On the second you opened the account before you read '
                  'the ____________ .  (card)',
          pairs=[['On the second you opened the account before you read '
                  'the ____________ .', 'card'],
                 ['The screen still asks for the account details '
                  '____________ .', 'first'],
                 ['One thing, and only one. ____________ first, screen '
                  'second.', 'Card'],
                 ['It was ____________ seconds longer.', 'eleven'],
                 ['I say what I saw and not what I ____________ of it.',
                  'thought'],
                 ['Write it down today and send it to the ____________ '
                  'team.', 'systems'],
                 ['I have added a line to the ____________ card about the '
                  'screen.', 'help'],
                 ['And away from the ____________ . That part is not '
                  'optional.', 'counter']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='What was the real cause?  (the screen order disagrees '
                  'with the card)',
          pairs=[['What turned out to be the cause of the error?',
                  'the screen asks for account details before '
                  'documents'],
                 ['Why does she say what she saw rather than what she '
                  'thought of it?',
                  'so that there is no adjective in it and nobody is in '
                  'trouble'],
                 ['What does she do about the screen, and why today?',
                  'writes it to the systems team, because it is '
                  'happening in every branch'],
                 ['Which part of coaching does she say everybody '
                  'forgets?',
                  'doing it away from the counter']])}),

 dict(title='Why last year changed nothing', genre='colleague exchange',
      speakers=['Nour Tannous', 'Mazen Dib'],
      what='a head of compliance and a regional manager working out why a '
           'training programme that everybody attended changed nothing at '
           'the counter, without blaming the branches',
      point='Training fails at the link nobody measured. Attendance, a '
            'knowledge check and a survey can all be green while the work '
            'has not changed at all.',
      conv_lines=[['N', 'Ninety-four attended. Ninety-one passed the '
                        'check.'],
                  ['M', 'And the work?'],
                  ['N', 'Unchanged. We never looked at the work.'],
                  ['M', 'So what do we measure this time?'],
                  ['N', 'Twenty files a branch, at the counter, in week '
                        'four.'],
                  ['M', 'And if it is bad in week four?'],
                  ['N', 'Then it is week four and not next year.']],
      conv_note='Three green numbers and an unchanged counter. The fourth '
                'number is the only one that was ever worth having.',
      conv_cap='What last year measured, and the one thing it did not.',
      fig=F.contrast('WHAT WAS GREEN AND WHAT WAS NOT',
          'green last year', ['ninety-four of ninety-eight attended',
                             'ninety-one passed the knowledge check',
                             'the survey scored four out of five',
                             'every branch signed the attendance sheet'],
          'never looked at',
          ['how many files were done the new way',
           'whether anybody watched the work',
           'whether the job aid reached the counter',
           'what the screen actually asks for'],
          'four numbers that were reported',
          'four questions that were not asked'),
      fig_cap='Four green numbers, none of which was about the work. The '
              'right-hand column is the whole of what went wrong.',
      script=[['Nour', 'I have the figures from last year, and they are '
                       'the reason I wanted to see you.'],
              ['Mazen', 'They were good figures.'],
              ['Nour', 'Ninety-four of ninety-eight attended. Ninety-one '
                       'passed the knowledge check.'],
              ['Mazen', 'And the survey was four out of five.'],
              ['Nour', 'It was. And when the inspection team pulled forty '
                       'files in March, nineteen were done the old '
                       'way.'],
              ['Mazen', 'Nearly half.'],
              ['Nour', 'Nearly half. So we measured three things and none '
                       'of them was the work.'],
              ['Mazen', 'The branches will say they were trained.'],
              ['Nour', 'They were trained, and they are right to say so. '
                       'That is my sentence, not theirs.'],
              ['Mazen', 'Then where did it go?'],
              ['Nour', 'Three places that I can find. The job aid was '
                       'emailed and never printed in six branches.'],
              ['Mazen', 'So it was on a screen nobody opens.'],
              ['Nour', 'In a folder, two clicks in. Second, nobody walked '
                       'a floor between March and September.'],
              ['Mazen', 'That is mine.'],
              ['Nour', 'Part of it is mine as well. I reported attendance '
                       'upwards every month and never asked for a file '
                       'count.'],
              ['Mazen', 'And the third?'],
              ['Nour', 'The champions. Eleven named, and nine of them had '
                       'no time allowed for it in the rota.'],
              ['Mazen', 'A name on a chart.'],
              ['Nour', 'A name on a chart. In the two branches where the '
                       'champion had an hour a week, the files were '
                       'clean.'],
              ['Mazen', 'Two out of eleven is not proof.'],
              ['Nour', 'It is not proof. It is the only thing in the '
                       'figures that points anywhere, and it costs us '
                       'eleven hours a week to test it.'],
              ['Mazen', 'What do you want this time?'],
              ['Nour', 'Twenty files a branch, counted at the counter, in '
                       'week four. Not week fifty-two.'],
              ['Mazen', 'And if week four is bad?'],
              ['Nour', 'Then it is bad in week four, when we can still do '
                       'something, and the something is a walkthrough and '
                       'not another course.'],
              ['Mazen', 'Will you still report attendance?'],
              ['Nour', 'I will record it and I will not report it. It '
                       'goes in the appendix where it belongs.'],
              ['Mazen', 'The committee likes a green number.'],
              ['Nour', 'The committee likes a green number that means '
                       'something. I would rather give them an amber one '
                       'in week four.'],
              ['Mazen', 'Then give the champions the hour as well.'],
              ['Nour', 'That is the paper I am writing, and I would '
                       'rather you signed it with me.'],
              ['Mazen', 'Put my name on it and I will read it tonight.'],
              ['Nour', 'There is one more thing in it you will not '
                       'like.'],
              ['Mazen', 'Go on.'],
              ['Nour', 'The job aid goes out printed, from here, to every '
                       'counter. Not emailed.'],
              ['Mazen', 'That is a courier to eleven branches.'],
              ['Nour', 'It is a courier to eleven branches, once, and six '
                       'branches that never printed it last year.'],
              ['Mazen', 'Against a day of every branch in a classroom.'],
              ['Nour', 'Against a day of every branch, twice, for '
                       'something they still do the old way.'],
              ['Mazen', 'Then send the courier. What do you want me to '
                        'do in week two?'],
              ['Nour', 'Walk one floor and watch six accounts being '
                       'opened. Not the sheet. The work.'],
              ['Mazen', 'And say nothing while I watch.'],
              ['Nour', 'Say nothing while you watch, and coach the one '
                       'person afterwards, away from the counter.']],
      pre=dict(rubric='Before you listen, answer in pairs.',
          how='Two sentences each. Then listen and check.',
          items=['Why can a training programme be green on every measure '
                 'and change nothing?',
                 'What would you measure in week four rather than week '
                 'fifty-two?']),
      **{'while': dict(kind='short',
          rubric='Listen, then answer in a few words.',
          example='How many attended?  (ninety-four of ninety-eight)',
          pairs=[['How many attended, out of how many?',
                  'ninety-four of ninety-eight'],
                 ['How many of the forty files pulled in March were done '
                  'the old way?', 'nineteen'],
                 ['What happened to the job aid in six branches?',
                  'it was emailed and never printed'],
                 ['How many of the eleven champions had time allowed in '
                  'the rota?', 'two'],
                 ['What does she want counted, and when?',
                  'twenty files a branch at the counter in week four'],
                 ['What will she do with the attendance figure?',
                  'record it and put it in the appendix']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why week four?  (something can still be done)',
          pairs=[['Why count files in week four rather than week '
                  'fifty-two?',
                  'in week four something can still be done about it'],
                 ['Why does she say the branches are right to say they '
                  'were trained?',
                  'they were trained, and the failure is hers and his to '
                  'own'],
                 ['What is the one thing in the figures that points '
                  'anywhere?',
                  'the two branches whose champion had an hour a week had '
                  'clean files'],
                 ['Why will she record attendance but not report it?',
                  'it is a green number that means nothing, so it goes in '
                  'the appendix']])}),
],
read_intro='Three texts. The first is a job aid that fits on one side of '
           'one card. The second is the cascade note that tells a branch '
           'manager what to say and what not to say. The third is a short '
           'paper on why uptake is counted at the counter and not in the '
           'room.',
reading=[
 dict(title='One card, one side', genre='job aid',
      source='Barada Bank, counter card 14: new accounts, second document',
      source_tier='internal',
      point='A job aid has steps and conditions and no reasons. It is read '
            'standing up with somebody waiting, so every line is either an '
            'instruction or the condition that tells you whether the '
            'instruction is yours.',
      fig=F.form_annotated('COUNTER CARD 14  ·  ONE SIDE',
          'NEW ACCOUNT: SECOND DOCUMENT',
          [('1', 'Read this card before you open the screen.'),
           ('2', 'Ask for two documents. Six count; they are listed '
                 'below.'),
           ('3', 'If they have two, open the account as usual.'),
           ('4', 'If they have one, open it and flag it for thirty '
                 'days.'),
           ('5', 'If they have none, do not open it. Give the leaflet.'),
           ('6', 'If the photograph does not match, call the supervisor '
                 'before you hand anything back.'),
           ('counts', 'identity card · passport · civil extract · '
                      'residence paper · salary letter · utility bill'),
           ('if asked why', 'One sentence: last year nine of eleven '
                            'disputed accounts had one document only.')],
          callouts=[(0, 'The card comes before the screen, because the '
                        'screen asks in a different order.'),
                    (3, 'The line everybody gets wrong: open it, and flag '
                        'it. Not refuse it.'),
                    (7, 'The only reason on the card, and it is at the '
                        'foot, for the customer who asks.')],
          note='Eight lines, one side, no policy text. Anything that does '
               'not fit on this card belongs on the help card or in the '
               'manual.'),
      fig_cap='A card read standing up. Six instructions, one list, and '
              'one reason at the foot for the customer who asks.',
      text=['Counter card 14 is one side of one card and lives to the left '
            'of the screen in every branch. It replaces a two-page note '
            'issued last year, which was emailed, filed, and read by '
            'nobody.',
            'Read this card before you open the screen. Ask the customer '
            'for two documents. Six kinds count and they are listed at the '
            'foot of the card.',
            'If the customer has two, open the account as usual. If the '
            'customer has one, open the account and flag it for thirty '
            'days: the flag is on the second screen and takes one '
            'keystroke. If the customer has none, do not open the account, '
            'give the leaflet, and write the date on it so that the next '
            'teller knows when they came. If the photograph does not match '
            'the person, call the supervisor before you hand anything '
            'back.',
            'That is the whole of the card. There is nothing on it about '
            'why the bank has decided this, except one sentence at the '
            'foot for the customer who asks: last year nine of eleven '
            'disputed accounts had one document only.',
            'Three things are deliberately not on the card. There is no '
            'reference to the policy, because a teller holding a queue '
            'does not need a paragraph number. There is no mention of the '
            'briefing, because the card has to work on the third Thursday '
            'when the briefing has been forgotten. And there is nothing '
            'addressed to the teller as a person: no please remember, no '
            'it is important that, no as you were told in March. Each of '
            'those turns an instruction into a remark about the reader, '
            'and a card that remarks on its reader is a card that is put '
            'in a drawer.',
            'The test of a job aid is not whether it is complete. It is '
            'whether somebody can do the next transaction correctly while '
            'holding it in one hand. Card 14 was tested that way with four '
            'tellers before it was printed, and two lines came off as a '
            'result. One was about overseas customers, which comes up '
            'twice a year and now sits on the help card. The other '
            'explained what the flag does, which nobody needed in order '
            'to press it.',
            'Two things about the physical card. It is printed on one '
            'side only, because a card printed on both sides is read on '
            'one side. And it is card and not paper, because paper is '
            'filed and card is propped against a screen. Neither decision '
            'cost the bank anything, and together they are most of the '
            'difference between a job aid that is used and one that '
            'merely exists. Branches that lose a card may print a '
            'replacement from the operations page, and six did so in the '
            'first month, which is worth knowing: a card that goes '
            'missing is a card that was being carried about.'],
      pre=dict(rubric='Before you read, answer in pairs.',
          how='Two sentences each. Then read and check.',
          items=['What should be on a card read standing up, and what '
                 'should not?',
                 'What is the test of whether a job aid works?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word.',
          example='Read this card before you open the ____________ .  '
                  '(screen)',
          pairs=[['Read this card before you open the ____________ .',
                  'screen'],
                 ['Ask the customer for ____________ documents.', 'two'],
                 ['Six kinds ____________ and they are listed at the '
                  'foot.', 'count'],
                 ['If the customer has one, open the account and flag it '
                  'for thirty ____________ .', 'days'],
                 ['If the customer has none, give the ____________ .',
                  'leaflet'],
                 ['Last year nine of ____________ disputed accounts had '
                  'one document only.', 'eleven'],
                 ['A card that remarks on its reader is a card that is '
                  'put in a ____________ .', 'drawer'],
                 ['Card 14 was tested with four ____________ before it '
                  'was printed.', 'tellers']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Why no policy reference?  (a teller holding a queue '
                  'does not need one)',
          pairs=[['Why is there no reference to the policy on the card?',
                  'a teller holding a queue does not need a paragraph '
                  'number'],
                 ['Why must the card work without the briefing?',
                  'on the third Thursday the briefing has been '
                  'forgotten'],
                 ['Why is nothing on the card addressed to the teller as '
                  'a person?',
                  'it turns an instruction into a remark about the '
                  'reader'],
                 ['Which two lines were removed after testing, and why?',
                  'overseas customers, which is rare, and what the flag '
                  'does, which nobody needed']])}),

 dict(title='What to say, and what not to say', genre='cascade note',
      source='Barada Bank, cascade note to branch managers, counter card '
             '14',
      source_tier='internal',
      point='A cascade note gives the four points in the words to use, and '
            'then names what must not be said, because every layer adds '
            'its own emphasis and the eleventh branch hears what nobody '
            'decided.',
      fig=F.contrast('THE CASCADE NOTE, IN TWO HALVES',
          'say this, in these words',
          ['From Monday, every new account needs two documents.',
           'One document: open it and flag it for thirty days.',
           'The card is on the counter, left of the screen.',
           'Last year nine of eleven disputed accounts had one '
           'document.'],
          'do not say any of this',
          ['The regulator has asked us to do this.',
           'This is because of what happened in Homs last year.',
           'Head office will be checking up on you.',
           'I know it is more work, but we have no choice.'],
          'four sentences that survive four layers',
          'four sentences that arrive as somebody else policy'),
      fig_cap='Two halves of one note. The right-hand half is the half '
              'that is usually left to the manager to invent.',
      text=['To branch managers. Counter card 14 takes effect on Monday. '
            'Brief your team in four points, in three minutes, at the '
            'morning meeting. Use these words.',
            'One. From Monday, every new account needs two documents. Two. '
            'If the customer has only one, open the account and flag it '
            'for thirty days. Three. The card is on the counter, to the '
            'left of the screen, and it is to stay there. Four, and last: '
            'last year nine of eleven disputed accounts had one document '
            'only.',
            'Do not add to those four. In particular, do not say that the '
            'regulator has asked for this, because it has not, and a rule '
            'that arrives as somebody else policy is applied as somebody '
            'else policy. Do not refer to what happened in Homs last year: '
            'nobody in your branch decided it and two of your tellers were '
            'not employed then. Do not say that head office will be '
            'checking up, because what head office will actually do is '
            'count twenty files in week four, which is a different thing '
            'and you may say so. And do not say that you know it is more '
            'work but there is no choice. It is eleven seconds more work, '
            'measured, and a manager who opens with no choice has told the '
            'team the decision is not worth defending.',
            'Two questions you will be asked. If a customer walks out '
            'rather than come back with a second document, the answer is '
            'on the card: open nothing, give the leaflet, write the date '
            'on it. If a regular customer of eleven years objects, the '
            'answer is that the rule has no exceptions and the flag exists '
            'exactly so that nobody is turned away.',
            'What we will do. Somebody will walk your floor in the second '
            'week and watch six new accounts being opened. They will not '
            'look at your attendance sheet. If something is going wrong '
            'they will coach the person at the desk, away from the '
            'counter, and tell you afterwards what they changed. In week '
            'four we will count twenty files from each branch.',
            'What we want from you by Friday. Confirm that the card is '
            'printed and on the counter. Name the person in your branch '
            'who holds this when you are not there, and tell us what hour '
            'of the week they have for it. If the answer is that they have '
            'no hour, say that: we would rather know on Friday than find '
            'out in week four.',
            'One last thing, which is not an instruction. If you think '
            'this rule is wrong, write to me and say why, and I will '
            'answer. What I am asking you not to do is brief it in a tone '
            'that tells your team you disagree, because a branch that '
            'half believes a rule applies it half the time and nobody can '
            'afterwards point to the sentence that caused it. Brief it '
            'straight on Monday and argue with me on Tuesday.'],
      pre=dict(rubric='Before you read, answer in pairs.',
          how='Two sentences each. Then read and check.',
          items=['Why would a cascade note tell a manager what not to '
                 'say?',
                 'What would you ask a branch manager to confirm by '
                 'Friday?']),
      **{'while': dict(kind='short',
          rubric='Read, then answer in a few words, using the words of the '
                 'text.',
          example='How long is the briefing?  (four points, three '
                  'minutes)',
          pairs=[['How long is the briefing, and how many points?',
                  'four points, in three minutes'],
                 ['Where must the card stay?',
                  'on the counter, to the left of the screen'],
                 ['Why must nobody say the regulator asked for this?',
                  'it has not, and it would be applied as somebody else '
                  'policy'],
                 ['How much more work is it, measured?',
                  'eleven seconds'],
                 ['What happens if a customer with eleven years objects?',
                  'the rule has no exceptions and the flag means nobody '
                  'is turned away'],
                 ['What will the floor walk look at, and not look at?',
                  'six new accounts being opened, not the attendance '
                  'sheet'],
                 ['What is counted in week four?',
                  'twenty files from each branch'],
                 ['What must the manager name by Friday?',
                  'the person who holds this, and what hour of the week '
                  'they have']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Why not mention Homs?  (nobody there decided it)',
          pairs=[['Why is the branch told not to mention what happened '
                  'last year?',
                  'nobody in the branch decided it and two tellers were '
                  'not there'],
                 ['Why is opening with no choice the wrong thing to say?',
                  'it tells the team the decision is not worth '
                  'defending'],
                 ['Why does the note say what head office will actually '
                  'do?',
                  'so the manager can answer the checking-up question '
                  'honestly'],
                 ['Why ask for the hour the champion has, and not only '
                  'the name?',
                  'a champion with no time is a name on a chart']])}),

 dict(title='Counted at the counter', genre='argued note',
      source='Barada Bank, note to the operations committee on measuring '
             'roll-out',
      source_tier='internal',
      point='Attendance, a knowledge check and a survey can all be green '
            'while the work is unchanged. Only a count of the work tells '
            'you anything, and it has to be taken early enough to act on.',
      fig=F.mini_table('FOUR MEASURES, AND WHAT EACH ONE IS WORTH',
          ['The measure', 'What it tells you'],
          [['attendance', 'who was in a room on one morning'],
           ['the knowledge check', 'who can state the rule that day'],
           ['the post-course survey', 'what people thought of the '
                                      'facilitator'],
           ['the competence check',
            'who was watched doing it, and by whom'],
           ['uptake at the counter', 'how much of the work changed'],
           ['uptake in week four', 'how much changed while you can still '
                                   'act']],
          highlight=[4]),
      fig_cap='Six measures in rising order of usefulness. The first three '
              'are the three most often reported.',
      text=['This note argues for one change in how the bank measures a '
            'roll-out: that the figure reported to this committee should '
            'be a count of the work, taken in week four, and that '
            'attendance should be recorded and not reported.',
            'Last year ninety-four of ninety-eight staff attended the '
            'training on new account documentation, ninety-one passed the '
            'knowledge check, and the post-course survey scored four out '
            'of five. All three figures were reported monthly and all '
            'three were green. In March the inspection team pulled forty '
            'files and found nineteen opened the old way. The three green '
            'figures were accurate and none of them was about the work.',
            'The argument is not that attendance is worthless. It is that '
            'attendance is a necessary condition reported as though it '
            'were a sufficient one, and that a committee reading a green '
            'attendance figure every month has no way of knowing that '
            'nearly half the work is unchanged. The failure last year was '
            'not in the branches, which were trained, and which were right '
            'to say so. It was in three links that nobody measured: the '
            'card was emailed and never printed in six branches, no '
            'senior person walked a branch floor between March and '
            'September, and nine of the eleven named champions had no time '
            'allowed in the rota.',
            'A count of the work is cheap. Twenty files from each of '
            'eleven branches is two hundred and twenty files, which one '
            'person can read in a day, and the reading can be done from '
            'the system without visiting anybody.',
            'The timing matters more than the sample. A count in week '
            'fifty-two produces a finding; a count in week four produces a '
            'walkthrough. If week four shows a branch at half, the remedy '
            'is an hour at the counter with two tellers, and it costs an '
            'hour. The same finding in March of the following year buys '
            'another course. That costs the bank a day of every branch '
            'and generally changes nothing, because the branch has now '
            'been trained twice on something it still does the old way.',
            'One objection to this proposal should be stated here rather '
            'than waited for. A count in week four measures a branch '
            'before it has settled, and a branch at half in week four may '
            'be at nine tenths by week eight without anybody doing '
            'anything. That is why the recommendation asks for two counts '
            'and not one. The week-four figure exists to be acted on and '
            'not to be reported as an outcome, and the week-twelve figure '
            'is the one that should reach the board.',
            'The recommendation is therefore in three parts. Report uptake '
            'at the counter in week four and again in week twelve. Record '
            'attendance in the appendix and stop reporting it. And require '
            'every named champion to have an hour a week in the rota, '
            'because the only thing in last year figures that points '
            'anywhere is that the two branches whose champions had that '
            'hour were the two branches whose files were clean. Two out of '
            'eleven is not proof, and eleven hours a week is what it costs '
            'to find out.'],
      pre=dict(rubric='Before you read, answer in pairs.',
          how='Two sentences each. Then read and check.',
          items=['Why is attendance a necessary condition and not a '
                 'sufficient one?',
                 'What is the difference between a count in week four and '
                 'one in week fifty-two?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word.',
          example='The survey scored four out of ____________ .  (five)',
          pairs=[['The post-course survey scored four out of '
                  '____________ .', 'five'],
                 ['The inspection team pulled forty files and found '
                  '____________ opened the old way.', 'nineteen'],
                 ['The card was emailed and never ____________ in six '
                  'branches.', 'printed'],
                 ['Nine of the eleven named ____________ had no time '
                  'allowed.', 'champions'],
                 ['Twenty files from each of eleven branches is two '
                  'hundred and ____________ files.', 'twenty'],
                 ['A count in week fifty-two produces a ____________ .',
                  'finding'],
                 ['A count in week four produces a ____________ .',
                  'walkthrough'],
                 ['Record attendance in the ____________ and stop '
                  'reporting it.', 'appendix']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Why is a count cheap?  (one person, one day, from the '
                  'system)',
          pairs=[['Why does the note say the failure was not in the '
                  'branches?',
                  'they were trained, and the three unmeasured links were '
                  'elsewhere'],
                 ['Why is a count of the work cheap?',
                  'two hundred and twenty files is one person for a day, '
                  'from the system'],
                 ['Why does the timing matter more than the sample?',
                  'week four produces a walkthrough and week fifty-two '
                  'produces a finding'],
                 ['Why does the note admit that two out of eleven is not '
                  'proof?',
                  'it is the only thing that points anywhere, and an hour '
                  'a week is what it costs to test']])}),
],
speaking=[
 dict(title='Four points, three minutes', genre='briefing drill',
      point='Four points, in the words of the cascade note, in three '
            'minutes, with the reason last and nothing added. The test is '
            'whether the person listening can do it on Monday.',
      rubric='In threes. One briefs the team; two are branch staff, one of '
             'whom asks the awkward question. Three minutes, timed, then '
             'the listeners say whether they could do it on Monday. Swap.',
      how='Four points only. Where the card lives is one of them. The '
          'reason is one sentence and comes last. Add nothing from the '
          'forbidden list.',
      prompts=['a new second-document rule, from Monday',
               'a change to the counter cut-off time',
               'a new flag that must be set on dormant accounts',
               'a change nobody in the branch agrees with',
               'a change that makes a regular customer come back twice',
               'a change you have been told to brief and were not '
               'consulted on'],
      model=[['Delal', 'Four things, three minutes. One: from Monday '
                       'every new account needs two documents.'],
             ['Mazen', 'And if they have one?'],
             ['Delal', 'Two: open it and flag it for thirty days. Nobody '
                       'is turned away.'],
             ['Delal', 'Three: the card is on the counter, left of the '
                       'screen, and it stays there.'],
             ['Delal', 'Four: last year nine of eleven disputed accounts '
                       'had one document only.'],
             ['Mazen', 'Is head office checking up on us?'],
             ['Delal', 'They will count twenty files in week four. That is '
                       'what they will do and I would rather you heard it '
                       'from me.']],
      fig=F.icon_cards('THE FOUR POINTS, AND NOTHING ELSE',
          [('what to do from Monday', 'calendar'),
           ('what to do when they cannot', 'hand'),
           ('where the card lives', 'signcard'),
           ('one sentence of reason, last', 'balance')], cols=4,
          note='A fifth point is a reason in disguise, and the reason is '
               'already point four.'),
      fig_cap='Four cards. The third is the one that is always left out '
              'and the first to be missed.',
      ask='In your own practice, who briefs a branch, and are they given '
          'the words?',
      checklist=['Four points, and no fifth.',
                 'Where the card lives was one of the four.',
                 'The reason was one sentence and came last.',
                 'I said nothing about the regulator and nothing about '
                 'last year beyond the reason.',
                 'I answered the checking-up question with what will '
                 'actually happen.',
                 'My listeners said they could do it on Monday.']),

 dict(title='Away from the counter', genre='coaching role-play',
      point='Say what you saw with no adjective in it, ask what they were '
            'working from, agree one thing, and watch the next one. The '
            'cause is usually not the person.',
      rubric='In pairs, with a third person timing. One coaches, one is '
             'the teller who did it the old way. Three minutes, then the '
             'timekeeper says whether any adjective was used. Swap.',
      how='Move away from the counter first. No adjective about the '
          'person. One change only. Watch the next one in silence.',
      prompts=['a teller who opened the account before reading the card',
               'a teller who refused an account instead of flagging it',
               'a teller who is faster than everybody and skips the flag',
               'a teller who did it right and does not know they did',
               'a teller who disagrees with the rule',
               'a teller who says nobody told them'],
      model=[['Araxi', 'Have you two minutes away from the counter?'],
             ['Delal', 'Yes.'],
             ['Araxi', 'On the second account you opened before you read '
                       'the card. What were you working from?'],
             ['Delal', 'The screen. It asks for the account first.'],
             ['Araxi', 'Then one thing: card first, screen second, '
                       'whatever the screen asks.'],
             ['Delal', 'Card first.'],
             ['Araxi', 'Do the next one and I will say nothing while you '
                       'do it.'],
             ['Araxi', 'That was right, and it took eleven seconds '
                       'longer, which you will not notice by '
                       'Wednesday.']],
      fig=F.contrast('WITH AND WITHOUT AN ADJECTIVE',
          'what you saw', ['you opened before you read the card',
                          'the flag was not set on that one',
                          'the card was in the drawer',
                          'that was right, and it was no slower'],
          'what you thought of it',
          ['you were careless with that one',
           'you keep forgetting the flag',
           'nobody in this branch uses the card',
           'at last, that is more like it'],
          'four sentences about work',
          'four sentences about a person'),
      fig_cap='The same four observations, twice. The right column ends '
              'the conversation and teaches nothing.',
      ask='Say in your own words the sentence you would use with somebody '
          'who had done it right.',
      checklist=['I moved away from the counter before I said anything.',
                 'I said what I saw with no adjective in it.',
                 'I asked what they were working from, and waited.',
                 'We agreed one change, not three.',
                 'I watched the next one in silence and said it was '
                 'right.',
                 'I wrote down what the cause turned out to be.']),

 dict(title='The hour in the rota', genre='persuasion at the desk',
      point='A champion with no time is a name on a chart. Asking for an '
            'hour a week is a small ask that has to be made to somebody '
            'who is already short of hours.',
      rubric='In pairs. One is the compliance officer asking a regional '
             'manager for an hour a week for each champion; the other is '
             'the manager, who is eleven people short across the region. '
             'Five minutes each way.',
      how='Name the ask and its cost first. Give the evidence you have and '
          'admit what it does not prove. Say what you will do if the '
          'answer is no.',
      prompts=['the ask: one hour a week for eleven champions',
               'the cost: eleven hours a week across the region',
               'the evidence: the two branches whose files were clean',
               'what the evidence does not prove',
               'what you will measure to find out',
               'what you will do if the answer is no'],
      model=[['Nour', 'One hour a week for each of the eleven champions. '
                      'Eleven hours across the region.'],
             ['Mazen', 'I am eleven people short. You are asking for a '
                       'twelfth.'],
             ['Nour', 'I am asking for an hour, not a person. And I will '
                      'tell you what it buys and what I do not know.'],
             ['Mazen', 'Go on.'],
             ['Nour', 'The two branches whose champion had the hour were '
                      'the two whose files were clean. Two out of eleven '
                      'is not proof.'],
             ['Mazen', 'Then why am I paying for it?'],
             ['Nour', 'For twelve weeks, and I will bring you the file '
                      'count. If it shows nothing, I will say so and stop '
                      'asking.']],
      fig=F.step_sequence('ASKING FOR SOMETHING SMALL FROM SOMEBODY BUSY',
          ['name the ask and its exact cost, first',
           'say what you think it buys',
           'give the evidence you actually have',
           'say plainly what the evidence does not prove',
           'offer a period and a measurement, not a permanent change',
           'say what you will do if it shows nothing',
           'do not ask for more than you will measure'],
          stop_points=[4, 6],
          note='The fourth step is what makes the ask credible. The sixth '
               'is the one that gets you a second ask next year.'),
      fig_cap='Seven steps for a small ask. The fourth costs you nothing '
              'and buys the whole of the answer.',
      ask='In your own practice, what would you have to give up to free an '
          'hour a week?',
      checklist=['I named the ask and its cost in the first sentence.',
                 'I said what I think it buys.',
                 'I gave the evidence and said what it does not prove.',
                 'I asked for a period and a measurement, not a permanent '
                 'change.',
                 'I said what I would do if it showed nothing.']),
],
writing=[
 dict(title='One card, one side', genre='job aid',
      point='Steps, conditions and no reasons. Every line is either an '
            'instruction or the condition that tells the reader whether '
            'the instruction is theirs.',
      rubric='Write a job aid on one side of one card for a step in your '
             'own work, in no more than eight lines, and then mark it '
             'against the three things that must not be on it.',
      how='Bare imperatives. Condition before instruction. At most one '
          'reason, at the foot, for the customer who asks. Nothing '
          'addressed to the reader as a person.',
      prompts=['the first line: what to read or do before the screen',
               'the normal case, in one line',
               'the two awkward cases, each with its condition first',
               'the case that needs a supervisor',
               'the list the reader will need',
               'one reason, at the foot, or none'],
      scaffold=['Read ____________ before you ____________ .',
                'Ask the customer for ____________ .',
                'If ____________ , ____________ as usual.',
                'If ____________ , ____________ and ____________ .',
                'If ____________ , do not ____________ . Give '
                '____________ .',
                'If asked why: ____________ .'],
      model=['Read this card before you open the screen.',
             'Ask the customer for two documents. Six count; they are '
             'listed below.',
             'If they have two, open the account as usual.',
             'If they have one, open it and flag it for thirty days. The '
             'flag is on the second screen.',
             'If they have none, do not open it. Give the leaflet and '
             'write the date on it.',
             'If the photograph does not match, call the supervisor '
             'before you hand anything back.',
             'Counts: identity card, passport, civil extract, residence '
             'paper, salary letter, utility bill.',
             'If asked why: last year nine of eleven disputed accounts '
             'had one document only.'],
      fig=F.mini_table('THREE THINGS THAT MUST NOT BE ON A CARD',
          ['What must not be there', 'Why not'],
          [['a paragraph number from the policy',
            'a teller holding a queue cannot use it'],
           ['a reference to the briefing',
            'the card must work when the briefing is forgotten'],
           ['anything addressed to the reader as a person',
            'it turns an instruction into a remark'],
           ['a reason before each step',
            'the reader is doing, not deciding'],
           ['a rule that applies twice a year',
            'it belongs on the help card']],
          highlight=[2]),
      fig_cap='Five things to leave off. The third is the one that puts '
              'cards in drawers.',
      checklist=['Every line is an instruction or a condition.',
                 'Conditions come before their instructions.',
                 'At most one reason, at the foot.',
                 'Nothing addressed to the reader as a person.',
                 'It fits on one side and can be held in one hand.',
                 'The rare case has been moved to the help card.']),

 dict(title='The cascade note', genre='cascade note',
      point='The four points in the words to use, then what must not be '
            'said, then what the bank will actually do, then what the '
            'manager must confirm and by when.',
      rubric='Write the cascade note to branch managers for the job aid '
             'you have just written, in four short blocks.',
      how='Give the four points as sentences to be used, not summarised. '
          'Name at least three things not to say, each with its reason. '
          'End with a confirmation and a date.',
      prompts=['the four points, in the words to use',
               'what not to say, and why each one travels badly',
               'the two questions they will be asked, with the answers',
               'what the bank will do, and what it will not look at',
               'what to confirm, and by when',
               'the question whose honest answer you would rather have '
               'early'],
      scaffold=['Brief your team in ____________ points, in '
                '____________ minutes. Use these words.',
                'One. ____________ . Two. ____________ . Three. '
                '____________ . Four, and last: ____________ .',
                'Do not say ____________ , because ____________ .',
                'If a customer ____________ , the answer is '
                '____________ .',
                'In week ____________ we will ____________ . We will not '
                'look at ____________ .',
                'By ____________ , confirm ____________ and name '
                '____________ .'],
      model=['Counter card 14 takes effect on Monday. Brief your team in '
             'four points, in three minutes, at the morning meeting. Use '
             'these words.',
             'One. From Monday, every new account needs two documents. '
             'Two. If the customer has only one, open the account and '
             'flag it for thirty days. Three. The card is on the counter, '
             'to the left of the screen, and it stays there. Four, and '
             'last: last year nine of eleven disputed accounts had one '
             'document only.',
             'Do not say that the regulator asked for this, because it '
             'did not, and a rule that arrives as somebody else policy is '
             'applied as somebody else policy. Do not refer to last year '
             'beyond that one sentence, because nobody in your branch '
             'decided it. Do not say head office will be checking up, '
             'because what we will actually do is count files and you may '
             'say so. Do not open with no choice: it is eleven seconds '
             'more work, measured, and no choice tells your team the '
             'decision is not worth defending.',
             'If a customer walks out rather than return with a second '
             'document: open nothing, give the leaflet, write the date on '
             'it. If a customer of eleven years objects: the rule has no '
             'exceptions, and the flag exists so that nobody is turned '
             'away.',
             'In week two somebody will walk your floor and watch six new '
             'accounts being opened. They will not look at your '
             'attendance sheet. In week four we will count twenty files '
             'from each branch.',
             'By Friday, confirm that the card is printed and on the '
             'counter, name the person who holds this when you are not '
             'there, and tell us what hour of the week they have for it. '
             'If they have no hour, say so: we would rather know on '
             'Friday than find out in week four.'],
      fig=F.step_sequence('THE FOUR BLOCKS OF A CASCADE NOTE',
          ['the four points, in the words to use',
           'what not to say, with the reason for each',
           'the questions they will be asked, with the answers',
           'what the bank will do, and what it will not look at',
           'what to confirm, and by when',
           'the invitation to give the bad answer early',
           'nothing else at all'],
          stop_points=[2, 6],
          note='The second block is the one that is almost always left to '
               'the manager to invent. The sixth is what turns a '
               'confirmation into information.'),
      fig_cap='Seven blocks, of which the last is a prohibition. A longer '
              'note is read by fewer managers.',
      checklist=['The four points are given as words to use, not '
                 'summarised.',
                 'At least three things not to say, each with a reason.',
                 'The two likely questions are answered.',
                 'What the bank will do is named, with what it will not '
                 'look at.',
                 'A confirmation and a date, and permission to give the '
                 'bad answer.']),

 dict(title='The week-four count', genre='measurement note',
      point='One figure reported, one recorded, and a recommendation that '
            'admits what the evidence does not prove.',
      rubric='Write the note to your own committee arguing for one change '
             'in how a roll-out is measured where you work.',
      how='Five short blocks: what is measured now, what it showed, where '
          'the failure actually was, what a count costs, and a '
          'recommendation in three parts with its weakness admitted.',
      prompts=['what is measured now, and what each measure is worth',
               'the figures that were green and the figure that was not',
               'the links that nobody measured',
               'what a count of the work actually costs',
               'why timing matters more than sample size',
               'the recommendation, and what the evidence does not prove'],
      scaffold=['At present we report ____________ .',
                'Last year ____________ were green, and ____________ .',
                'The failure was in ____________ , ____________ and '
                '____________ .',
                'A count of ____________ files costs ____________ .',
                'A count in week ____________ produces ____________ ; in '
                'week ____________ it produces ____________ .',
                'We recommend ____________ , and we do not claim that '
                '____________ .'],
      model=['At present we report attendance, the knowledge check and '
             'the post-course survey, monthly, to this committee.',
             'Last year all three were green: ninety-four of ninety-eight '
             'attended, ninety-one passed the check, the survey scored '
             'four out of five. In March the inspection team pulled forty '
             'files and nineteen had been opened the old way.',
             'The failure was not in the branches, which were trained. It '
             'was in three links nobody measured: the card was emailed '
             'and never printed in six branches, no senior person walked '
             'a floor between March and September, and nine of eleven '
             'named champions had no hour in the rota.',
             'A count of the work is cheap. Twenty files from each of '
             'eleven branches is two hundred and twenty files, which one '
             'person reads in a day, from the system, without visiting '
             'anybody.',
             'A count in week fifty-two produces a finding; a count in '
             'week four produces a walkthrough. A branch at half in week '
             'four costs an hour at the counter to put right. The same '
             'branch found in March costs a day of every branch and '
             'generally changes nothing, because it has now been trained '
             'twice on something it still does the old way.',
             'We recommend three things: report uptake at the counter in '
             'week four and week twelve; record attendance in the '
             'appendix and stop reporting it; and give every named '
             'champion an hour a week in the rota. We do not claim the '
             'third is proved. Two of eleven branches had that hour and '
             'both had clean files, and eleven hours a week for twelve '
             'weeks is what it costs to find out.'],
      fig=F.contrast('TWO NOTES ABOUT THE SAME FAILURE',
          'the note that gets a decision',
          ['nineteen of forty files were done the old way',
           'the card was never printed in six branches',
           'two hundred and twenty files is one person for a day',
           'we do not claim the third is proved'],
          'the note that gets noted',
          ['uptake has been disappointing',
           'implementation was inconsistent across the network',
           'enhanced monitoring is proposed',
           'the benefits are expected to be significant'],
          'four sentences a committee can act on',
          'four sentences a committee can only receive'),
      fig_cap='Two notes about one year. Only one of them tells a '
              'committee what it is being asked to buy.',
      checklist=['What is measured now is stated plainly.',
                 'The green figures and the one that was not are both '
                 'given.',
                 'The failure is located in links, not in people.',
                 'The cost of the count is given in people and days.',
                 'The recommendation has three parts and admits its '
                 'weakness.']),
],
cases_intro='Three situations from one roll-out. Work in threes: two argue '
            'it out and one holds counter card 14 from the first reading '
            'and reads the relevant line aloud, word for word, whenever '
            'somebody says what the rule means. Twelve minutes each for '
            'the first two, eighteen for the third.',
cases=[
 dict(title='Trained three times, and still the old way',
      tier='B',
      who=['Mazen Dib', 'Nour Tannous'],
      point='A branch that has been trained three times and still does it '
            'the old way is telling you that the obstacle is not '
            'knowledge. A fourth course trains the same people in the same '
            'thing and tells you the same.',
      situation=['The branch at Jaramana has had the second-document rule '
                 'three times: a course in March, a refresher in '
                 'September, and a visit from compliance in January. '
                 'Attendance was complete on all three occasions and every '
                 'member of staff passed the knowledge check each time.',
                 'The week-four count shows nine of twenty files opened '
                 'the old way, which is the worst figure in the region and '
                 'is unchanged across all three rounds. The branch manager '
                 'is competent, well regarded and says, when asked, that '
                 'his people know the rule perfectly well. Nobody has yet '
                 'spent an hour watching the work being done in that '
                 'branch.'],
      facts=['Three rounds of training, complete attendance each time.',
             'Every member of staff passed the knowledge check each '
             'time.',
             'Nine of twenty files were opened the old way in week four.',
             'The figure is unchanged across all three rounds.',
             'The manager says his people know the rule.',
             'Nobody has watched the work in that branch for an hour.'],
      question='What does the bank do next, and who does it?',
      questions=['Write the one sentence that says what three identical '
                 'results tell you about the obstacle.',
                 'Say why a fourth course would be the easiest thing to '
                 'arrange and the least likely to work.',
                 'Say in your own practice what you would look at in the '
                 'first hour on that floor, and in what order.'],
      how='In threes. Twelve minutes. One is the regional manager, one the '
          'head of compliance, and one is the branch manager at Jaramana, '
          'who may interrupt at any point to say that his people know the '
          'rule.',
      ask='Say the first three things you would look at on that floor, in '
          'order.',
      words=['the refresher', 'the job aid', 'the walkthrough',
             'the uptake'],
      icons=['desk', 'signcard', 'tick', 'orgchart'],
      language=[['Reading the three identical results',
                 ['Three rounds and the same figure means the obstacle is '
                  'not knowledge.',
                  'They can state the rule and they are not doing it, so '
                  'something at the counter is in the way.']],
                ['Declining the fourth course',
                 ['A fourth course would train the same people in the '
                  'same thing.',
                  'I would rather spend that day watching twenty accounts '
                  'being opened.']],
                ['Saying what you will look at',
                 ['Where the card is, what the screen asks first, and who '
                  'has the hour.',
                  'If the card is in a drawer we have found it in ten '
                  'minutes.']]]),

 dict(title='A champion nobody listens to', tier='B',
      who=['Delal Osman', 'Araxi Boghossian'],
      point='A champion is a person with a job, an hour and some standing. '
            'Naming somebody without the second and third makes the '
            'roll-out fail in that branch and makes the person who was '
            'named look as though they failed.',
      situation=['The champion at the Mezzeh branch is the newest member '
                 'of staff, named because she had attended the fullest '
                 'version of the course and because nobody else '
                 'volunteered. She knows the rule better than anybody in '
                 'the branch and has been told to help her colleagues with '
                 'it.',
                 'She has no hour in the rota, she is nineteen years '
                 'younger than two of the tellers she is meant to coach, '
                 'and when she corrected one of them last month she was '
                 'told, pleasantly enough, that this was not how things '
                 'were done here. The week-four count at Mezzeh is six of '
                 'twenty the old way. She has asked to be released from '
                 'the role and says she is not suited to it.'],
      facts=['The champion is the newest member of staff and knows the '
             'rule best.',
             'She was named because nobody else volunteered.',
             'She has no hour in the rota.',
             'She is much younger than two of the tellers she must '
             'coach.',
             'A correction she made last month was dismissed '
             'pleasantly.',
             'Six of twenty files at Mezzeh were opened the old way.'],
      question='Who should hold this role at Mezzeh, and what does the '
               'bank owe the person who holds it now?',
      questions=['Write the two sentences you would say to her about why '
                 'the role did not work.',
                 'Say why asking the most knowledgeable person to coach '
                 'is not the same as asking the right person.',
                 'Say in your own words what the bank would have to give '
                 'the next champion for the role to mean anything.'],
      how='In threes. Twelve minutes. One is the relationship officer, one '
          'the head of operations, and one is the champion herself, who '
          'may say at any point that she would rather simply do her own '
          'work well.',
      ask='Say in your own words the sentence you would use to release '
          'somebody from a role without making it a failure.',
      words=['to coach', 'the walkthrough', 'the competence check',
             'the briefing'],
      icons=['person', 'speech', 'tick', 'escalladder'],
      language=[['Taking the fault off the person',
                 ['The role did not work because we gave you a title and '
                  'no hour.',
                  'You corrected somebody correctly and were overruled by '
                  'habit, and that is ours to fix.']],
                ['Saying what the role actually needs',
                 ['It needs somebody with an hour, and somebody the '
                  'branch already listens to.',
                  'Knowing the rule best makes you the right teacher and '
                  'not automatically the right champion.']],
                ['Leaving her something',
                 ['I would like you to run the walkthrough, with the '
                  'manager standing there.',
                  'The teaching is yours. The standing has to come from '
                  'him.']]]),

 dict(title='A rule you have to teach and privately think is wrong',
      tier='B',
      who=['Nour Tannous', 'Mazen Dib'],
      point='An officer who teaches a rule they think is wrong may say so '
            'upwards in writing and must not say so downwards at a '
            'briefing, because a briefing that undermines the rule leaves '
            'the branch with neither the rule nor the alternative.',
      situation=['A new rule requires a second document from every new '
                 'account holder, including pensioners opening an account '
                 'solely to receive a state pension, who in practice '
                 'rarely have a second document and are the least likely '
                 'customers in the bank to be opening an account under a '
                 'false name.',
                 'The regional manager thinks the rule is right in general '
                 'and wrong for that one group, and has said so twice in '
                 'writing without reply. He has to brief eleven branches '
                 'on Monday. He is a persuasive man and he knows that if '
                 'he briefs it in a certain tone, with a certain pause, '
                 'eleven branches will apply it to everybody except '
                 'pensioners by the end of the month, and that nobody will '
                 'ever be able to point to a sentence he said.'],
      facts=['The rule requires a second document from every new account '
             'holder.',
             'Pensioners opening an account for a state pension rarely '
             'have one.',
             'The manager thinks the rule is right in general and wrong '
             'for that group.',
             'He has said so twice in writing and had no reply.',
             'He must brief eleven branches on Monday.',
             'A tone and a pause would produce an exception nobody could '
             'quote.'],
      question='What does he say on Monday, and what does he do about the '
               'rule?',
      questions=['Write the four points exactly as he should give them on '
                 'Monday.',
                 'Say why a pause and a tone are worse for the branch than '
                 'an open refusal would be.',
                 'Say in your own practice where a disagreement of this '
                 'kind should go, and what you would do if it went '
                 'unanswered a third time.'],
      how='In threes. Eighteen minutes. One is the regional manager, one '
          'the head of compliance, and one is a branch manager who has '
          'heard the tone and is deciding on Tuesday what to tell her '
          'tellers.',
      ask='Say aloud the one sentence you would add to the written '
          'objection, having briefed the rule straight.',
      words=['the briefing', 'the cascade', 'the uptake', 'to coach'],
      icons=['speech', 'orgchart', 'balance', 'openform'],
      language=[['Briefing it straight',
                 ['From Monday every new account needs two documents, '
                  'with no exceptions.',
                  'That includes pensioners, and I will come to what I am '
                  'doing about that.']],
                ['Saying where the disagreement lives',
                 ['I have put my objection in writing twice and I will '
                  'put it a third time.',
                  'What I will not do is leave you to work out from my '
                  'tone that I disagree.']],
                ['Making the third attempt differently',
                 ['I am asking for a decision in writing, yes or no, '
                  'before the end of the month.',
                  'If the answer is no I will brief it as it stands and '
                  'say nothing further.']]]),
],
review_intro='Everything this unit asked of you, between a decision and a '
             'counter: four points, one card, one person at a time, and a '
             'number counted where the work happens.',
review=[
 dict(title='The eight terms, in sentences you have not seen',
      skill='vocabulary', kind='gap',
      rubric='Write the missing term, and say why the nearest other term '
             'would have been wrong.',
      how='None of these sentences appeared earlier in the unit. Each '
          'term is used once.',
      example='The proportion of work really done the new way is the '
              '____________ .  →  uptake',
      bank=['the briefing', 'the cascade', 'the job aid',
            'the walkthrough', 'the refresher', 'to coach',
            'the competence check', 'the uptake'],
      bank_head='The eight terms',
      pics=['orgchart', 'signcard', 'desk', 'tick'],
      pairs=[['Three minutes in which a team learns what to do '
              'differently tomorrow is the ____________ .', 'briefing'],
             ['The journey of one decision down through four layers of an '
              'organisation is the ____________ .', 'cascade'],
             ['A card with no reasons on it, kept where the hand can '
              'reach it, is a ____________ .', 'job aid'],
             ['A step-by-step run through the new way with their hands on '
              'it is a ____________ .', 'walkthrough'],
             ['A short repeat given because memory fades rather than '
              'because anybody failed is a ____________ .', 'refresher'],
             ['To watch one person work, ask what they were working from, '
              'and agree one change is to ____________ .', 'coach'],
             ['A record that a named person watched this person work '
              'correctly is a ____________ .', 'competence check'],
             ['The proportion of the work really being done the new way '
              'is the ____________ .', 'uptake']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the briefing', 'speech'), ('the cascade', 'orgchart'),
           ('the job aid', 'signcard'), ('the walkthrough', 'desk'),
           ('the refresher', 'calendar'), ('to coach', 'person'),
           ('the competence check', 'tick'), ('the uptake', 'balance')],
          cols=4,
          note='Cover the words and say them from the pictures, with the '
               'article.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase.'),

 dict(title='Four openings, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the one a '
             'branch can act on, and say what the other one makes the '
             'branch do.',
      how='Your teacher reads each pair twice, at normal speed. Do not '
          'look at the page while you listen.',
      example='a) Signature verification is an important control.   b) '
              'Check the signature against the card.  →  b',
      bank=['a branch can act on it', 'the branch has to interpret it'],
      bank_head='Which one',
      pics=['hand', 'signcard', 'speech', 'cross'],
      pairs=[['a) Signature verification is an important control for the '
              'bank.   b) Check the signature against the card.', 'b'],
             ['a) If the amount is over the limit, take it to the '
              'supervisor.   b) Counter limits must be observed at all '
              'times.', 'a'],
             ['a) Staff are reminded of the need for care with new '
              'accounts.   b) Read this card before you open the '
              'screen.', 'b'],
             ['a) I know it is more work, but we have no choice.   b) It '
              'is eleven seconds more work, and here is what it buys.',
              'b']],
      fig=F.contrast('WHAT A HAND CAN FOLLOW',
          'instructs', ['check the signature against the card',
                       'if it is over the limit, take it to the '
                       'supervisor',
                       'read this card before you open the screen',
                       'eleven seconds more work, and here is what it '
                       'buys'],
          'describes or appeals',
          ['signature verification is an important control',
           'limits must be observed at all times',
           'staff are reminded of the need for care',
           'I know it is more work, but we have no choice'],
          'four lines a branch acts on',
          'four lines a branch interprets'),
      fig_cap='Eight openings. The left column leaves a branch with '
              'something to do in the morning.'),

 dict(title='What each measure is worth', skill='reading', kind='match',
      rubric='Match each measure with what it actually tells you, and say '
             'why the first three are the three most often reported.',
      how='Read the eight lines in silence first, then match them. Three '
          'of the eight tell you nothing about the work.',
      bank=['who was in a room on one morning',
            'who can state the rule that day',
            'what people thought of the person running it',
            'who was watched doing it, and by whom',
            'how much of the work changed',
            'how much changed while you can still act',
            'whether the card ever reached the counter',
            'whether anybody has an hour for it in the rota'],
      bank_head='What it tells you',
      pics=['openform', 'tick', 'balance', 'clock'],
      pairs=[['the attendance sheet',
              'who was in a room on one morning'],
             ['the knowledge check', 'who can state the rule that day'],
             ['the post-course survey',
              'what people thought of the person running it'],
             ['the on-the-job sign-off',
              'who was watched doing it, and by whom'],
             ['uptake at week twelve', 'how much of the work changed'],
             ['uptake at week four',
              'how much changed while you can still act'],
             ['the printing confirmation',
              'whether the card ever reached the counter'],
             ['the rota entry for the champion',
              'whether anybody has an hour for it in the rota']],
      fig=F.mini_table('THREE LINKS NOBODY MEASURED',
          ['The link', 'What happened when it was not measured'],
          [['the card reaching the counter',
            'emailed and never printed in six branches'],
           ['somebody watching the work',
            'no floor walk between March and September'],
           ['the champion having an hour',
            'nine of eleven had none, and the role was a title'],
           ['the screen order matching the card',
            'nobody knew until one teller was asked what she worked '
            'from']],
          highlight=[3]),
      fig_cap='Four links in the chain, three unmeasured. The fourth was '
              'found by asking one person a question.'),

 dict(title='Instruct, do not describe', skill='grammar', kind='short',
      rubric='Rewrite each line as an instruction, and say why the '
             'original would be read as a remark about the reader.',
      how='One line each, in writing. Bare imperative, condition first if '
          'there is one, no adverb of character and no reference to last '
          'time.',
      example='Please try to remember the flag.  →  If they have one '
              'document, flag it for thirty days.',
      bank=['if', 'check', 'read', 'call'],
      bank_head='Useful words',
      pics=['hand', 'signcard', 'clock', 'cross'],
      pairs=[['Please try to remember the flag on single-document '
              'accounts.',
              'If they have one document, open it and flag it for thirty '
              'days'],
             ['It is important that the card is consulted at the '
              'appropriate time.',
              'Read this card before you open the screen'],
             ['Staff should exercise caution where photographs appear '
              'inconsistent.',
              'If the photograph does not match, call the supervisor '
              'before you hand anything back'],
             ['You have been told twice about amounts over the counter '
              'limit.',
              'If the amount is over the limit, take it to the '
              'supervisor']],
      fig=F.step_sequence('TURNING A REMARK INTO AN INSTRUCTION',
          ['find the verb the reader actually has to do',
           'put it first, bare, with no please and no try',
           'move any condition in front of it',
           'delete every adverb about the reader',
           'delete every reference to a previous occasion',
           'put the reason once, at the end, if at all',
           'read it aloud as though holding a queue'],
          stop_points=[4, 7],
          note='The fourth step removes most of the words. The seventh is '
               'the only test that matters.'),
      fig_cap='Seven steps from a memorandum to a card. The last one is '
              'done standing up.'),

 dict(title='Brief it, then coach one person', skill='speaking',
      rubric='Give a four-point briefing in three minutes, then coach one '
             'of your listeners who did it the old way, away from the '
             'counter, in four moves.',
      how='Six minutes in all, timed. Your partner marks whether the '
          'briefing had four points and whether the coaching used any '
          'adjective about the person, and says why any line would have '
          'travelled badly through four layers.',
      model=[['Delal', 'Four things. One: from Monday every new account '
                       'needs two documents.'],
             ['Delal', 'Two: one document, open it and flag it for thirty '
                       'days. Three: the card stays on the counter.'],
             ['Delal', 'Four: last year nine of eleven disputed accounts '
                       'had one document only.'],
             ['Delal', 'Mazen, have you two minutes away from the '
                       'counter?'],
             ['Mazen', 'Yes.'],
             ['Delal', 'On the second account you opened before you read '
                       'the card. What were you working from?'],
             ['Mazen', 'The screen asks for the account first.'],
             ['Delal', 'Then one thing: card first, screen second. Do the '
                       'next one and I will say nothing.']],
      checklist=['Four points, no fifth, and the card location was one of '
                 'them.',
                 'The reason was one sentence, last.',
                 'I moved away from the counter before coaching.',
                 'I said what I saw with no adjective in it.',
                 'We agreed one change and I watched the next one in '
                 'silence.',
                 'I said nothing that would arrive as somebody else '
                 'policy.'],
      fig=F.mini_table('SIX MINUTES, TWO HALVES',
          ['The half', 'What is being marked'],
          [['the briefing', 'four points, and the reason last'],
           ['the card location', 'was it one of the four?'],
           ['the move away from the counter', 'did it happen first?'],
           ['the observation', 'was there an adjective in it?'],
           ['the agreement', 'one change, or three?'],
           ['the silence', 'did the coach watch without speaking?']],
          highlight=[3]),
      fig_cap='Six things marked across six minutes. The fourth is the one '
              'everybody fails on the first attempt.'),

 dict(title='A card and a note, for one change of your own',
      skill='writing',
      rubric='Write a one-side job aid and the cascade note that sends it '
             'out, for one real change in your own institution.',
      how='Twenty-five minutes. Eight lines of card, four blocks of note. '
          'Then exchange, and mark each other by reading only the card and '
          'saying what you would do with a customer who has one document '
          'of two.',
      model=['CARD. Read this card before you open the screen. Ask for '
             'two documents; six count, listed below. If they have two, '
             'proceed as usual. If they have one, proceed and flag it for '
             'thirty days. If they have none, do not proceed; give the '
             'leaflet and write the date on it. If the photograph does '
             'not match, call the supervisor before you hand anything '
             'back. If asked why: last year nine of eleven disputed '
             'accounts had one document only.',
             'NOTE, one. Brief your team in four points, in three '
             'minutes, in these words: two documents from Monday; one '
             'document means proceed and flag for thirty days; the card '
             'stays on the counter to the left of the screen; and last, '
             'nine of eleven disputed accounts last year had one document '
             'only.',
             'NOTE, two. Do not say the regulator asked for this, because '
             'it did not. Do not refer to last year beyond that one '
             'sentence. Do not say head office will be checking up: say '
             'that files will be counted in week four, which is what will '
             'happen. Do not open with no choice; it is eleven seconds '
             'more work and no choice tells your team the decision is not '
             'worth defending.',
             'NOTE, three. In week two somebody will watch six accounts '
             'being opened and will not look at your attendance sheet. In '
             'week four we will count twenty files from each branch, and '
             'in week twelve we will count again.',
             'NOTE, four. By Friday confirm the card is printed and on '
             'the counter, name the person who holds this in your '
             'absence, and tell us what hour of the week they have. If '
             'they have none, say so now rather than in week four.'],
      checklist=['The card is instructions and conditions only.',
                 'At most one reason, at the foot of the card.',
                 'The note gives the four points as words to use.',
                 'At least three things not to say, each with a reason.',
                 'What the bank will do is named, with what it will not '
                 'look at.',
                 'A confirmation, a date, and permission to give the bad '
                 'answer early.'],
      fig=F.contrast('THE CARD AND THE NOTE DO DIFFERENT WORK',
          'the card, for the hand', ['read this before the screen',
                                    'if they have one, flag it',
                                    'if the photograph does not match, '
                                    'call',
                                    'six documents count'],
          'the note, for the manager',
          ['brief it in four points, in these words',
           'do not say the regulator asked for this',
           'files will be counted in week four',
           'name the person and the hour they have'],
          'eight lines for a counter',
          'four blocks for an office'),
      fig_cap='One change, two documents. Writing the card first is what '
              'keeps the note short.'),
],
phrase_note='Four groups. The first two are the briefing and the card; the '
            'last two are what you say to one person and what you say '
            'about a number.',
phrases=[['The four points',
          ['From Monday, every new account needs two documents.',
           'If they have one, open it and flag it for thirty days.',
           'The card is on the counter, to the left of the screen.',
           'Last year nine of eleven disputed accounts had one '
           'document.']],
         ['On the card, and nowhere else',
          ['Read this card before you open the screen.',
           'If the photograph does not match, call the supervisor.',
           'If asked why: one sentence, at the foot.']],
         ['Coaching one person',
          ['Have you two minutes away from the counter?',
           'What were you working from?',
           'Then one thing: card first, screen second.']],
         ['About the number',
          ['Twenty files a branch, counted at the counter, in week four.',
           'Attendance is recorded and not reported.',
           'We do not claim the third recommendation is proved.']]],
phrase_fig_title='THIRTEEN SENTENCES',
phrase_fig_cap='Thirteen sentences. The third group is the shortest and is '
               'the one that changes what happens at a counter.',

fluency=dict(title='A roll-out in sixty seconds',
    rubric='Say the whole discipline aloud: what a briefing contains, what '
           'belongs on a card and what does not, the four moves of '
           'coaching, the difference between attendance and uptake, and '
           'why the count is taken in week four.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. Say why the reason comes last '
        'every time.',
    point='You can state the whole discipline at the speed of a corridor '
          'conversation with a manager who is about to brief eleven '
          'branches in the morning.',
    content=['A briefing is four points in three minutes, and one of the '
             'four is where the card lives.',
             'A card carries instructions and conditions, at most one '
             'reason, and nothing addressed to the reader as a person.',
             'A cascade note says what to say and what not to say, '
             'because every layer adds its own emphasis.',
             'Coaching is: say what you saw, ask what they were working '
             'from, agree one thing, watch the next one in silence.',
             'Attendance records a morning; a competence check records '
             'that somebody was watched; uptake records the work.',
             'The count is taken in week four, because week four produces '
             'a walkthrough and week fifty-two produces a finding.'],
    words=['the briefing', 'the cascade', 'the job aid',
           'the walkthrough', 'the refresher', 'to coach',
           'the competence check', 'the uptake'],
    icons=['orgchart', 'signcard', 'desk', 'tick'],
    ask='Which of the six lines fell out first when you had only sixty '
        'seconds, and why?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),
end_fig_title='FROM A DECISION TO A COUNTER, AND BACK',
end_fig_steps=['the decision, with its reason written down once',
               'the cascade note: the words to use, and the words not to '
               'use',
               'the briefing: four points in three minutes, reason last',
               'the card: one side, instructions and conditions only',
               'the walkthrough: their hands on it, and your silence',
               'the coaching: one person, one change, away from the '
               'counter',
               'the count in week four, at the counter, which starts it '
               'again'],
end_fig_cap='Seven stages from a decision to a counter. The seventh '
            'returns to the first, which is the only reason any of it '
            'improves.',
end_fig_note='The institution that gets a change into eleven branches is '
             'not the one that trains hardest. It is the one that counts '
             'the work early enough to spend an hour instead of a day.',
p10_ask='Which of the seven stages is weakest where you work, and what '
        'would the first hour of fixing it look like?',
p10_recap=['A decision reaches a counter through a cascade note, a '
           'four-point briefing, a one-side card and a walkthrough, and '
           'any of the four can lose it.',
           'The bare imperative instructs; a condition comes before it; '
           'the reason comes last and only once; nothing is addressed to '
           'the reader as a person.',
           'Attendance measures a morning and uptake measures the work. '
           'Counted in week four it buys an hour; counted in week '
           'fifty-two it buys a finding.'],
)
