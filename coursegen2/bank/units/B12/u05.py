# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=5,
level='B1.2',
allow=['acknowledgement', 'attachment', 'formal', 'register'],
title='The Answer You Write Back',
strap='CEFR B1.2  ·  Grammar: formal register  '
      '·  One screen, every question answered, and nothing in it that '
      'nobody said',
threads={'domain': ['the reply', 'the subject line', 'the attachment'],
         'function': ['answering everything at once', 'writing to a bank',
                      'saying what happens next']},
can_do=['write a reply that answers every question in the query',
        'choose a subject line a busy reader can act on',
        'use the formal phrases a bank expects, and no more than those',
        'say what is attached and why it is attached',
        'end a reply with what happens next and who will do it'],
recycles='Unit 4, where you carried a query to the customer and took his '
         'answer down. This is the half-hour afterwards, when you write the '
         'answer that stops the question coming back.',
prepares='Unit 6, where a documentary credit is walked from both ends, and '
         'every step of it is a written instruction somebody has to read.',

warm=['A query asked four things. Your reply answers three. What happens '
      'next, and how long does it take?',
      'Which is better in a subject line: your reference, or what the '
      'message is about? Say why.',
      'A reply says the matter is receiving attention. What has the reader '
      'actually been told?'],
warm_fig=F.contrast('TWO REPLIES TO THE SAME QUERY',
    'WHAT GETS ANOTHER QUERY', ['The matter is receiving attention.',
                                'We refer to your message.',
                                'The customer has been contacted.',
                                'We trust this is in order.'],
    'WHAT CLOSES THE QUERY', ['Purpose of payment: university fees.',
                              'Further to your query QRY-889 of 12 November.',
                              'The customer confirmed the number on 12 '
                              'November.',
                              'The street will follow by 14 November.'],
    'four sentences with no fact in them',
    'four sentences a reader can act on'),
warm_fig_cap='The left column is polite and empty. The right column is '
             'polite and finished.',
warm_fig_alt='Formal does not mean vague. The formal phrases are there to '
             'carry facts, not to replace them.',
warm_fig2=F.icon_cards('FIVE PARTS OF A REPLY',
    [('the subject line', 'statement'), ('the acknowledgement', 'tick'),
     ('the answers', 'openform'), ('the attachment', 'attachment'),
     ('the sign-off', 'pen')], cols=5,
    note='Five parts. Four of them are short, and the third is the whole '
         'point.'),
warm_fig2_cap='The parts of a reply that closes a query.',

preview_intro='Eight terms carry this unit. Read each one aloud and then the '
              'example. Two of them are about how a message looks before '
              'anybody reads a word of it.',
set=[
 dict(term='the reply', pos='noun', thread='domain',
      definition='the written answer that closes a query',
      example='A reply that answers three of four questions is not a reply; '
              'it is half of one.',
      collocation='to send a reply  ·  in reply to', recycle=[6, 9, 10]),
 dict(term='the subject line', pos='noun', thread='domain',
      definition='the one line at the top that says what the message is '
                 'about',
      example='A subject line is read by somebody with ninety messages, so '
              'it carries the reference and the point.',
      collocation='the subject line  ·  to put it in the subject line',
      recycle=[7, 10]),
 dict(term='the acknowledgement', pos='noun', thread='domain',
      definition='a short message saying that something has arrived',
      example='An acknowledgement is two lines and it buys you three days.',
      collocation='to send an acknowledgement  ·  for your '
                  'acknowledgement', recycle=[9]),
 dict(term='the attachment', pos='noun', thread='domain',
      definition='a document sent with a message',
      example='Name the attachment in the message, or the reader will not '
              'know which paper proves what.',
      collocation='please find attached  ·  the attachment', recycle=[6, 8]),
 dict(term='to advise', pos='verb', thread='function',
      definition='in bank English, to tell somebody something formally',
      example='We write to advise that the customer has confirmed the '
              'account number.',
      collocation='to advise that  ·  please advise', recycle=[6, 9, 10]),
 dict(term='to follow up', pos='verb', thread='function',
      definition='to come back to something that is not yet finished',
      example='Say who will follow up and on what day, or nobody will.',
      collocation='to follow up  ·  I will follow up on Thursday',
      recycle=[8, 9]),
 dict(term='the sign-off', pos='noun', thread='domain',
      definition='the last lines, with the name and the way to reply',
      example='A sign-off without a name and a number is a message from a '
              'building.',
      collocation='the sign-off  ·  to sign off', recycle=[10]),
 dict(term='the house style', pos='noun', thread='domain',
      definition='the way one bank has agreed to write things',
      example='House style decides whether you write 14 November or '
              '14/11, and it is not a matter of taste.',
      collocation='the house style  ·  in house style', recycle=[7]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A WRITTEN ANSWER',
    [('the reply', 'the answer that closes it'),
     ('the subject line', 'read before anything else'),
     ('the acknowledgement', 'two lines, buys three days'),
     ('the attachment', 'name it or it is invisible'),
     ('to advise', 'bank English for to tell'),
     ('to follow up', 'who, and on what day'),
     ('the sign-off', 'a name and a number'),
     ('the house style', 'agreed, not a matter of taste')]),
set_fig_title='THE EIGHT WORDS OF A WRITTEN ANSWER',
set_fig_cap='Six things on the page and two actions. The two actions are '
            'what the reader is waiting for.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud.',
    pairs=[['the reply', 'the answer that closes a query'],
           ['the subject line', 'the one line read before anything else'],
           ['the acknowledgement', 'a short message saying it arrived'],
           ['the attachment', 'a document sent with the message'],
           ['to advise', 'to tell somebody, formally'],
           ['the house style', 'the way one bank has agreed to write']]),
p1_ask='Which two of the eight are read before anybody reads the reply '
       'itself?',
p1_icons=['statement', 'tick', 'attachment', 'pen'],
p1_recap=['A reply has five parts and only one of them carries the answers.',
          'Two actions the reader is waiting for: to advise, and to follow '
          'up on a named day.'],

receptive=[
 dict(term='further to', definition='about something already written about',
      example='Further to your query of 12 November is the only opening a '
              'reply needs.'),
 dict(term='with reference to', definition='about, in formal writing',
      example='With reference to and further to do the same work; choose one '
              'and keep it.'),
 dict(term='we are grateful', definition='a formal way of saying thank you',
      example='We are grateful for your message is shorter than thanking '
              'somebody twice.'),
 dict(term='in order', definition='correct and complete',
      example='We trust this is in order says nothing; say what you have '
              'sent instead.'),
 dict(term='at your earliest convenience',
      definition='as soon as you can, in old bank English',
      example='At your earliest convenience has no date in it, so write a '
              'date.'),
 dict(term='a template', definition='a message with the fixed parts already '
                                    'written',
      example='A good template leaves the facts blank and nothing else.'),
 dict(term='the tone', definition='how a message sounds to the person '
                                  'reading it',
      example='Tone is not politeness; a very polite message can still sound '
              'as if nobody read the question.'),
 dict(term='a bullet point', definition='one short line in a list',
      example='Four bullet points answer four questions, and a reader can '
              'see at once that none is missing.'),
 dict(term='to copy somebody in', definition='to send a message to somebody '
                                             'else as well',
      example='Copy in the officer who sent the payment, and nobody else.'),
 dict(term='a holding reply', definition='a message saying you are working '
                                         'on it',
      example='A holding reply is honest if it has a date in it and a lie if '
              'it does not.'),
],
p2_ask='Which three of these ten would you take out of a reply you were '
       'checking?',
p2_recap=['Eight terms you can now use, from the reply to the house style.',
          'Ten more you can recognise, from further to to a holding reply.'],

g_point='formal register',
g_source='Barada Bank, correspondence standards, part 1',
g_rule=['Formal means short and exact, not long and soft: we have asked the '
        'customer, not the customer has been approached by ourselves.',
        'Use the formal opening once: further to your query of 12 November. '
        'Then stop referring and start answering.',
        'Prefer a verb to a noun built on a verb: we have confirmed, not '
        'confirmation has been obtained.',
        'Keep the passive for the payment and the active for yourself: the '
        'account was debited; we have asked the customer.',
        'Never write a sentence whose only content is politeness. We trust '
        'this is in order is not a sentence, it is a sound.'],
g_fig=('THE SAME FACT, TWICE', 'LONG AND SOFT',
       ['Confirmation has been obtained from the customer.',
        'The matter is receiving our attention.',
        'We would advise that the address is incomplete.',
        'Please be advised that a response will follow.'],
       'SHORT AND EXACT',
       ['The customer confirmed the number on 12 November.',
        'We asked the customer yesterday.',
        'The address is incomplete.',
        'The street will follow by 14 November.'],
       'formal, and empty',
       'formal, and finished'),
g_fig_cap='Both columns are formal. The right one is shorter and every line '
          'of it has a fact or a date in it.',
g_mnemonic_title='ONE OPENING, THEN FACTS',
g_mnemonic=[('Further to your query of …', 'the opening, once',
             'Further to your query QRY-889 of 12 November.', 'statement'),
            ('We have asked …', 'you, in the active',
             'We have asked the customer and he has confirmed it.', 'person'),
            ('The account was …', 'the payment, in the passive',
             'The account was debited on 4 November.', 'balance'),
            ('We will advise by …', 'the next step, with a date',
             'We will advise by 14 November.', 'calendar')],
g_mnemonic_cap='Four frames in the order they appear in a reply: the '
               'opening, what you did, what happened to the money, what '
               'happens next.',
g_mnemonic_note='One opening, then facts. Everything in a reply that is not '
                'one of these four frames is probably a sound.',
g_tasks=[
 dict(kind='choice', rubric='Choose the formal sentence that carries a fact, '
                            'and say what the other one is missing.',
      example='a) The matter is receiving attention.  b) We asked the '
              'customer yesterday.  →  b',
      how='Ask what the reader now knows that they did not know before.',
      pairs=[['a) The matter is receiving attention.   b) We asked the '
              'customer yesterday.', 'b'],
             ['a) Confirmation has been obtained.   b) The customer '
              'confirmed the number on 12 November.', 'b'],
             ['a) A response will follow in due course.   b) The street will '
              'follow by 14 November.', 'b'],
             ['a) We trust this is in order.   b) Please advise if anything '
              'further is required.', 'b']]),
 dict(kind='short', rubric='Rewrite each sentence short and exact, and say '
                           'what you took out.',
      example='Confirmation has been obtained from the customer.  →  The '
              'customer confirmed it.',
      how='Find the verb hiding inside the noun and put it back to work.',
      pairs=[['Confirmation has been obtained from the customer.',
              'The customer confirmed it'],
             ['A request has been made for a change.',
              'We have asked for a change'],
             ['Clarification of the purpose of payment is attached.',
              'The purpose of payment is attached'],
             ['A reply will be provided when the paper arrives.',
              'We will reply when it arrives']]),
 dict(kind='gap', rubric='Write the missing word, and say which of the four '
                         'frames the sentence is using.',
      example='____________ to your query of 12 November.  →  Further',
      pairs=[['____________ to your query of 12 November.', 'Further'],
             ['We ____________ asked the customer and he has confirmed it.',
              'have'],
             ['The account ____________ debited on 4 November.', 'was'],
             ['We will ____________ by 14 November.', 'advise'],
             ['Please ____________ attached the sale contract.', 'find'],
             ['Please ____________ if anything further is required.',
              'advise']]),
 dict(kind='odd', rubric='One sentence in each line does not belong in a '
                         'reply. Which, and why?',
      example='four facts and one sound  —  the sound',
      pairs=[['Purpose: university fees. / The customer confirmed the '
              'number. / We trust this is in order. / The street follows by '
              'Thursday.', 'We trust this is in order.'],
             ['Further to your query of 12 November. / With reference to '
              'your message. / The account was debited on 4 November. / '
              'Please find attached the contract.',
              'With reference to your message.'],
             ['We asked the customer yesterday. / The matter is receiving '
              'attention. / He does not know the street number. / We will '
              'advise by Thursday.', 'The matter is receiving attention.'],
             ['We will advise by Thursday. / A response will follow in due '
              'course. / Please advise if anything further is required. / '
              'The attachment is the sale contract.',
              'A response will follow in due course.']]),
],
p3_ask='Which of the four frames is missing from most of the replies you '
       'see?',
p3_icons=['statement', 'person', 'balance', 'calendar'],
p3_recap=['Formal means short and exact: a verb rather than a noun built on '
          'a verb.',
          'One opening, then facts, then a next step with a date on it.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='Two lines that buy three days: an ____________ .  →  '
              'acknowledgement',
      how='The eight terms are on the preview page.',
      pairs=[['The written answer that closes a query is the '
              '____________ .', 'reply'],
             ['The one line read before anything else is the '
              '____________ .', 'subject line'],
             ['Two lines saying it arrived is an ____________ .',
              'acknowledgement'],
             ['Name the ____________ or the reader will not know what '
              'proves what.', 'attachment'],
             ['In bank English, to tell somebody formally is to '
              '____________ .', 'advise'],
             ['Say who will ____________ up, and on what day.', 'follow'],
             ['A name and a number belong in the ____________ .',
              'sign-off'],
             ['Whether you write 14 November or 14/11 is the '
              '____________ .', 'house style']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='reply / acknowledgement / holding reply / house style  '
              '—  house style is not a message',
      pairs=[['the reply / the acknowledgement / a holding reply / the house '
              'style', 'the house style'],
             ['further to / with reference to / in order / about',
              'in order'],
             ['the subject line / the sign-off / the attachment / to advise',
              'to advise'],
             ['at your earliest convenience / by Thursday / on 14 November / '
              'before the deadline', 'at your earliest convenience']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='please find ____________  →  attached',
      pairs=[['please find ____________ ', 'attached'],
             ['____________ to your query of 12 November', 'further'],
             ['the ____________ line', 'subject'],
             ['to ____________ up on Thursday', 'follow'],
             ['in ____________ style', 'house'],
             ['please ____________ if anything further is required',
              'advise']]),
 dict(kind='short', rubric='Answer about your own branch, in a few words, '
                           'and say what you would change.',
      example='Who checks a reply before it leaves where you work?  (your '
              'own answer)',
      how='Answer about the replies you actually send. Nobody marks this '
          'one.',
      pairs=[['Who checks a reply before it leaves where you work?',
              'your own answer'],
             ['Does your bank have a written house style? Where is it?',
              'your own answer'],
             ['What goes in your subject lines now?', 'your own answer'],
             ['Which empty formal phrase do you see most often?',
              'your own answer']]),
 dict(kind='match', rubric='Match each part of a reply with what it is for.',
      how='Say the whole sentence, not only the word.',
      example='the subject line  —  so a busy reader can find it again',
      pairs=[['the subject line', 'so a busy reader can find it again'],
             ['the acknowledgement', 'so they know somebody has it'],
             ['the answers', 'so the query closes'],
             ['the attachment', 'so a claim has a paper behind it'],
             ['the next step', 'so nobody has to ask again'],
             ['the sign-off', 'so there is somebody to ask']]),
],
p4_ask='Which part of a reply is left out most often where you work?',
p4_recap=['Five drills on the eight terms, including what each part of a '
          'reply is for.',
          'A reply is read in this order: subject line, answers, attachment, '
          'next step.'],

listen_intro='Three recordings. The first is a reply read aloud and cut in '
             'half. The second is the officer who answered three of four '
             'questions. The third is what a holding reply has to contain.',
listening=[
 dict(title='Read it back and cut it', genre='colleague exchange',
      speakers=['Nour Tannous', 'Delal Osman'],
      what='Nour Tannous making Delal read her own reply aloud and strike '
           'out every sentence that carries no fact',
      point='A sentence that tells the reader nothing new is a sentence to '
            'strike out, however polite it is.',
      conv_lines=[['L', 'Read me your first sentence.'],
                  ['R', 'We refer to your message and thank you for the '
                        'same.'],
                  ['L', 'What does the reader now know?'],
                  ['R', 'That I received it.'],
                  ['L', 'The subject line said that. Strike it.'],
                  ['R', 'Then I start with the answer.']],
      conv_note='Six sentences read aloud, three of them struck out, and the '
                'reply gets shorter and more useful at the same time.',
      conv_cap='A reply cut from eleven lines to six, with every fact still '
               'in it.',
      fig=F.form_annotated('ELEVEN LINES, SIX OF THEM WORKING',
          'the same reply, marked up',
          [['keep', 'Further to your query QRY-889 of 12 November.'],
           ['strike', 'We refer to your message and thank you for the same.'],
           ['keep', 'Purpose of payment: university fees, second year.'],
           ['strike', 'The matter is receiving our attention.'],
           ['keep', 'Customer states he does not know the street number.']],
          callouts=[(1, 'The subject line already said this.'),
                    (3, 'Attention is not a fact. A date is.')],
          note='Nothing that was struck out carried a fact, a date or a '
               'name.'),
      fig_cap='Five of the eleven lines, marked. The struck ones are the '
              'polite ones.',
      script=[['Nour', 'You wrote this reply yesterday. Read it to me.'],
              ['Delal', 'We refer to your message and thank you for the '
                        'same.'],
              ['Nour', 'Stop. What does the reader now know?'],
              ['Delal', 'That I received it.'],
              ['Nour', 'The subject line told them that. Strike it.'],
              ['Delal', 'It feels rude to start without it.'],
              ['Nour', 'Then start with further to your query of the '
                       'twelfth.'],
              ['Delal', 'That is formal enough?'],
              ['Nour', 'That is exactly formal enough. Next line.'],
              ['Delal', 'Purpose of payment: university fees, second year.'],
              ['Nour', 'Good. That is why they wrote to us. Keep it.'],
              ['Delal', 'Then: the matter is receiving our attention.'],
              ['Nour', 'What is receiving attention?'],
              ['Delal', 'The query.'],
              ['Nour', 'And what are they going to do with that sentence?'],
              ['Delal', 'Nothing. They cannot do anything with it.'],
              ['Nour', 'Strike it. What is left to tell them?'],
              ['Delal', 'That he does not know the street number.'],
              ['Nour', 'That goes in. It is the only thing they still '
                       'want.'],
              ['Delal', 'And then a date for the street.'],
              ['Nour', 'And a date. What was your last line?'],
              ['Delal', 'We trust this is in order.'],
              ['Nour', 'Is it in order? Half the address is missing.'],
              ['Delal', 'Then no. It is not in order.'],
              ['Nour', 'So do not write that it is. Write what you need.'],
              ['Delal', 'Please advise if anything further is required.'],
              ['Nour', 'That is a real last line. Eleven down to six.'],
              ['Delal', 'And the six are all facts.'],
              ['Nour', 'The six are all facts. That is the whole lesson.'],
              ['Delal', 'May I ask something? It still sounds too short to me.'],
              ['Nour', 'Read the six lines straight through, as a whole.'],
              ['Delal', 'Further to your query of the twelfth. Purpose: '
                        'university fees.'],
              ['Nour', 'Does that sound rude to you?'],
              ['Delal', 'No. It sounds like somebody who read the '
                        'question.'],
              ['Nour', 'That is the politeness. Nothing else is needed.'],
              ['Delal', 'I will keep the six and send it this morning.'],
              ['Nour', 'Send it this morning. And count their questions '
                       'first.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs.',
          items=['What does we refer to your message tell a reader?',
                 'Is we trust this is in order ever true?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that '
                 'word.',
          example='The subject line told them that. ____________ it.  '
                  '→  Strike',
          pairs=[['The subject line told them that. ____________ it.',
                  'Strike'],
                 ['Then start with further to your query of the '
                  '____________ .', 'twelfth'],
                 ['Nothing. They cannot ____________ anything with it.',
                  'do'],
                 ['It is the only thing they ____________ want.', 'still'],
                 ['Is it in order? ____________ the address is missing.',
                  'Half'],
                 ['Eleven down to ____________ .', 'six']]),
       'post': dict(kind='choice',
          rubric='Choose, and say which line of the recording told you.',
          example='Politeness is the problem.   a) yes   b) no  →  b',
          bank=['the subject line said it', 'attention is not a fact',
                'it was not in order', 'six facts left'],
          bank_head='Four reasons a line was struck',
          pics=['statement', 'openform', 'tick', 'pen'],
          pairs=[['We refer to your message was struck because   a) it was '
                  'rude   b) the subject line said it', 'b'],
                 ['We trust this is in order was struck because   a) it was '
                  'not true   b) it was too short', 'a'],
                 ['The reply ended up   a) longer   b) shorter', 'b']])}),

 dict(title='Three of four is not an answer', genre='operations exchange',
      speakers=['Bassel Ayoub', 'Delal Osman'],
      what='Bassel Ayoub showing Delal that a reply which leaves one of four '
           'questions unanswered costs the same week as no reply at all',
      point='A query closes when every question in it has been answered, '
            'including the ones you cannot answer.',
      conv_lines=[['L', 'They asked four things. You answered three.'],
                  ['R', 'The fourth I could not answer.'],
                  ['L', 'Then say that. That is an answer.'],
                  ['R', 'And they will accept it?'],
                  ['L', 'They will decide. Silence they cannot decide on.'],
                  ['R', 'So four lines, not three.']],
      conv_note='The fourth line is the one that closes the query, and it is '
                'the one that says I do not know.',
      conv_cap='Four questions, four lines, and one of them is a gap.',
      fig=F.mini_table('FOUR QUESTIONS AND WHAT THE REPLY SAID',
          ['The question', 'The line in the reply'],
          [['purpose of payment', 'university fees, second year'],
           ['beneficiary address', 'customer does not know the street'],
           ['account number', 'confirmed by the customer on 12 November'],
           ['relationship to beneficiary', '(nothing)']],
          highlight=[3]),
      fig_cap='Three good lines and one silence, and the silence sent the '
              'query back.',
      script=[['Bassel', 'The Nassar query came back a second time.'],
              ['Delal', 'A second time? I answered it.'],
              ['Bassel', 'They asked four things. You answered three.'],
              ['Delal', 'Which one did I miss?'],
              ['Bassel', 'The relationship between him and the '
                         'beneficiary.'],
              ['Delal', 'His son. I thought that was obvious.'],
              ['Bassel', 'Obvious to you. Not written anywhere.'],
              ['Delal', 'It is in the file.'],
              ['Bassel', 'In our file. They cannot see our file.'],
              ['Delal', 'So every question gets a line, even an easy one.'],
              ['Bassel', 'Every question gets a line. Four questions, four '
                         'lines.'],
              ['Delal', 'And when I cannot answer one?'],
              ['Bassel', 'Then the line says so. That is still an answer.'],
              ['Delal', 'They will accept I do not know?'],
              ['Bassel', 'They will decide what to do with it.'],
              ['Delal', 'And with silence?'],
              ['Bassel', 'With silence they cannot decide anything.'],
              ['Delal', 'So the second query cost us a week.'],
              ['Bassel', 'Nine days. And the customer telephoned twice.'],
              ['Delal', 'For one line I thought was obvious.'],
              ['Bassel', 'For one line. Put the questions in a list.'],
              ['Delal', 'A list, and tick them as I answer them?'],
              ['Bassel', 'Tick them. Four ticks before you press send.'],
              ['Delal', 'That I can do in thirty seconds.'],
              ['Bassel', 'Thirty seconds against nine days.'],
              ['Delal', 'I will put it on the card at my desk.'],
              ['Bassel', 'Put it on the card. Everybody here needs it.'],
              ['Delal', 'Should I write to them again about the Nassar '
                        'file?'],
              ['Bassel', 'Write today, with all four lines this time.'],
              ['Delal', 'And say the fourth was missed?'],
              ['Bassel', 'Say nothing about the missing. Just answer it.'],
              ['Delal', 'No apology at all?'],
              ['Bassel', 'An apology is another line with no fact in it.'],
              ['Delal', 'Four lines and a date, then.'],
              ['Bassel', 'Four lines and a date. They will close it today.'],
              ['Delal', 'And I will telephone the customer this '
                        'afternoon.'],
              ['Bassel', 'Telephone him. He has waited nine days for one '
                         'line.']],
      pre=dict(rubric='Before you listen, decide what you would do.',
          how='Two sentences each, in pairs.',
          items=['A question has an obvious answer. Do you still write it?',
                 'What is the difference between I do not know and '
                 'silence?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that '
                 'word.',
          example='They asked four things. You answered ____________ .  '
                  '→  three',
          pairs=[['They asked four things. You answered ____________ .',
                  'three'],
                 ['Obvious to you. Not ____________ anywhere.', 'written'],
                 ['In our file. They cannot ____________ our file.', 'see'],
                 ['Then the line says so. That is still an ____________ .',
                  'answer'],
                 ['With silence they cannot ____________ anything.',
                  'decide'],
                 ['Thirty seconds against nine ____________ .', 'days']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='Which question was missed?  (the relationship)',
          bank=['the relationship', 'not written anywhere',
                'they cannot see our file', 'four ticks'],
          bank_head='Four things Bassel said',
          pics=['openform', 'pen', 'statement', 'tick'],
          pairs=[['Which of the four questions was left out?',
                  'the relationship to the beneficiary'],
                 ['Why was obvious not good enough?',
                  'it was not written anywhere'],
                 ['What did the second query cost?',
                  'nine days and two telephone calls'],
                 ['What goes on the card at her desk?',
                  'a list of the questions, ticked']])}),

 dict(title='A holding reply with a date in it', genre='desk exchange',
      speakers=['Delal Osman', 'Araxi Boghossian'],
      what='Delal Osman and Araxi Boghossian agreeing what a holding reply '
           'must contain when the real answer will take another three days',
      point='A holding reply is honest when it has a date in it, and a lie '
            'when it has not.',
      conv_lines=[['L', 'I cannot answer this until Thursday.'],
                  ['R', 'Then write that, with Thursday in it.'],
                  ['L', 'Not that it is receiving attention?'],
                  ['R', 'Attention is not a day. Thursday is.'],
                  ['L', 'And if Thursday slips?'],
                  ['R', 'Then you write again on Thursday.']],
      conv_note='Two lines, one date, one name, and the other bank stops '
                'telephoning.',
      conv_cap='A holding reply that holds, because it says when.',
      fig=F.contrast('TWO HOLDING REPLIES',
          'A LIE', ['The matter is receiving attention.',
                    'We will revert in due course.',
                    'The customer is being contacted.',
                    'We trust you will bear with us.'],
          'HONEST', ['We have asked the customer and are waiting for him.',
                     'We will advise by Thursday 14 November.',
                     'He was asked on 12 November and again today.',
                     'D. Osman, 2231 118, if you need it sooner.'],
          'nothing a reader can plan around',
          'a day, a name and a number'),
      fig_cap='Both are two or three lines. Only one of them stops the other '
              'bank telephoning on Wednesday.',
      script=[['Delal', 'This query I cannot answer until Thursday.'],
              ['Araxi', 'Why Thursday?'],
              ['Delal', 'His son in Beirut has the street number.'],
              ['Araxi', 'Then write that, and write Thursday.'],
              ['Delal', 'I thought I should wait until I had it.'],
              ['Araxi', 'Then they hear nothing for three days.'],
              ['Delal', 'And they telephone on Wednesday.'],
              ['Araxi', 'They telephone on Wednesday, and twice.'],
              ['Delal', 'So two lines today, and the answer Thursday.'],
              ['Araxi', 'Two lines today. What goes in them?'],
              ['Delal', 'That we have asked him, and the date.'],
              ['Araxi', 'And one more thing.'],
              ['Delal', 'My name and my number.'],
              ['Araxi', 'Your name and your number. Not the branch.'],
              ['Delal', 'Why not the branch?'],
              ['Araxi', 'A branch cannot answer a telephone at nine.'],
              ['Delal', 'And if Thursday comes and I still have nothing?'],
              ['Araxi', 'Then you write again on Thursday.'],
              ['Delal', 'Saying what?'],
              ['Araxi', 'What you have, what you have not, and a new date.'],
              ['Delal', 'That feels like admitting I failed.'],
              ['Araxi', 'It feels like somebody is working on it.'],
              ['Delal', 'Which is the thing they actually want to know.'],
              ['Araxi', 'It is the only thing they want to know.'],
              ['Delal', 'Then I will send the two lines now.'],
              ['Araxi', 'Send them now. It takes four minutes.'],
              ['Delal', 'What do I put in the subject line?'],
              ['Araxi', 'Their reference, and the words address to follow.'],
              ['Delal', 'So they can see it from the list without opening '
                        'it.'],
              ['Araxi', 'Without opening it. That is the whole point of a '
                        'subject line.'],
              ['Delal', 'And the attachment? I have nothing to attach.'],
              ['Araxi', 'Then attach nothing and say nothing about it.'],
              ['Delal', 'Two lines, a date, a name, a number.'],
              ['Araxi', 'Two lines, a date, a name, a number. That is a '
                        'holding reply.'],
              ['Delal', 'And on Thursday the real one.'],
              ['Araxi', 'On Thursday the real one, with all three answers '
                        'in it.'],
              ['Delal', 'I will put Thursday in my book now.'],
              ['Araxi', 'Put it in your book. A date nobody wrote down is '
                        'not a date.']],
      pre=dict(rubric='Before you listen, answer from your own desk.',
          how='Two sentences each, in pairs.',
          items=['Do you write when you have nothing to report?',
                 'Whose name and number belongs at the bottom of a reply?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say why it is that '
                 'word.',
          example='Then they hear nothing for ____________ days.  '
                  '→  three',
          pairs=[['Then they hear nothing for ____________ days.', 'three'],
                 ['They telephone on Wednesday, and ____________ .',
                  'twice'],
                 ['Your name and your number. Not the ____________ .',
                  'branch'],
                 ['A branch cannot answer a ____________ at nine.',
                  'telephone'],
                 ['What you have, what you have not, and a new '
                  '____________ .', 'date'],
                 ['It feels like somebody is ____________ on it.',
                  'working']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='What makes a holding reply honest?  (a date)',
          bank=['a date in it', 'a person, not a branch',
                'write again on the day', 'somebody is working on it'],
          bank_head='Four things a holding reply does',
          pics=['calendar', 'person', 'envelope', 'tick'],
          pairs=[['What makes a holding reply honest rather than a lie?',
                  'a date in it'],
                 ['Why your own name rather than the branch?',
                  'a branch cannot answer a telephone'],
                 ['What do you do if the date comes and you have nothing?',
                  'write again with a new date'],
                 ['What is the only thing the other bank wants to know?',
                  'that somebody is working on it']])}),
],

read_intro='Three texts. The first is what formal writing is actually for. '
           'The second is the five parts of a reply. The third is a bank '
           'that rewrote its standard replies and measured what happened.',
reading=[
 dict(title='What formal writing is for', genre='procedure note',
      source='Barada Bank, correspondence standards, part 1',
      source_tier='internal',
      point='Formal register exists to carry facts between strangers '
            'quickly, not to sound respectful.',
      fig=F.mini_table('WHAT A FORMAL PHRASE IS DOING',
          ['The phrase', 'Its job'],
          [['Further to your query of 12 November',
            'tells them which of ninety messages this answers'],
           ['We have asked the customer',
            'says who did it, so it can be asked about'],
           ['The account was debited on 4 November',
            'says what happened, with no need for a name'],
           ['We will advise by 14 November',
            'gives them a day they can plan around']],
          highlight=[3]),
      fig_cap='Four formal phrases, four jobs. A phrase with no job in this '
              'column does not belong in the reply.',
      text=['New officers are taught that formal writing is polite writing, '
            'and so they write long soft sentences and believe they are '
            'doing it well. Formal register is not politeness. It is a way '
            'of carrying facts between two people who have never met and '
            'will never meet.',
            'Everything in a formal reply has a job. Further to your query '
            'of 12 November tells a reader with ninety messages which one '
            'this answers. We have asked the customer says who acted, so '
            'that somebody can be asked about it later. The account was '
            'debited on 4 November says what happened without naming '
            'anybody, which is right, because no one person debits an '
            'account. We will advise by 14 November gives the reader a day '
            'to plan around.',
            'A phrase with no job is a sound, and there are four or five '
            'famous ones. The matter is receiving our attention. We trust '
            'this is in order. A response will follow in due course. Please '
            'be advised that the position is being reviewed. None of these '
            'tells a reader anything they did not know before they read it, '
            'and each of them costs the reader three seconds.',
            'The test is simple and you can apply it to your own sentence '
            'while you are still writing it. What does the reader now know '
            'that they did not know a moment ago? If the answer is nothing, '
            'the sentence comes out, however well it is dressed.',
            'There is one more rule and it is about verbs. English bank '
            'writing has a habit of turning verbs into nouns: confirmation '
            'has been obtained, a reply will be provided, a request has been '
            'made for a change. Put the verb back to work and the sentence '
            'shortens by half: the customer confirmed it, we will reply, we '
            'have asked for a change.',
            'None of this makes a reply less respectful. A short exact reply '
            'is the most respectful thing you can send somebody who is '
            'reading ninety of them, and the officer at the far end will '
            'remember your name for the right reason.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Is formal writing the same as polite writing?',
                 'What job does further to your query of 12 November do?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='Formal register is not ____________ .  →  politeness',
          pairs=[['Formal register is not ____________ .', 'politeness'],
                 ['Everything in a formal reply has a ____________ .',
                  'job'],
                 ['A phrase with no job is a ____________ .', 'sound'],
                 ['What does the reader now ____________ ?', 'know'],
                 ['Put the verb back to work and the sentence shortens by '
                  '____________ .', 'half'],
                 ['A short exact reply is the most ____________ thing you '
                  'can send.', 'respectful']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='What is formal writing for?  (carrying facts between '
                  'strangers)',
          pairs=[['What is formal register actually for?',
                  'carrying facts between strangers'],
                 ['What is the one test for any sentence?',
                  'what does the reader now know?'],
                 ['What habit turns verbs into nouns?',
                  'confirmation has been obtained'],
                 ['Why is a short reply respectful?',
                  'the reader has ninety of them']])}),

 dict(title='The five parts of a reply', genre='argued explanation',
      source='Barada Bank, correspondence standards, part 2',
      source_tier='internal',
      point='A reply has five parts, and a query comes back when any one of '
            'them is missing.',
      fig=F.step_sequence('A REPLY, IN THE ORDER IT IS READ',
          ['the subject line: their reference and the point',
           'one opening line: further to your query of the twelfth',
           'one line for every question they asked, including the gaps',
           'the attachment, named and explained in one clause',
           'the next step with a date, and your own name and number'],
          stop_points=[2],
          note='The stop point is the third part. Count their questions and '
               'count your lines before you send anything.'),
      fig_cap='Five parts, and a reader goes through them in this order '
              'whether you write them in it or not.',
      text=['A reply has five parts. They are not a style; they are the '
            'order in which a reader goes through it, and leaving one out '
            'costs a week.',
            'The subject line is read first and often alone. It needs their '
            'reference and the point: QRY-889, Nassar, purpose and address '
            'supplied. A subject line that says our reference BRD-2411-00934 '
            'and nothing else makes the reader open the message to find out '
            'whether they can ignore it.',
            'One opening line is enough. Further to your query QRY-889 of 12 '
            'November. A second opening line that thanks them for their '
            'message repeats what the subject line said, and after two of '
            'those the reader is already reading past it.',
            'Then one line for every question they asked. This is the part '
            'that closes the query and it is the part officers get wrong, '
            'because an easy question feels too obvious to answer. It is not '
            'obvious at the far end, where they cannot see your file. If you '
            'cannot answer one, the line says so, with a date for when you '
            'will be able to.',
            'The attachment comes next, and it is named. Please find '
            'attached the sale contract dated 3 September. A message with an '
            'unnamed attachment makes the reader guess which claim the paper '
            'is supposed to support, and a reader who guesses wrongly writes '
            'back.',
            'Last is the next step and the sign-off. We will advise by 14 '
            'November. D. Osman, 2231 118. A name and a number, not a '
            'branch, because a branch cannot answer a telephone at nine in '
            'the morning and a person can.',
            'One habit holds all five parts together, and it takes thirty '
            'seconds. Before you send anything, count the questions in their '
            'message and count the lines in yours. If their message asked '
            'four things and your reply has three answers in it, you have '
            'written half a reply, and the half you left out is the half '
            'that brings it back. Officers who count never send a reply '
            'twice.'],
      pre=dict(rubric='Before you read, predict the five parts.',
          how='Two sentences each, in pairs.',
          items=['What belongs in a subject line besides a reference?',
                 'Why name an attachment in the message itself?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='A reply has ____________ parts.  →  five',
          pairs=[['A reply has ____________ parts.', 'five'],
                 ['The subject line is read first and often '
                  '____________ .', 'alone'],
                 ['One ____________ line is enough.', 'opening'],
                 ['It is not obvious at the far end, where they cannot see '
                  'your ____________ .', 'file'],
                 ['The attachment comes next, and it is ____________ .',
                  'named'],
                 ['A branch cannot answer a telephone at ____________ in '
                  'the morning.', 'nine']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='Which part closes the query?  (one line per question)',
          pairs=[['Which of the five parts actually closes the query?',
                  'one line for every question'],
                 ['Why is a reference-only subject line bad?',
                  'they must open it to know if it matters'],
                 ['What goes wrong with an unnamed attachment?',
                  'the reader guesses which claim it supports'],
                 ['Why a name rather than the branch?',
                  'a person can answer a telephone']])}),

 dict(title='The bank that rewrote its standard replies', genre='case '
                                                                'account',
      source='Barada Bank, correspondence review, two quarters',
      source_tier='internal',
      point='Rewriting eleven standard replies cut repeat queries by more '
            'than half, and the rewriting was mostly taking lines out.',
      fig=F.contrast('ELEVEN STANDARD REPLIES, BEFORE AND AFTER',
          'BEFORE', ['average 14 lines',
                     '4 lines of opening and closing',
                     '38 per cent came back a second time',
                     'no reply carried a date'],
          'AFTER', ['average 7 lines',
                    '1 line of opening, 2 of sign-off',
                    '15 per cent came back a second time',
                    'every reply carries a date'],
          'polite, and half of it empty',
          'shorter, and all of it facts'),
      fig_cap='Seven lines of eleven standard replies were deleted and one '
              'thing was added: a date.',
      text=['A bank with forty branches had eleven standard replies in its '
            'system. Officers chose one from a list, filled in the blanks '
            'and sent it. Everybody used them and nobody had read them for '
            'nine years.',
            'The review began by counting. Thirty-eight per cent of replies '
            'sent from those eleven templates produced a second query on the '
            'same payment. That is one reply in three doing no work at all, '
            'and each of those second queries cost about six working days.',
            'Then somebody read the eleven. Each one averaged fourteen '
            'lines. Four of the fourteen were opening and closing: we refer '
            'to your message of the above date, we thank you for the same, '
            'we trust this is in order, we remain at your service. Two more '
            'were a sentence about the matter receiving attention. Not one '
            'of the eleven contained a line where a date could be typed.',
            'The rewriting took one afternoon and was mostly taking lines '
            'out. The '
            'four opening and closing lines became one opening line and two '
            'lines of sign-off with a name and a telephone number. The '
            'attention sentence went. In its place a line was added that '
            'could not be left blank: we will advise by, and then a box for '
            'the date.',
            'Nothing else changed. No system was replaced, no training was '
            'given except a single page on every desk, and the eleven '
            'replies kept their names so that nobody had to learn a new '
            'list.',
            'In the two quarters that followed, the share of replies '
            'producing a second query fell from thirty-eight per cent to '
            'fifteen. The review was careful about what it claimed: fifteen '
            'per cent is not nothing, and some of those second queries were '
            'about real problems that no wording could have prevented. But '
            'one reply in three had become one in seven, and the only thing '
            'anybody had done was take four lines out and put a date in.'],
      pre=dict(rubric='Before you read, predict the change.',
          how='Two sentences each, in pairs.',
          items=['How many lines of a standard reply are opening and '
                 'closing?',
                 'What one line would you add that cannot be left blank?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='____________ standard replies in its system.  '
                  '→  Eleven',
          pairs=[['The bank had ____________ standard replies in its '
                  'system.', 'eleven'],
                 ['Nobody had read them for ____________ years.', 'nine'],
                 ['Each one averaged ____________ lines.', 'fourteen'],
                 ['The rewriting took one afternoon and was mostly taking '
                  'lines ____________ .', 'out'],
                 ['A line was added that could not be left '
                  '____________ .', 'blank'],
                 ['One reply in three had become one in ____________ .',
                  'seven']]),
       'post': dict(kind='short',
          rubric='Answer in a few words.',
          example='What was most of the rewriting?  (taking lines out)',
          pairs=[['What did thirty-eight per cent of replies do?',
                  'produced a second query'],
                 ['How many of the fourteen lines were opening and '
                  'closing?', 'four'],
                 ['What one line was added?', 'we will advise by, and a '
                  'date'],
                 ['What was the review careful not to claim?',
                  'that wording could prevent every second query']])}),
],

speaking=[
 dict(title='Reading your own reply aloud',
      rubric='Read a reply aloud and strike out every sentence that carries '
             'no fact.',
      how='In pairs. A reads one sentence at a time. B asks after each one: '
          'what does the reader now know? Swap.',
      point='A sentence that survives being read aloud with that question '
            'after it belongs in the reply.',
      genre='desk role-play',
      icons=['statement', 'speech', 'pen', 'tick'],
      frame=[['Change this', 'to this'],
             ['we refer to your message', 'any empty opening you have seen'],
             ['the matter is receiving attention',
              'any empty middle sentence'],
             ['we trust this is in order', 'any empty closing'],
             ['12 November', 'any date you like']],
      conv=['Nour Tannous', 'Delal Osman'],
      conv_lines=[['L', 'Read me your first sentence.'],
                  ['R', 'We refer to your message and thank you for the '
                        'same.'],
                  ['L', 'What does the reader now know?'],
                  ['R', 'That I received it. The subject line said that.'],
                  ['L', 'So strike it. What is your real first line?'],
                  ['R', 'Further to your query of the twelfth.']],
      model=[['You', 'Read me your first sentence.'],
             ['Colleague', 'We refer to your message and thank you for the '
                           'same.'],
             ['You', 'What does the reader now know?'],
             ['Colleague', 'That I received it.'],
             ['You', 'The subject line told them that. Strike it.'],
             ['Colleague', 'Then I start with further to your query of the '
                           'twelfth.'],
             ['You', 'That is formal enough. Next line.'],
             ['Colleague', 'The matter is receiving our attention.'],
             ['You', 'What can they do with that sentence? Strike it too.']],
      checklist=['every sentence read aloud, one at a time',
                 'the question asked after each one',
                 'every empty sentence struck out',
                 'nothing struck out that carried a fact or a date']),

 dict(title='Counting their questions',
      rubric='Count the questions in a query out loud and point to the line '
             'in the reply that answers each one.',
      how='In pairs. A has the query, B has the reply. A reads the questions '
          'one by one; B must find the line. Swap.',
      point='Four questions, four lines, and the gap gets a line too.',
      genre='operations exchange',
      icons=['openform', 'tick', 'pen', 'escalladder'],
      frame=[['Change this', 'to this'],
             ['four questions', 'three, five, however many there are'],
             ['the relationship', 'any question with an obvious answer'],
             ['his son', 'any relationship you have seen on a file'],
             ['Thursday', 'any date before the deadline']],
      conv=['Bassel Ayoub', 'Delal Osman'],
      conv_lines=[['L', 'Question one: purpose of payment.'],
                  ['R', 'Line two: university fees, second year.'],
                  ['L', 'Question four: the relationship.'],
                  ['R', 'There is no line.'],
                  ['L', 'Then the query comes back.'],
                  ['R', 'His son. I will add the line now.']],
      model=[['You', 'I will read their questions. Find me the line.'],
             ['Colleague', 'Go on.'],
             ['You', 'Purpose of payment.'],
             ['Colleague', 'University fees, second year.'],
             ['You', 'Beneficiary address.'],
             ['Colleague', 'Customer does not know the street number.'],
             ['You', 'Relationship to the beneficiary.'],
             ['Colleague', 'There is no line for that one.'],
             ['You', 'Then add it. His son, in one line, before you send '
                     'it.']],
      checklist=['every question read out separately',
                 'a line found or admitted missing for each',
                 'the obvious one written down as well',
                 'the gap written as a line, not left blank']),

 dict(title='The holding reply, out loud',
      rubric='Say the two lines of a holding reply to a colleague, with the '
             'date in them.',
      how='In threes. A says the two lines, B is the other bank and may ask '
          'one question, C marks whether a date, a name and a number were '
          'all said. Rotate.',
      point='Two lines, a date, a name and a number, and nothing else.',
      genre='counter enquiry',
      icons=['calendar', 'person', 'phone', 'tick'],
      frame=[['Change this', 'to this'],
             ['Thursday 14 November', 'any date you can actually meet'],
             ['his son in Beirut', 'whoever holds the missing detail'],
             ['D. Osman, 2231 118', 'your own name and number'],
             ['sooner', 'at once, before Thursday']],
      conv=['Delal Osman', 'Araxi Boghossian'],
      conv_lines=[['L', 'I cannot answer until Thursday.'],
                  ['R', 'Then write that, with Thursday in it.'],
                  ['L', 'And my name and number.'],
                  ['R', 'Yours, not the branch.'],
                  ['L', 'And if Thursday slips?'],
                  ['R', 'You write again on Thursday with a new date.']],
      model=[['You', 'We have asked the customer and are waiting for him.'],
             ['Colleague', 'When will you know?'],
             ['You', 'We will advise by Thursday 14 November.'],
             ['Colleague', 'And if you do not?'],
             ['You', 'Then I will write again on Thursday with a new date.'],
             ['Colleague', 'Who do I ask in the meantime?'],
             ['You', 'D. Osman, 2231 118, if you need it sooner.'],
             ['Colleague', 'Not the branch number?'],
             ['You', 'Mine. A branch cannot answer a telephone at nine.']],
      checklist=['a date said out loud',
                 'a name and a number, not the branch',
                 'what happens if the date slips',
                 'no sentence about attention or in due course']),
],
writing=[
 dict(title='The subject line and the opening',
      rubric='Write the subject line and the first line of a reply. Two '
             'lines.',
      how='Alone, five minutes. Then swap and check that a reader with '
          'ninety messages could act on the subject line alone.',
      point='Their reference, the point, and one opening line.',
      genre='reply heading',
      icons=['statement', 'pen', 'tick', 'openform'],
      scaffold=['Their query reference',
                'The customer name or the payment reference',
                'What this message supplies, in three or four words',
                'The one opening line, with their date in it'],
      model=['Subject: QRY-889 — Nassar — purpose and account '
             'number supplied, address to follow',
             'Further to your query QRY-889 of 12 November.'],
      checklist=['their reference first',
                 'what the message supplies, in a few words',
                 'what is still to come, named',
                 'one opening line and no second one']),

 dict(title='One line for every question',
      rubric='Write the body of the reply. Four lines, one for each question '
             'in the query.',
      how='Alone, eight minutes. Then count their questions and count your '
          'lines. They must be the same number.',
      point='Four questions, four lines, and the gap is one of the lines.',
      genre='internal reply',
      icons=['openform', 'pen', 'attachment', 'calendar'],
      scaffold=['Question one, answered with the fact',
                'Question two, answered or the gap stated',
                'Question three, with who confirmed it and when',
                'Question four, including the obvious one',
                'The attachment, named'],
      model=['Purpose of payment: university fees, second year, Beirut.',
             'Beneficiary address: the customer states he does not know the '
             'street number; it will follow by 14 November.',
             'Account number 4471-33 was read back and confirmed by the '
             'customer on 12 November.',
             'Relationship: the beneficiary is the customer’s son.',
             'Please find attached the school letter dated 1 September.'],
      checklist=['one line for every question they asked',
                 'the gap written as a line, with a date',
                 'who confirmed what, and when',
                 'the attachment named, not just attached']),

 dict(title='The whole reply, one screen',
      rubric='Write the complete reply. All five parts, no more than nine '
             'lines.',
      how='Alone, twelve minutes. Then read a partner’s aloud and '
          'strike out any sentence that carries no fact.',
      point='Five parts, nine lines, every question answered and a date at '
            'the end.',
      genre='complete reply',
      icons=['statement', 'openform', 'attachment', 'calendar'],
      scaffold=['The subject line',
                'One opening line',
                'One line for each question',
                'The attachment, named',
                'The next step with a date, then your name and number'],
      model=['Subject: QRY-889 — Nassar — purpose and account '
             'number supplied, address to follow',
             'Further to your query QRY-889 of 12 November.',
             'Purpose of payment: university fees, second year, Beirut.',
             'Account number 4471-33 confirmed by the customer on 12 '
             'November.',
             'Relationship: the beneficiary is the customer’s son.',
             'Beneficiary address: the customer does not know the street '
             'number.',
             'Please find attached the school letter dated 1 September.',
             'We will advise the street number by 14 November.',
             'D. Osman, Relationship Officer, 2231 118'],
      checklist=['nine lines or fewer',
                 'all five parts present',
                 'no sentence whose only content is politeness',
                 'a date for what is still to come',
                 'a name and a number, not a branch']),
],

cases_intro='Three situations from one week of correspondence. Work in '
            'threes: two argue it out and one holds the query and reads '
            'back, line by line, what the reply would actually say. Ten '
            'minutes each for the first two, fifteen for the third.',
cases=[
 dict(title='The reply that said nothing', tier='B',
      who=['Delal Osman'],
      point='A reply can be perfectly polite, perfectly formal and carry no '
            'information at all.',
      situation=['A reply went out of your branch yesterday and the query '
                 'has come back this morning. The reply is five lines long. '
                 'It thanks the other bank for their message, says the '
                 'matter is receiving attention, says the customer is being '
                 'contacted, trusts this is in order and remains at their '
                 'service.',
                 'The officer who wrote it has been at the bank eleven years '
                 'and writes like this because she was taught to. She is not '
                 'careless and the file behind the reply is complete: the '
                 'customer answered two of the three questions on Tuesday '
                 'and the third is coming on Thursday.'],
      facts=['The reply is five lines and carries no fact.',
             'The customer answered two questions on Tuesday.',
             'The third answer is expected Thursday.',
             'The officer was taught to write this way.'],
      question='What does the reply say instead, and what do you say to her?',
      questions=['What exactly could the other bank do with the five lines '
                 'as they stand?',
                 'Write the five lines again with the facts she already has.',
                 'She says this is how formal letters are written. Answer '
                 'her in your own words.'],
      how='In threes. Ten minutes. One is the officer, one the reviewer, one '
          'reads each line aloud and asks what the reader now knows.',
      ask='Say your first replacement line out loud.',
      words=['the reply', 'to advise', 'to follow up', 'the sign-off'],
      language=[['Naming the problem without blaming',
                 ['Every line here is polite and none of them is a fact.',
                  'The other bank cannot act on any of these five lines.']],
                ['Putting the facts in',
                 ['The customer answered two of the three on Tuesday.',
                  'We will advise the third by Thursday.']],
                ['Answering the habit',
                 ['It is how letters were written. It is not how they are '
                  'read.',
                  'A reader with ninety messages wants the fact in line '
                  'one.']]]),

 dict(title='The question nobody answered twice', tier='B',
      who=['Delal Osman', 'Bassel Ayoub'],
      point='The question an officer thinks is too obvious to answer is the '
            'one that sends the query back.',
      situation=['Three queries this month have come back a second time, and '
                 'in all three the missing line was the same kind of thing: '
                 'the relationship between the customer and the beneficiary. '
                 'Each time the answer was in the file and each time it '
                 'seemed too obvious to type.',
                 'Your colleague points out, correctly, that the standard '
                 'reply in the system has three blank lines and these queries '
                 'ask four things. Officers fill the three blanks and send '
                 'it. Nobody has ever been told to add a line.'],
      facts=['Three repeat queries this month, one missing line each.',
             'The answer was in the file every time.',
             'The standard reply has three blank lines.',
             'The queries regularly ask four things.'],
      question='What goes out today, and what do you ask for?',
      questions=['Why is obvious not an answer when the reader cannot see '
                 'your file?',
                 'How would you change the standard reply, in one sentence?',
                 'An officer says she filled in every blank. Say why that is '
                 'the point and not an excuse, in your own words.'],
      how='In threes. Ten minutes. One argues for the officers, one for '
          'correspondence, one reads the standard reply aloud as it is now.',
      ask='Say the one line you would add to the standard reply.',
      words=['the reply', 'the subject line', 'the house style',
             'to advise'],
      language=[['Naming the cause',
                 ['Three blanks on the form, four questions in the query.',
                  'Everybody filled in every blank.']],
                ['Keeping people out of it',
                 ['Nobody was ever told to add a line.',
                  'The answer was in the file each time.']],
                ['Asking for the change',
                 ['Could the standard reply end with an open line?',
                  'One line per question, however many they ask.']]]),

 dict(title='The three days of silence', tier='C',
      who=['Delal Osman', 'Nour Tannous'],
      point='Silence while you wait for a perfect answer reads, at the far '
            'end, exactly like silence because nobody is working on it.',
      situation=['A payment of nine thousand dollars has been held abroad '
                 'for eleven days. The query arrived on the first day. Your '
                 'branch could have answered two of its three questions on '
                 'the second day and chose to wait until the customer '
                 'supplied the third, which he did on the ninth.',
                 'In those seven days the other bank telephoned four times '
                 'and finally wrote to the head office asking whether Barada '
                 'Bank intended to answer at all. The reply that eventually '
                 'went was excellent: complete, exact, five lines. Head '
                 'office has asked your branch to explain the delay, and the '
                 'officer who waited did so in order to send one good reply '
                 'rather than two incomplete ones.'],
      facts=['Eleven days held; the query arrived on day one.',
             'Two of the three answers existed on day two.',
             'Four telephone calls and a letter to head office.',
             'The final reply was complete and exact.'],
      question='What do you write to head office, and what changes at the '
               'branch?',
      questions=['What was the officer actually trying to do, and why was it '
                 'reasonable?',
                 'What would the day-two holding reply have said, exactly?',
                 'Head office asks who is at fault. Answer in your own '
                 'words.'],
      how='In threes. Fifteen minutes. One is the officer, one is head '
          'office, one reads the dates aloud whenever anybody says the '
          'branch was slow.',
      ask='Say the two lines you would have sent on day two.',
      words=['the acknowledgement', 'to advise', 'to follow up',
             'the reply'],
      language=[['Defending the intention',
                 ['She was waiting so that the reply would be complete.',
                  'The reply she finally sent was exactly right.']],
                ['Naming what was missing',
                 ['Two lines on day two would have stopped four telephone '
                  'calls.',
                  'A date is not half an answer; it is an answer about '
                  'time.']],
                ['Saying what changes',
                 ['Any query older than one day gets a holding reply with a '
                  'date.',
                  'Two lines, a name and a number, and then wait properly.']]]),
],

review_intro='Six items. Four are drills and two are the work itself. The '
             'whole reply on one screen is what this unit is for, so give it '
             'the time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say which other term was the near '
             'miss.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='Two lines that buy three days.  →  acknowledgement',
      bank=['the reply', 'the subject line', 'the acknowledgement',
            'the attachment', 'to advise', 'to follow up', 'the sign-off',
            'the house style'],
      bank_head='The eight terms',
      pics=['statement', 'tick', 'attachment', 'pen'],
      pairs=[['It answers every question they asked, so it is a proper '
              '____________ .', 'reply'],
             ['Ninety messages, and they read the ____________ first.',
              'subject line'],
             ['Two lines saying it has arrived is an ____________ .',
              'acknowledgement'],
             ['A paper sent with the message is the ____________ .',
              'attachment'],
             ['In a reply you do not tell, you ____________ .', 'advise'],
             ['Say who will ____________ up, and name the day.', 'follow'],
             ['A name and a telephone number belong in the ____________ .',
              'sign-off'],
             ['Whether the date is written 14 November or 14/11 is settled '
              'by the ____________ .', 'house style']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the reply', 'envelope'), ('the subject line', 'statement'),
           ('the acknowledgement', 'tick'),
           ('the attachment', 'attachment'), ('to advise', 'speech'),
           ('to follow up', 'calendar'), ('the sign-off', 'pen'),
           ('the house style', 'book')], cols=4,
          note='Cover the words and say them from the pictures.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase, with its '
              'article.'),

 dict(title='Four sentences, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the one you '
             'would send, and say what the other one is missing.',
      how='Your teacher reads each pair twice, at normal speed. Do not look '
          'at the page while you listen.',
      example='a) The position is being reviewed.   b) We wrote to him on '
              'Monday.  →  b',
      bank=['no fact in it', 'no date in it', 'a noun doing a verb’s '
            'work', 'politeness only'],
      bank_head='What the other one is missing',
      pics=['speech', 'calendar', 'openform', 'tick'],
      pairs=[['a) The position is being reviewed.   b) We wrote to him on '
              'Monday.', 'b'],
             ['a) We will write again shortly.   b) We will advise by 21 '
              'November.', 'b'],
             ['a) Receipt of the contract is acknowledged.   b) The contract '
              'arrived on 18 November.', 'b'],
             ['a) We remain at your service.   b) D. Osman, 2231 118.',
              'b']],
      fig=F.phrase_box('FOUR PAIRS, FOUR FAULTS',
          [('no fact', ['The position is being reviewed.']),
           ('no date', ['We will write again shortly.']),
           ('a noun doing a verb’s work',
            ['Receipt of the contract is acknowledged.']),
           ('politeness only', ['We remain at your service.'])],
          note='Name the fault before you choose the replacement.'),
      fig_cap='Four faults, and all four of them sound perfectly '
              'professional read aloud.'),

 dict(title='Four replies, cold', skill='reading', kind='short',
      rubric='Read each reply as it stands, then say which of the five parts '
             'is missing and what you would add.',
      how='One sentence each. Name the missing part, then give the line.',
      example='Subject: our reference BRD-2411.  →  no point in the '
              'subject line: say what it supplies',
      bank=['the point of the subject line', 'a line for one question',
            'the attachment named', 'a date for the next step'],
      bank_head='What goes missing',
      pics=['statement', 'openform', 'attachment', 'calendar'],
      pairs=[['Subject: our reference BRD-2411-00934.',
              'the point of the subject line'],
             ['Three answers to a query that asked four things.',
              'a line for one question'],
             ['Please find attached as requested.',
              'the attachment named'],
             ['We will advise in due course.',
              'a date for the next step']],
      fig=F.form_annotated('ONE COMPLETE REPLY, AND FOUR GAPS',
          'the same reply, five ways',
          [['complete', 'Subject: QRY-889 — purpose and number '
                        'supplied, address to follow'],
           ['no point', 'Subject: our reference BRD-2411-00934'],
           ['a question short', 'three answers to four questions'],
           ['attachment unnamed', 'Please find attached as requested.'],
           ['no date', 'We will advise in due course.']],
          callouts=[(0, 'A reader can act on this without opening the '
                        'message.'),
                    (4, 'In due course is the phrase that costs the most '
                        'days.')],
          note='Four of these five bring the query back within a week.'),
      fig_cap='Five versions of one reply. Only the first one closes '
              'anything.'),

 dict(title='Register, under pressure', skill='grammar', kind='short',
      rubric='Rewrite each sentence short and exact, and say in three words '
             'what was wrong.',
      how='Say the correction aloud, then name the fault.',
      example='Confirmation has been obtained.  →  The customer '
              'confirmed it — a noun doing a verb’s work',
      bank=['a noun doing a verb’s work', 'no date in it',
            'no fact in it', 'two openings'],
      bank_head='Four faults',
      pics=['openform', 'calendar', 'speech', 'tick'],
      pairs=[['Receipt of your query is acknowledged.',
              'We have your query'],
             ['Advice of the value date will be given later.',
              'We will advise the value date by Thursday'],
             ['The position is being reviewed.',
              'We asked the customer this morning'],
             ['We thank you for your message. With reference to the same.',
              'Further to your query of the eighteenth']],
      fig=F.mini_table('THE FOUR FAULTS AND THE ONE TEST',
          ['What went wrong', 'The test that catches it'],
          [['a noun built on a verb', 'where is the verb? put it back to '
            'work'],
           ['a promise with no day', 'what date can they plan around?'],
           ['a sentence with no fact', 'what does the reader now know?'],
           ['two opening lines', 'has the subject line already said this?']],
          highlight=[2]),
      fig_cap='Four faults, one test each. The third test will remove more '
              'lines from your writing than the other three together.'),

 dict(title='Read a reply aloud', skill='speaking',
      rubric='In pairs: read a reply you have written aloud, one sentence at '
             'a time, and let your partner ask what the reader now knows.',
      how='Four minutes. Your partner counts the sentences struck out. A '
          'nine-line reply should lose none.',
      model=['Further to your query QRY-889 of 12 November.',
             'Purpose of payment: university fees, second year, Beirut.',
             'Account number 4471-33 confirmed by the customer on 12 '
             'November.',
             'Relationship: the beneficiary is the customer’s son.',
             'We will advise the street number by 14 November.'],
      checklist=['every sentence read separately',
                 'the question asked after each one',
                 'no sentence surviving that carries no fact',
                 'the date read out as part of the reply',
                 'the name and number read out at the end'],
      fig=F.step_sequence('READING A REPLY ALOUD',
          ['read one sentence, then stop',
           'ask what the reader now knows',
           'strike it if the answer is nothing',
           'check their questions against your lines',
           'read the last line and look for a date in it'],
          stop_points=[3],
          note='The stop point is the count. It takes thirty seconds and it '
               'is where repeat queries are prevented.'),
      fig_cap='Five moves, two minutes, and a reply that does not come '
              'back.'),

 dict(title='A holding reply, two lines', skill='writing',
      rubric='Write the holding reply for a query you cannot answer until '
             'Thursday.',
      how='Two lines and a sign-off. A date, a name and a number, and no '
          'sentence about attention.',
      model=['Further to your query QRY-901 of 18 November.',
             'We have asked the customer and are waiting for his reply; we '
             'will advise by Thursday 21 November.',
             'D. Osman, Relationship Officer, 2231 118'],
      checklist=['one opening line with their reference',
                 'what you have actually done so far',
                 'a date they can plan around',
                 'a name and a number, not the branch',
                 'nothing about attention or due course'],
      fig=F.mini_table('WHAT EACH LINE OF A HOLDING REPLY IS FOR',
          ['The line', 'The question it answers'],
          [['further to your query of the eighteenth',
            'which message is this about?'],
           ['we have asked the customer', 'is anybody doing anything?'],
           ['we will advise by Thursday', 'when can I stop waiting?'],
           ['D. Osman, 2231 118', 'who do I telephone?']],
          highlight=[2]),
      fig_cap='Four parts, three lines. The third is the one that stops the '
              'telephone ringing on Wednesday.'),
],

phrase_note='Four groups. The first two are the unit; the last two are what '
            'you write when you cannot answer yet and when you are asking '
            'them for something.',
phrases=[['Opening and closing a reply',
          ['Further to your query QRY-889 of 12 November.',
           'Please advise if anything further is required.',
           'D. Osman, Relationship Officer, 2231 118.']],
         ['Answering a question in one line',
          ['Purpose of payment: university fees, second year.',
           'The customer confirmed the number on 12 November.',
           'The beneficiary is the customer’s son.']],
         ['When you cannot answer yet',
          ['We have asked the customer and are waiting for him.',
           'We will advise by Thursday 21 November.',
           'The customer states he does not know the street number.']],
         ['When you need something from them',
          ['Please confirm whether the account has been credited.',
           'Please advise what further document is required.',
           'We would be grateful for your reply by Friday.']]],
phrase_fig_title='TWELVE SENTENCES',
phrase_fig_cap='Twelve sentences. The third group is the one to learn by '
               'heart, because it is the one you will need on a day when you '
               'have nothing good to report.',

fluency=dict(title='A reply in sixty seconds',
    rubric='Say a whole reply aloud, all five parts, in sixty seconds.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All five parts every time.',
    point='You can say a complete reply at the speed of a real morning.',
    content=['Further to your query QRY-889 of 12 November.',
             'Purpose of payment: university fees, second year.',
             'Account number confirmed by the customer on 12 November.',
             'The beneficiary is the customer’s son.',
             'We will advise the street number by 14 November.',
             'D. Osman, 2231 118, if you need it sooner.'],
    words=['the reply', 'the subject line', 'the attachment', 'to advise',
           'to follow up', 'the sign-off'],
    icons=['statement', 'openform', 'calendar', 'pen'],
    ask='Which of the five parts fell out first when you had only sixty '
        'seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='THE ANSWER YOU WRITE BACK, ON ONE PAGE',
end_fig_steps=['Formal means short and exact. It is not politeness, and '
               'politeness is not a sentence.',
               'One opening line: further to your query of the twelfth. '
               'Then stop referring and start answering.',
               'One line for every question they asked, including the one '
               'that looks too obvious to type.',
               'A question you cannot answer still gets a line, with a date '
               'on it.',
               'Name the attachment, or the reader has to guess what it '
               'proves.',
               'Put the verb back to work: the customer confirmed it, not '
               'confirmation has been obtained.',
               'End with a day, a name and a number, because a branch cannot '
               'answer a telephone at nine.'],
end_fig_cap='The whole of Unit 5 on one page.',
end_fig_note='Seven lines. The third is the one that stops a query coming '
             'back, and the last is the one that stops it being telephoned '
             'about.',
p10_ask='Which of the seven lines would change the next reply you write?',
p10_recap=['You can write a reply that answers every question in a query, '
           'including the gaps.',
           'You can tell a formal sentence that carries a fact from one that '
           'only sounds professional.',
           'You can send a holding reply that stops the telephone ringing, '
           'because it has a date in it.'],
)
