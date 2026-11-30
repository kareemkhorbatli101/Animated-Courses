# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=10,
level='B1.1',
allow=['topic', 'signpost', 'marker', 'examiner', 'conclusion',
       'paragraph'],
title='Answering a Short Examination Question',
strap='CEFR B1.1  ·  Grammar: structuring a short answer — state the '
      'point, support it, explain it, conclude  ·  A whole paragraph '
      'that answers exactly what was asked',
threads={'domain': ['the question', 'the answer', 'the point'],
         'function': ['stating the point', 'supporting it',
                      'concluding']},
can_do=['read a short examination question and see exactly what it '
        'asks',
        'write a one-paragraph answer that states a point first',
        'support the point with a reason or an example',
        'use signposting words: firstly, for example, in short',
        'answer the question that was asked, not the one you wish had '
        'been asked'],
recycles='The whole book. Unit 8’s passive, Unit 9’s process, and every '
         'reason, contrast and cause taught before them.',
prepares='Book 3, where the short written answer becomes the ward '
         'referral and the handover note.',

warm=['An examiner asks a short question. You know the topic well. Why '
      'is it still easy to lose marks?',
      'Think of a question you once answered badly, not from lack of '
      'knowledge. What went wrong?',
      'A good answer is not the longest one. What makes a short answer '
      'a strong answer?'],
warm_fig=F.mini_table('A ONE-PARAGRAPH ANSWER, FOUR MOVES',
    ['Move', 'What it does'],
    [['state', 'the point, in the first sentence'],
     ['support', 'a reason or an example'],
     ['explain', 'why the example proves the point'],
     ['conclude', 'the point again, in a few words'],
     ['check', 'does it answer the question asked?']],
    highlight=[0]),
warm_fig_cap='Five moves. The first and the last carry the point; the '
            'check keeps the whole answer honest.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE ANSWER',
    [('the question','speech'),('the answer','pen'),
     ('the point','tick'),('to support','counttriangle'),
     ('to conclude','send')], cols=5,
    note='Five words. You will plan and write a full exam answer with '
         'them by the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five moves of a one-paragraph answer: '
             'state, support, explain, conclude, and check.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud. Then come back to this page whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 10',
set_fig_cap='The eight terms you will be able to use by the end of this '
            'unit.',
set=[
 dict(term='the question', pos='noun', thread='domain',
      definition='what the examiner really asks you to do',
      example='Read the question twice before you write a word.',
      collocation='read the question  ·  the exam question', recycle=[10]),
 dict(term='the answer', pos='noun', thread='domain',
      definition='the paragraph you write in reply',
      example='A good answer fits the question like a key fits a '
              'lock.',
      collocation='a full answer  ·  the model answer', recycle=[10]),
 dict(term='the point', pos='noun', thread='domain',
      definition='the one main idea the answer makes',
      example='Every answer needs one clear point, stated first.',
      collocation='the main point  ·  make your point', recycle=[10]),
 dict(term='the example', pos='noun', thread='domain',
      definition='the real case that supports the point',
      example='One good example is worth three unclear sentences.',
      collocation='for example  ·  a clear example', recycle=[10]),
 dict(term='to state', pos='verb', thread='function',
      definition='to say the point plainly, at the start',
      example='State the point in the first sentence, not the last.',
      collocation='state the point  ·  clearly stated', recycle=[10]),
 dict(term='to support', pos='verb', thread='function',
      definition='to back the point with a reason or an example',
      example='Support every point; a point alone is just an '
              'opinion.',
      collocation='support the point  ·  well supported', recycle=[10]),
 dict(term='to explain', pos='verb', thread='function',
      definition='to say why the example proves the point',
      example='Explain the link; do not leave the reader to guess '
              'it.',
      collocation='explain why  ·  explain the link', recycle=[10]),
 dict(term='to conclude', pos='verb', thread='function',
      definition='to close by returning to the point, briefly',
      example='Conclude in one line; do not start a new idea.',
      collocation='to conclude  ·  in conclusion', recycle=[10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the topic', definition='the subject the question is '
      'about',
      example='Knowing the topic is not the same as answering the '
              'question.'),
 dict(term='the command word', definition='the verb that tells you '
      'what to do: describe, explain, compare',
      example='The command word decides the whole shape of your '
              'answer.'),
 dict(term='to signpost', definition='to guide the reader with words '
      'like firstly and in short',
      example='Signposting lets the examiner follow your answer at '
              'speed.'),
 dict(term='the marker', definition='the person who reads and scores '
      'your answer',
      example='Write for a tired marker reading answer after answer.'),
 dict(term='the mark scheme', definition='the list of what an answer '
      'must contain to score',
      example='The mark scheme rewards the point, the support, and '
              'the link.'),
 dict(term='to pad', definition='to fill with words that add no '
      'meaning',
      example='Padding wastes the time a real point would have '
              'taken.'),
 dict(term='relevant', definition='about the question really '
      'asked',
      example='A true sentence that is not relevant scores '
              'nothing.'),
 dict(term='concise', definition='short, with nothing wasted',
      example='A concise answer respects the marker’s time.'),
 dict(term='the rubric', definition='the instructions at the top of '
      'the paper',
      example='The rubric says how many questions to answer; read '
              'it first.'),
 dict(term='to the point', definition='straight to what matters, no '
      'wandering',
      example='An answer that is to the point is read with '
              'relief.'),
],

phrase_fig_title='WHAT YOU WRITE, AND WHEN',
phrase_fig_cap='Ten sentences. They build a one-paragraph answer that '
               'states a point, supports it, and concludes.',
phrases=[
 ('Stating the point',
  ['The main reason is that the second check catches errors.',
   'There are two main points, which I will take in turn.']),
 ('Supporting it',
  ['For example, a look-alike box is caught before it is '
   'released.',
   'This is shown clearly in the dispensing process.']),
 ('Explaining the link',
  ['This matters because the busy day is when errors rise.',
   'In other words, the check is worth most when it is hardest.']),
 ('Concluding',
  ['In short, the second check is the key safety step.',
   'To conclude, the point is not speed but safety.']),
],
phrase_note='State the point first. Support it with for example. Explain '
            'the link with because or this means. Conclude with in short '
            'or to conclude — and add no new idea.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the four-moves table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the question', 'what the examiner really asks you to '
          'do'),
         ('the point', 'the one main idea the answer makes'),
         ('the example', 'the real case that supports the point'),
         ('to state', 'to say the point plainly, at the start'),
         ('to support', 'to back the point with a reason or an '
          'example'),
         ('to conclude', 'to close by returning to the point, '
          'briefly')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='Read the question twice before you write a word.',
      how='The eight terms are on the preview page.',
      pairs=[('Read the ____________ twice before you write a '
              'word.', 'question'),
             ('A good ____________ fits the question like a key fits '
              'a lock.', 'answer'),
             ('Every answer needs one clear ____________, stated '
              'first.', 'point'),
             ('One good ____________ is worth three unclear '
              'sentences.', 'example'),
             ('____________ the point in the first sentence.', 'State'),
             ('____________ every point with a reason.', 'Support'),
             ('____________ why the example proves the point.', 'Explain'),
             ('____________ in one line; do not start a new idea.', 'Conclude')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='to state / to support / to explain / the point  —  '
              'the point is a thing, the others are actions',
      bank=['an action in the answer', 'a part of the answer', 'a '
            'person', 'a bad habit'],
      bank_head='The four groups these words fall into',
      pics=['tick', 'pen', 'person', 'cross'],
      pairs=[('to state / to support / to explain / the point', 'the point'),
             ('the question / the answer / the point / to conclude', 'to conclude'),
             ('the marker / the examiner / the mark scheme / to '
              'support', 'to support'),
             ('to pad / to go on / to repeat / to the point', 'to the point'),
             ('firstly / for example / in short / the topic', 'the topic')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='read the question',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('read the ____________', 'question'),
             ('the main ____________', 'point'),
             ('for ____________', 'example'),
             ('support the ____________', 'point'),
             ('in ____________', 'conclusion'),
             ('to the ____________', 'point')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='State the point.  (The main reason is that the second '
              'check catches errors.)',
      how='Use the sentences from the preview page. Then answer one '
          'short question from your own study in the same way.',
      pairs=[('State the point.',
              'The main reason is that the second check catches '
              'errors.'),
             ('Support it.',
              'For example, a look-alike box is caught before '
              'release.'),
             ('Explain the link.',
              'This matters because errors rise on a busy day.'),
             ('Conclude.',
              'In short, the second check is the key safety step.'),
             ('Say what to do first.',
              'Read the question twice before you write.'),
             ('Say what to avoid.',
              'Do not pad; answer the question that was asked.')]),
],

g_point='structuring a short answer: state the point, support it, '
        'explain it, conclude',
g_source='the ordered answer sentences on the preview page',
g_rule=['State the point in the first sentence: the main reason is '
        'that…',
        'Support it with an example, starting with for example or such as.',
        'Explain the link with because, this means, or this matters '
        'because.',
        'Conclude by returning to the point, starting with in short or to '
        'conclude.',
        'Signpost the moves — firstly, for example, in short — so the '
        'marker follows at speed, and add no new idea at the end.'],
g_mnemonic_title='FOUR MOVES OF A SHORT ANSWER',
g_mnemonic=[('the main reason is…', 'state the point first',
             'The main reason is the second check.', 'tick'),
            ('for example…', 'support with a real case',
             'For example, a look-alike is caught.', 'counttriangle'),
            ('this matters because…', 'explain the link',
             'This matters because errors rise.', 'speech'),
            ('in short…', 'conclude, no new idea',
             'In short, the check keeps patients safe.', 'send')],
g_mnemonic_cap='State, support, explain, conclude: four signposted '
               'moves make a short answer the marker can follow.',
g_mnemonic_note='If you only learn one thing, learn to state the point '
                'first. A marker should know your answer from the first '
                'sentence.',
g_fig=('TWO WAYS TO ANSWER', 'NO SHAPE',
       ['Well, there are many things.',
        'The check is important and so is speed.',
        'It depends on the day, really.',
        'So that is my answer, I think.'],
       'STATE, SUPPORT, EXPLAIN, CONCLUDE',
       ['The main reason is the second check.',
        'For example, a look-alike is caught before release.',
        'This matters because errors rise when it is busy.',
        'In short, the check is the key safety step.'],
       'a topic circled, never answered',
       'a point stated, supported, and closed'),
g_fig_cap='The left answer knows the topic but never makes a point. The '
          'right answer states one and proves it.',
g_tasks=[
 dict(kind='gap', rubric='Write the signposting words that fit.',
      example='____________, the main reason is the second check. '
              '(stating the point)  →  Firstly',
      pairs=[('____________, a look-alike is caught before release. '
              '(giving an example)', 'For example'),
             ('This matters ____________ errors rise when it is '
              'busy. (the link)', 'because'),
             ('____________, the check is the key safety step. '
              '(concluding)', 'In short'),
             ('There are two points, ____________ I will take in '
              'turn. (signposting)', 'which'),
             ('The check is slow; ____________, it is worth the '
              'minutes. (contrast)', 'however'),
             ('____________ other words, the check matters most '
              'when hardest. (restating)', 'In')]),
 dict(kind='short', rubric='Turn the plain point into a stated, '
                           'supported sentence.',
      example='The second check is important.  →  The main reason '
              'the process is safe is the second check, which '
              'catches errors before release.',
      pairs=[('The second check is important.',
              'The main reason the process is safe is the second '
              'check, which catches errors before release.'),
             ('The passive is used in reports.',
              'Reports use the passive because they must be true '
              'whoever is on shift.'),
             ('Near misses should be written down.',
              'Near misses are written down because they are a free '
              'lesson with no harm done.'),
             ('A summary should be short.',
              'A summary is short because only a page that is read '
              'can be acted on.'),
             ('Look-alikes are dangerous.',
              'Look-alikes are dangerous because their names are '
              'easy to confuse under pressure.'),
             ('The gate must not move.',
              'The gate must not move because a check dropped under '
              'pressure was never a gate.')]),
 dict(kind='short', rubric='Read the command word and say what the '
                           'answer must do.',
      example='“Describe the dispensing process.”  (give the steps '
              'in order)',
      pairs=[('“Describe the dispensing process.”',
              'give the steps in order, in the passive'),
             ('“Explain why the second check matters.”',
              'give the reason, not just the fact'),
             ('“Compare a near miss and a real mistake.”',
              'say what is the same and what is different'),
             ('“State the purpose of the written record.”',
              'say what it is for, in one clear point'),
             ('“Give an example of a look-alike error.”',
              'name one real case, briefly'),
             ('“Outline the four features of a process.”',
              'list them, each in a few words')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the '
                         'right word.',
      example='The main reason are the second check.  →  is',
      pairs=[('The main reason are the second check.', 'is'),
             ('For sample, a look-alike is caught.', 'example'),
             ('This matters although errors rise when busy.', 'because'),
             ('In shortly, the check is the key step.', 'short'),
             ('State the point in the last sentence.', 'first'),
             ('Conclude by starting a new idea.', 'returning')]),
],

listen_intro='Three recordings. The first is a short lecture; the other '
             'two are workplace talk. Do the task before you listen, '
             'then the task while you listen, then the task after. The '
             'transcripts are at the back of this book, but do not read '
             'them first.',
listening=[
 dict(title='How a short answer is built', genre='lecture extract',
      what='Dr Ricci explaining the four moves of a '
           'one-paragraph answer',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('L', 'Most lost marks are not from not '
                        'knowing. They are from not answering.'),
                  ('R', 'You can know the topic and still miss '
                        'the question?'),
                  ('L', 'Easily. You write about the topic, not '
                        'the question asked.'),
                  ('R', 'So what is the fix?'),
                  ('L', 'State a point first. Then support, '
                        'explain, conclude.'),
                  ('R', 'Four moves, and the point comes first.')],
      conv_note='Six turns: why marks are lost, and the four moves '
                'that save them.',
      conv_cap='The gap between knowing a topic and answering a '
               'question, in one exchange.',
      fig=F.step_sequence('A SHORT ANSWER, FOUR MOVES',
            ['State: the point, in the first sentence.',
             'Support: a reason or an example.',
             'Explain: why the example proves the point.',
             'Conclude: the point again, briefly, with no new '
             'idea.'],
            note='Four moves. Listen for the one that new writers '
                 'always leave out.'),
      fig_cap='The shape of a one-paragraph answer, before you '
              'hear it.',
      script=[('Lina', 'You said most lost marks are not about '
               'knowledge. That surprised me.'),
              ('Dr Ricci', 'It surprises everyone. A student '
               'revises hard, knows the topic, and still loses '
               'marks. Why?'),
              ('Lina', 'Because they do not know it well '
               'enough?'),
              ('Dr Ricci', 'No. Because they answer the topic, '
               'not the question. The question says “explain why”, '
               'and they write everything they know about the '
               'subject.'),
              ('Lina', 'Which is not the same thing.'),
              ('Dr Ricci', 'Not at all. The marker is not asking '
               'what you know. They are asking one specific thing, '
               'and they want that thing, clearly, first.'),
              ('Lina', 'So where do you start?'),
              ('Dr Ricci', 'With the point. The first sentence '
               'states it: the main reason is the second check. '
               'Now the marker knows your answer before they read '
               'the rest.'),
              ('Lina', 'And then you prove it.'),
              ('Dr Ricci', 'Then you support it. For example — a '
               'real case. A look-alike box, caught before '
               'release. Not a general claim; one real '
               'example.'),
              ('Lina', 'Is the example enough on its own?'),
              ('Dr Ricci', 'No, and this is the move people skip. '
               'You must explain the link. Why does that example '
               'prove the point? Because the busy day is when '
               'errors rise. Say it; do not make the marker guess '
               'it.'),
              ('Lina', 'And then you stop?'),
              ('Dr Ricci', 'Then you conclude, in one line, '
               'returning to the point. In short, the check is the '
               'key safety step. No new idea at the end — that is '
               'the other common mistake.'),
              ('Lina', 'State, support, explain, conclude.'),
              ('Dr Ricci', 'Four moves, and the point comes '
               'first. Learn that shape and you will never again '
               'write a page that circles a topic and never lands '
               'on an answer.'),
              ('Lina', 'So the shape is worth as much as the '
               'knowledge.'),
              ('Dr Ricci', 'The knowledge gets you into the room. '
               'The shape is what lets the marker see it. Both, or '
               'the marks do not come.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose why marks are lost.',
          how='Use the four-moves figure. Decide, then listen.',
          example='Most marks are lost because students   a) do '
                  'not know   b) do not answer the question   c) '
                  'write too little.   Answer: b',
          bank=['knowing the topic', 'answering the question',
                'the point', 'the link'],
          bank_head='The four ideas of the lecture',
          pics=['book', 'tick', 'speech', 'send'],
          pairs=[('Most marks are lost from   a) not knowing   b) '
                  'not answering the question   c) bad spelling', 'b'),
                 ('The point should come   a) first   b) last   c) '
                  'never', 'a'),
                 ('The move people skip is   a) stating   b) '
                  'explaining the link   c) concluding', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Most lost marks are not about knowledge.',
               pairs=[('They answer the topic, not the '
                       '____________.', 'question'),
                      ('The first sentence ____________ the '
                       'point.', 'states'),
                      ('Then you ____________ it, with a real '
                       'case.', 'support'),
                      ('You must explain the ____________.', 'link'),
                      ('Then you conclude, with no new '
                       '____________.', 'idea'),
                      ('The knowledge gets you into the '
                       '____________.', 'room')])},
      post=dict(kind='short', rubric='Answer in a sentence.',
               example='Why are marks lost even when the student '
                       'knows the topic?  (they answer the topic, '
                       'not the question)',
               pairs=[('Why are marks lost when the student knows '
                       'the topic?',
                       'they answer the topic, not the question '
                       'asked'),
                      ('Where should the point come?',
                       'in the first sentence'),
                      ('What is the move people skip?',
                       'explaining the link between example and '
                       'point'),
                      ('What should the conclusion not contain?',
                       'a new idea'),
                      ('Why is the shape worth as much as the '
                       'knowledge?',
                       'it lets the marker see what the student '
                       'knows')])),
 dict(title='Marking a weak answer and a strong one',
      genre='tutorial dialogue',
      what='Marcus showing Petra two answers to the same '
           'question, and why one scores',
      speakers=['Marcus Oyelaran', 'Petra Horakova'],
      conv_lines=[('L', 'Same question, two answers. One scores, '
                        'one does not.'),
                  ('R', 'They look about the same length.'),
                  ('L', 'Length is not the point. Read the first '
                        'sentence of each.'),
                  ('R', 'One states a point. One just names the '
                        'topic.'),
                  ('L', 'That is the whole difference, in one '
                        'line.'),
                  ('R', 'So the marker knows by sentence one.')],
      conv_cap='Two answers of equal length, split by their first '
               'sentence.',
      fig=F.contrast('TWO ANSWERS, ONE QUESTION',
            'THE WEAK ANSWER', ['Opens by naming the topic.',
                                'Lists everything known.',
                                'No clear point.',
                                'The marker hunts for an '
                                'answer.'],
            'THE STRONG ANSWER', ['Opens by stating the point.',
                                  'Gives one example.',
                                  'Explains the link.',
                                  'The marker sees the answer at '
                                  'once.'],
            'knowledge on display', 'a question answered'),
      fig_cap='Same length, same knowledge. Only the strong answer '
              'makes a point the marker can score.',
      script=[('Marcus', 'Two answers to the same question: '
               '“Explain why the second check matters.” Both from '
               'students who know the material.'),
              ('Petra', 'And one scores much higher.'),
              ('Marcus', 'Nearly full marks against nearly none. '
               'Read the first answer’s opening.'),
              ('Petra', '“The second check is a part of the '
               'dispensing process, which has several stages…”'),
              ('Marcus', 'Stop there. What has that sentence '
               'done?'),
              ('Petra', 'Named the topic. Not answered anything '
               'yet.'),
              ('Marcus', 'And it never does. It describes the '
               'whole process, accurately, and never says why the '
               'check matters.'),
              ('Petra', 'It answers a question that was not '
               'asked.'),
              ('Marcus', 'Exactly. Now the strong answer’s '
               'opening.'),
              ('Petra', '“The second check matters because it '
               'catches errors the first check misses.”'),
              ('Marcus', 'One sentence. What has it done?'),
              ('Petra', 'Stated the point, and answered the '
               'question. Already.'),
              ('Marcus', 'And it is downhill from there, in the '
               'good sense. An example, the link, a conclusion.'),
              ('Petra', 'So the first answer knew more, almost.'),
              ('Marcus', 'Possibly. But the marker cannot score '
               'what they cannot find. The strong answer hands '
               'them the point.'),
              ('Petra', 'Write for the marker, not for '
               'yourself.'),
              ('Marcus', 'Write for a tired marker reading answer after answer. Make the point easy to find, and '
               'they will find it.'),
              ('Petra', 'So the weak student is not less clever.'),
              ('Marcus', 'Often cleverer. But the exam does not '
               'reward cleverness; it rewards a clear answer.'),
              ('Petra', 'And the clear answer starts with the '
               'point.'),
              ('Marcus', 'With the point, stated first. '
               'Everything after it is support.'),
              ('Petra', 'I used to think length was safety.'),
              ('Marcus', 'A long answer feels safe and scores '
               'badly. A short, aimed one feels unsafe and scores '
               'well.'),
              ('Petra', 'So I should trust the point, not the '
               'page.'),
              ('Marcus', 'Trust the point. One good sentence the '
               'marker can find beats a page they have to search.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what splits the two '
                 'answers.',
          how='Use the two-answers figure. Decide, then listen.',
          example='The answers differ most in   a) length   b) '
                  'their first sentence   c) handwriting.   Answer: '
                  'b',
          bank=['the first sentence', 'the length', 'the point',
                'the marker'],
          bank_head='The four ideas of the tutorial',
          pics=['pen', 'counttriangle', 'tick', 'person'],
          pairs=[('The weak answer opens by   a) stating a point   '
                  'b) naming the topic   c) concluding', 'b'),
                 ('The strong answer states its point in sentence   '
                  'a) one   b) five   c) none', 'a'),
                 ('The marker can score only what they can   a) '
                  'find   b) guess   c) remember', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Two answers to the same question.',
               pairs=[('The weak answer named the '
                       '____________.', 'topic'),
                      ('It answers a question that was not '
                       '____________.', 'asked'),
                      ('The strong answer ____________ the point '
                       'first.', 'states'),
                      ('The marker cannot score what they cannot '
                       '____________.', 'find'),
                      ('Write for a tired ____________.', 'marker'),
                      ('Make the point easy to '
                       '____________.', 'find')])},
      post=dict(kind='short', rubric='Answer in a sentence.',
               example='What does the weak answer do in its first '
                       'sentence?  (names the topic)',
               pairs=[('What does the weak answer do first?',
                       'names the topic without making a point'),
                      ('What is wrong with describing the whole '
                       'process?',
                       'it answers a question that was not asked'),
                      ('What does the strong answer do in sentence '
                       'one?',
                       'states the point and answers the '
                       'question'),
                      ('Why does the strong answer score?',
                       'the marker can find the point'),
                      ('Who should you write for?',
                       'a tired marker on their hundredth '
                       'answer')])),
 dict(title='The question behind the question', genre='study '
            'discussion',
      what='Lina and Marcus on reading the command word and '
           'answering exactly what is asked',
      speakers=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'Two questions can share a topic and want '
                        'opposite things.'),
                  ('R', 'Because of the command word.'),
                  ('L', 'Describe wants steps. Explain wants '
                        'reasons.'),
                  ('R', 'And compare wants both sides.'),
                  ('L', 'Answer the command word, or lose the '
                        'marks.'),
                  ('R', 'However much you write.')],
      conv_cap='The command word, and why it decides the whole '
               'answer.',
      fig=F.mini_table('THE COMMAND WORD DECIDES THE ANSWER',
            ['Command word', 'What the answer must do'],
            [['describe', 'give the steps or features, in order'],
             ['explain', 'give the reasons why'],
             ['compare', 'say what is same and different'],
             ['state', 'give the one point, briefly'],
             ['evaluate', 'weigh both sides, then judge']],
            highlight=[1]),
      fig_cap='Five command words, five different answers. The '
              'topic may be the same; the task is not.',
      script=[('Lina', 'Here is what took me longest to learn. '
               'Two questions, same topic, can want opposite '
               'answers.'),
              ('Marcus', 'Because of one word.'),
              ('Lina', 'The command word. The verb at the start: '
               'describe, explain, compare.'),
              ('Marcus', 'Give me the difference.'),
              ('Lina', '“Describe the second check” wants the '
               'steps: who, when, what is signed.'),
              ('Marcus', 'And “explain the second check”?'),
              ('Lina', 'Wants the reasons. Why it exists, why a '
               'different person, why it holds on a busy day.'),
              ('Marcus', 'Same topic. Opposite answer.'),
              ('Lina', 'Opposite. Write the steps for an “explain” '
               'question and you score almost nothing, however '
               'correct the steps.'),
              ('Marcus', 'Because they are not what was asked.'),
              ('Lina', 'Right. And “compare” wants both sides, '
               'held against each other. Describe one and you have '
               'answered half.'),
              ('Marcus', 'So the first thing you read is the '
               'command word.'),
              ('Lina', 'The first thing, and the thing you keep '
               'checking against. Every sentence, ask: is this '
               'what the command word asked for?'),
              ('Marcus', 'And if it is not?'),
              ('Lina', 'Cut it, however true it is. A true '
               'sentence that does not answer the question scores '
               'nothing and costs time.'),
              ('Marcus', 'The hardest marks to earn are the ones '
               'you throw away writing the wrong thing well.'),
              ('Marcus', 'And this is the last thing the course '
               'leaves us with.'),
              ('Lina', 'It is. Everything we have learned is the '
               'same move, in different clothes.'),
              ('Marcus', 'Read the report, describe the process, '
               'write the near miss.'),
              ('Lina', 'And now answer the question. Every one is '
               'about hearing what a reader needs.'),
              ('Marcus', 'And giving them that, with nothing in '
               'the way.'),
              ('Lina', 'That is the whole lesson. Know the topic, '
               'read the command word, and answer exactly what was '
               'asked.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what decides the '
                 'answer.',
          how='Use the command-word table. Decide, then listen.',
          example='Two questions on one topic can differ by   a) '
                  'length   b) the command word   c) nothing.   '
                  'Answer: b',
          bank=['the topic', 'the command word', 'describe',
                'explain'],
          bank_head='The four ideas of the discussion',
          pics=['book', 'tick', 'counttriangle', 'speech'],
          pairs=[('“Describe” wants   a) reasons   b) steps   c) '
                  'both sides', 'b'),
                 ('“Explain” wants   a) steps   b) reasons   c) a '
                  'list', 'b'),
                 ('A true sentence that is not relevant scores   a) '
                  'full marks   b) nothing   c) half', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Two questions, same topic, opposite '
                       'answers.',
               pairs=[('The ____________ word is the verb at the '
                       'start.', 'command'),
                      ('“Describe” wants the ____________.', 'steps'),
                      ('“Explain” wants the ____________.', 'reasons'),
                      ('“Compare” wants both ____________.', 'sides'),
                      ('A true sentence that does not answer scores '
                       '____________.', 'nothing'),
                      ('Answer exactly what was '
                       '____________.', 'asked')])},
      post=dict(kind='short', rubric='Answer in a sentence.',
               example='What is the command word?  (the verb that '
                       'says what to do)',
               pairs=[('What is the command word?',
                       'the verb that tells you what the answer '
                       'must do'),
                      ('What does “describe” want?',
                       'the steps or features, in order'),
                      ('What does “explain” want?',
                       'the reasons why'),
                      ('What happens if you give steps for an '
                       '“explain” question?',
                       'you score almost nothing, however correct'),
                      ('What should you cut, however true?',
                       'a sentence that does not answer the '
                       'question')])),
],

speaking=[
 dict(title='The answer, planned out loud', genre='scripted model',
      rubric='Plan a one-paragraph answer out loud: state the '
             'point, support it, explain it, conclude.',
      how='Work in pairs. Read the model twice. Then close the book '
          'and, in your own words, plan an answer to a question of '
          'your own.',
      model=[('You', 'The point: the second check catches errors '
              'the first misses.'),
             ('You', 'The support: for example, a look-alike box, '
              'caught before release.'),
             ('You', 'The link: this matters because errors rise '
              'on a busy day.'),
             ('You', 'The conclusion: in short, it is the key '
              'safety step.'),
             ('You', 'And the check: yes, that answers “explain '
              'why”.')],
      conv=['Marcus Oyelaran', 'Petra Horakova'],
      conv_lines=[('L', 'State the point first: the second check '
                        'catches errors.'),
                  ('R', 'And the support?'),
                  ('L', 'For example, a look-alike, caught before '
                        'release.'),
                  ('R', 'Then the link, then the conclusion.')],
      frame=[['Change this', 'To this'],
             ['the second check', 'the point in your question'],
             ['a look-alike box', 'your own example'],
             ['errors rise on a busy day', 'your own link'],
             ['the key safety step', 'your own conclusion']],
      fig=F.phrase_box('THE ANSWER, IN FOUR SPOKEN MOVES', [
          ('State', ['The main reason is the second check.']),
          ('Support', ['For example, a look-alike is caught.']),
          ('Explain', ['This matters because errors rise when '
                       'busy.']),
          ('Conclude', ['In short, it is the key safety step.'])]),
      fig_cap='A whole answer planned in four spoken moves, ending '
              'with the check.',
      checklist=['the point was stated first',
                 'the support was one real example',
                 'the link was explained, not assumed',
                 'the conclusion added no new idea']),
 dict(title='The topic answer, made an answer', genre='register '
            'shift',
      rubric='A partner gives a topic answer that never makes a '
             'point. Turn it into a real answer.',
      how='Your partner talks about the topic for a minute. You '
          'give back a four-move answer to the question. Then '
          'swap.',
      model=[('Partner', 'Well, the process has many stages, '
              'receiving, checking…'),
             ('You', 'The point: the second check is what makes '
              'it safe.'),
             ('You', 'For example, a look-alike caught before '
              'release.'),
             ('You', 'This matters because the busy day is the '
              'dangerous one.'),
             ('You', 'In short, the check, not the speed, keeps '
              'patients safe.')],
      frame=[['Change this', 'To this'],
             ['the process has many stages', 'state one clear '
              'point'],
             ['listing everything', 'one example, explained'],
             ['no link', 'this matters because…'],
             ['no ending', 'in short, the point again']],
      fig=F.contrast('A TOPIC ANSWER, OR A REAL ONE',
            'THE TOPIC ANSWER', ['The process has many stages.',
                                 'There is a lot to say.',
                                 'It is all important.',
                                 'So, that is the process.'],
            'THE REAL ANSWER', ['The point is the second check.',
                                'For example, a look-alike '
                                'caught.',
                                'This matters because errors '
                                'rise.',
                                'In short, the key safety '
                                'step.'],
            'circles the topic', 'answers the question'),
      fig_cap='The topic answer displays knowledge. The real answer '
              'spends it on the question asked.',
      checklist=['a single point replaced the topic tour',
                 'one example supported it',
                 'the link was made explicit',
                 'it ended on the point, not a new one']),
 dict(title='Reading the command word, from cards', genre='role-play '
            'with a task',
      rubric='Take a question on a card, name its command word, and '
             'say what the answer must do.',
      how='Student A reads the question; Student B names the '
          'command word and the shape of the answer. Then swap '
          'cards.',
      model=[('You', '“Explain why near misses are written '
              'down.”'),
             ('Reader', 'Command word: explain. It wants '
              'reasons.'),
             ('You', 'So I state the reason, then support and '
              'explain it.'),
             ('Reader', 'Not the steps — the why.'),
             ('You', '“Describe the dispensing process” would be '
              'different.'),
             ('Reader', 'That one wants the steps, in order.')],
      conv=['Lina Petrova', 'Petra Horakova'],
      conv_lines=[('L', '“Compare a near miss and a mistake.”'),
                  ('R', 'Command word: compare. Both sides.'),
                  ('L', 'Same and different, held together.'),
                  ('R', 'Not just one of them.')],
      cards=[dict(who='Question card 1', brief='“Explain why the '
                  'second check is done by a different person.” '
                  'Command word: explain — give the reasons, not '
                  'the steps; state the main reason first, then '
                  'support and explain it.'),
             dict(who='Question card 2', brief='“Describe the '
                  'parts of a laboratory report.” Command word: '
                  'describe — give the parts in order, briefly, '
                  'without arguing why; one clear point per '
                  'part.')],
      fig=F.step_sequence('FROM COMMAND WORD TO ANSWER',
            ['Read the command word first.',
             'Decide what it wants: steps, reasons, or both.',
             'State a point that fits the command word.',
             'Support and explain, on that track only.',
             'Check: does every sentence answer it?'],
            stop_points=[0],
            note='The marked move is reading the command word. '
                 'Skip it, and a correct answer can still be the '
                 'wrong one.'),
      fig_cap='Five moves from question to answer. The first — the '
              'command word — decides the other four.',
      checklist=['the command word was named',
                 'the shape of the answer matched it',
                 'the point fit the command word',
                 'irrelevant steps or reasons were ruled out']),
],

reading=[
 dict(title='Why marks are lost by people who know the answer',
      genre='textbook extract',
      fig=F.mini_table('KNOWING AGAINST ANSWERING',
            ['Knowing the topic', 'Answering the question'],
            [['revise the subject', 'read the command word'],
             ['write all you know', 'make one clear point'],
             ['hope it is in there', 'state it in sentence one'],
             ['the marker hunts', 'the marker finds it'],
             ['a page, unscored', 'a paragraph, scored']],
            highlight=[1]),
      fig_cap='Knowing a topic and answering a question are '
              'different skills. The exam scores the second, not '
              'the first.',
      pre=dict(rubric='Look at the two columns. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['What does answering the question need that '
                      'knowing the topic does not?',
                      'Why can a full page score less than a '
                      'paragraph?']),
      text=[
       'Every teacher of examinations meets the same problem. A '
       'student revises hard, clearly knows the subject, writes a '
       'full and fluent page in the exam — and loses marks. It is '
       'tempting to tell them to study more, but study is not the '
       'problem. They know enough. What they have not learned is a '
       'second skill, separate from knowledge and just as '
       'teachable: how to answer the exact question that was '
       'asked.',
       'The trouble begins with a quiet mix-up between the topic and the question. A question has a topic — the '
       'second check, the passive voice, the dispensing process — '
       'and it is easy to think that the topic is what you are '
       'being asked about. It is not. The topic is only the '
       'subject area. The question is a specific task set within '
       'it, and the task is nearly always narrower, and sharper, '
       'than the whole topic. “Explain why the second check '
       'matters” is not an invitation to write everything you '
       'know about checking. It is a request for reasons, and for '
       'nothing else.',
       'This is why a student who writes all they know scores so '
       'poorly against one who writes far less. The first student '
       'empties the whole topic onto the page, correct and '
       'complete, and somewhere inside it the answer to the '
       'real question may well be hiding. But the marker is not '
       'paid to hunt. They have a mark scheme that rewards '
       'specific things — the point, the reason, the example, the '
       'link — and if those things are buried in a page of true '
       'but unasked material, they may not be found, and what is '
       'not found cannot be scored.',
       'The second student does the opposite. They read the '
       'command word, decide exactly what the question wants, and '
       'give it, plainly and first. The point is stated in the '
       'opening sentence, so the marker knows the answer before '
       'they reach the second line. The rest supports it: an '
       'example, the link, a short conclusion. Nothing is on the '
       'page that does not earn its place. The paragraph is '
       'shorter than the first student’s page, and it scores far '
       'more, because every sentence answers the question.',
       'None of this means knowledge does not matter. It matters '
       'completely — you cannot make a point you do not '
       'understand, or support it with an example you do not '
       'know. Knowledge is what gets you into the room. But it is '
       'not, by itself, enough to score, because the exam cannot '
       'read your mind. It can only read your paragraph, and the '
       'paragraph has to carry the knowledge to the marker in a '
       'shape they can see and credit.',
       'It helps to see this as a kindness, not a trap. The '
       'marker is not trying to catch you out. They are a reader '
       'with limited time and a fixed list of what the question '
       'wants, and they are hoping you will make their job easy. '
       'When you state your point in the first sentence, you are '
       'not performing; you are handing the reader exactly what '
       'they came for, at the top, where they cannot miss it. '
       'When you cut a true but unasked sentence, you are not '
       'hiding knowledge; you are clearing the path to the thing '
       'that scores. Every move in a good answer is really a move '
       'to respect the reader’s time. That is why the same '
       'student who writes a buried, full page out of '
       'eagerness can, with no more knowledge, write a short '
       'scoring paragraph out of discipline. The knowledge did '
       'not change. The care for the reader did.',
       'So the lesson of this unit sits beside everything the '
       'book has taught. You have learned to read a report, '
       'describe a process, write a near miss and sum up a week. '
       'This last skill is the one that lets an examiner see all '
       'of it: read the command word, state a point, support it, '
       'and stop. Answer the question that was asked — not the '
       'one you revised for, and not the whole topic it came '
       'from — and the marks that your knowledge has earned will '
       'finally reach the page.'],
      source=('Exam performance depends on answering the specific '
              'question, not displaying topic knowledge.',
              'Common study-skills guidance, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a short '
                                            'sentence.',
               example='What second skill do students lack?  (how '
                       'to answer the exact question asked)',
               pairs=[('What second skill do many students lack?',
                       'how to answer the exact question asked'),
                      ('What is the difference between a topic and '
                       'a question?',
                       'the topic is the subject; the question is a '
                       'narrower task in it'),
                      ('Why does writing all you know score '
                       'poorly?',
                       'the answer is buried, and the marker will '
                       'not hunt'),
                      ('What does the second student do first?',
                       'read the command word and state the point'),
                      ('Why does knowledge alone not score?',
                       'the exam can read only the paragraph, not '
                       'your mind'),
                      ('What is the lesson beside the rest of the '
                       'book?',
                       'answer the question asked, so your '
                       'knowledge reaches the page')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a sentence.',
               example='Why state the point first?  (the marker '
                       'knows the answer at once)',
               pairs=[('Why is answering a separate skill from '
                       'knowing?',
                       'you can know a topic and still not answer '
                       'the task'),
                      ('Why does the marker not hunt for the '
                       'answer?',
                       'they score against a scheme, not search a '
                       'page'),
                      ('Why does a shorter paragraph score more?',
                       'every sentence answers the question'),
                      ('Why must the paragraph carry the '
                       'knowledge?',
                       'the exam reads the page, not the mind')])),
 dict(title='One question, answered two ways', genre='annotated '
            'answers',
      fig=F.contrast('THE SAME QUESTION, TWO ANSWERS',
            'THE TOPIC ANSWER', ['Opens: “The second check is '
                                 'part of a process…”',
                                 'Describes every stage.',
                                 'Never says why it matters.',
                                 'Correct, complete, unscored.'],
            'THE REAL ANSWER', ['Opens: “It matters because it '
                                'catches errors.”',
                                'Gives one example.',
                                'Explains the link.',
                                'Short, pointed, scored.'],
            'answers the topic', 'answers the question'),
      fig_cap='The same question and the same knowledge, answered '
              'two ways. Only one makes a point the marker can '
              'score.',
      pre=dict(rubric='Look at the two answers. Find three things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['which answer states a point first',
                      'which answer explains the link',
                      'which answer could score the mark scheme']),
      text=[
       'Here is one examination question, answered twice: '
       '“Explain why the second check in dispensing is done by a '
       'different person.” Both answers come from students who '
       'know the process well. One scores almost full marks; the '
       'other almost none. The difference is worth studying line '
       'by line, because it is the difference the whole unit is '
       'about.',
       'The topic answer opens like this: “The second check is '
       'part of the dispensing process, which has several stages: '
       'the prescription is received, checked, prepared, and so '
       'on.” Every word is true. By the end of the first '
       'sentence, though, the student has told the marker the '
       'topic and answered nothing. The question asked why a '
       'different person; the sentence describes the process. It '
       'is a correct answer to a question that was not asked.',
       'And it continues as it began. The paragraph walks through '
       'the whole workflow, accurately and in order, and it is '
       'genuinely good knowledge. But the command word was '
       '“explain”, and explaining means giving reasons. The '
       'student gives steps. Somewhere near the end a reason '
       'almost appears — “so that errors are caught” — but it is '
       'one clause in a paragraph of description, easy to miss, '
       'and never developed. The marker, scoring reasons, finds '
       'hardly one.',
       'The real answer opens on the point: “The second check is '
       'done by a different person because a fresh pair of eyes '
       'catches errors the first person has stopped seeing.” That '
       'single sentence answers the question. It gives a reason, '
       'and it gives the right kind of reason — a why, not a '
       'what. The marker, two lines in, already has a point to '
       'credit.',
       'Then the real answer does what a good answer does: it '
       'supports and explains. “For example, after reading a '
       'name twenty times, the eye starts to see what it expects, '
       'not what is there.” That is the example. “This matters '
       'most on a busy day, when the first checker is tired and '
       'rushed.” That is the link, spelled out. And it closes: '
       '“In short, the second person is separate precisely so that the first person’s blind spots do not reach the '
       'patient.” A conclusion, returning to the point, adding '
       'nothing new.',
       'It is worth pausing on why the weak answer feels so right '
       'to the student writing it. Under exam pressure, a full '
       'page of correct material feels like safety. You can see '
       'your own knowledge on the paper; it looks like work, and '
       'it looks like value. The trouble is that the feeling of '
       'having answered and the fact of having answered come '
       'apart under pressure, and the fuller the page, the wider '
       'they can move apart. A student can leave the exam sure they '
       'did well, precisely because they wrote so much, and open '
       'the result to find the marks were never there. The page '
       'was busy; the question was never met.',
       'The cure is not to write less out of fear, but to aim '
       'better out of discipline. A single pass before writing '
       'does most of the work: read the question, underline the '
       'command word, and say to yourself, in one plain phrase, '
       'what the answer must do. Reasons, if it is explain. Steps, '
       'if it is describe. Both sides, if it is compare. Hold that '
       'phrase in mind, write the point that fits it in the first '
       'sentence, and let every sentence after it serve that '
       'point. The discipline costs twenty seconds of planning '
       'and saves a paragraph of wasted, unscored writing.',
       'Put the two side by side and the lesson is plain. The '
       'topic answer knew as much as the real one — perhaps more. '
       'But it spent its knowledge describing, when the question '
       'asked it to explain, and a marker can only reward what '
       'the question asked for. The real answer is shorter, and '
       'it wins, because every sentence is aimed at the question '
       'and the point is impossible to miss. Read the command '
       'word, state the point, support it, explain the link, and '
       'stop. That is the whole of it.'],
      **{'while': dict(kind='short', rubric='Answer with a short '
                                            'sentence.',
               example='What does the topic answer tell the marker '
                       'in its first sentence?  (the topic, not an '
                       'answer)',
               pairs=[('What does the topic answer’s first sentence '
                       'do?',
                       'names the topic and answers nothing'),
                      ('What command word did the question use?',
                       '“explain” — it wanted reasons'),
                      ('What does the topic answer give instead of '
                       'reasons?', 'steps, in order'),
                      ('What does the real answer do in sentence '
                       'one?', 'states the reason — the point'),
                      ('What three moves follow the point in the '
                       'real answer?',
                       'support, explain the link, and conclude'),
                      ('Why does the shorter answer win?',
                       'every sentence is aimed at the question')])},
      post=dict(kind='short', rubric='What is wrong? Write the '
                                     'opening of a real answer.',
               example='“The second check is part of a process…”  '
                       '(It matters because a fresh pair of eyes '
                       'catches errors.)',
               pairs=[('“The second check is part of a process with '
                       'several stages.”',
                       'The second check matters because a '
                       'different person catches errors the first '
                       'misses.'),
                      ('“There is a lot to say about checking.”',
                       'The main reason is that fresh eyes see what '
                       'tired eyes miss.'),
                      ('“The process is received, checked, '
                       'prepared…”',
                       'A different person is used because a separate check catches blind spots.'),
                      ('“It is all very important.”',
                       'The key reason is that errors rise exactly '
                       'when the first checker tires.')])),
 dict(title='Why the command word comes first', genre='explainer',
      fig=F.step_sequence('READING THE COMMAND WORD',
            ['Find the verb that sets the task: describe, explain, '
             'compare.',
             'Decide what it wants: steps, reasons, or both '
             'sides.',
             'Plan a point that fits that exact task.',
             'Write only sentences that answer it.',
             'Check each sentence against the command word.'],
            note='Five steps. The first decides the other four; '
                 'skip it, and a correct answer can be the wrong '
                 'one.'),
      fig_cap='The command word is read first and checked against '
              'last. It is the frame the whole answer hangs on.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with an exam you have sat in your own '
                   'country.',
               items=['How can two questions on one topic want '
                      'opposite answers?',
                      'Why is a true sentence sometimes worth no '
                      'marks?'],),
      text=[
       'If a single habit separates students who do well in '
       'written exams from those who do not, it is this: the '
       'strong ones read the command word first, and keep reading '
       'it. The command word is the verb that sets the task — '
       'describe, explain, compare, state, evaluate — and it '
       'decides the entire shape of the answer, more than the '
       'topic does. This reading is about why that one word '
       'carries so much weight.',
       'Consider two questions on exactly the same topic. '
       '“Describe the second check” and “Explain the second '
       'check” share every noun, but they ask for opposite '
       'things. The first wants the steps: who does it, when, '
       'what is signed. The second wants the reasons: why it '
       'exists, why a different person, why it holds under '
       'pressure. A perfect description scores almost nothing on '
       'the “explain” question, not because it is wrong, but '
       'because it answers a question that was not asked. The '
       'command word, not the topic, is where the real question '
       'lives.',
       'This explains something that feels unfair to new '
       'students: a sentence can be completely true and earn no '
       'marks at all. Truth is not the test. Relevance is. A mark '
       'scheme lists what the specific question wants, and a '
       'sentence scores only if it matches that list. “The '
       'prescription is received first” is a true and useful '
       'sentence — on a “describe” question. On an “explain” '
       'question it is a true sentence in the wrong place, and it '
       'earns nothing while using up time a real reason would '
       'have needed.',
       'The discipline that follows is simple to state and hard '
       'to keep. Read the command word before anything else. '
       'Decide, in one phrase, what it wants. Then write only '
       'sentences that do that, and after each one, check it back '
       'against the command word: is this a reason, if the word '
       'was explain? Is this a comparison, if the word was '
       'compare? The moment a sentence moves away from the command '
       'word, however interesting it is, it has left the '
       'question, and on an exam leaving the question is the most '
       'expensive thing you can do.',
       'There is a deeper point here about respect for the '
       'reader, which is really what the whole book has been '
       'about. A report written in the passive respects whoever '
       'is on shift. A process described in order respects the '
       'next person at the bench. A week summed up on one page '
       'respects the Monday reader. An exam answer aimed exactly '
       'at the command word respects the marker, who has a '
       'hundred papers and a scheme to apply, and who can only '
       'reward what they can clearly see. In every case the '
       'skill is the same: find out precisely what the reader '
       'needs, and give them that, with nothing in the way.',
       'Seen like this, the exam stops being a strange, separate '
       'test and becomes the same job you will do every working '
       'day. A prescriber who asks you a question at the counter '
       'wants an answer to that question, not a lecture on the '
       'drug. A nurse who asks why a dose was held wants '
       'the reason, not the whole rule. A manager who asks '
       'for one figure wants that figure, clearly, not a report '
       'to search through. In each case someone has asked a '
       'specific thing, under time pressure, and your value is in '
       'giving them exactly that, fast and plainly. The command '
       'word in an exam is only the written form of a question a '
       'real person will one day ask you aloud, and the habit you '
       'build here — hear the real question, answer that — is the '
       'habit that will mark you out at work.',
       'Where your own examinations place the command word, and '
       'what verbs they like, will differ, and your course '
       'will teach you the local list. The portable habit is the '
       'one this unit leaves you with, and it is the book’s last '
       'and simplest lesson: before you write, read the question '
       'until you know exactly what it asks — then answer that, '
       'and only that.'],
      source=('Identifying the command word and answering it '
              'directly is the core of written-exam technique.',
              'Common study-skills guidance, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a short '
                                            'sentence.',
               example='What is the command word?  (the verb that '
                       'sets the task)',
               pairs=[('What is the command word?',
                       'the verb that sets the task, such as '
                       'describe or explain'),
                      ('How can two questions on one topic differ?',
                       'their command words ask for opposite '
                       'things'),
                      ('Why can a true sentence score nothing?',
                       'it is not relevant to the question asked'),
                      ('What should you do after each sentence?',
                       'check it back against the command word'),
                      ('What does aiming at the command word '
                       'respect?',
                       'the marker, who can reward only what they '
                       'see'),
                      ('What is the book’s last lesson?',
                       'read the question until you know what it '
                       'asks, then answer only that')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in a short sentence.',
          how='Then say the command-word rule in your own words.',
          example='A true sentence always scores.  —  false: it '
                  'scores only if it is relevant',
          bank=['the command word', 'the topic', 'relevance',
                'the marker'],
          bank_head='The four ideas of the reading',
          pics=['tick', 'book', 'counttriangle', 'person'],
          pairs=[('The command word decides the shape of the '
                  'answer.', 'true'),
                 ('Two questions on one topic always want the same '
                  'answer.',
                  'false — different command words want different '
                  'things'),
                 ('A true sentence always earns marks.',
                  'false — it earns marks only if it is relevant'),
                 ('You should check each sentence against the '
                  'command word.', 'true'),
                 ('Aiming at the command word respects the '
                  'marker.', 'true')])),
],

writing=[
 dict(title='The one-paragraph answer', genre='examination answer',
      rubric='Answer this question in one paragraph: “Explain why '
             'near misses are written down, even when no harm is '
             'done.”',
      how='In your own words, state the point first, support it, '
          'explain the link, and conclude — no new idea at the '
          'end.',
      fig=F.form_annotated('THE ANSWER, MOVE BY MOVE', 'FOUR '
            'MOVES',
            [('State', 'the main reason, in sentence one'),
             ('Support', 'for example, a real case'),
             ('Explain', 'this matters because…'),
             ('Conclude', 'in short, the point again')],
            callouts=[(0, 'answer the command word: explain'),
                      (3, 'no new idea at the end')]),
      fig_cap='Four moves. The first answers the command word; the '
              'last closes without opening anything new.',
      model=['Near misses are written down because they are a free '
             'lesson paid for by no one. For example, a look-alike '
             'caught at the check reveals a trap that is still on '
             'the shelf. This matters because writing it down '
             'turns one lucky catch into a fix that protects '
             'everyone. In short, a near miss is recorded not to '
             'blame, but to remove the trap before it harms a '
             'patient.'],
      scaffold=['State the main reason', 'Support with an example',
                'Explain why it matters', 'Conclude on the point'],
      checklist=['the point was stated first',
                 'one example supported it',
                 'the link was explained',
                 'the conclusion added no new idea']),
 dict(title='Turning a topic answer into a real one', genre='rewrite',
      rubric='A weak answer describes the topic without making a '
             'point. Rewrite its opening to answer the question '
             '“Explain why the passive is used in reports.”',
      how='Cut the topic tour. State the reason first, then '
          'support and explain it.',
      fig=F.contrast('A TOPIC OPENING, REWRITTEN',
            'THE TOPIC OPENING', ['“The passive is a grammar '
                                  'form.”',
                                  '“It is used in many kinds of '
                                  'writing.”',
                                  '“Reports have many '
                                  'features.”'],
            'THE REAL OPENING', ['“Reports use the passive '
                                 'because they must be true '
                                 'whoever is on shift.”',
                                 'For example: “the sample is '
                                 'tested”, not “Dr Ricci tested '
                                 'it.”',
                                 'This matters because the step '
                                 'is the same whoever does '
                                 'it.'],
            'describes the grammar', 'answers the question'),
      fig_cap='The topic opening defines the passive. The real '
              'opening says why reports use it.',
      model=['Reports use the passive because they must be true '
             'whoever is on shift. For example, “the sample is '
             'tested” stays correct on every shift, while “Dr '
             'Ricci tested the sample” is false the moment she is '
             'off duty. This matters because a report describes '
             'the step, not the person. In short, the passive '
             'keeps a report true for everyone who reads it.'],
      scaffold=['State the reason first', 'Support with the '
                'contrast', 'Explain the link', 'Conclude on the '
                'point'],
      checklist=['the topic tour was cut',
                 'the reason was stated first',
                 'an example supported it',
                 'it answered “explain why”']),
 dict(title='The point sentence', genre='opening line',
      rubric='Write the single opening sentence that states the '
             'point for this question: “Explain why the second '
             'check is done by a different person.”',
      how='One sentence. It must answer the command word and state '
          'the point, so the marker knows your answer at once.',
      fig=F.mini_table('THE POINT SENTENCE',
            ['Weak opening', 'Strong opening'],
            [['the second check is a stage', 'it is done by a '
              'different person because fresh eyes catch errors'],
             ['there are two checks', 'a separate check catches what '
              'the first checker misses'],
             ['checking is important', 'a different person removes '
              'the first person’s blind spot']],
            highlight=[1]),
      fig_cap='The weak opening names a fact. The strong opening '
              'states a reason — and answers “explain why”.',
      model=['The second check is done by a different person '
             'because a fresh pair of eyes catches the errors the '
             'first checker has stopped seeing.'],
      scaffold=['The point, as a because-reason, in one sentence'],
      checklist=['it was one sentence',
                 'it answered the command word “explain”',
                 'it stated a reason, not a fact',
                 'the marker would know the answer at once']),
],

review_intro='Five activities, one for each skill. None of them repeats '
             'a task you have already done: the terms are the same, the '
             'sentences are new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='The answer, rebuilt',
   kind='order', rubric='Put the four moves of a one-paragraph '
                        'answer in order, then add the check.',
   how='Then say which move new writers leave out, and what it '
       'costs.',
   example='The main reason is the second check.  —  1',
   bank=['state', 'support', 'explain', 'conclude', 'check'],
   bank_head='The five moves these lines belong to',
   pics=['tick', 'counttriangle', 'speech', 'send'],
   pairs=[('The main reason is the second check.', '1'),
          ('For example, a look-alike is caught before release.', '2'),
          ('This matters because errors rise when busy.', '3'),
          ('In short, it is the key safety step.', '4'),
          ('And yes — that answers “explain why”.', '5')],
   fig=F.step_sequence('THE ANSWER, IN ORDER',
     ['State.', 'Support.', 'Explain.', 'Conclude.', 'Check.'],
     stop_points=[2],
     note='The marked move — explaining the link — is the one new '
          'writers skip, and it costs the most marks.'),
   fig_cap='Five moves, once they are in the right order.'),
 dict(skill='listening', title='Four things from 10.3',
   kind='choice', rubric='Listen to 10.3 once more and circle a, b '
                         'or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions from part 5.',
   example='A true but irrelevant sentence scores   a) full '
           '  b) nothing   c) half.   Answer: b',
   bank=['the command word', 'relevance', 'what you cut', 'the '
         'first thing read'],
   bank_head='The four things to listen for this time',
   pics=['counttriangle', 'speech', 'tick', 'cross'],
   pairs=[('The first thing Lina reads is the   a) topic   b) '
           'command word   c) last line', 'b'),
          ('A sentence that does not answer scores   a) full   b) '
           'nothing   c) half', 'b'),
          ('You should cut a sentence   a) if it is short   b) '
           'however true, if irrelevant   c) never', 'b'),
          ('The hardest marks to earn are the ones you   a) skip '
           '  b) throw away writing the wrong thing   c) guess', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the whole discussion', 'what each command word wants'],
      ['the topic', 'why a true sentence can score nothing'],
      ['the mood', 'what you cut, however true']]),
   fig_cap='The same discussion, listened to for different '
           'things.'),
 dict(skill='speaking', title='The student who writes everything',
   rubric='A classmate plans to “write everything I know” for a '
          'short question. Talk them into answering the question '
          'instead.',
   how='Student B says: “I will just write all I know and the '
       'answer is bound to be in there.” Three minutes, then '
       'swap.',
   model=[('Partner', 'I will write all I know. The answer is '
           'bound to be in there.'),
          ('You', 'It might be — but the marker will not hunt for '
           'it.'),
          ('You', 'State the point first, so they see it at '
           'once.'),
          ('Partner', 'But what if I leave something out?'),
          ('You', 'Anything that does not answer the question '
           'scores nothing anyway.'),
          ('You', 'A short, aimed answer beats a long, buried '
           'one.')],
   checklist=['the “write everything” plan was shown to fail',
              'stating the point first was urged',
              'relevance was named as what scores',
              'the short aimed answer was defended'],
   fig=F.conversation('EVERYTHING, OR THE ANSWER',
     dict(name='You', role='aiming at the question', skin='3',
          hair='black', style='short', tunic='teal'),
     dict(name='The classmate', role='writing everything', skin='2',
          hair='brown', style='tied', tunic='plum'),
     [('R', 'I will write all I know; the answer is in there.'),
      ('L', 'The marker will not hunt for it.'),
      ('L', 'State the point first, so they see it at once.'),
      ('R', 'But what if I leave something out?'),
      ('L', 'What does not answer the question scores nothing '
       'anyway.')],
     note='A long answer that buries the point loses to a short '
          'one that states it.'),
   fig_cap='The exam answer, argued down from everything to the '
           'point.'),
 dict(skill='writing', title='The command-word plan',
   rubric='Write the two-line plan you would make before '
          'answering: the command word, and the shape of the '
          'answer.',
   how='Not the answer. The plan: name the command word, and in '
       'one line say what the answer must do.',
   model=['Command word: explain — it wants reasons, not steps.',
          'Plan: state the main reason, support with one '
          'example, explain the link, conclude.'],
   scaffold=['The command word and what it wants',
             'The shape of the answer in one line'],
   checklist=['the command word was named',
              'what it wants was stated',
              'the four-move shape was planned',
              'no steps were planned for an “explain” question'],
   fig=F.mini_table('THE PLAN, BEFORE THE ANSWER',
     ['Command word', 'The answer must'],
     [['describe', 'give the steps, in order'],
      ['explain', 'give the reasons why'],
      ['compare', 'give both sides'],
      ['state', 'give one point, briefly']],
     highlight=[1]),
   fig_cap='Two lines of plan save a paragraph of wrong answer. '
           'The command word sets the shape.'),
 dict(skill='reading', title='Relevant, or just true?',
   kind='sort', rubric='For the question “Explain why the second '
                       'check matters”, write R for a relevant '
                       'sentence and T for one that is merely '
                       'true.',
   columns=('R', 'T'),
   how='The test: does it give a reason the check matters? Then '
       'rewrite one T as an R.',
   example='It catches errors the first check misses.  —  R',
   bank=['gives a reason', 'true but not a reason', 'answers the '
         'question', 'answers a different one'],
   bank_head='What a sentence can be',
   pics=['tick', 'cross', 'speech', 'book'],
   pairs=[('It catches errors the first check misses.', 'R'),
          ('The prescription is received first.', 'T'),
          ('A fresh pair of eyes sees what tired eyes miss.', 'R'),
          ('The process has six stages.', 'T'),
          ('It matters most on a busy, error-prone day.', 'R'),
          ('The label is printed before it is stuck on.', 'T')],
   fig=F.contrast('THE TWO KINDS OF SENTENCE',
     'RELEVANT (A REASON)', ['It catches errors the first '
                             'misses.',
                             'Fresh eyes see what tired eyes '
                             'miss.',
                             'It matters most on a busy day.'],
     'TRUE BUT NOT ASKED', ['The prescription is received '
                            'first.',
                            'The process has six stages.',
                            'The label is printed first.'],
     'answers “explain why”', 'answers “describe how”'),
   fig_cap='Both columns are true. Only the left one answers the '
           'question that was asked.'),
],

fluency=dict(
  title='The answer, three times',
  rubric='Answer the same short question out loud, to three '
         'different partners.',
  how='Three minutes with the first partner, two with the second, '
      'one with the third. Answer the same question every time. '
      'Nothing new goes in.',
  content=['The main reason is the second check catches errors.',
           'For example, a look-alike is caught before release.',
           'This matters because errors rise on a busy day.',
           'In short, the second check is the key safety step.',
           'And yes — that answers the question “explain why”.',
           'Read the command word, state the point, and stop.'],
  words=['the question', 'the answer', 'the point', 'the example',
         'to state', 'to support', 'to explain', 'to conclude'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can answer a short examination question cleanly — read '
        'the command word, state a point, support and explain it, '
        'and conclude — so that the marker sees your answer at '
        'once.',
  ask='Which move fell out first when you spoke faster — and which '
      'one, if lost, turns an answer back into a topic tour?',
  icons=['speech', 'tick', 'counttriangle', 'send']),

cases_intro='Three short cases from real study. Each one can be answered '
            'in more than one way. Work in threes. Say what you would '
            'do, and give a reason every time. The words you need are '
            'under each case.',
cases=[
 dict(tier='B', title='The student who revised the wrong skill',
  situation=['A classmate knows the whole course and still '
             'failed the written paper. Her answers are long, '
             'accurate, and full — and they describe topics where '
             'the questions asked for reasons. She blames bad '
             'luck and plans to revise the content again.',
             'Lina has to show her the missing skill without calling her lazy or saying she did not study.'],
  who=['Lina Petrova'],
  facts=['She knows the content well.',
         'Her answers describe the topic, not the question.',
         'The command words asked for reasons, not steps.',
         'More content revision will not fix it.'],
  question='What does Lina show her, and how?',
  questions=['Why will revising content again not help?',
             'What second skill is she missing?',
             'How is this shown kindly, not as a fault of her knowledge?'],
  words=['the question', 'the point', 'the command word', 'to '
         'state', 'relevant'],
  language=[('Naming the real gap', ['The marks were lost in the '
                                     'answering, not the '
                                     'knowing.',
                                     'She answered the topic; the '
                                     'question asked something '
                                     'narrower.']),
            ('The fix', ['Read the command word; state the point '
                         'first.',
                         'One aimed paragraph beats a full, '
                         'unfocused page.'])],
  how='In threes. Five minutes. Take one of her long answers and '
      'cut it to a four-move answer to the real question.',
  point='You can help a strong student by showing that answering '
        'is a skill separate from knowing — read the command '
        'word, state the point, and aim every sentence at the '
        'question.',
  ask='Say the one change that would turn her next long answer '
      'into a scoring one.',
  note='She is not lazy or unaware; she revised the wrong thing. '
       'The kind move is to name a skill she can learn, not a gap '
       'in what she knows.',
  icons=['book', 'tick', 'speech', 'pen'],
  guidance=('Common practice', 'Exam technique — answering the '
            'command word — is taught as a skill distinct from '
            'content knowledge',
            'Common study-skills guidance, 2025–2026.')),
 dict(tier='C', title='The answer that says everything but the '
                      'point',
  situation=['A classmate’s answer is well written and covers the '
             'whole topic, but nowhere states a single clear '
             'point. Asked what his main point was, he cannot say '
             'in one sentence. He thinks a point would make the '
             'answer “too simple”.',
             'Marcus has to show that stating a point is strength, not making it too simple.'],
  who=['Marcus Oyelaran'],
  facts=['The answer covers everything and states nothing.',
         'He cannot name his point in one sentence.',
         'He fears a clear point looks too simple.',
         'A marker cannot score a point that is never made.'],
  question='How does Marcus show that a stated point is a '
           'strength?',
  questions=['Why is “too simple” the wrong fear?',
             'What does a stated point let the marker do?',
             'How can the detail still appear, after the point?'],
  words=['the point', 'to state', 'the answer', 'to support',
         'concise'],
  language=[('Why state it', ['If you cannot say the point in one '
                              'sentence, the marker cannot find '
                              'it.',
                              'A clear point is not simple; it is '
                              'focused.']),
            ('Where the detail goes', ['State the point first, '
                                       'then spend the detail '
                                       'supporting it.',
                                       'The detail proves the '
                                       'point; it does not '
                                       'replace it.'])],
  how='In threes. Five minutes. Take his answer and write the one '
      'point sentence it is missing, then reorder around it.',
  point='You can show that a stated point is strength by proving '
        'the marker cannot score what is never said — and that '
        'the detail becomes support once there is a point to '
        'support.',
  ask='Say the one point sentence his answer is missing.',
  note='His fear is real: beginners are told not to be shallow. '
       'But a clear point is the opposite of shallow — it is the '
       'frame the detail hangs on.',
  icons=['tick', 'pen', 'counttriangle', 'speech']),
 dict(tier='C', title='The two questions that look the same',
  situation=['Two past-paper questions share almost every word: '
             '“Describe the second check” and “Explain the second '
             'check.” A classmate has one prepared answer and '
             'plans to use it for both, since the topic is '
             'the same.',
             'Petra has to show why one answer cannot serve both, '
             'and what changes between them.'],
  who=['Petra Horakova'],
  facts=['The two questions share the topic.',
         'One command word is describe, the other explain.',
         'Describe wants steps; explain wants reasons.',
         'One answer cannot score on both.'],
  question='How does Petra show the two questions need different '
           'answers?',
  questions=['What is the only difference between the two '
             'questions?',
             'What must change between the two answers?',
             'Why would the prepared answer half-fail on one of '
             'them?'],
  words=['the command word', 'the question', 'to explain', 'the '
         'point', 'relevant'],
  language=[('The hidden difference', ['Same topic, different '
                                       'command word, opposite '
                                       'task.',
                                       'Describe wants steps; '
                                       'explain wants reasons.']),
            ('Why one will not serve', ['Steps on an “explain” '
                                        'question score almost '
                                        'nothing.',
                                        'Each command word needs '
                                        'its own answer.'])],
  how='In threes. Five minutes. Write the first sentence of each '
      'answer — one describing, one explaining — from the same '
      'topic.',
  point='You can show that the command word, not the topic, sets '
        'the task — so two questions that share every noun can '
        'still need two completely different answers.',
  ask='Say the first sentence of a describe answer and of an '
      'explain answer, on the same topic.',
  note='The classmate’s shortcut is tempting and common. The '
       'lesson is that the topic is not the question: the command '
       'word is.',
  icons=['counttriangle', 'speech', 'tick', 'book']),
],

end_fig_title='A SHORT ANSWER, IN ONE PICTURE',
end_fig_steps=['Read the command word: describe, explain, compare — '
               'it sets the task.',
               'State the point in the first sentence, so the marker '
               'sees it at once.',
               'Support it with one real example, marked by for '
               'example.',
               'Explain the link: why the example proves the point.',
               'Conclude in one line, returning to the point, with '
               'no new idea.',
               'Check every sentence against the command word: does '
               'it answer what was asked?'],
end_fig_note='Six lines. If you remember one, remember the first: '
             'read the command word, and answer exactly what it '
             'asks.',
end_fig_cap='The whole of Unit 10 — and the last lesson of the book '
            '— on one page.',

p1_recap=['You have met the four moves of a short answer, and the '
          'idea under them: answer the question, not the topic.',
          'You have met the skill that scores: state a point the '
          'marker can find.'],
p1_ask='Which of the three warm-up questions was hardest to answer '
       'in English?',
p1_icons=['speech', 'tick', 'pen', 'send'],
p2_recap=['Eight terms you can now use: the question, the answer, '
          'the point, the example, to state, to support, to '
          'explain, to conclude.',
          'Ten sentences that build a one-paragraph answer.'],
p2_ask='Which three of the eight terms would you need to plan one '
       'answer?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, so '
          'say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['speech', 'tick', 'counttriangle', 'send'],
p4_recap=['A short answer states the point, supports it, explains '
          'the link, and concludes.',
          'Signpost the moves — firstly, for example, in short — '
          'and answer the command word, not the topic.'],
p4_ask='Plan a one-paragraph answer to an “explain” question from '
       'your own study.',
p10_recap=['You can read a command word, state a point, support '
           'and explain it, and conclude.',
           'You can tell a relevant sentence from a merely true '
           'one, and answer exactly what was asked.',
           'This is the last unit of the book: every skill it '
           'taught now has a shape the examiner can see.'],
p10_ask='Answer one short question from the whole book, to the '
        'person next to you, in four moves.',
)

for _i, _pt in enumerate([
    'You now know why marks are lost by people who know the '
    'answer, and the four moves that save them.',
    'You now know what splits a scoring answer from an unscored '
    'one: the first sentence states a point, or it does not.',
    'You now know that the command word, not the topic, sets the '
    'task — and that a true but irrelevant sentence scores '
    'nothing.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Where should the point come, and which '\
                           'move do writers skip?'
U['listening'][1]['ask'] = 'What splits the weak answer from the '\
                           'strong one?'
U['listening'][2]['ask'] = 'What does the command word decide, and '\
                           'what do you cut however true?'

for _i, _pt in enumerate([
    'You can plan a one-paragraph answer in four moves, ending '
    'with the check.',
    'You can turn a topic answer that circles the subject into a '
    'real answer that makes a point.',
    'You can read the command word and say exactly what the '
    'answer must do.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'Marks are lost not from knowing too little, but from '
    'answering the topic instead of the question.',
    'One question answered two ways: a topic tour that is never '
    'scored, or a stated point the marker can credit.',
    'The command word, not the topic, sets the task — read it '
    'first, and answer exactly what it asks.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A one-paragraph answer states the point first, supports and '
    'explains it, and concludes with no new idea.',
    'A topic answer becomes a real one when you cut the tour and '
    'state the reason first.',
    'A point sentence answers the command word and states a '
    'reason, so the marker knows the answer at once.']):
    U['writing'][_i]['point'] = _pt
