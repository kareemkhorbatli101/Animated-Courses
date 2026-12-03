# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=10,
level='B2.2',
allow=['rationale', 'addressee', 'dissenting', 'appendix', 'editorial'],
title='The Written Voice of the Institution',
strap='CEFR B2.2  ·  Grammar: review, through the shape of a position '
      'paper  ·  One position, stated once, with its counter-argument at '
      'full strength and a clear mark on what it commits the bank to',
threads={'domain': ['the position paper', 'the executive summary',
                    'the counter-argument'],
         'function': ['separating what you recommend from why',
                      'stating the other case at its strongest',
                      'marking what a sentence commits the bank to']},
can_do=['write an executive summary somebody can act on',
        'state a counter-argument at its strongest',
        'separate the recommendation from the rationale',
        'mark what a paper commits the bank to',
        'take one position and defend it on paper, in the voice of the '
        'institution'],
recycles='The whole book. Unit 1 wrote to another institution; unit 5 '
         'answered an inspection; unit 6 briefed a board; unit 7 spoke in '
         'public; unit 8 wrote for a reader in 2031; unit 9 reached a '
         'counter. All of it now has to hold one position on two pages.',
prepares='The work itself. After this unit the next paper you write is a '
         'real one, and it will be read by somebody who was not in the '
         'room.',

warm=['A paper is signed by a department and not by a person. What changes '
      'about how it has to be written?',
      'Your honest recommendation is to do nothing yet. How do you write '
      'that so that it reads as a decision?',
      'What is the difference between a sentence that recommends something '
      'and a sentence that commits the bank to it?'],
warm_fig=F.step_sequence('A POSITION PAPER, IN THE ORDER IT IS WRITTEN',
    ['decide the one position, in one sentence, before anything else',
     'write the recommendation: what is to be done, by whom, by when',
     'write the rationale: why, in three reasons and no more',
     'write the counter-argument at its strongest, in its own words',
     'answer it, or concede it, and say which you have done',
     'write the implications: what follows, including what it costs',
     'write the executive summary last, from what is now on the page'],
    stop_points=[4, 7],
    note='Two stop points. The counter-argument is where a paper earns '
         'trust, and the summary is written last because a summary '
         'written first is a hope.'),
warm_fig_cap='Seven steps in the order they are written, which is not the '
             'order they are read. The reader starts at step seven.',
warm_fig_alt='The institution has one voice on one subject. A paper that '
             'holds two positions has not finished being written.',
warm_fig2=F.icon_cards('FIVE WORDS OF A PAPER',
    [('the position paper', 'openform'),
     ('the executive summary', 'signcard'),
     ('the recommendation', 'tick'), ('the rationale', 'balance'),
     ('the counter-argument', 'notepair')], cols=5,
    note='Five words. By the end of this unit you can write a two-page '
         'paper that holds one position and states the other case at full '
         'strength.'),
warm_fig2_cap='The words of the document that commits an institution to a '
              'view.',

preview_intro='Eight terms carry this unit. Read each one aloud and then '
              'the example. Six are parts of one document, one is what '
              'follows from it, and one is what a single sentence can do '
              'to the whole bank.',
set=[
 dict(term='the position paper', pos='noun', thread='domain',
      definition='a short document that states what the institution thinks '
                 'about one question, and what it proposes to do',
      example='A position paper answers one question. A paper that answers '
              'three is a report, and nobody decides anything from a '
              'report.',
      collocation='to write a position paper  ·  the agreed position',
      recycle=[10]),
 dict(term='the executive summary', pos='noun', thread='domain',
      definition='the opening half-page that gives the position, the '
                 'recommendation and the cost, written last',
      example='An executive summary is written last and read first, and if '
              'it is the only thing read the reader must still be able to '
              'act.',
      collocation='the executive summary  ·  to summarise in half a page',
      recycle=[10]),
 dict(term='the recommendation', pos='noun', thread='function',
      definition='what the paper proposes should be done, by whom, and by '
                 'when',
      example='A recommendation without a person and a date is an opinion '
              'with a verb in it.',
      collocation='to make a recommendation  ·  the recommendation at '
                  'paragraph 4',
      recycle=[10]),
 dict(term='the rationale', pos='noun', thread='function',
      definition='the reasons for the recommendation, kept separate from '
                 'the recommendation itself',
      example='Mixing the rationale into the recommendation produces a '
              'paragraph that cannot be agreed or refused, because nobody '
              'can tell which part they are voting on.',
      collocation='the rationale for  ·  to set out the rationale',
      recycle=[10]),
 dict(term='the counter-argument', pos='noun', thread='domain',
      definition='the strongest case against the recommendation, stated in '
                 'the words its own supporters would use',
      example='A counter-argument stated weakly is worse than none at all, '
              'because the reader who holds it now knows the author either '
              'misunderstood it or hid it.',
      collocation='to state the counter-argument  ·  the strongest '
                  'objection',
      recycle=[10]),
 dict(term='the implication', pos='noun', thread='function',
      definition='what follows if the recommendation is adopted, including '
                 'what it costs and what it forecloses',
      example='The implications section is where a paper admits what the '
              'recommendation will make harder, and a paper with no such '
              'section is read as a paper that has not looked.',
      collocation='the implications for  ·  to set out the implications',
      recycle=[10]),
 dict(term='the appendix', pos='noun', thread='domain',
      definition='the material a reader may check but need not read in '
                 'order to decide',
      example='Anything in an appendix that the decision depends on is in '
              'the wrong place, and anything on the two pages that the '
              'decision does not depend on belongs in the appendix.',
      collocation='at appendix 2  ·  to annex the figures',
      recycle=[10]),
 dict(term='to commit the bank', pos='verb', thread='function',
      definition='to write a sentence that a third party could later hold '
                 'the institution to',
      example='To commit the bank is not a matter of intention: a sentence '
              'that reads as a promise is a promise, whatever the author '
              'meant by it.',
      collocation='to commit the bank to  ·  without committing the bank',
      recycle=[10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A POSITION PAPER',
    [('the position paper', 'one question, one answer'),
     ('the executive summary', 'written last, read first'),
     ('the recommendation', 'what, by whom, by when'),
     ('the rationale', 'why, kept separate from what'),
     ('the counter-argument', 'the other case, at full strength'),
     ('the implication', 'what follows, including the cost'),
     ('the appendix', 'checkable, not needed to decide'),
     ('to commit the bank', 'to write what somebody can hold us to')]),
set_fig_title='THE EIGHT WORDS OF A POSITION PAPER',
set_fig_cap='Eight words. Six are parts of the document, one is what '
            'follows from it, and the last is what one careless sentence '
            'can do.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud, with the '
        'article.',
    pairs=[['the position paper', 'one question, one answer'],
           ['the executive summary', 'written last, read first'],
           ['the recommendation', 'what, by whom, by when'],
           ['the rationale', 'why, kept separate from what'],
           ['the counter-argument', 'the other case, at full strength'],
           ['to commit the bank',
            'to write what somebody can hold us to']]),
p1_ask='Which two of the eight are most often written as one paragraph, '
       'and what goes wrong when they are?',
p1_icons=['openform', 'signcard', 'tick', 'balance'],
p1_recap=['A position paper answers one question: recommendation, '
          'rationale, counter-argument, implications, and a summary '
          'written last.',
          'The recommendation says what, by whom and by when; the '
          'rationale says why; a sentence that reads as a promise commits '
          'the bank.'],

receptive=[
 dict(term='the house view',
      definition='the settled position of the institution on a question, '
                 'which individuals may not contradict in writing',
      example='A house view exists so that two departments do not send '
              'opposite letters to the same ministry in one week.'),
 dict(term='the editorial standard',
      definition='the rules about how the institution writes: what it '
                 'calls things, how it dates, what it never says',
      example='An editorial standard is dull to read and is the reason '
              'eleven branches describe the same product with the same '
              'words.'),
 dict(term='version control',
      definition='knowing which draft is current, who changed what, and '
                 'which version was the one sent',
      example='Version control is a clerical discipline that becomes a '
              'legal question the moment two versions of one sentence '
              'exist.'),
 dict(term='the circulation list',
      definition='the named people who receive the paper, and in what '
                 'order',
      example='A circulation list is a decision and not an afterthought: '
              'who sees a paper before the meeting determines what happens '
              'in it.'),
 dict(term='the confidentiality marking',
      definition='the words at the head of a document saying how widely it '
                 'may be shared',
      example='A marking nobody enforces trains everybody to ignore the '
              'next one.'),
 dict(term='the embargo date',
      definition='the date before which a document or a figure may not be '
                 'used outside the circulation list',
      example='An embargo date protects a number that would be wrong if '
              'quoted early, and nothing else.'),
 dict(term='the dissenting note',
      definition='a short recorded disagreement by a named person, '
                 'attached to a paper that nonetheless goes forward',
      example='A dissenting note is the civilised alternative to a paper '
              'that pretends everybody agreed.'),
 dict(term='the addressee',
      definition='the person or body the paper is actually written for, as '
                 'distinct from everybody who receives it',
      example='A paper written for everybody on the circulation list is '
              'written for nobody, and reads like it.'),
 dict(term='the review cycle',
      definition='the agreed interval at which a settled position is '
                 'looked at again',
      example='A position with no review cycle is either permanent or '
              'forgotten, and it is usually the second.'),
 dict(term='the archive copy',
      definition='the version kept unaltered, with its date, as the record '
                 'of what the institution actually said',
      example='The archive copy is the one that matters in 2035, and it is '
              'the one nobody checks in 2032.'),
],
p2_ask='Which three of these ten exist to stop two parts of one bank '
       'saying different things?',
p2_recap=['Eight terms you can use about a paper, from the position paper '
          'to committing the bank.',
          'Ten more you can recognise, from the house view to the archive '
          'copy.'],

g_point='review: the whole book held inside the shape of a position paper',
g_source='Barada Bank, editorial standard, section 2',
g_rule=['Separate the recommendation from the rationale, as unit 6 '
        'separated the ask from the pack. We recommend that the bank '
        'decline the mandate. Then, separately: the three reasons are at '
        'paragraphs 5 to 7.',
        'State the counter-argument in the words its supporters would use, '
        'as unit 7 said what was not yet known. It is argued, with force, '
        'that declining this mandate loses the bank a relationship of '
        'nineteen years. Not: some may feel that there could be '
        'relationship implications.',
        'Use the honest passive for what the institution did and the '
        'active for what it recommends, as unit 7 required: the figures '
        'were revised in June. We recommend that the limit be reduced.',
        'Mark every sentence that commits the bank, as unit 1 marked what '
        'a letter undertook. The bank will means we are bound; the bank '
        'would expect to means we are not. Know which you have written '
        'before it leaves the building.',
        'Attach a date and an owner to everything, as units 5, 6 and 8 '
        'did: to be implemented by the head of treasury by 31 March; to '
        'be reviewed by this committee in September.'],
g_fig=('TWO WAYS TO WRITE ONE POSITION', 'DEFENSIBLE',
       ['We recommend that the bank decline the mandate.',
        'It is argued, with force, that this loses a relationship of '
        'nineteen years.',
        'The figures were revised in June; the revision is at appendix 2.',
        'The bank would expect to review this in September.'],
       'NOT DEFENSIBLE',
       ['On balance it is felt that the mandate may not be appropriate at '
        'this time.',
        'Some may feel that there could be relationship implications.',
        'There were some issues with the figures earlier in the year.',
        'The bank will keep this under continuous review.'],
       'four sentences with an author behind them',
       'four sentences with nobody behind them'),
g_fig_cap='The left column can be agreed or refused. The right column can '
          'only be received, which is why nothing happens after it.',
g_mnemonic_title='ONE POSITION · DEFENSIBLE ON PAPER',
g_mnemonic=[('One question', 'and one answer to it',
             'Should the bank accept the correspondent mandate? We '
             'recommend declining it.', 'openform'),
            ('What, then why', 'recommendation and rationale apart',
             'We recommend declining. The three reasons are at paragraphs '
             '5 to 7.', 'tick'),
            ('The other case', 'at full strength, in their words',
             'It is argued, with force, that this loses nineteen years of '
             'relationship.', 'balance'),
            ('What it binds', 'marked, before it leaves the building',
             'The bank will reduce the limit. The bank would expect to '
             'review it in September.', 'notepair')],
g_mnemonic_cap='Four frames. The third is what makes the paper trusted and '
               'the fourth is what keeps the bank out of court.',
g_mnemonic_note='One question and one answer. What, then why. The other '
                'case at full strength. And a mark on every sentence that '
                'binds the institution.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing word, and say why the weaker '
                         'version would not survive the meeting.',
      example='We ____________ that the bank decline the mandate.  →  '
              'recommend',
      how='Ask whether the sentence can be agreed or refused as it '
          'stands.',
      pairs=[['We ____________ that the bank decline the mandate.',
              'recommend'],
             ['It is argued, with ____________ , that this loses nineteen '
              'years of relationship.', 'force'],
             ['The three reasons are at ____________ 5 to 7.',
              'paragraphs'],
             ['The figures were revised in ____________ ; the revision is '
              'at appendix 2.', 'June'],
             ['The bank ____________ expect to review this in September.',
              'would'],
             ['To be implemented by the head of treasury ____________ 31 '
              'March.', 'by']]),
 dict(kind='short', rubric='Rewrite each sentence so that it can be agreed '
                           'or refused, and say what you removed.',
      example='On balance it is felt the mandate may not be appropriate.  '
              '→  We recommend that the bank decline the mandate.',
      how='One recommendation, with a verb somebody performs. The reasons '
          'go somewhere else. No on balance and no at this time.',
      pairs=[['On balance it is felt that the mandate may not be '
              'appropriate at this time.',
              'We recommend that the bank decline the mandate'],
             ['Some may feel that there could be relationship '
              'implications.',
              'It is argued, with force, that declining loses a '
              'relationship of nineteen years'],
             ['There were some issues with the figures earlier in the '
              'year.',
              'The figures were revised in June and the revision is at '
              'appendix 2'],
             ['The bank will keep this under continuous review.',
              'The bank would expect to review this in September']]),
 dict(kind='choice', rubric='Choose the sentence that does not commit the '
                            'bank, and say what the other one binds it '
                            'to.',
      example='a) The bank will reduce the limit by 31 March.   b) The '
              'bank would expect to review the limit in September.  →  b',
      pairs=[['a) The bank will reduce the limit by 31 March.   b) The '
              'bank would expect to review the limit in September.', 'b'],
             ['a) We are able to consider an increase once the accounts '
              'are audited.   b) We will increase the facility once the '
              'accounts are audited.', 'a'],
             ['a) No further security will be required.   b) No further '
              'security is required at the present level of '
              'borrowing.', 'b'],
             ['a) Pricing would be discussed at that stage.   b) Pricing '
              'will be held at the current level.', 'a']]),
 dict(kind='order', rubric='Put the parts of the paper in the order they '
                           'are written, which is not the order they are '
                           'read.',
      example='summary / rationale / recommendation  →  recommendation, '
              'rationale, summary',
      pairs=[['the executive summary / the rationale / the '
              'recommendation',
              'the recommendation, the rationale, the executive summary'],
             ['answer it or concede it / state the counter-argument / '
              'write the implications',
              'state the counter-argument, answer it or concede it, write '
              'the implications'],
             ['what, by whom, by when / the one position in one sentence '
              '/ the three reasons',
              'the one position in one sentence, what by whom by when, '
              'the three reasons'],
             ['the appendix / the two pages / the question',
              'the question, the two pages, the appendix']]),
],
p3_ask='Which of the four frames does your own institution most often '
       'leave out of a paper?',
p3_icons=['openform', 'tick', 'balance', 'notepair'],
p3_recap=['One question, one answer. The recommendation says what, by whom '
          'and by when; the rationale says why, separately.',
          'The counter-argument goes in at full strength, and every '
          'sentence that binds the bank is marked before the paper '
          'leaves.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The other case, at full strength, is the ____________ .  →  '
              'counter-argument',
      how='The eight terms are on the preview page.',
      pairs=[['A short document answering one question in the name of the '
              'institution is a ____________ .', 'position paper'],
             ['The half-page written last and read first is the '
              '____________ .', 'executive summary'],
             ['What is to be done, by whom and by when, is the '
              '____________ .', 'recommendation'],
             ['The reasons, kept apart from what is proposed, are the '
              '____________ .', 'rationale'],
             ['The other case, stated at full strength, is the '
              '____________ .', 'counter-argument'],
             ['What follows if it is adopted, cost included, is the '
              '____________ .', 'implication'],
             ['What a reader may check but need not read to decide is the '
              '____________ .', 'appendix'],
             ['To write a sentence a third party could hold us to is to '
              '____________ .', 'commit the bank']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='the recommendation / the rationale / the implication / the '
              'appendix  —  the appendix is not part of the argument',
      pairs=[['the recommendation / the rationale / the implication / the '
              'appendix', 'the appendix'],
             ['the house view / the editorial standard / the archive copy '
              '/ the review cycle', 'the archive copy'],
             ['the circulation list / the addressee / the confidentiality '
              'marking / the rationale', 'the rationale'],
             ['version control / the embargo date / the dissenting note / '
              'the archive copy', 'the dissenting note']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to ____________ a position paper  →  write',
      pairs=[['to ____________ a position paper', 'write'],
             ['to ____________ a recommendation', 'make'],
             ['to ____________ the rationale', 'set'],
             ['to ____________ the counter-argument', 'state'],
             ['to ____________ the figures', 'annex'],
             ['to ____________ the bank', 'commit']]),
 dict(kind='short', rubric='Answer about your own practice, in a few '
                           'words, and say in your own words what you '
                           'would change.',
      example='Who writes papers where you work?  (your own answer)',
      how='Answer about your own institution as it actually is. Nobody '
          'marks this one.',
      pairs=[['Who is allowed to write in the name of your institution?',
              'your own answer'],
             ['Does any paper you have read state the other case '
              'properly?', 'your own answer'],
             ['Where you work, who checks what a sentence commits you '
              'to?', 'your own answer'],
             ['Has a settled position where you work ever been reviewed '
              'on time?', 'your own answer']]),
 dict(kind='match', rubric='Match each unit of this book with the thing it '
                           'contributed to a paper, and say which one you '
                           'use most.',
      how='Say the whole sentence, not only the number.',
      example='unit 1  —  what a letter to another institution undertakes',
      pairs=[['unit 1',
              'what a letter to another institution undertakes'],
             ['unit 5', 'conceding a fact without conceding everything'],
             ['unit 6', 'the ask, separated from the pack behind it'],
             ['unit 7', 'what is not yet known, in its own sentence'],
             ['unit 8', 'writing for a reader who cannot ask you '
                        'anything'],
             ['unit 9', 'the four points a reader can act on tomorrow']]),
],
p4_ask='Which unit of this book has changed something you actually write?',
p4_recap=['Eight terms you can use about a paper, and ten you can '
          'recognise in the discipline around it.',
          'Six earlier units, each of which contributed one habit that a '
          'position paper now needs.'],
listen_intro='Three recordings. The first is two heads of department '
             'disagreeing about one sentence. The second is an author '
             'reading his own summary aloud and cutting it in half. The '
             'third is a board secretary explaining what a paper may and '
             'may not commit the bank to.',
listening=[
 dict(title='One sentence, two departments', genre='drafting dispute',
      speakers=['Fadi Khadra', 'Ghassan Mourad'],
      what='a head of treasury and a head of internal audit disagreeing '
           'about a single sentence in a position paper, and resolving it '
           'by establishing what the sentence commits the bank to',
      point='A disagreement about a sentence is usually a disagreement '
            'about what the sentence binds the bank to. Settle that and '
            'the wording settles itself.',
      conv_lines=[['F', 'No further security will be required.'],
                  ['G', 'That sentence binds us for the life of the '
                        'facility.'],
                  ['F', 'It is what we mean today.'],
                  ['G', 'Then say today. No further security is required '
                        'at the present level.'],
                  ['F', 'That is weaker.'],
                  ['G', 'It is narrower. Weaker would be we do not '
                        'presently envisage requiring security.']],
      conv_note='Six turns and the difference is one phrase. Narrower is '
                'not weaker, and vague is not strong.',
      conv_cap='The same position in three strengths. Only one of them is '
               'both honest and bounded.',
      fig=F.contrast('THREE STRENGTHS OF ONE SENTENCE',
          'bounded and honest', ['no further security is required at the '
                                'present level of borrowing',
                                'the bank would expect to review this in '
                                'September',
                                'pricing would be discussed at that '
                                'stage',
                                'we are able to consider an increase once '
                                'the accounts are audited'],
          'either binding or vague',
          ['no further security will be required',
           'the bank will keep this under continuous review',
           'pricing will be held at the current level',
           'we do not presently envisage requiring security'],
          'four sentences with a boundary on them',
          'four that bind too far or say nothing'),
      fig_cap='Eight versions of four sentences. The left column says '
              'exactly how far the bank has gone.',
      script=[['Fadi', 'Paragraph nine. No further security will be '
                       'required. I am content with it.'],
              ['Ghassan', 'I am not. That sentence binds us for the life '
                          'of the facility.'],
              ['Fadi', 'It is what we mean today.'],
              ['Ghassan', 'Today is not in the sentence. A reader in 2034 '
                          'has a paper from this bank saying no further '
                          'security will be required.'],
              ['Fadi', 'Nobody reads a position paper in 2034.'],
              ['Ghassan', 'Their lawyer does, and he reads it aloud.'],
              ['Fadi', 'Then what do you want?'],
              ['Ghassan', 'No further security is required at the present '
                          'level of borrowing.'],
              ['Fadi', 'That is weaker and the client will notice.'],
              ['Ghassan', 'It is narrower, which is not the same thing. '
                          'Weaker would be we do not presently envisage '
                          'requiring security.'],
              ['Fadi', 'Nobody could act on that.'],
              ['Ghassan', 'Nobody could hold us to it either, which is '
                          'why I am not proposing it.'],
              ['Fadi', 'So you want a boundary and not a hedge.'],
              ['Ghassan', 'I want the sentence to say exactly how far we '
                          'have gone. At the present level is a boundary. '
                          'Presently envisage is a fog.'],
              ['Fadi', 'And if the client asks what happens when the '
                       'level rises?'],
              ['Ghassan', 'Then you have a conversation, and that is '
                          'better than having it with their lawyer.'],
              ['Fadi', 'Put it in. What else have you marked?'],
              ['Ghassan', 'Two. Paragraph twelve: the bank will keep this '
                          'under continuous review.'],
              ['Fadi', 'That is a nothing sentence.'],
              ['Ghassan', 'It is a nothing sentence that commits us to '
                          'something continuous. If we look at it twice a '
                          'year, it is untrue.'],
              ['Fadi', 'Would expect to review in September.'],
              ['Ghassan', 'Then it is a date somebody can check, and I '
                          'will put the review in the calendar '
                          'myself.'],
              ['Fadi', 'And the third?'],
              ['Ghassan', 'There is no third. The rest of the paper is '
                          'good, and the counter-argument at paragraph '
                          'fifteen is the best I have read this year.'],
              ['Fadi', 'I had to be talked into that paragraph.'],
              ['Ghassan', 'By whom?'],
              ['Fadi', 'By Delal. She said a reader who holds that view '
                       'will know in one line whether we understood '
                       'it.'],
              ['Ghassan', 'She is right. And the committee will spend '
                          'twenty minutes on paragraph nine and none on '
                          'fifteen.'],
              ['Fadi', 'Which is as it should be. Fifteen is not in '
                       'dispute.'],
              ['Ghassan', 'Fifteen is why nobody will dispute the rest. '
                          'Send it with both changes.'],
              ['Fadi', 'One thing before I do. Your dissenting note.'],
              ['Ghassan', 'I am not writing one. I agree with the '
                          'recommendation.'],
              ['Fadi', 'I know. I am asking whether I should.'],
              ['Ghassan', 'You think we are wrong to decline?'],
              ['Fadi', 'I think a quarter of the volume is inside what '
                       'we already monitor.'],
              ['Ghassan', 'Then write the note. Half a page, under your '
                          'name.'],
              ['Fadi', 'It will look like treasury against compliance '
                       'again.'],
              ['Ghassan', 'It will look like a bank in which somebody '
                          'said so before the decision.'],
              ['Fadi', 'And if the committee goes the other way?'],
              ['Ghassan', 'Then you implement it, and the record shows '
                          'the alternative was weighed.'],
              ['Fadi', 'Say that last sentence again.'],
              ['Ghassan', 'The record shows it was weighed and rejected, '
                          'rather than never raised.']],
      pre=dict(rubric='Before you listen, answer in pairs.',
          how='Two sentences each. Then listen and check.',
          items=['What is the difference between a narrower sentence and a '
                 'weaker one?',
                 'Why would an auditor object to a sentence that says '
                 'continuous review?']),
      **{'while': dict(kind='gap',
          rubric='Listen and write the missing word.',
          example='No further ____________ will be required.  (security)',
          pairs=[['No further ____________ will be required.',
                  'security'],
                 ['That sentence binds us for the ____________ of the '
                  'facility.', 'life'],
                 ['A reader in ____________ has a paper from this bank.',
                  '2034'],
                 ['No further security is required at the present '
                  '____________ of borrowing.', 'level'],
                 ['It is ____________ , which is not the same thing.',
                  'narrower'],
                 ['At the present level is a ____________ .', 'boundary'],
                 ['Presently envisage is a ____________ .', 'fog'],
                 ['The counter-argument at paragraph ____________ is the '
                  'best I have read this year.', 'fifteen']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Who reads a paper in 2034?  (their lawyer, aloud)',
          pairs=[['Who does the auditor say will read the paper in 2034?',
                  'the lawyer of the other side, and he reads it aloud'],
                 ['Why is at the present level better than presently '
                  'envisage?',
                  'the first is a boundary and the second is a fog'],
                 ['What is wrong with continuous review?',
                  'it commits the bank to something continuous, which '
                  'would be untrue'],
                 ['Why does he say paragraph fifteen is why nobody will '
                  'dispute the rest?',
                  'a fairly stated counter-argument is what makes the '
                  'paper trusted']])}),

 dict(title='Half a page, read aloud', genre='summary rehearsal',
      speakers=['Nour Tannous', 'Lina Haffar'],
      what='a head of compliance reading her own executive summary aloud '
           'to the deputy general manager and cutting it in half, line by '
           'line, as each line fails one test',
      point='An executive summary is tested by being read aloud to '
            'somebody who will not read the rest. Every line that does not '
            'help them act comes out.',
      conv_lines=[['N', 'This paper considers the question of '
                        'correspondent relationships.'],
                  ['L', 'Cut. I know what the paper is about from the '
                        'title.'],
                  ['N', 'We recommend declining the mandate.'],
                  ['L', 'Keep. Next.'],
                  ['N', 'There are a number of considerations.'],
                  ['L', 'Cut. Give me the cost and the date and stop.']],
      conv_note='Three lines read, two cut. What survives is a '
                'recommendation, a cost and a date.',
      conv_cap='Reading a summary aloud to somebody who will not read the '
               'rest is the only test it has.',
      fig=F.step_sequence('CUTTING A SUMMARY IN HALF',
          ['read it aloud to somebody who will not read the paper',
           'cut any line that describes what the paper is about',
           'cut any line that says there are considerations',
           'keep the position, in one sentence',
           'keep what it costs and who pays',
           'keep the date by which a decision is needed',
           'keep nothing else, however good it is'],
          stop_points=[3, 7],
          note='The third cut removes a third of most summaries. The '
               'seventh is the hardest, because what you cut is usually '
               'the sentence you were proudest of.'),
      fig_cap='Seven steps, four of which are cuts. A summary that '
              'survives them can be acted on without the paper.',
      script=[['Nour', 'I will read it as it stands. Stop me where you '
                       'would stop reading.'],
              ['Lina', 'Go on.'],
              ['Nour', 'This paper considers the question of '
                       'correspondent banking relationships in the '
                       'current environment.'],
              ['Lina', 'Cut. The title tells me that.'],
              ['Nour', 'It sets out the background, the applicable '
                       'framework and a number of options.'],
              ['Lina', 'Cut. You are describing the paper to somebody '
                       'holding it.'],
              ['Nour', 'We recommend that the bank decline the mandate '
                       'offered by the counterparty.'],
              ['Lina', 'Keep. That is the first line.'],
              ['Nour', 'There are a number of considerations which point '
                       'in both directions.'],
              ['Lina', 'Cut. Which direction does the paper point?'],
              ['Nour', 'Declining. The paper is clear.'],
              ['Lina', 'Then the summary must be. Next line.'],
              ['Nour', 'Three reasons. No published ownership record.'],
              ['Nour', 'The volume against our own balance sheet. And the '
                       'cost of the monitoring we would build.'],
              ['Lina', 'Keep, and I would put a figure on the third.'],
              ['Nour', 'Two officers and a system change. I have it at '
                       'appendix 3.'],
              ['Lina', 'Put the two officers in the summary. Appendix 3 '
                       'is for the system change.'],
              ['Nour', 'Next. It is argued, with force, that declining '
                       'loses a relationship of nineteen years.'],
              ['Lina', 'Keep. That line is why the committee will believe '
                       'the rest.'],
              ['Nour', 'Then: a decision is sought at the September '
                       'meeting.'],
              ['Lina', 'Keep. What is left?'],
              ['Nour', 'Four lines out of nine.'],
              ['Lina', 'Read the four.'],
              ['Nour', 'We recommend declining the mandate.'],
              ['Nour', 'Three reasons: no published ownership record, the '
                       'volume, and two officers of monitoring.'],
              ['Nour', 'It is argued, with force, that we lose nineteen '
                       'years of relationship.'],
              ['Nour', 'A decision is sought in September.'],
              ['Lina', 'I could take that to the board tomorrow without '
                       'the paper.'],
              ['Nour', 'The paper is still better.'],
              ['Lina', 'The paper is better and nobody will read it. '
                       'Write the four lines first next time.'],
              ['Nour', 'I could not have. I did not know the three '
                       'reasons were the three reasons until I had '
                       'written eleven paragraphs.'],
              ['Lina', 'Then write it last and cut it in half, which is '
                       'what you have just done.'],
              ['Nour', 'May I keep one of the cut lines?'],
              ['Lina', 'Which one?'],
              ['Nour', 'The one about registers. It is the best sentence '
                       'in the paper.'],
              ['Lina', 'It probably is. Where is it now?'],
              ['Nour', 'Paragraph eight, in the answer to the '
                       'counter-argument.'],
              ['Lina', 'Then it is where it belongs and it stays '
                       'there.'],
              ['Nour', 'Nobody will read paragraph eight.'],
              ['Lina', 'The two officers who disagree will read '
                       'paragraph eight twice.'],
              ['Nour', 'That is fair.'],
              ['Lina', 'A summary is not where you put your best '
                       'writing. It is where you put the decision.'],
              ['Nour', 'And the cost and the date.'],
              ['Lina', 'And the cost and the date. Four lines. Send '
                       'it.'],
              ['Nour', 'One more question. Does the dissenting note go '
                       'in the summary?'],
              ['Lina', 'It gets a line. A dissenting note is attached, '
                       'and nothing more.'],
              ['Nour', 'Not what it says?'],
              ['Lina', 'Not what it says. He wrote half a page and they '
                       'can read his half page.'],
              ['Nour', 'Then that is five lines, not four.'],
              ['Lina', 'Then it is five lines. I would rather have five '
                       'honest ones than four tidy ones.']],
      pre=dict(rubric='Before you listen, answer in pairs.',
          how='Two sentences each. Then listen and check.',
          items=['What should survive in an executive summary?',
                 'Why can a summary not honestly be written first?']),
      **{'while': dict(kind='short',
          rubric='Listen, then answer in a few words.',
          example='Which line is cut first?  (the one describing the '
                  'paper)',
          pairs=[['Which kind of line does she cut first?',
                  'the line describing what the paper is about'],
                 ['What is the first line she keeps?',
                  'the recommendation to decline the mandate'],
                 ['What are the three reasons?',
                  'no published ownership record, the volume, and the '
                  'monitoring cost'],
                 ['What figure goes into the summary?',
                  'two officers of new monitoring'],
                 ['Which line does Lina say will make the committee '
                  'believe the rest?',
                  'the counter-argument about nineteen years of '
                  'relationship'],
                 ['How many lines of nine survive?', 'four']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why write the summary last?  (you do not know the '
                  'reasons yet)',
          pairs=[['Why does she say she could not have written the four '
                  'lines first?',
                  'she did not know which three reasons mattered until '
                  'eleven paragraphs were written'],
                 ['Why does the system change stay in the appendix?',
                  'the decision does not depend on it and the two '
                  'officers figure does'],
                 ['What is the test of a summary, in this recording?',
                  'whether somebody could take it to the board without '
                  'the paper'],
                 ['Why does Lina keep the counter-argument in the '
                  'summary?',
                  'it is what makes the committee believe the rest']])}),

 dict(title='What a paper may and may not commit us to',
      genre='board secretary briefing',
      speakers=['Dr Samar Kheir', 'Delal Osman'],
      what='a non-executive director and a relationship officer going '
           'through which sentences in a paper bind the institution, which '
           'merely recommend, and which have no business being in a paper '
           'at all',
      point='A paper recommends; a minute decides; a letter commits. A '
            'sentence in a paper that reads like a letter has committed '
            'the bank without a decision.',
      conv_lines=[['S', 'What does a paper actually commit us to?'],
                  ['D', 'Nothing, until the minute records a decision.'],
                  ['S', 'And this sentence?'],
                  ['D', 'We have confirmed to the counterparty that the '
                        'limit will stand. That one is a letter inside a '
                        'paper.'],
                  ['S', 'So it has already happened.'],
                  ['D', 'It has already happened, and the committee is '
                        'being asked to approve it afterwards.']],
      conv_note='Three kinds of sentence and one that has slipped between '
                'them. The committee is being asked to ratify, not to '
                'decide.',
      conv_cap='A paper recommends, a minute decides, a letter commits. '
               'Confusing the three is how banks end up bound by '
               'accident.',
      fig=F.mini_table('THREE DOCUMENTS, THREE POWERS',
          ['The document', 'What it can do'],
          [['the position paper', 'recommend, and set out why'],
           ['the minute', 'record that a decision was taken'],
           ['the letter', 'commit the bank to a third party'],
           ['a sentence in a paper reporting a letter',
            'tell the committee what it is being asked to ratify'],
           ['a sentence in a paper that reads like a letter',
            'commit the bank with nobody having decided']],
          highlight=[4]),
      fig_cap='Five rows. The last is the one that causes trouble, and it '
              'is always written by accident.',
      script=[['Samar', 'Before I read this, tell me plainly. What does a '
                        'paper commit us to?'],
              ['Delal', 'Nothing. A paper recommends. The minute records '
                        'what was decided.'],
              ['Samar', 'And the letter?'],
              ['Delal', 'The letter commits us. Once it is signed and '
                        'sent, a third party can hold us to it.'],
              ['Samar', 'Then what is this sentence at paragraph eleven?'],
              ['Delal', 'Read it to me.'],
              ['Samar', 'We have confirmed to the counterparty that the '
                        'limit will stand until the year end.'],
              ['Delal', 'That is a letter reported inside a paper. The '
                        'commitment already exists.'],
              ['Samar', 'So I am not being asked to decide it.'],
              ['Delal', 'You are being asked to ratify it, and the paper '
                        'should say so in those words.'],
              ['Samar', 'It does not say so.'],
              ['Delal', 'No, and that is a fault. It should read: the '
                        'committee is asked to ratify the confirmation '
                        'given on 4 June.'],
              ['Samar', 'Who gave it?'],
              ['Delal', 'The head of treasury, within his authority, and '
                        'the paper should name him and the date.'],
              ['Samar', 'And if it had been outside his authority?'],
              ['Delal', 'Then the bank would still be bound and the paper '
                        'would have to say that as well.'],
              ['Samar', 'That is an uncomfortable sentence to write.'],
              ['Delal', 'It is, and the alternative is a committee that '
                        'finds out in October.'],
              ['Samar', 'What else in here binds us?'],
              ['Delal', 'Paragraph nine as it was first drafted. It now '
                        'reads at the present level of borrowing, which '
                        'bounds it.'],
              ['Samar', 'And paragraph twelve?'],
              ['Delal', 'Would expect to review in September. That is a '
                        'statement of intention and nobody can hold us to '
                        'it.'],
              ['Samar', 'Should they be able to?'],
              ['Delal', 'Not in a paper. If we want to be held to it, it '
                        'goes in the minute as a decision with a '
                        'date.'],
              ['Samar', 'Put it in the minute, then. One more thing.'],
              ['Delal', 'Yes?'],
              ['Samar', 'The dissenting note. Does a paper carry one?'],
              ['Delal', 'It can, and this one should. The head of '
                        'treasury thinks we are wrong and has said so '
                        'twice.'],
              ['Samar', 'Then let him say it in half a page, under his '
                        'name, and let it travel with the paper.'],
              ['Delal', 'That is the civilised version, and it is better '
                        'than a paper pretending we all agreed.'],
              ['Samar', 'How often does a paper come to us with a '
                        'dissent attached?'],
              ['Delal', 'Twice in four years.'],
              ['Samar', 'That is too few.'],
              ['Delal', 'It is. Most of them are settled by taking the '
                        'sentence out instead.'],
              ['Samar', 'Which settles nothing.'],
              ['Delal', 'Which settles nothing and leaves nobody '
                        'answerable for the view that lost.'],
              ['Samar', 'Then say so in the standard.'],
              ['Delal', 'Say what, exactly?'],
              ['Samar', 'That a paper may go forward with a dissent and '
                        'is the better for it.'],
              ['Delal', 'I will draft it this week.'],
              ['Samar', 'And put your own name on the draft. If it '
                        'carries no name it will be read as nobody '
                        'asking for it.'],
              ['Delal', 'That is the whole of this unit in one '
                        'sentence.'],
              ['Samar', 'It is the whole of the book in one sentence. '
                        'Somebody has to be answerable for the '
                        'words.']],
      pre=dict(rubric='Before you listen, answer in pairs.',
          how='Two sentences each. Then listen and check.',
          items=['What is the difference between a paper, a minute and a '
                 'letter?',
                 'Why would a committee want a dissenting note attached to '
                 'a paper?']),
      **{'while': dict(kind='gap',
          rubric='Listen and write the missing word.',
          example='A paper ____________ . The minute records.  '
                  '(recommends)',
          pairs=[['A paper ____________ . The minute records what was '
                  'decided.', 'recommends'],
                 ['The ____________ commits us, once it is signed and '
                  'sent.', 'letter'],
                 ['We have confirmed that the limit will stand until the '
                  'year ____________ .', 'end'],
                 ['You are being asked to ____________ it.', 'ratify'],
                 ['The committee is asked to ratify the confirmation '
                  'given on 4 ____________ .', 'June'],
                 ['Paragraph nine now reads at the present '
                  '____________ of borrowing.', 'level'],
                 ['Would expect to review in September is a statement of '
                  '____________ .', 'intention'],
                 ['Let him say it in half a page, under his '
                  '____________ .', 'name']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='What is wrong with paragraph eleven?  (a letter '
                  'reported inside a paper)',
          pairs=[['What is paragraph eleven actually reporting?',
                  'a commitment already given by letter, which the '
                  'committee must ratify'],
                 ['What should paragraph eleven say instead?',
                  'that the committee is asked to ratify the confirmation '
                  'of 4 June'],
                 ['What happens if a commitment was given outside '
                  'somebody authority?',
                  'the bank is still bound and the paper must say so'],
                 ['Where does a commitment the bank wants to be held to '
                  'belong?',
                  'in the minute, as a decision with a date']])}),
],
read_intro='Three texts. The first is a two-page position paper with its '
           'counter-argument stated fairly. The second is the same paper '
           'with the counter-argument buried. The third is a short note on '
           'what the view of the bank means and who is allowed to write '
           'it.',
reading=[
 dict(title='Two pages, one position', genre='position paper',
      source='Barada Bank, position paper 2032/7, correspondent mandate',
      source_tier='internal',
      point='One question, one answer, three reasons, the other case at '
            'full strength, and a mark on every sentence that binds the '
            'bank. Two pages and an appendix.',
      fig=F.step_sequence('PAPER 2032/7, AS IT IS LAID OUT',
          ['the question, in one line, at the head of page one',
           'the recommendation: decline, with who signs and by when',
           'the three reasons, numbered, one paragraph each',
           'the counter-argument, in the words of those who hold it',
           'our answer to it, and the part of it we concede',
           'the implications, including what declining costs us',
           'what the committee is asked to decide, and to ratify'],
          stop_points=[4, 7],
          note='The fourth and fifth steps take half of page two. They are '
               'the reason the first three are believed.'),
      fig_cap='Seven parts across two pages. The appendix holds everything '
              'the decision does not depend on.',
      text=['Question. Should the bank accept the correspondent mandate '
            'offered by the counterparty in February?',
            'Recommendation. We recommend that the bank decline the '
            'mandate. If the committee agrees, the reply would be signed '
            'by the deputy general manager and sent by 30 September.',
            'Reasons. First, the ownership of the counterparty is not '
            'published in any register we can reach, and two of the three '
            'names we have been given do not appear in the commercial '
            'registry of the country of incorporation. Second, the volume '
            'offered is large against our own balance sheet, and a single '
            'month of it would exceed the whole of our present '
            'correspondent business. Third, monitoring at that volume '
            'would require two officers and a change to the screening '
            'system; the system change is at appendix 3 and the two '
            'officers are not in the budget.',
            'The case for accepting, stated as its supporters state it. '
            'It is argued, with force, that this counterparty has dealt '
            'with this bank for nineteen years without a single returned '
            'instruction. The relationship survived two periods in which '
            'no other correspondent would deal with us at all. The '
            'ownership question is about a register and not about the '
            'people, whom our own officers have met. And a bank which '
            'declines its oldest counterparty on a documentary point will '
            'have fewer friends when it next needs one. Those who hold '
            'this view include the two officers who have dealt with the '
            'counterparty throughout. Their judgement about people has '
            'been better than ours about registers.',
            'Our answer, and what we concede. We concede the fourth point '
            'entirely: declining will cost us something that cannot be '
            'recovered by a later change of mind, and we have no answer to '
            'it except that the first three reasons are still the first '
            'three reasons. On ownership we do not accept that a '
            'register is a formality. A register is how the bank shows '
            'its own supervisor what it knows. The judgement of officers '
            'who have met people is not a substitute for it, however good '
            'that judgement has been.',
            'Implications. Declining ends an arrangement of nineteen years '
            'and will be understood as a judgement about the '
            'counterparty, whatever the letter says. It leaves our own '
            'correspondent network at three banks, which is thin. It saves '
            'two officers and a system change this year. It does not '
            'foreclose a different answer in two years if the ownership '
            'record is published, and the letter should say so without '
            'committing the bank to anything.',
            'Decisions sought. The committee is asked to decide whether to '
            'decline, and separately to ratify the confirmation given to '
            'the counterparty on 4 June, by the head of treasury within '
            'his authority, that the existing limit will stand until the '
            'year end. A dissenting note from the head of treasury is '
            'attached.'],
      pre=dict(rubric='Before you read, answer in pairs.',
          how='Two sentences each. Then read and check.',
          items=['What should a paper do with the strongest argument '
                 'against it?',
                 'What is the difference between deciding something and '
                 'ratifying it?']),
      **{'while': dict(kind='short',
          rubric='Read, then answer in a few words, using the words of the '
                 'text.',
          example='What does the paper recommend?  (declining the '
                  'mandate)',
          pairs=[['What does the paper recommend?',
                  'that the bank decline the mandate'],
                 ['Who would sign the reply, and by when?',
                  'the deputy general manager, by 30 September'],
                 ['How many of the three names appear in the commercial '
                  'registry?', 'one'],
                 ['What would monitoring at that volume require?',
                  'two officers and a change to the screening system'],
                 ['How long has the counterparty dealt with this bank?',
                  'nineteen years'],
                 ['Which point does the paper concede entirely?',
                  'the fourth, that declining costs something '
                  'unrecoverable'],
                 ['How many banks would remain in the correspondent '
                  'network?', 'three'],
                 ['What is the committee asked to ratify?',
                  'the confirmation of 4 June that the limit stands to '
                  'the year end']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Why name who holds the other view?  (it is a judgement '
                  'about people, not registers)',
          pairs=[['Why does the paper name who holds the opposing view?',
                  'their judgement about people has been better than ours '
                  'about registers'],
                 ['Why does the paper concede one point and not the '
                  'others?',
                  'it has no answer to the fourth, and the first three '
                  'still stand'],
                 ['Why is a register not a formality, on the argument '
                  'given?',
                  'it is how the bank shows its supervisor what it '
                  'knows'],
                 ['Why must the ratification be sought separately from '
                  'the decision?',
                  'the commitment already exists and the committee is '
                  'approving it afterwards']])}),

 dict(title='The same paper, with the case against it buried',
      genre='weakened paper',
      source='Barada Bank, position paper 2032/7, earlier draft',
      source_tier='internal',
      point='The facts are the same and the paper is worse. Burying the '
            'counter-argument does not remove it from the room; it removes '
            'the author from the conversation about it.',
      fig=F.contrast('THE SAME CASE, TWICE',
          'stated fairly', ['it is argued, with force, that …',
                           'nineteen years without a returned '
                           'instruction',
                           'those who hold this view include two officers',
                           'we concede the fourth point entirely'],
          'buried', ['there are of course relationship considerations',
                    'the counterparty has a long history with the bank',
                    'some colleagues have expressed a different view',
                    'on balance the reasons for declining prevail'],
          'four sentences a reader can test',
          'four sentences that make a reader look harder'),
      fig_cap='The same objection in two drafts. The right column is '
              'shorter, politer, and tells the reader the author has '
              'something to hide.',
      text=['The earlier draft of paper 2032/7 contains every fact that '
            'the final draft contains. It recommends the same thing for '
            'the same three reasons, and the appendices are identical. It '
            'is two hundred words shorter. It was rejected by the deputy '
            'general manager and is reproduced here because the difference '
            'between the two drafts is the whole subject of this unit.',
            'In the earlier draft the case for accepting appears in one '
            'sentence at paragraph fourteen, after the implications: there '
            'are of course relationship considerations, the counterparty '
            'having a long history with the bank, and some colleagues have '
            'expressed a different view.',
            'Three things are wrong with that sentence. It does not say '
            'what the argument is: a reader who does not already know it '
            'cannot reconstruct it from relationship considerations. It '
            'does not say who holds it, so the two officers who have dealt '
            'with this counterparty for nineteen years appear as some '
            'colleagues. And it is placed after the implications, where it '
            'reads as an afterthought rather than as something the author '
            'had to answer.',
            'The practical consequence was predictable. At the meeting the '
            'two officers made the argument themselves, at length, and '
            'made it better than the paper had. The committee spent forty '
            'minutes on a point the paper had given one sentence, the '
            'author spent that time hearing the argument for the first '
            'time in public, and the decision was deferred to the '
            'following month. The final draft states the same objection in '
            'a hundred and ten words and the item took eleven minutes.',
            'The general rule is easier to state than to follow. The '
            'strongest argument against your recommendation is going to be '
            'made. The only question is whether it is made by you, in your '
            'paper, in the words its holders would use, or by them, in the '
            'room, in words you have not prepared for. A paper that makes '
            'it first keeps the author in charge of the discussion. A paper '
            'that buries it hands the discussion to whoever makes it '
            'properly.',
            'One further point. The author of the earlier draft was not '
            'being dishonest and did not think he was hiding anything. He '
            'thought he was being brief, and he thought a long statement '
            'of the opposing case would weaken a recommendation he '
            'believed in. The opposite is true, and it is worth being '
            'plain about why: a reader cannot tell the difference between '
            'an argument you have answered and an argument you have not '
            'noticed, unless you state it well enough to prove you '
            'understood it.',
            'Two practical notes. Write the counter-argument before you '
            'write the summary. If you cannot state it in a hundred '
            'words, you have not understood it yet, and the reader will '
            'know. And show the paragraph to somebody who holds that '
            'view before you send the paper. It takes ten minutes. It '
            'has twice changed a recommendation in this bank, and on '
            'both occasions the change was right.'],
      pre=dict(rubric='Before you read, answer in pairs.',
          how='Two sentences each. Then read and check.',
          items=['What happens in a meeting if a paper buries the main '
                 'objection?',
                 'Why does a weakly stated objection make a reader '
                 'suspicious?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word.',
          example='The earlier draft is two hundred words '
                  '____________ .  (shorter)',
          pairs=[['The earlier draft is two hundred words '
                  '____________ .', 'shorter'],
                 ['The case for accepting appears in one sentence at '
                  'paragraph ____________ .', 'fourteen'],
                 ['The two officers appear as some ____________ .',
                  'colleagues'],
                 ['The committee spent ____________ minutes on a point '
                  'the paper had given one sentence.', 'forty'],
                 ['The decision was ____________ to the following '
                  'month.', 'deferred'],
                 ['The final draft states the objection in a hundred and '
                  '____________ words.', 'ten'],
                 ['The item took ____________ minutes.', 'eleven'],
                 ['He thought he was being ____________ .', 'brief']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Why was the item deferred?  (the argument was made in '
                  'the room instead)',
          pairs=[['Why did the earlier draft cost the committee forty '
                  'minutes?',
                  'the argument was made in the room, better than the '
                  'paper had made it'],
                 ['What are the three faults in the one-sentence '
                  'version?',
                  'it does not say what the argument is, who holds it, or '
                  'come early enough'],
                 ['Why can a reader not tell an answered argument from an '
                  'unnoticed one?',
                  'unless it is stated well, nothing shows the author '
                  'understood it'],
                 ['Was the author of the earlier draft being dishonest?',
                  'no, he thought he was being brief and protecting his '
                  'recommendation']])}),

 dict(title='Who is allowed to write in the name of the bank',
      genre='editorial note',
      source='Barada Bank, editorial standard, note on the house view',
      source_tier='internal',
      point='The view of the bank is not the view of whoever wrote the '
            'sentence. It is a settled position with a date, an owner and '
            'a review cycle, and an individual may argue against it in '
            'writing and may not contradict it in writing.',
      fig=F.mini_table('FOUR SENTENCES AND WHO MAY WRITE THEM',
          ['The sentence', 'Who may write it, and where'],
          [['the bank will reduce the limit by 31 March',
            'only a signatory, and only in a letter'],
           ['we recommend that the limit be reduced',
            'any officer, in a paper'],
           ['the view of the bank is that limits of this kind are '
            'unsound',
            'only where a house view exists, with its date'],
           ['I do not agree with the house view, for these reasons',
            'any officer, in a dissenting note, under their name'],
           ['the bank takes no position on this',
            'only the committee that would have taken one']],
          highlight=[2]),
      fig_cap='Five sentences, five different authorities. Writing the '
              'third when no house view exists is the commonest fault in '
              'the bank.',
      text=['This note exists because three letters left this bank in one '
            'month saying three different things about the same question, '
            'and each of the three officers who signed them believed they '
            'were stating the position of the bank.',
            'A house view is a settled position on a question, recorded '
            'with the date it was settled, the committee that settled it, '
            'and the date it is next to be looked at. There are at present '
            'eleven of them and they are on the operations page. Anything '
            'not on that list is not the view of the bank, however widely '
            'it is believed inside the bank, and an officer who writes the '
            'view of the bank is that about an unlisted question has '
            'committed the institution to something nobody decided.',
            'What an individual may do. Any officer may recommend anything '
            'in a paper, however much it departs from the house view, '
            'provided the paper says that it departs from it and names the '
            'view it departs from. Any officer may write a dissenting '
            'note, under their own name, attached to a paper that goes '
            'forward against their judgement. Any officer may say in a '
            'meeting that they think a house view is wrong.',
            'What an individual may not do. No officer may write to a '
            'third party in terms that contradict a house view, even where '
            'they have argued against it and been overruled. The reason is '
            'not discipline but arithmetic: a bank with eleven house views '
            'and four hundred officers can be made to say anything at all '
            'by the simple method of asking enough people.',
            'Two practical rules follow. Before writing the view of the '
            'bank, check the list, and if the question is not on it write '
            'we recommend or our present practice is instead. And when a '
            'house view is six months past its review date, say so in the '
            'paper that relies on it, because a position settled in 2029 '
            'may be the right position and is not automatically the '
            'current one.',
            'The eleven house views are reviewed on a two-year cycle, '
            'which is in practice two and a half years, and the dates are '
            'published with them so that anybody relying on one can see '
            'how old it is. Three of the eleven are at present overdue. '
            'They are marked as overdue and not quietly carried forward. '
            'The reason is the one unit 8 gave for recording a covenant '
            'breach that nobody noted: the absence of a review is itself '
            'information about how much weight the position will bear.',
            'Two short rules close this note. Check the list first. If '
            'the question is not on it, you are writing for yourself and '
            'not for the bank, and the words must say so.'],
      pre=dict(rubric='Before you read, answer in pairs.',
          how='Two sentences each. Then read and check.',
          items=['What makes something the view of an institution rather '
                 'than of a person?',
                 'What may an officer do if they think a settled position '
                 'is wrong?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word.',
          example='There are at present ____________ house views.  '
                  '(eleven)',
          pairs=[['Three letters left the bank in one ____________ saying '
                  'three different things.', 'month'],
                 ['There are at present ____________ house views.',
                  'eleven'],
                 ['They are on the ____________ page.', 'operations'],
                 ['Any officer may write a ____________ note, under their '
                  'own name.', 'dissenting'],
                 ['No officer may write to a ____________ party '
                  'contradicting a house view.', 'third'],
                 ['The reason is not discipline but ____________ .',
                  'arithmetic'],
                 ['If the question is not on the list, write we '
                  '____________ instead.', 'recommend'],
                 ['Three of the eleven are at present ____________ .',
                  'overdue']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Why is it arithmetic?  (four hundred officers can be '
                  'made to say anything)',
          pairs=[['Why does the note say the reason is arithmetic rather '
                  'than discipline?',
                  'with four hundred officers a bank can be made to say '
                  'anything by asking enough people'],
                 ['What must a paper do if it departs from a house view?',
                  'say that it departs from it and name the view'],
                 ['What should an officer write when the question is not '
                  'on the list?',
                  'we recommend, or our present practice is'],
                 ['Why are overdue reviews marked rather than carried '
                  'forward?',
                  'the absence of a review is information about how much '
                  'weight the position will bear']])}),
],
speaking=[
 dict(title='Three minutes, one position', genre='paper presentation',
      point='Say the position, the three reasons, the other case at full '
            'strength and what is being asked for. In that order, and the '
            'third part out loud rather than in a footnote.',
      rubric='In threes. One presents a paper in three minutes; two are '
             'the committee, one of whom holds the opposing view and will '
             'say so if the presenter does not. Then swap.',
      how='Position first, in one sentence. Three reasons. Then the other '
          'case, in the words its holders would use. Then the decision '
          'sought, and the thing to be ratified.',
      prompts=['declining a mandate from the oldest counterparty',
               'reducing a limit on a customer who has never defaulted',
               'refusing a product the branches want',
               'recommending that nothing be done yet',
               'ratifying a confirmation already given',
               'departing from a house view that is overdue for review'],
      model=[['Nour', 'We recommend declining the mandate. Three reasons '
                      'and then the case against us.'],
             ['Samar', 'Go on.'],
             ['Nour', 'No published ownership record, the volume against '
                      'our balance sheet, and two officers of new '
                      'monitoring.'],
             ['Nour', 'Against that, it is argued with force that we lose '
                      'nineteen years without a returned instruction.'],
             ['Samar', 'Who argues it?'],
             ['Nour', 'Two officers who have dealt with them throughout, '
                      'and their judgement about people has been better '
                      'than ours about registers.'],
             ['Samar', 'And what do you want from us?'],
             ['Nour', 'A decision to decline, and separately the '
                      'ratification of the confirmation of 4 June.']],
      fig=F.icon_cards('FOUR PARTS, IN THREE MINUTES',
          [('the position, in one sentence', 'openform'),
           ('three reasons, numbered', 'tick'),
           ('the other case, in their words', 'balance'),
           ('what you want decided', 'notepair')], cols=4,
          note='If the third part is not said aloud, somebody else will '
               'say it, and they will say it better.'),
      fig_cap='Four cards. The third is the one that keeps the presenter '
              'in charge of the discussion.',
      ask='In your own practice, who would state the case against your '
          'recommendation if you did not?',
      checklist=['The position was the first sentence.',
                 'Three reasons, numbered, and no fourth.',
                 'The other case was stated in the words its holders '
                 'would use.',
                 'I named who holds it.',
                 'I said what I wanted decided and what ratified, '
                 'separately.',
                 'Nobody in the room had to make my counter-argument '
                 'for me.']),

 dict(title='One sentence, two departments', genre='drafting dispute',
      point='A disagreement about wording is a disagreement about what the '
            'sentence binds the bank to. Establish the boundary and the '
            'words follow.',
      rubric='In pairs. One wants a sentence as drafted; the other thinks '
             'it binds the bank too far. Four minutes to agree a version '
             'that is narrower without being vague. Then swap sentences.',
      how='Say what you think the sentence commits the bank to. Offer a '
          'boundary, not a hedge. Refuse any version that nobody could be '
          'held to at all.',
      prompts=['no further security will be required',
               'the bank will keep this under continuous review',
               'pricing will be held at the current level',
               'we will increase the facility once the accounts are '
               'audited',
               'the bank has no concerns about the ownership structure',
               'this arrangement will continue for the foreseeable future'],
      model=[['Ghassan', 'No further security will be required. That '
                         'binds us for the life of the facility.'],
             ['Fadi', 'It is what we mean today.'],
             ['Ghassan', 'Today is not in the sentence. At the present '
                         'level of borrowing is.'],
             ['Fadi', 'That is weaker.'],
             ['Ghassan', 'It is narrower. Weaker would be we do not '
                         'presently envisage requiring security.'],
             ['Fadi', 'Nobody could act on that.'],
             ['Ghassan', 'Nor hold us to it, which is why I am not '
                         'proposing it.'],
             ['Fadi', 'Put the boundary in.']],
      fig=F.step_sequence('SETTLING A SENTENCE',
          ['say what you think it commits the bank to',
           'ask whether that is what the author meant',
           'propose a boundary: at the present level, until the year '
           'end',
           'refuse a version nobody could be held to at all',
           'say which of the two risks you are accepting',
           'agree the words, and read them back once',
           'tell the author what you have not changed'],
          stop_points=[4, 7],
          note='The fourth step keeps a narrowing from becoming a fog. The '
               'seventh keeps the author willing to send you the next '
               'draft.'),
      fig_cap='Seven steps for one sentence. The last one costs five '
              'seconds and buys the next paper.',
      ask='In your own practice, who reads a paper for what it commits you '
          'to?',
      checklist=['I said what I thought the sentence committed us to.',
                 'I asked what the author meant by it.',
                 'I proposed a boundary rather than a hedge.',
                 'I refused the version nobody could be held to.',
                 'I said which risk I was accepting.',
                 'I told the author what I had not changed.']),

 dict(title='Half a page, out loud', genre='summary rehearsal',
      point='A summary is tested by reading it aloud to somebody who will '
            'not read the paper. Every line that does not help them act '
            'comes out, including the one you are proudest of.',
      rubric='In pairs. One reads an executive summary aloud; the other '
             'says cut or keep after every line and must give a reason. '
             'Then count what survives. Swap.',
      how='Cut any line that describes the paper. Cut any line that says '
          'there are considerations. Keep the position, the cost, the '
          'other case and the date.',
      prompts=['a summary that opens by describing the paper',
               'a summary with no figure in it',
               'a summary whose recommendation is in the fourth line',
               'a summary that omits the counter-argument',
               'a summary with no date for the decision',
               'a nine-line summary that must become four'],
      model=[['Nour', 'This paper considers the question of correspondent '
                      'relationships.'],
             ['Lina', 'Cut. The title says that.'],
             ['Nour', 'We recommend declining the mandate.'],
             ['Lina', 'Keep. That is the first line.'],
             ['Nour', 'There are a number of considerations pointing both '
                      'ways.'],
             ['Lina', 'Cut. Which way does the paper point?'],
             ['Nour', 'It is argued, with force, that we lose nineteen '
                      'years of relationship.'],
             ['Lina', 'Keep. That is why they will believe the rest.']],
      fig=F.mini_table('CUT OR KEEP',
          ['The line', 'Cut or keep, and why'],
          [['this paper considers the question of',
            'cut: the title already says it'],
           ['it sets out the background and the options',
            'cut: you are describing a paper to its holder'],
           ['we recommend that the bank decline',
            'keep: it is the first line'],
           ['there are considerations pointing both ways',
            'cut: the paper points one way'],
           ['two officers of new monitoring',
            'keep: it is the cost, and it is a figure'],
           ['a decision is sought in September',
            'keep: it is the date']],
          highlight=[2]),
      fig_cap='Six lines, three cut. What survives can be carried to a '
              'board without the paper.',
      ask='Say in your own words the line you would most hate to cut from '
          'something you have written.',
      checklist=['Every line got a cut or a keep, with a reason.',
                 'The lines describing the paper came out.',
                 'The recommendation is the first surviving line.',
                 'A figure survives, and it is the cost.',
                 'The counter-argument survives.',
                 'A date survives, and what is left could go to a board '
                 'alone.']),
],
writing=[
 dict(title='Two pages, one position', genre='position paper',
      point='The whole book, in one document: one question, a '
            'recommendation with an owner and a date, three reasons, the '
            'other case at full strength, the implications, and a mark on '
            'what binds the bank.',
      rubric='Write a two-page position paper on one real question in your '
             'own institution, in the seven parts of the first reading.',
      how='The question in one line. The recommendation with a person and '
          'a date. Three reasons and no fourth. The counter-argument in '
          'the words its holders would use, and who holds it. Then the '
          'implications and what you want decided.',
      prompts=['the question, in one line',
               'the recommendation: what, who signs, by when',
               'three reasons, one paragraph each',
               'the other case, at full strength, and who holds it',
               'your answer, and the part you concede',
               'the implications, including what it costs and forecloses',
               'what is to be decided, and what ratified'],
      scaffold=['Question. Should ____________ ?',
                'Recommendation. We recommend that ____________ . The '
                'reply would be signed by ____________ and sent by '
                '____________ .',
                'Reasons. First, ____________ . Second, ____________ . '
                'Third, ____________ .',
                'The case for the other course, as its supporters state '
                'it. It is argued, with force, that ____________ . Those '
                'who hold this view include ____________ .',
                'Our answer, and what we concede. We concede '
                '____________ . On ____________ we do not accept that '
                '____________ .',
                'Decisions sought. The committee is asked to decide '
                '____________ and separately to ratify ____________ .'],
      model=['Question. Should the bank accept the correspondent mandate '
             'offered by the counterparty in February?',
             'Recommendation. We recommend that the bank decline the '
             'mandate. If the committee agrees, the reply would be signed '
             'by the deputy general manager and sent by 30 September.',
             'Reasons. First, the ownership of the counterparty is not '
             'published in any register we can reach, and two of three '
             'names given do not appear in the commercial registry of the '
             'country of incorporation. Second, a single month of the '
             'volume offered would exceed the whole of our present '
             'correspondent business. Third, monitoring at that volume '
             'needs two officers and a screening change; the change is at '
             'appendix 3 and the officers are not in the budget.',
             'The case for accepting, as its supporters state it. It is '
             'argued, with force, that this counterparty has dealt with '
             'us for nineteen years without a returned instruction; that '
             'the relationship survived two periods when no other '
             'correspondent would deal with us; that the ownership '
             'question is about a register and not about people our '
             'officers have met; and that a bank declining its oldest '
             'counterparty on a documentary point will have fewer friends '
             'when it next needs one. Those who hold this view include '
             'the two officers who have dealt with them throughout.',
             'Our answer, and what we concede. We concede the fourth '
             'point entirely and have no answer to it beyond the first '
             'three reasons. On ownership we do not accept that a '
             'register is a formality: it is how the bank demonstrates to '
             'its supervisor what it knows.',
             'Decisions sought. The committee is asked to decide whether '
             'to decline, and separately to ratify the confirmation given '
             'on 4 June, within authority, that the existing limit stands '
             'to the year end. A dissenting note is attached.'],
      fig=F.mini_table('SEVEN PARTS, AND THE TEST OF EACH',
          ['The part', 'The test it must pass'],
          [['the question', 'is it one question?'],
           ['the recommendation', 'is there a person and a date?'],
           ['the reasons', 'are there three, and only three?'],
           ['the counter-argument',
            'would its holders recognise it as theirs?'],
           ['what you concede', 'is anything conceded at all?'],
           ['the decisions sought',
            'is deciding kept apart from ratifying?']],
          highlight=[3]),
      fig_cap='Six tests for seven parts. The fourth is the only one a '
              'reader can apply without knowing the subject.',
      checklist=['One question, answered once.',
                 'The recommendation names who signs and by when.',
                 'Three reasons, each a paragraph, and no fourth.',
                 'The counter-argument is in its holders words, and they '
                 'are named.',
                 'Something is conceded, and the concession is real.',
                 'Deciding and ratifying are asked for separately.']),

 dict(title='The summary, written last', genre='executive summary',
      point='Half a page that works alone: the position, the cost, the '
            'other case and the date. Written after the paper and cut by '
            'half before it is sent.',
      rubric='Write the executive summary for the paper you have just '
             'written, then cut it to four lines and mark what you cut.',
      how='Nine lines, then four. Cut every line that describes the paper '
          'or says there are considerations. The cost must carry a figure.',
      prompts=['the position, in one sentence',
               'the three reasons, compressed to one line',
               'the cost, with a figure',
               'the other case, in one line',
               'the date a decision is needed',
               'the four lines that survive'],
      scaffold=['We recommend ____________ .',
                'Three reasons: ____________ , ____________ and '
                '____________ .',
                'The cost is ____________ .',
                'It is argued, with force, that ____________ .',
                'A decision is sought ____________ .',
                'Cut from this summary: ____________ .'],
      model=['We recommend that the bank decline the correspondent '
             'mandate.',
             'Three reasons: no published ownership record, a volume '
             'exceeding our whole present correspondent business in one '
             'month, and monitoring we have not budgeted for.',
             'The cost of accepting would be two officers and a screening '
             'change; the change is at appendix 3.',
             'It is argued, with force, that declining loses a '
             'relationship of nineteen years without a single returned '
             'instruction, and the two officers who hold that view have '
             'dealt with the counterparty throughout.',
             'A decision is sought at the September meeting, together '
             'with ratification of the confirmation given on 4 June.',
             'Cut from this summary: the line describing what the paper '
             'considers, the line listing the background and the options, '
             'the line saying considerations point both ways, the '
             'paragraph of history about the two difficult periods, and '
             'the sentence I liked best, which explained why registers '
             'matter and belongs at paragraph eight.'],
      fig=F.contrast('NINE LINES, THEN FOUR',
          'survives the cut', ['we recommend declining the mandate',
                              'three reasons, in one line',
                              'two officers and a screening change',
                              'a decision is sought in September'],
          'does not survive',
          ['this paper considers the question of',
           'it sets out the background and the options',
           'there are considerations pointing both ways',
           'the sentence the author liked best'],
          'four lines that can go to a board alone',
          'five lines that describe a document'),
      fig_cap='Nine lines reduced to four. The last line of the right '
              'column is the one that hurts.',
      checklist=['The recommendation is the first line.',
                 'Three reasons compressed into one line.',
                 'The cost carries a figure.',
                 'The counter-argument is there, with who holds it.',
                 'A date for the decision is named.',
                 'What was cut is listed, including the line I liked '
                 'best.']),

 dict(title='The dissenting note', genre='dissenting note',
      point='Half a page, under your own name, that disagrees with a paper '
            'going forward without undermining it: what you would do '
            'instead, why, and what you accept.',
      rubric='Write the dissenting note of the head of treasury to the '
             'paper in the first reading, in no more than half a page.',
      how='Say what you would recommend instead, in one sentence. Give '
          'your reasons. Say what in the paper you accept. Say what would '
          'change your mind, and ask for nothing procedural.',
      prompts=['what you would recommend instead, in one sentence',
               'your reasons, in two or three lines',
               'what in the paper you accept',
               'what you do not accept, and why',
               'what would change your mind',
               'the sentence that makes clear you are not asking for a '
               'delay'],
      scaffold=['I would recommend ____________ instead.',
                'My reasons are ____________ .',
                'I accept ____________ in the paper.',
                'I do not accept that ____________ .',
                'I would change my view if ____________ .',
                'I am not asking for ____________ .'],
      model=['I would recommend accepting the mandate at a limit of one '
             'quarter of the volume offered, for twelve months, with the '
             'ownership question made a condition of any increase.',
             'My reasons are that a quarter of the volume is inside the '
             'monitoring we already have, that twelve months is short '
             'enough to stop without a dispute, and that a limited yes '
             'keeps a nineteen-year relationship alive in a way that no '
             'letter explaining a refusal will.',
             'I accept the three reasons in the paper, and I accept that '
             'the ownership record is unsatisfactory and that a register '
             'is not a formality. I accept that the full volume should be '
             'declined.',
             'I do not accept that the choice is between the full volume '
             'and nothing. The paper states that case well and does not '
             'consider a smaller one, and I think that is the weakness of '
             'an otherwise good paper.',
             'I would change my view if operations advised that a quarter '
             'of the volume cannot be monitored within the present team, '
             'and I have asked for that advice in writing.',
             'I am not asking for a deferral. If the committee prefers '
             'the recommendation in the paper I will implement it without '
             'reservation, and this note is attached so that the record '
             'shows the alternative was considered and rejected rather '
             'than not raised.'],
      fig=F.step_sequence('A DISSENTING NOTE THAT HELPS',
          ['say what you would do instead, in one sentence',
           'give your reasons, briefly, with a figure if you have one',
           'say what in the paper you accept, and mean it',
           'name the one thing you do not accept',
           'say what would change your mind',
           'say plainly that you are not asking for a delay',
           'sign it, and implement whatever is decided'],
          stop_points=[3, 7],
          note='The third step is what makes a dissent readable. The '
               'seventh is what makes the writer worth having in the '
               'room next time.'),
      fig_cap='Seven steps for half a page. The sixth is the sentence that '
              'stops a dissent being read as obstruction.',
      checklist=['An alternative recommendation, in one sentence.',
                 'Reasons, with a figure where one exists.',
                 'What I accept in the paper, stated genuinely.',
                 'One thing I do not accept, named precisely.',
                 'What would change my mind, and whether I have asked for '
                 'it.',
                 'A plain statement that I am not asking for a delay.']),
],
cases_intro='Three papers, and in each of them one sentence is the whole '
            'difficulty. Work in threes: two argue it out and one holds '
            'paper 2032/7 from the first reading and reads the relevant '
            'paragraph aloud, word for word, whenever somebody says what '
            'the paper does. Twelve minutes each for the first two, '
            'eighteen for the third.',
cases=[
 dict(title='A paper whose honest recommendation is do nothing yet',
      tier='B',
      who=['Delal Osman', 'Lina Haffar'],
      point='Do nothing yet is a recommendation and not an absence of one, '
            'but only if it says what is being waited for, who is '
            'watching, and the date on which the question returns.',
      situation=['A paper has been commissioned on whether the bank should '
                 'open a branch in a governorate where two competitors '
                 'have just opened. The honest answer is that nobody can '
                 'tell yet: the two competitors opened eleven weeks ago, '
                 'their volumes are not published, and the one figure that '
                 'would settle it is a census due in March.',
                 'The committee asked for the paper and expects a '
                 'recommendation. The officer who wrote it has twice been '
                 'told by colleagues that a paper recommending nothing '
                 'will be read as a paper that was not worth '
                 'commissioning, and that she should recommend a small '
                 'pilot instead so that the paper has something in it. She '
                 'does not think a pilot is the right answer; she thinks '
                 'it is the right answer to the problem of writing a '
                 'paper.'],
      facts=['The competitors opened eleven weeks ago and publish no '
             'volumes.',
             'The census due in March would settle the question.',
             'The committee commissioned the paper and expects a '
             'recommendation.',
             'Colleagues have advised recommending a small pilot '
             'instead.',
             'The author does not think a pilot is the right answer.',
             'A pilot would commit premises and two staff for a year.'],
      question='What does the paper recommend, and in what words?',
      questions=['Write the recommendation, in the form it should take, so '
                 'that do nothing yet reads as a decision.',
                 'Say why recommending a pilot to give the paper something '
                 'to say is worse than recommending nothing.',
                 'Say in your own practice what a paper must contain for a '
                 'wait to be agreed rather than merely noted.'],
      how='In threes. Twelve minutes. One is the author, one the deputy '
          'general manager, and one reads the recommendation aloud each '
          'time it is redrafted and says whether it could be refused as '
          'well as agreed.',
      ask='Say your recommendation aloud and then say what somebody '
          'refusing it would be refusing.',
      words=['the recommendation', 'the rationale', 'the implication',
             'the position paper'],
      icons=['tick', 'balance', 'calendar', 'openform'],
      language=[['Writing a wait as a decision',
                 ['We recommend that no decision be taken before the '
                  'census is published in March.',
                  'We recommend that the question return to this '
                  'committee at the April meeting.']],
                ['Saying what is being waited for',
                 ['The one figure that would settle this is the household '
                  'count, due in March.',
                  'Operations will report the two competitor branch '
                  'volumes monthly if they become visible.']],
                ['Declining the pilot',
                 ['A pilot commits premises and two staff for a year in '
                  'order to answer a question March will answer.',
                  'I would rather bring you a thin paper than a '
                  'recommendation written to make the paper look '
                  'thicker.']]]),

 dict(title='A counter-argument stronger than the recommendation',
      tier='B',
      who=['Nour Tannous', 'Fadi Khadra'],
      point='Writing the other case at full strength sometimes shows the '
            'author that it is the better case. The honest response is to '
            'change the recommendation, and the hard part is that the '
            'paper is due on Thursday.',
      situation=['The author has written paragraph fifteen of paper 2032/7, '
                 'the paragraph that states the case for accepting the '
                 'mandate in the words its supporters would use. She has '
                 'written it properly, as the standard requires, and '
                 'having written it she thinks it is stronger than her own '
                 'three reasons.',
                 'She does not think it is stronger than all three: the '
                 'ownership point still stands. But she now thinks the '
                 'answer is a limited acceptance rather than a refusal, '
                 'which is what the head of treasury has been arguing for '
                 'three weeks and which she has twice described in '
                 'writing as commercially driven. The paper is due to the '
                 'committee on Thursday and the recommendation has been '
                 'circulated in draft to four people.'],
      facts=['She wrote the counter-argument properly and now finds it '
             'strong.',
             'She still regards the ownership point as sound.',
             'She now favours a limited acceptance rather than a '
             'refusal.',
             'That is what the head of treasury has argued for three '
             'weeks.',
             'She twice described his position in writing as commercially '
             'driven.',
             'The draft recommendation has gone to four people and the '
             'paper is due Thursday.'],
      question='What goes to the committee on Thursday, and what does she '
               'say to the head of treasury?',
      questions=['Write the sentence that changes the recommendation '
                 'without pretending it was always the recommendation.',
                 'Say why the three weeks of argument make this harder '
                 'than it should be, and whose problem that is.',
                 'Say in your own words what you would say to the '
                 'colleague whose position you have just adopted.'],
      how='In threes. Twelve minutes. One is the author, one is the head '
          'of treasury, and one holds the draft that went to four people '
          'and reads the original recommendation aloud whenever the new '
          'one is proposed.',
      ask='Say in your own words the sentence you would use to tell a '
          'colleague they were right.',
      words=['the counter-argument', 'the recommendation', 'the rationale',
             'to commit the bank'],
      icons=['balance', 'tick', 'openform', 'person'],
      language=[['Changing a recommendation in writing',
                 ['Having written paragraph fifteen, I have changed my '
                  'recommendation, and this draft replaces the one '
                  'circulated on Monday.',
                  'The three reasons stand. What I no longer accept is '
                  'that they require a refusal rather than a limit.']],
                ['Saying it to the colleague',
                 ['You have been right for three weeks and I have been '
                  'describing your position badly.',
                  'I would like your figures for a quarter of the volume, '
                  'and I would like them to go in under your name.']],
                ['Protecting the paper',
                 ['The paper is better for having changed and I would '
                  'rather say so than bury it.',
                  'The committee should see both versions of the '
                  'recommendation and the reason for the change.']]]),

 dict(title='A sentence that commits the bank further than its author '
            'meant',
      tier='B',
      who=['Ghassan Mourad', 'Mazen Dib'],
      point='A sentence that reads as a promise is a promise. Intention is '
            'not a defence, the remedy is not to argue about what was '
            'meant, and the question is what the bank does now that it is '
            'bound.',
      situation=['A letter went out six weeks ago, signed by a regional '
                 'manager within his authority, confirming a limit to a '
                 'customer. The paragraph he used was copied from a paper, '
                 'where it read: no further security will be required. In '
                 'the paper it was a recommendation about the present '
                 'position. In the letter it is an undertaking with no '
                 'boundary on it.',
                 'The customer has since borrowed twice as much, within '
                 'the limit, and has told a third party that the bank has '
                 'confirmed in writing that no security will ever be '
                 'required. Internal audit found the letter in a routine '
                 'sample. The regional manager says, correctly, that he '
                 'meant the present level and that the paper the sentence '
                 'came from said so two paragraphs earlier.'],
      facts=['The letter was signed within authority six weeks ago.',
             'The sentence was copied from a paper where it had a '
             'boundary.',
             'In the letter it has no boundary.',
             'The customer has since doubled its borrowing within the '
             'limit.',
             'The customer has told a third party the bank will never '
             'require security.',
             'The manager meant the present level and the paper said so '
             'earlier.'],
      question='What does the bank do about the letter, and what does it '
               'change so that this does not recur?',
      questions=['Write the one sentence the bank now writes to the '
                 'customer, and say what it does not try to do.',
                 'Say why arguing about what the author meant would make '
                 'the position worse.',
                 'Say in your own practice what would have caught this '
                 'sentence before the letter was signed.'],
      how='In threes. Eighteen minutes. One is the head of internal audit, '
          'one the regional manager, and one is the customer relationship '
          'officer who has to telephone the customer this afternoon and '
          'may interrupt to ask what they are allowed to say.',
      ask='Say the sentence you would write to the customer, and then say '
          'what it costs the bank to write it.',
      words=['to commit the bank', 'the implication', 'the appendix',
             'the position paper'],
      icons=['notepair', 'balance', 'cross', 'openform'],
      language=[['Accepting that the bank is bound',
                 ['The letter says what it says and we are bound by it '
                  'for the facility as it stands.',
                  'What the author meant is not available to us as a '
                  'defence and I am not going to argue it.']],
                ['Writing to the customer',
                 ['We are writing to confirm the position and to correct '
                  'something we should have made clearer.',
                  'We do not seek to withdraw the confirmation given on '
                  '14 May for the borrowing then outstanding.']],
                ['Changing what happens next',
                 ['A sentence copied from a paper into a letter loses the '
                  'paragraph that bounded it.',
                  'No paragraph goes from a paper into a letter without '
                  'somebody reading what it now commits us to.']]]),
],
review_intro='The last review of the book, and it reviews the book: one '
             'position, held on paper, with everything the nine units '
             'before it taught about saying exactly how far the bank has '
             'gone.',
review=[
 dict(title='The eight terms, in sentences you have not seen',
      skill='vocabulary', kind='gap',
      rubric='Write the missing term, and say why the nearest other term '
             'would have been wrong.',
      how='None of these sentences appeared earlier in the unit. Each '
          'term is used once.',
      example='What a reader may check but need not read is the '
              '____________ .  →  appendix',
      bank=['the position paper', 'the executive summary',
            'the recommendation', 'the rationale', 'the counter-argument',
            'the implication', 'the appendix', 'to commit the bank'],
      bank_head='The eight terms',
      pics=['openform', 'signcard', 'tick', 'balance'],
      pairs=[['A document that answers one question in the name of the '
              'institution is a ____________ .', 'position paper'],
             ['The half-page a reader could act on without the rest is '
              'the ____________ .', 'executive summary'],
             ['The sentence a committee can agree or refuse is the '
              '____________ .', 'recommendation'],
             ['The reasons, written where they cannot be voted on by '
              'accident, are the ____________ .', 'rationale'],
             ['The best case against you, in the words of those who hold '
              'it, is the ____________ .', 'counter-argument'],
             ['What the proposal will make harder, and what it will '
              'cost, is the ____________ .', 'implication'],
             ['What a reader may check but need not read in order to '
              'decide is the ____________ .', 'appendix'],
             ['To write a sentence a third party could later hold us to '
              'is to ____________ .', 'commit the bank']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the position paper', 'openform'),
           ('the executive summary', 'signcard'),
           ('the recommendation', 'tick'), ('the rationale', 'balance'),
           ('the counter-argument', 'notepair'),
           ('the implication', 'escalladder'), ('the appendix', 'desk'),
           ('to commit the bank', 'badge')], cols=4,
          note='Cover the words and say them from the pictures, with the '
               'article.'),
      fig_cap='Eight terms, eight pictures. The last book of the line '
              'ends where every document begins.'),

 dict(title='Bound, or not bound?', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the one '
             'that does not commit the bank, and say what the other one '
             'binds it to.',
      how='Your teacher reads each pair twice, at normal speed. Do not '
          'look at the page while you listen.',
      example='a) The fee will be waived for this transaction.   b) The '
              'fee would normally be waived in a case of this kind.  →  b',
      bank=['does not commit the bank', 'commits the bank'],
      bank_head='Which one',
      pics=['notepair', 'balance', 'calendar', 'cross'],
      pairs=[['a) The fee will be waived for this transaction.   b) The '
              'fee would normally be waived in a case of this kind.',
              'b'],
             ['a) We are willing to look at the tenor again in the '
              'autumn.   b) The tenor will be extended to five years in '
              'the autumn.', 'a'],
             ['a) The guarantee will be released on completion.   b) The '
              'guarantee may be released once the completion test is '
              'passed.', 'b'],
             ['a) This arrangement will continue for the foreseeable '
              'future.   b) This arrangement runs to 31 December and is '
              'reviewed in November.', 'b']],
      fig=F.contrast('WHAT BINDS AND WHAT DOES NOT',
          'binds the bank', ['the bank will reduce the limit by 31 March',
                            'we will increase the facility once audited',
                            'no further security will be required',
                            'pricing will be held at the current level'],
          'does not bind the bank',
          ['the bank would expect to review in September',
           'we are able to consider an increase once audited',
           'no further security is required at the present level',
           'pricing would be discussed at that stage'],
          'four sentences a third party can enforce',
          'four sentences that state an intention'),
      fig_cap='Eight sentences, four of them enforceable. The difference '
              'is one auxiliary and sometimes one phrase.'),

 dict(title='Which document can do what', skill='reading', kind='match',
      rubric='Match each sentence with the document it belongs in, and say '
             'why putting it in the wrong one is a fault rather than a '
             'style.',
      how='Read the eight lines in silence first, then match them. Two of '
          'the eight belong in no document at all.',
      bank=['a position paper',
            'a minute of the committee',
            'a letter to the counterparty',
            'a dissenting note',
            'a job aid at the counter',
            'a file note at page 1',
            'an appendix',
            'nowhere at all'],
      bank_head='Where it belongs',
      pics=['openform', 'signcard', 'desk', 'cross'],
      pairs=[['We recommend that the bank decline the mandate.',
              'a position paper'],
             ['It was resolved that the mandate be declined.',
              'a minute of the committee'],
             ['We confirm that the existing limit stands to the year '
              'end.', 'a letter to the counterparty'],
             ['I would recommend a limited acceptance instead, for these '
              'reasons.', 'a dissenting note'],
             ['If they have one document, open it and flag it for thirty '
              'days.', 'a job aid at the counter'],
             ['The whole case rests on the cement price above eleven '
              'thousand a tonne.', 'a file note at page 1'],
             ['The screening system change, costed, over three years.',
              'an appendix'],
             ['On balance it is felt that this may not be appropriate at '
              'this time.', 'nowhere at all']],
      fig=F.mini_table('THE DOCUMENTS OF THIS BOOK',
          ['The document', 'What it alone can do'],
          [['the letter', 'commit the bank to a third party'],
           ['the minute', 'record that a decision was taken'],
           ['the position paper', 'recommend, with the other case stated'],
           ['the dissenting note', 'disagree on the record, by name'],
           ['the job aid', 'tell a hand what to do, standing up'],
           ['the file note', 'tell a reader in 2031 what it rests on']],
          highlight=[0]),
      fig_cap='Six documents from six units. Each one can do something '
              'none of the others can.'),

 dict(title='Make it agreeable or refusable', skill='grammar',
      kind='short',
      rubric='Rewrite each sentence so that a committee could agree it or '
             'refuse it, and say what the original left the reader to do.',
      how='One sentence each, in writing. A verb somebody performs, a '
          'person where one is needed, a date where one is needed, and no '
          'on balance.',
      example='On balance it is felt the mandate may not be appropriate.  '
              '→  We recommend that the bank decline the mandate.',
      bank=['we recommend', 'it is argued', 'by', 'at the present level'],
      bank_head='Useful words',
      pics=['tick', 'balance', 'calendar', 'openform'],
      pairs=[['On balance it is felt that the mandate may not be '
              'appropriate at this time.',
              'We recommend that the bank decline the mandate'],
             ['Some colleagues have expressed a different view about the '
              'relationship.',
              'It is argued, with force, that declining loses nineteen '
              'years of relationship'],
             ['The limit will be looked at again in due course.',
              'The bank would expect to review the limit in September'],
             ['Security is not thought to be necessary.',
              'No further security is required at the present level of '
              'borrowing']],
      fig=F.step_sequence('FROM A FEELING TO A DECISION',
          ['find who is doing the recommending, and name them',
           'find the verb the bank would perform, and use it',
           'delete on balance, it is felt and at this time',
           'add the person who signs, if the sentence needs one',
           'add the date, if the sentence needs one',
           'add the boundary, if the sentence would otherwise bind too '
           'far',
           'read it back and ask whether it could be refused'],
          stop_points=[3, 7],
          note='The third step removes the words that make a sentence '
               'unrefusable. The seventh is the only test.'),
      fig_cap='Seven steps from a sentence nobody can vote on to one that '
              'can be agreed or refused.'),

 dict(title='The whole book, in four minutes', skill='speaking',
      rubric='Present one position paper in four minutes, taking one '
             'question from each of the nine units of this book.',
      how='Four minutes, then nine questions, one a unit: a letter, a '
          'questionnaire, a committee, a limit, an inspection, a board, '
          'the public, a long file, a branch. Your partner marks whether '
          'each answer used the habit that unit taught, and says why.',
      model=[['Nour', 'We recommend declining the mandate. Three reasons, '
                      'then the case against us.'],
             ['Samar', 'Unit 5: the inspection asks why you did not spot '
                       'the ownership gap in 2029.'],
             ['Nour', 'We accept that it was not spotted in 2029. While '
                      'the register was then unavailable, we would add '
                      'that we did not ask.'],
             ['Samar', 'Unit 7: a journalist asks whether the '
                       'counterparty did something wrong.'],
             ['Nour', 'We do not yet know, and I am not going to talk '
                      'about them. I will talk about what we require.'],
             ['Samar', 'Unit 8: the officer who holds this in 2038.'],
             ['Nour', 'Page 1 says the whole decision rests on the '
                      'ownership register, and where to look when it is '
                      'published.']],
      checklist=['The position was the first sentence.',
                 'The counter-argument was given at full strength, '
                 'unprompted.',
                 'The concession answer used while and we would add '
                 'that.',
                 'The public answer marked what is not yet known.',
                 'The file answer named the assumption and where it '
                 'lives.',
                 'Nothing I said committed the bank further than I '
                 'meant.'],
      fig=F.mini_table('NINE UNITS, NINE QUESTIONS',
          ['The unit', 'The habit it should produce'],
          [['1 and 2', 'say exactly what the letter undertakes'],
           ['3 and 4', 'say the quorum, the limit and the day'],
           ['5', 'concede the fact, not the conclusion'],
           ['6', 'the ask first and last, in the same words'],
           ['7', 'what is not yet known, in its own sentence'],
           ['8', 'the assumption, for a reader who cannot ask'],
           ['9', 'four points a hand can follow tomorrow']],
          highlight=[4]),
      fig_cap='Seven rows for nine units. Each habit should appear without '
              'being asked for.'),

 dict(title='One paper, one summary, one dissent', skill='writing',
      rubric='Write the three documents of this unit for one real question '
             'in your own institution: the two-page paper, the half-page '
             'summary, and the dissenting note of the colleague who '
             'disagrees.',
      how='Forty minutes. Write the paper, then the summary, then the '
          'dissent as the colleague would write it. Then exchange and mark '
          'each other on the dissent alone.',
      model=['PAPER. Question. Should the branch network take on the '
             'state pension payment contract? Recommendation. We '
             'recommend accepting it for two governorates only, for '
             'eighteen months, signed by the deputy general manager by 30 '
             'June. Reasons. First, the counter volume in those two '
             'governorates is within present staffing. Second, the '
             'contract carries a six-month notice on either side. Third, '
             'the pensioner population gives us the account base we have '
             'twice tried to buy. The case against, as its supporters '
             'state it: it is argued, with force, that two governorates '
             'is the cost of eleven without the revenue of eleven, and '
             'that the ministry will not renew a partial service. Those '
             'who hold this view include the regional manager, whose '
             'volume estimates have been right twice.',
             'SUMMARY. We recommend accepting the pension contract in two '
             'governorates for eighteen months. Three reasons: volume '
             'inside present staffing, a six-month notice, and an account '
             'base we have twice tried to buy. The cost is eleven extra '
             'counter hours a week and one supervisor. It is argued, with '
             'force, that a partial service will not be renewed. A '
             'decision is sought in May.',
             'DISSENT, from the regional manager. I would recommend '
             'accepting for all eleven governorates or declining '
             'entirely. My reasons are that the fixed cost of the '
             'contract falls on us whether we serve two governorates or '
             'eleven, and that the ministry has not renewed a partial '
             'service in the three cases I know of. I accept the volume '
             'figures in the paper and I accept that eleven governorates '
             'would need four more staff. I do not accept that eighteen '
             'months of a partial service leaves us better placed than '
             'not starting. I would change my view if the ministry '
             'confirmed in writing that a two-governorate service is '
             'renewable. I am not asking for a deferral, and I will '
             'implement whichever course is decided.'],
      checklist=['The paper states the other case in the words its '
                 'holders would use, and names them.',
                 'The summary could go to a board without the paper.',
                 'The summary carries a figure and a date.',
                 'The dissent proposes an alternative in one sentence.',
                 'The dissent says what it accepts, genuinely.',
                 'The dissent says it is not asking for a delay.'],
      fig=F.contrast('THE THREE DOCUMENTS, AND WHAT EACH IS FOR',
          'what each one does',
          ['the paper recommends, with the other case in it',
           'the summary lets somebody act without the paper',
           'the dissent disagrees on the record, by name',
           'together they show a question was properly decided'],
          'what none of them does',
          ['commit the bank to a third party',
           'record that a decision was taken',
           'tell a teller what to do on Monday',
           'settle anything by itself'],
          'three documents and one record',
          'four things that need a letter, a minute or a card'),
      fig_cap='Three documents about one question. The fourth row of the '
              'left column is the whole purpose of the exercise.'),
],
phrase_note='Four groups. The first two are the paper; the third is what '
            'binds the bank and the fourth is how to disagree with your '
            'own institution in writing.',
phrases=[['The shape of a paper',
          ['We recommend that the bank decline the mandate.',
           'The three reasons are at paragraphs 5 to 7.',
           'It is argued, with force, that this loses nineteen years.',
           'We concede the fourth point entirely.']],
         ['The summary, after the cut',
          ['A decision is sought at the September meeting.',
           'The cost is two officers and a screening change.',
           'The committee is asked to decide, and separately to '
           'ratify.']],
         ['What binds, and what does not',
          ['No further security is required at the present level of '
           'borrowing.',
           'The bank would expect to review this in September.',
           'We are able to consider an increase once the accounts are '
           'audited.']],
         ['Disagreeing in writing',
          ['I would recommend a limited acceptance instead.',
           'I accept the three reasons and not the conclusion drawn from '
           'them.',
           'I am not asking for a deferral and will implement whatever '
           'is decided.']]],
phrase_fig_title='THIRTEEN SENTENCES',
phrase_fig_cap='Thirteen sentences to end the book. The third group is the '
               'one a lawyer reads and the fourth is the one a colleague '
               'remembers.',

fluency=dict(title='The whole book in sixty seconds',
    rubric='Say the discipline of the book aloud: what a paper holds, '
           'where the counter-argument goes, the difference between '
           'recommending and committing, what belongs in a letter, a '
           'minute, a card and a file note, and what a dissent must say.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. Say why the counter-argument '
        'comes before the implications every time.',
    point='You can state the written discipline of an institution at the '
          'speed of a corridor conversation, which is where most of it is '
          'actually transmitted.',
    content=['A position paper answers one question: recommendation, '
             'rationale, the other case, the implications, and a summary '
             'written last.',
             'The counter-argument goes in at full strength and in the '
             'words its holders would use, or they will make it better '
             'than you did.',
             'A paper recommends, a minute records, a letter commits, and '
             'a sentence that reads as a promise is a promise.',
             'A boundary is not a hedge: at the present level says how '
             'far we have gone, and presently envisage says nothing.',
             'A card tells a hand what to do; a file note tells a reader '
             'in 2031 what the case rests on.',
             'A dissent names an alternative, says what it accepts, and '
             'says plainly that it is not asking for a delay.'],
    words=['the position paper', 'the executive summary',
           'the recommendation', 'the rationale', 'the counter-argument',
           'the implication', 'the appendix', 'to commit the bank'],
    icons=['openform', 'signcard', 'tick', 'balance'],
    ask='Which of the six lines fell out first when you had only sixty '
        'seconds, and why?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),
end_fig_title='ONE QUESTION, FROM A DESK TO AN ARCHIVE',
end_fig_steps=['the question, asked by somebody who needs an answer',
               'the paper: one position, three reasons, the other case at '
               'full strength',
               'the summary, written last and cut by half',
               'the dissent, by name, travelling with the paper',
               'the minute, recording what was decided and when',
               'the letter, which is the only one of these that binds the '
               'bank',
               'the archive copy, unaltered, for whoever asks in 2038'],
end_fig_cap='Seven documents from one question. Only the sixth binds the '
            'bank, and only the seventh survives everybody who wrote the '
            'others.',
end_fig_note='The institution that writes well is not the one with the '
             'best drafters. It is the one in which an officer who '
             'disagrees can say so on the record, and in which nobody '
             'commits the bank by accident.',
p10_ask='Which of the seven documents does your own institution produce '
        'least well, and what would the first change be?',
p10_recap=['A position paper answers one question: recommendation, '
           'rationale, the other case at full strength, the implications, '
           'and a summary written last and cut by half.',
           'A paper recommends, a minute records, and a letter commits. A '
           'boundary says how far the bank has gone; a hedge says '
           'nothing.',
           'A dissent names an alternative, concedes what it accepts, and '
           'says plainly that it is not asking for a delay. That is the '
           'end of the book, and the beginning of writing in the name of '
           'an institution.'],
)
