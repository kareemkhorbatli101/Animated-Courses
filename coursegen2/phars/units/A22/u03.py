# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=3,
level='A2.2',
title='The Prescription, Line by Line',
strap='CEFR A2.2  ·  Grammar: must be signed, must carry: requirement in the passive  '
      '·  The paper as a message, and what every line is for',
threads={'domain': ['the prescription', 'its lines', 'what makes it valid'],
         'function': ['naming the parts', 'stating requirements', 'testing completeness']},
can_do=['name the lines of a prescription in the order they are read',
        'say what each line is for, and what goes wrong without it',
        'state a requirement in the passive: the paper must be signed',
        'test a paper for completeness and name the missing line',
        'write a short answer on why a line is required'],
recycles='the dose forms and their names, from Unit 2; the bench and the basket, from Unit 1',
prepares='Unit 4, where the directions line becomes the label',

warm=['What is written on a prescription in your country, from the top of the paper '
      'to the bottom?',
      'Who is a prescription really written to — the patient who carries it, or '
      'somebody else?',
      'Which line would you miss first: the date, the signature, or the strength?'],
warm_fig=F.form_annotated('THE PAPER, BEFORE THE NAMES', 'PRESCRIPTION',
    [('?', 'a block of patient details at the top'),
     ('?', 'a small line with a day in it'),
     ('?', 'one line for each medicine, in four parts'),
     ('?', 'a handwritten mark near the bottom'),
     ('?', 'a printed name under the mark')],
    callouts=[(2, 'the lines this unit spends longest on'),
              (3, 'the mark that makes the paper real')]),
warm_fig_cap='The paper with its names removed. By the end of the unit, every '
             'question mark has a name and a job.',
warm_fig2=F.icon_cards('THE LINES, AS PICTURES',
    [('the heading','form'),('the date','calendar'),('an item line','pillbottle'),
     ('the signature','signature')], cols=4,
    note='Four of the lines. The unit adds the rest, and the reasons.'),
warm_fig2_cap='Four lines as pictures to point at.',
warm_fig_alt='A prescription drawn with question marks instead of labels: a details '
             'block, a date line, item lines in four parts, a handwritten mark and a '
             'printed name, with two callouts.',

preview_intro='Everything in this unit uses these eight terms and these ten sentences. '
              'Read this page first, and say each term out loud as you meet it. The '
              'lines of the paper sit under everything a dispensary does.',
set_fig_title='THE EIGHT TERMS OF UNIT 3',
set_fig_cap='The eight terms you will be able to define by the end of this unit.',
set=[
 dict(term='a prescription', pos='noun', thread='domain',
      definition='a written order for a medicine, sent by a prescriber to a pharmacy',
      example='A prescription is a message, and the patient is its carrier, not its reader.',
      collocation='write a prescription  ·  a paper prescription', recycle=[3, 4, 10]),
 dict(term='a line', pos='noun', thread='domain',
      definition='one row of the paper, carrying one kind of information',
      example='Each line of the paper has one job, and the jobs do not overlap.',
      collocation='the date line  ·  line by line', recycle=[3, 4, 8]),
 dict(term='the prescriber', pos='noun', thread='domain',
      definition='the person with the legal right to order a medicine',
      example='The prescriber owns every decision about the medicine on the paper.',
      collocation='the prescriber’s signature  ·  contact the prescriber', recycle=[3, 7, 10]),
 dict(term='the heading', pos='noun', thread='domain',
      definition='the block at the top that says who the patient is',
      example='The heading carries the name and the address, and it is read first.',
      collocation='in the heading  ·  the patient’s heading', recycle=[3, 4, 9]),
 dict(term='the signature', pos='noun', thread='domain',
      definition='the prescriber’s handwritten mark that makes the paper real',
      example='Without the signature, the paper is a note, not a prescription.',
      collocation='signed and dated  ·  the signature line', recycle=[3, 7, 10]),
 dict(term='the strength', pos='noun', thread='domain',
      definition='the part of an item line that says how strong the medicine is',
      example='The strength is written by the prescriber and copied by everybody else.',
      collocation='the strength line  ·  check the strength', recycle=[3, 6, 8]),
 dict(term='the quantity', pos='noun', thread='domain',
      definition='the part of an item line that says how much is to be supplied',
      example='The quantity decides what leaves the shelf, so it is read twice.',
      collocation='the quantity line  ·  count the quantity', recycle=[3, 6, 8]),
 dict(term='valid', pos='adjective', thread='domain',
      definition='accepted by the law: complete, signed and in date',
      example='A valid prescription is one the law lets the pharmacy act on.',
      collocation='a valid prescription  ·  no longer valid', recycle=[3, 7, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the date line', definition='the line that says which day the paper was written',
      example='The date line tells the law how old the message is.'),
 dict(term='an item line', definition='one medicine’s whole row: name, strength, quantity, directions',
      example='A paper with two medicines has two item lines.'),
 dict(term='the printed name', definition='the prescriber’s name in print, under the signature',
      example='The printed name lets strangers read who signed.'),
 dict(term='the directions', definition='the words that tell the patient how to take the medicine',
      example='The directions are copied onto the label, word for word.'),
 dict(term='an electronic prescription', definition='the same message, sent on the screen instead of paper',
      example='An electronic prescription cannot be sent with its date missing.'),
 dict(term='a private prescription', definition='a prescription written outside the public system',
      example='A private prescription follows the same shape with different paperwork.'),
 dict(term='an abbreviation', definition='a shortened way of writing a word',
      example='An abbreviation saves the writer time and can cost the reader more.'),
 dict(term='incomplete', definition='missing at least one required line',
      example='An incomplete paper stops at the query desk, not at the bench.'),
 dict(term='the query desk', definition='where an incomplete paper waits while its question is asked',
      example='The query desk is a place in small pharmacies and a book in most.'),
 dict(term='the top copy', definition='the first sheet of a paper prescription',
      example='The top copy is the legal one; a photograph of it is not.'),
],

phrase_fig_title='HOW A REQUIREMENT IS STATED',
phrase_fig_cap='Ten sentence frames. Every rule about the paper is built from them.',
phrases=[
 ('Stating what must be there',
  ['The paper must be signed by the prescriber.',
   'Every item line must carry a strength and a quantity.',
   'The heading must name the patient.']),
 ('Stating what must not happen',
  ['The paper must not be changed by anyone except the prescriber.',
   'A missing line must not be guessed.']),
 ('Testing a paper',
  ['Is it signed? Is it dated? Is it complete?',
   'This one is valid: complete, signed and in date.']),
 ('Naming the failure',
  ['This paper is incomplete: the date line is empty.',
   'Without the signature, it is a note, not a prescription.']),
],
phrase_note='Say the whole frame. A requirement without must is only a habit.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the figure above. Do this before you read anything else in this unit.',
  pairs=[('a prescription', 'a written order sent by a prescriber to a pharmacy'),
         ('the heading', 'the block that says who the patient is'),
         ('the signature', 'the handwritten mark that makes the paper real'),
         ('the strength', 'the part that says how strong the medicine is'),
         ('the quantity', 'the part that says how much is to be supplied'),
         ('valid', 'accepted by the law: complete, signed and in date')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='Without the signature, the paper is a note, not a prescription.',
      how='The eight terms are on the preview page.',
      pairs=[('Without the ____________, the paper is a note, not a prescription.', 'signature'),
             ('The ____________ carries the name and the address.', 'heading'),
             ('The ____________ owns every decision about the medicine.', 'prescriber'),
             ('The ____________ says how strong the medicine is.', 'strength'),
             ('The ____________ decides what leaves the shelf.', 'quantity'),
             ('A ____________ prescription is one the law lets us act on.', 'valid'),
             ('Each ____________ of the paper has one job.', 'line'),
             ('A ____________ is a message, and the patient is its carrier.', 'prescription')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that does not, and say why.',
      how='There is more than one good reason in some lines. Say yours out loud.',
      example='the heading / the date line / the signature / the prescriber  —  the prescriber is a person, not a line',
      bank=['a line of the paper', 'a person', 'a state of the paper', 'a part of an item line'],
      bank_head='The four groups these words fall into',
      pics=['a line', 'the prescriber', 'valid', 'the strength'],
      pairs=[('the heading / the date line / the signature / the prescriber', 'the prescriber'),
             ('the strength / the quantity / the directions / the query desk', 'the query desk'),
             ('valid / incomplete / in date / the top copy', 'the top copy'),
             ('an electronic prescription / a private prescription / a paper one / an abbreviation', 'an abbreviation'),
             ('the printed name / the signature / the heading / to supply', 'to supply')]),
 dict(kind='gap', rubric='Put the word that goes with it, and say why the two live together.',
      example='a valid prescription',
      how='These are the pairs the dispensary speaks in. Learn them together.',
      pairs=[('a ____________ prescription', 'valid'),
             ('signed and ____________', 'dated'),
             ('the ____________ line', 'date'),
             ('check the ____________', 'strength'),
             ('count the ____________', 'quantity'),
             ('line by ____________', 'line')]),
 dict(kind='short', rubric='Define it in one sentence, out loud, then in writing.',
      example='the signature  (The signature is the prescriber’s handwritten mark that makes the paper real.)',
      how='Use the frames from the preview page. A definition needs a verb.',
      pairs=[('the signature', 'the prescriber’s handwritten mark that makes the paper real'),
             ('the heading', 'the block at the top that says who the patient is'),
             ('the strength', 'the part of an item line that says how strong the medicine is'),
             ('the quantity', 'the part that says how much is to be supplied'),
             ('valid', 'accepted by the law: complete, signed and in date'),
             ('a prescription', 'a written order sent by a prescriber to a pharmacy')]),
],

g_point='must be signed, must carry: requirement in the passive',
g_source='the requirement frames on the preview page',
g_rule=['A requirement names no person, because it is true for every person: the '
        'paper must be signed.',
        'Make it with must be and the third form: signed, dated, named — or '
        'with must carry for what sits on the paper.',
        'The negative requirement says never: the paper must not be changed.',
        'Need not releases: the heading need not repeat the prescriber’s name, '
        'because the printed name carries it.'],
g_mnemonic_title='THREE FRAMES, THREE FORCES',
g_mnemonic=[('must be …', 'always: this has to happen',
             'The paper must be signed.', 'signature'),
            ('must not be …', 'never: this may not happen',
             'The paper must not be changed.', 'cross'),
            ('need not …', 'free: this is not required',
             'The heading need not repeat the name.', 'tick')],
g_mnemonic_cap='Always, never, free. Three forces, and the paper under all of them.',
g_mnemonic_note='If the force is unclear, ask: who gets in trouble, and for what?',
g_fig=('TWO WAYS TO STATE A RULE', 'AS A HABIT',
       ['We always check the date.', 'People usually sign here.',
        'You should look at the strength.', 'Nobody changes the paper.'],
       'AS A REQUIREMENT',
       ['The paper must be dated.',
        'The paper must be signed by the prescriber.',
        'Every item line must carry a strength.',
        'The paper must not be changed by anyone except the prescriber.'],
       'four habits, true until somebody is tired',
       'four requirements, true whoever is standing there'),
g_fig_cap='Both columns describe the same pharmacy. Only one of them is examinable.',
g_tasks=[
 dict(kind='gap', rubric='Write must be, must not be or need not.',
      example='The paper must be signed.',
      pairs=[('The paper ____________ signed by the prescriber.', 'must be'),
             ('The paper ____________ changed by anyone else.', 'must not be'),
             ('The heading ____________ repeat the prescriber’s name.', 'need not'),
             ('Every item line ____________ complete.', 'must be'),
             ('A missing line ____________ guessed.', 'must not be'),
             ('The quantity ____________ written twice.', 'need not')]),
 dict(kind='short', rubric='Turn the habit into a requirement.',
      example='We always check the date.  →  The paper must be dated.',
      pairs=[('We always check the date.', 'The paper must be dated.'),
             ('People usually sign here.', 'The paper must be signed by the prescriber.'),
             ('You should look at the strength.', 'Every item line must carry a strength.'),
             ('Nobody changes the paper.', 'The paper must not be changed by anyone except the prescriber.'),
             ('We like the heading complete.', 'The heading must name the patient.'),
             ('Guessing is a bad idea.', 'A missing line must not be guessed.')]),
 dict(kind='short', rubric='Answer the question with the right frame.',
      example='Does the paper need a signature?  →  Yes. It must be signed by the prescriber.',
      pairs=[('Does the paper need a signature?', 'Yes. It must be signed by the prescriber.'),
             ('May the pharmacy correct a line?', 'No. The paper must not be changed by anyone except the prescriber.'),
             ('Does the heading repeat the prescriber’s name?', 'No. It need not — the printed name carries it.'),
             ('Does every item line need a quantity?', 'Yes. Every item line must carry a quantity.'),
             ('May a missing line be guessed?', 'No. A missing line must not be guessed.'),
             ('Does the paper need a date?', 'Yes. It must be dated.')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the right word.',
      example='The paper must be signed. — correct',
      pairs=[('The paper must be sign by the prescriber.', 'signed'),
             ('The paper must not changed by anyone else.', 'be'),
             ('The heading need not to repeat the name.', 'repeat'),
             ('Every item line must carries a strength.', 'carry'),
             ('A missing line must not being guessed.', 'be'),
             ('The paper must be date and signed.', 'dated')]),
],

listen_intro='Three recordings. Each one is two minutes or less. Do the task before you '
             'listen, then the task while you listen, then the task after. The transcripts '
             'are at the back of this book, but do not read them first.',
listening=[
 dict(title='Lecture: a message with required parts', genre='lecture extract',
      what='a lecturer reading a prescription as a message, line by line',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('L', 'A prescription is a message with required parts.'),
                  ('L', 'The heading says who. The date says when.'),
                  ('L', 'The item lines say what, and the signature says: I order this.'),
                  ('R', 'Who is the message written to?'),
                  ('L', 'To the pharmacy. The patient carries it, and does not have to read it.')],
      conv_note='A lecture with one question from the floor, and the question is '
                'the one the whole unit answers.',
      conv_cap='The lecturer, and the five sentences the extract hangs on.',
      fig=F.step_sequence('THE MESSAGE, PART BY PART',
            ['The heading: who the patient is.',
             'The date: when the message was sent.',
             'The item lines: what is ordered, in four parts each.',
             'The signature and the printed name: who orders it, twice over.'],
            note='Four stops. The lecture visits them in reading order.'),
      fig_cap='The route, before you hear it.',
      script=[('Dr Ricci', 'Last week, the forms. Today, the paper that orders them.'),
              ('Dr Ricci', 'A prescription is a message with required parts.'),
              ('Dr Ricci', 'Required means the law asks for them, not the pharmacy.'),
              ('Dr Ricci', 'Take the parts in reading order, top to bottom.'),
              ('Dr Ricci', 'The heading says who: the patient’s name and address.'),
              ('Dr Ricci', 'Two people can share a name. Nobody shares both lines.'),
              ('Dr Ricci', 'The date says when the message was sent.'),
              ('Dr Ricci', 'A message with no date cannot be aged, and the law ages these messages.'),
              ('Dr Ricci', 'Then the item lines. One medicine, one line.'),
              ('Dr Ricci', 'Each line in four parts: name, strength, quantity, directions.'),
              ('Dr Ricci', 'The strength and the quantity are the prescriber’s numbers, never ours.'),
              ('Dr Ricci', 'We copy them. We query them. We do not invent them.'),
              ('Lina', 'Who is the message written to?'),
              ('Dr Ricci', 'To the pharmacy. The patient carries it, and does not have to read it.'),
              ('Dr Ricci', 'That is why every part must be on the paper itself.'),
              ('Dr Ricci', 'The carrier cannot be asked to fill the gaps.'),
              ('Dr Ricci', 'Last, the signature, and under it the printed name.'),
              ('Dr Ricci', 'The signature makes the order real. The printed name makes it readable.'),
              ('Dr Ricci', 'Together they answer the question every pharmacy must be able to answer:'),
              ('Dr Ricci', 'who ordered this, and could we reach them by lunchtime?'),
              ('Dr Ricci', 'A paper with all its parts, signed and in date, is called valid.'),
              ('Dr Ricci', 'Valid is a legal word, and it is the first test every paper must pass.'),
              ('Dr Ricci', 'Next week: the directions line grows up and becomes the label.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what you expect the lecture to say.',
          how='Look at the route figure. Decide, then listen.',
          example='The lecture reads the paper   a) bottom up   b) top to bottom   c) items first.   Answer: b',
          bank=['the heading', 'the date', 'the item lines', 'the signature'],
          bank_head='The four stops of the lecture',
          pics=['the heading', 'the date', 'an item line', 'the signature'],
          pairs=[('Required parts are asked for by   a) the pharmacy   b) the law   c) habit', 'b'),
                 ('The strength and quantity belong to   a) the pharmacy   b) the patient   c) the prescriber', 'c'),
                 ('The message is written to   a) the patient   b) the pharmacy   c) the family', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='A prescription is a message with required parts.',
               pairs=[('A prescription is a message with required ____________.', 'parts'),
                      ('Two people can share a name. Nobody shares both ____________.', 'lines'),
                      ('A message with no date cannot be ____________.', 'aged'),
                      ('We copy them. We query them. We do not ____________ them.', 'invent'),
                      ('The patient carries it, and does not have to ____________ it.', 'read'),
                      ('The signature makes the order ____________.', 'real')])},
      post=dict(kind='short', rubric='Answer in one or two words.',
               example='Who asks for the required parts?  (the law)',
               pairs=[('Who asks for the required parts?', 'the law'),
                      ('Why are both heading lines needed?', 'nobody shares both'),
                      ('Whose numbers are the strength and quantity?', 'the prescriber’s'),
                      ('What makes the order readable?', 'the printed name'),
                      ('What is next week about?', 'the label')])),
 dict(title='Tutorial: why sign twice?', genre='tutorial',
      what='a tutorial group testing why the paper carries a signature and a printed name',
      speakers=['Dr Sofia Ricci', 'Marcus Oyelaran', 'Lina Petrova'],
      conv_lines=[('L', 'The paper names the prescriber twice. Why?'),
                  ('R', 'The signature is for the law, the print is for the reader?'),
                  ('L', 'Go on. What can each one do that the other cannot?'),
                  ('R', 'A signature proves. A printed name informs.'),
                  ('L', 'Good. Now say what happens when each is missing.')],
      conv_cap='The tutor and two students, splitting one puzzle into two jobs.',
      fig=F.mini_table('SIGNATURE AND PRINTED NAME, SIDE BY SIDE',
            ['', 'The signature', 'The printed name'],
            [['What it does', 'makes the order real', 'makes the signer readable'],
             ['Who can read it', 'often nobody', 'everybody'],
             ['Missing means', 'not a prescription yet', 'a telephone hunt for the signer'],
             ['Can one replace the other?', 'no', 'no']],
            highlight=[0]),
      fig_cap='The table the tutorial builds, row by row.',
      script=[('Dr Ricci', 'A question before you go.'),
              ('Dr Ricci', 'The paper names the prescriber twice: a signature, and a printed name.'),
              ('Dr Ricci', 'Why twice? One of them should be enough.'),
              ('Marcus', 'The signature is for the law, and the print is for the reader?'),
              ('Dr Ricci', 'Go on. What can each one do that the other cannot?'),
              ('Marcus', 'A signature proves. Nobody can sign for you.'),
              ('Lina', 'And a printed name informs. Anybody can read it.'),
              ('Dr Ricci', 'Good. Now cross them over.'),
              ('Dr Ricci', 'Could a printed name prove the order?'),
              ('Lina', 'No. Anybody can print a name.'),
              ('Dr Ricci', 'Could a signature alone inform the reader?'),
              ('Marcus', 'No. Most signatures cannot be read at all.'),
              ('Dr Ricci', 'So the paper needs both, doing different jobs.'),
              ('Dr Ricci', 'Now say what happens when each is missing.'),
              ('Lina', 'No signature: the paper is not a prescription yet. Nothing is supplied.'),
              ('Marcus', 'No printed name: the paper is real, but nobody can say who signed it.'),
              ('Marcus', 'The pharmacy has a telephone hunt instead of a name.'),
              ('Dr Ricci', 'Exactly. One failure stops the paper. The other slows every question about it.'),
              ('Dr Ricci', 'Write the pair in your notebooks as two sentences.'),
              ('Lina', 'The signature makes the order real.'),
              ('Marcus', 'The printed name makes the signer readable.'),
              ('Dr Ricci', 'Both would earn the mark. Off you go.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what you expect the puzzle to be.',
          how='Look at the table. Decide, then listen.',
          example='The puzzle is about   a) two names   b) two dates   c) two papers.   Answer: a',
          bank=['proves', 'informs', 'stops the paper', 'slows the questions'],
          bank_head='The four ideas the answer needs',
          pics=['the signature', 'the printed name', 'cross', 'phone'],
          pairs=[('A signature   a) informs   b) proves   c) decorates', 'b'),
                 ('A printed name   a) proves   b) informs   c) orders', 'b'),
                 ('A missing printed name causes   a) no supply   b) a telephone hunt   c) nothing', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='The paper names the prescriber twice.',
               pairs=[('The paper names the prescriber ____________.', 'twice'),
                      ('A signature ____________. Nobody can sign for you.', 'proves'),
                      ('And a printed name ____________.', 'informs'),
                      ('Anybody can ____________ a name.', 'print'),
                      ('Most signatures cannot be ____________ at all.', 'read'),
                      ('The pharmacy has a telephone ____________ instead of a name.', 'hunt')])},
      post=dict(kind='short', rubric='Answer in one or two words.',
               example='How many times is the prescriber named?  (twice)',
               pairs=[('How many times is the prescriber named?', 'twice'),
                      ('What can nobody do for you?', 'sign'),
                      ('What can anybody do?', 'print a name'),
                      ('Which failure stops the paper?', 'no signature'),
                      ('Which failure slows the questions?', 'no printed name')])),
 dict(title='In the teaching dispensary: find the missing line', genre='clinical supervision',
      what='a teaching pharmacist with four practice papers, each missing something',
      speakers=['Petra Horakova', 'Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'Four papers. Each one fails the test somewhere.'),
                  ('R', 'This one has no date.'),
                  ('L', 'So what is it, and what does it need?'),
                  ('R', 'Incomplete. It needs the writer, not a guess.'),
                  ('L', 'Good. Next paper.')],
      conv_cap='The pharmacist, two students, and four papers built to fail.',
      fig=F.exchange('THE COMPLETENESS ROUND', 'THE PHARMACIST',
            ['Test this paper.', 'What is missing?', 'What is it now: valid or not?',
             'What does it need?'],
            'THE STUDENTS',
            ['Read it top to bottom.', 'Name the empty line.', 'Say the state, with the reason.',
             'Name the next move, never a guess.'],
            note='Four questions per paper. Every answer is one sentence.'),
      fig_cap='The shape of the round: four questions, asked of four papers.',
      script=[('Petra', 'Good afternoon. Four papers on the bench.'),
              ('Petra', 'They are practice papers, and each one fails the test somewhere.'),
              ('Petra', 'Lina. Paper one. Read it top to bottom, out loud.'),
              ('Lina', 'Heading complete. Date — there is no date.'),
              ('Petra', 'So what is it, and what does it need?'),
              ('Lina', 'Incomplete. It needs the writer to confirm the date. Not a guess.'),
              ('Petra', 'Good. Marcus, paper two.'),
              ('Marcus', 'Heading, date, one item line… the strength is empty.'),
              ('Petra', 'Can we fill it from the patient’s record?'),
              ('Marcus', 'No. The record shows the past. Only the writer orders the present.'),
              ('Petra', 'Well said. Paper three, Lina.'),
              ('Lina', 'Everything is here… no. The signature line is empty.'),
              ('Petra', 'And so?'),
              ('Lina', 'It is a note, not a prescription. Nothing is supplied on it.'),
              ('Petra', 'Paper four, Marcus. This one is harder.'),
              ('Marcus', 'Heading, date, item lines, signature, printed name… it all seems there.'),
              ('Petra', 'Read the date again.'),
              ('Marcus', 'Oh. It is from last year. The paper is out of date.'),
              ('Petra', 'So complete is not the same as valid.'),
              ('Marcus', 'Valid is complete, signed and in date. This one is complete and dead.'),
              ('Petra', 'A hard way to say it, and correct.'),
              ('Petra', 'Remember the order of the test: complete first, then signed, then in date.'),
              ('Petra', 'Thursday we follow an incomplete paper to the query desk.'),
              ('Lina', 'Does the query desk get its own lesson?'),
              ('Petra', 'It gets its own week. Off you go.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a completeness round asks for.',
          how='Look at the exchange figure. Decide, then listen.',
          example='Each paper gets   a) one question   b) four questions   c) a mark.   Answer: b',
          bank=['no date', 'no strength', 'no signature', 'out of date'],
          bank_head='The four failures, one per paper',
          pics=['the date', 'the strength', 'the signature', 'book'],
          pairs=[('Paper one is missing   a) the date   b) the heading   c) the signature', 'a'),
                 ('The strength can be filled from the record   a) yes   b) no   c) sometimes', 'b'),
                 ('Paper four fails because it is   a) unsigned   b) out of date   c) unheaded', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='Each one fails the test somewhere.',
               pairs=[('Each one fails the ____________ somewhere.', 'test'),
                      ('It needs the writer to confirm the date. Not a ____________.', 'guess'),
                      ('The record shows the ____________.', 'past'),
                      ('It is a note, not a ____________.', 'prescription'),
                      ('So complete is not the same as ____________.', 'valid'),
                      ('This one is complete and ____________.', 'dead')])},
      post=dict(kind='short', rubric='Answer in one or two words.',
               example='How many papers are on the bench?  (four)',
               pairs=[('How many papers are on the bench?', 'four'),
                      ('Why can the record not fill the strength?', 'it shows the past'),
                      ('What is an unsigned paper?', 'a note'),
                      ('What three things make valid?', 'complete, signed, in date'),
                      ('What is Thursday about?', 'the query desk')])),
],

speaking=[
 dict(title='Present a line in thirty seconds', genre='present a structure',
      rubric='Present one line of the paper to your group in thirty seconds.',
      how='Choose one of the lines. Name it, define it, say its requirement in the '
          'passive, and what goes wrong without it. Thirty seconds, timed. Then the '
          'group asks one question.',
      model=[('You', 'This is the date line.'),
             ('You', 'It says which day the message was sent.'),
             ('You', 'The paper must be dated, because the law ages these messages.'),
             ('You', 'Without it, the line must wait while the writer confirms the day.'),
             ('A listener', 'Can the pharmacy add the date if the patient remembers it?'),
             ('You', 'No. The paper must not be changed by anyone except the prescriber.')],
      conv=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'This is the date line.'),
                  ('L', 'The paper must be dated.'),
                  ('L', 'Without it, the line must wait.'),
                  ('R', 'Can the pharmacy add it?')],
      frame=[['Change this', 'To this'],
             ['the date line', 'any line of the paper'],
             ['the law ages these messages', 'the reason that fits your line'],
             ['Can the pharmacy add it?', 'any one question'],
             ['thirty seconds', 'twenty, once it is easy']],
      fig=F.phrase_box('THE THIRTY-SECOND SHAPE', [
          ('Name it', ['This is the … line.']),
          ('Define it', ['It says …', 'It carries …']),
          ('Require and fail', ['The paper must be …',
                                'Without it, …'])]),
      fig_cap='Four moves. A line is known when its failure can be described.',
      checklist=['you named and defined the line',
                 'your requirement was in the passive, with must',
                 'you said what goes wrong without it',
                 'you answered the question without the book']),
 dict(title='Explain why the paper repeats nothing', genre='explain a process',
      rubric='Explain to a partner why each line exists, using because.',
      how='Your partner asks why after every sentence. Use because at least three '
          'times. Then swap and explain why the patient, the carrier, is never '
          'asked to fill a gap.',
      model=[('You', 'The heading carries the name and the address.'),
             ('Partner', 'Why both?'),
             ('You', 'Because two people can share a name, and nobody shares both lines.'),
             ('You', 'The date line ages the message.'),
             ('Partner', 'Why does the law age it?'),
             ('You', 'Because an old order may no longer be what the prescriber wants.'),
             ('You', 'And the signature sits above a printed name.'),
             ('Partner', 'Why two?'),
             ('You', 'Because a signature proves and a printed name informs, and neither '
                     'can do the other’s job.')],
      frame=[['Change this', 'To this'],
             ['the heading', 'the item line and its four parts'],
             ['three whys', 'five whys, for a strong pair'],
             ['the signature pair', 'why the carrier is never asked'],
             ['because', 'so that, for variety']],
      fig=F.step_sequence('THE PAPER, WITH ITS REASONS',
            ['The heading: two lines, because nobody shares both.',
             'The date: because the law ages the message.',
             'The item line: four parts, because each answers one question.',
             'The signature and the print: because proving and informing are two jobs.'],
            stop_points=[3],
            note='The marked line is the one the examination asks about most.'),
      fig_cap='Each line with its because. The reasons are the lesson.',
      checklist=['you gave a reason, not only a fact',
                 'you used because at least three times',
                 'your reasons were about the reader, not about habit',
                 'you could still do it with the book closed']),
 dict(title='The completeness round, run by you', genre='be questioned',
      rubric='Run the supervision round from listening 5.3 with your partner.',
      how='Draw four quick papers, each missing one thing: the date, the strength, '
          'the signature, and one in-date failure. Your partner tests each: what is '
          'missing, what is its state, what does it need. Then swap. The third '
          'round, use the shape of prescriptions in your own country and say which '
          'lines they share with these.',
      model=[('Partner', 'Test this paper.'),
             ('You', 'Heading complete. Date missing.'),
             ('Partner', 'Its state?'),
             ('You', 'Incomplete, so not valid.'),
             ('Partner', 'What does it need?'),
             ('You', 'The writer, not a guess. The query desk has it from here.')],
      conv=['Marcus Oyelaran', 'Lina Petrova'],
      conv_lines=[('L', 'Test this paper.'),
                  ('R', 'Heading complete. Date missing.'),
                  ('L', 'Its state?'),
                  ('R', 'Incomplete, so not valid.'),
                  ('L', 'What does it need?'),
                  ('R', 'The writer, not a guess.')],
      conv_cap='Question, answer, next. The round does not wait.',
      cards=[dict(who='Questioner card', brief='Four questions per paper: test it; '
                  'what is missing; valid or not, with the reason; what does it '
                  'need. If an answer has no reason, say: and because?'),
             dict(who='Answerer card', brief='One sentence per answer. The state '
                  'always comes with its reason: incomplete, so not valid. If you '
                  'do not know, say what you would check and where.')],
      fig=F.exchange('FOUR PAPERS, TWO MINUTES EACH', 'THE QUESTIONER',
            ['Test this paper.', 'What is missing?', 'Valid or not?', 'What does it need?'],
            'YOU',
            ['Top to bottom, out loud.', 'The empty line, named.',
             'The state, with its reason.', 'The writer — never a guess.'],
            note='The last answer is the same for every paper, and that is the lesson.'),
      fig_cap='What each side does. The reasons are the marks.',
      checklist=['you read each paper top to bottom, out loud',
                 'every state came with its reason',
                 'the needed move was the writer, never a guess',
                 'you kept the speed: four papers inside eight minutes']),
],

reading=[
 dict(title='Textbook: the paper, line by line', genre='textbook passage',
      fig=F.form_annotated('THE PAPER, FULLY NAMED', 'PRESCRIPTION',
            [('The heading', 'the patient’s name and address'),
             ('The date line', 'the day the message was sent'),
             ('Item line 1', 'name · strength · quantity · directions'),
             ('Item line 2', 'the same four parts, for the second medicine'),
             ('The signature', 'the handwritten mark that makes it real'),
             ('The printed name', 'the signer, readable by strangers')],
            callouts=[(2, 'the four parts this book keeps returning to'),
                      (4, 'the line the law reads first')]),
      fig_cap='The warm-up figure again, with every question mark answered.',
      pre=dict(rubric='Look at the figure. Find two things before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which two lines name the prescriber, and how do they differ?',
                      'How many parts does each item line carry?']),
      text=[
       'A prescription is a message with required parts, and this passage walks '
       'through the parts in reading order. The walk matters, because the order '
       'is how a missing part is found early, while the question is still cheap '
       'to ask. A dispensary reads every paper the same way for the same reason '
       'an airline checks every plane the same way: the routine is the safety.',
       'The heading opens the paper. It carries the patient’s name, and under '
       'it the address. Two lines for one person, because two people can share a '
       'name and nobody shares both lines. The heading is also how the paper '
       'finds its patient on the screen: name and address together pull up one '
       'record, not a choice of three.',
       'The date line follows, small and easy to miss, and the law reads it with '
       'care. A prescription is not a timeless document. It is written on a day, '
       'it ages from that day, and after a time set by local law it dies. A '
       'paper with no date cannot be aged, so it cannot be judged alive, so it '
       'waits for its writer. Nobody else may feed it a day.',
       'Then come the item lines, one for each medicine ordered. Each line has '
       'four parts, and each part answers one question. The name answers what. '
       'The strength answers how strong. The quantity answers how much, and it '
       'decides what leaves the shelf. The directions answer how to take it, '
       'and they are copied onto the label word for word, which is why Unit 4 '
       'gives them a week of their own.',
       'The strength and the quantity need one more sentence, because they '
       'are the parts a dispensary touches most and owns least. They are the '
       'prescriber’s numbers. The dispensary copies them, checks them, and '
       'queries them when they are unclear — and never, under any pressure, '
       'invents them. A number nobody ordered is not a small mistake. It is a '
       'different order.',
       'The paper closes with the prescriber, named twice. The signature is the '
       'handwritten mark that makes the order real; nobody can make it for the '
       'signer. The printed name underneath makes the signer readable; most '
       'signatures cannot be read at all. One proves, one informs, and a valid '
       'paper needs both, along with everything above them: complete, signed '
       'and in date. Valid is a legal word, and it is the gate every paper '
       'passes before the bench may begin.',
       'Electronic prescriptions carry the same parts on a screen, and the '
       'screen refuses to send an incomplete message, which is why their gaps '
       'are rare. Paper is more forgiving, and so paper needs readers. That is '
       'what the reading order is for, and why it is the first habit this book '
       'asks you to make automatic.'],
      source=('The standard parts of a prescription, as commonly taught.',
              'General professional guidance, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='Why does a dispensary read every paper the same way?  (the routine is the safety)',
               pairs=[('Why does a dispensary read every paper the same way?', 'the routine is the safety'),
                      ('Why does the heading carry two lines?', 'nobody shares both'),
                      ('What happens to a paper after a time set by law?', 'it dies'),
                      ('What does the quantity decide?', 'what leaves the shelf'),
                      ('What is a number nobody ordered?', 'a different order'),
                      ('Why are gaps rare on the screen?', 'it refuses to send an incomplete message')])},
      post=dict(kind='short', rubric='Why does the passage say this? Answer in a few words.',
               example='Why is the reading order a habit worth making automatic?  (it finds a missing part early)',
               pairs=[('Why is the reading order a habit worth making automatic?',
                       'it finds a missing part early, while the question is cheap'),
                      ('Why may nobody feed a dateless paper a day?',
                       'only the writer knows the day'),
                      ('Why do the directions get a week of their own?',
                       'they are copied onto the label word for word'),
                      ('Why does paper need readers more than the screen does?',
                       'paper is more forgiving of gaps')])),
 dict(title='A case: the paper that looked complete', genre='case',
      fig=F.form_annotated('WHAT THE TWO READINGS FOUND', 'THE TEACHING DISPENSARY, 11.30',
            [('First reading', 'at the desk — heading, items, signature: all there'),
             ('What it missed', 'the date line, hidden under a fold'),
             ('Second reading', 'at the bench, by a second person, top to bottom'),
             ('What it found', 'the fold, and the empty line under it'),
             ('The paper’s state', 'incomplete — to the query desk, not the bench'),
             ('Harm done', 'none — the case is about why not')],
            callouts=[(1, 'the fold: paper’s oldest trick'),
                      (3, 'the second reading is not a repeat; it is a different pair of eyes')]),
      fig_cap='The two readings, laid out as a record.',
      pre=dict(rubric='Look at the record. Find two things before you read.',
               how='Twenty seconds. The case turns on both of them.',
               items=['Where was the date line hiding?',
                      'Who found it — the first reader or the second?'],),
      text=[
       'On an ordinary Tuesday morning in the teaching dispensary, a practice paper came in '
       'folded, the way real papers arrive from real pockets and real bags. The student at '
       'the desk unfolded it and read: heading complete, two item lines in '
       'all four parts, signature present, printed name under it. She passed '
       'it to the bench with the state she honestly believed in, after an honest first reading: complete.',
       'The second reader at the bench began the way second readers are taught '
       'to begin here and everywhere, '
       'which is at the top, as if nobody had read the paper before. The '
       'habit feels wasteful for exactly as long as it finds nothing. On the '
       'second line it found something: a fold, pressed flat, and under the '
       'fold a date line with nothing in it.',
       'The folded paper went straight to the query desk, not to the bench, with its question '
       'already written in one answerable line, and the morning '
       'moved on. Nothing dramatic had happened, which is the point. The '
       'first reader had not been careless; she had read a folded paper, and '
       'paper folds. The system had simply refused to let one reading, '
       'however good, be the only reading.',
       'The tutor used the five quiet minutes afterwards, while the tea was '
       'made, to name what had '
       'actually been tested. Not the student’s eyes — the route. A '
       'paper’s state is not what the first reader believes. It is what '
       'survives two readings that start from nothing. Complete is a decision, '
       'and this decision needs two voices here.',
       'She also named the fold itself, because a fold hides things, and real '
       'papers arrive folded. A fold can hide a line, a stamp, a second page. The '
       'move it teaches is physical, not mental: flatten the paper all the way '
       'before the first reading, and let the second reader unfold it again '
       'for themselves. Hands first, then eyes.',
       'The class then measured the cost of the system, because systems are '
       'not free. The second reading had taken forty seconds. The telephone '
       'call a wrong supply would have needed takes ten minutes, and the '
       'trust it spends cannot be counted in minutes at all. Forty seconds '
       'against ten minutes is not really a choice. It only feels like one '
       'at half past five, and that feeling is exactly what the route is '
       'built to overrule.',
       'The student who read first asked the question the whole class was '
       'holding: should she have caught it? The tutor’s answer went up '
       'on the board and stayed there for the week. One reader missing a '
       'folded line is why the second reader exists. The system is not '
       'disappointed in you. The system is built for you.'],
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='How did the paper arrive?  (folded)',
               pairs=[('How did the paper arrive?', 'folded'),
                      ('What state did the first reader believe in?', 'complete'),
                      ('Where does a second reader begin?', 'at the top'),
                      ('What was under the fold?', 'an empty date line'),
                      ('Where did the paper go?', 'the query desk'),
                      ('What was actually being tested?', 'the route')])},
      post=dict(kind='short', rubric='What does the case teach? Answer in a few words.',
               example='What is a paper’s state?  (what survives two readings)',
               pairs=[('What is a paper’s state?',
                       'what survives two readings'),
                      ('Why does the second reading start from nothing?',
                       'so one reading is never the only reading'),
                      ('What is the physical move the fold teaches?',
                       'flatten the paper before reading'),
                      ('What is the board sentence about the second reader?',
                       'one reader missing a line is why the second exists')])),
 dict(title='Procedure: how an incomplete paper travels', genre='procedure',
      fig=F.step_sequence('FROM THE READING TO THE ANSWER',
            ['The reading names the empty line, out loud.',
             'The paper goes to the query desk, whole and unmarked.',
             'The entry is written: the question, one name, the time.',
             'The writer is asked, once. The safe work moves meanwhile.',
             'The answer returns, is read back, and is written with its name.',
             'Only then does the paper go to the bench, with its answer beside it.'],
            stop_points=[2],
            note='The marked step carries the rule the case in reading 2 is built on: '
                 'whole and unmarked.'),
      fig_cap='Six steps. The second is the one examination questions love.',
      pre=dict(rubric='Answer from what you already know.',
               how='One minute with your partner. The passage will check you.',
               items=['What must never be written on the paper itself, and who may write on it?',
                      'What may the dispensary do while the writer’s answer is '
                      'coming?']),
      text=[
       'An incomplete paper is not thrown away, it is not supplied, and it is not fixed by the '
       'person who finds the gap. It travels. The route is '
       'short, strict and worth learning before your first placement. '
       'Every pharmacy you ever work in will have some version of it, under one '
       'name or another.',
       'The journey begins at the reading, at the desk. The reader names the empty line '
       'out loud. The date line is empty; the strength is missing from '
       'item two. A named gap can be acted on, and a feeling '
       'cannot. Naming it aloud also lets the room hear it, and rooms catch '
       'what individuals drop.',
       'The paper then goes to the query desk whole and unmarked. Whole, '
       'because the paper is the prescriber’s document and the evidence '
       'of what they wrote. Unmarked, because nothing may be added to it by '
       'anyone except the prescriber — not a guessed date, not a helpful '
       'correction, not even a small tick. The pharmacy’s own notes live '
       'beside the paper, in the entry, never on it.',
       'At the desk, the entry is written out in full: which paper, what exactly '
       'is being asked, '
       'who holds the question, and the time it was raised. One question, one '
       'holder, one call. The discipline is the same in every pharmacy, '
       'because the problem is the same everywhere: a busy writer '
       'should be asked once, politely and by name, with a question that can be answered '
       'in a sentence. A question shaped that way is usually answered the same '
       'morning it is asked.',
       'While the answer is coming, the safe work moves, and it moves without hurry. Items the question '
       'does not touch may be prepared; the questioned line is left exactly '
       'as it stands. Nothing is promised against it and nothing is guessed '
       'about it. The waiting is active: the rest of the basket is '
       'the meanwhile.',
       'When the answer arrives at last, it is read back to the person who gave it, '
       'then written in the entry with their name and the time. If the answer '
       'changes the order — a new paper, a corrected line on the screen '
       '— the changed order goes through the pharmacist before any bench '
       'work touches it. And only then, with its answer beside it, does the '
       'paper finish its journey and reach the bench it was heading for all '
       'along.',
       'The exact details of who may ask, who may answer and what is recorded are '
       'set by local law and each pharmacy’s written procedures. The '
       'shape, though, is everywhere the same, and it is the shape to carry '
       'into your first week: name it, send it whole, ask once, move what is '
       'safe, write the answer like evidence.'],
      source=('Handling of incomplete prescriptions, as commonly taught.',
              'General professional guidance, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='Who fixes an incomplete paper?  (not the person who finds the gap)',
               pairs=[('Who fixes an incomplete paper?', 'not the person who finds the gap'),
                      ('Why is the gap named out loud?', 'a named gap can be acted on'),
                      ('Why does the paper travel whole and unmarked?', 'it is the prescriber’s document'),
                      ('Where do the pharmacy’s notes live?', 'in the entry, never on the paper'),
                      ('What is the waiting, if not empty?', 'active — the safe work moves'),
                      ('What happens to a changed order?', 'it goes through the pharmacist first')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the correction in six words or fewer.',
          how='Then say which step the pharmacies in your own country do differently.',
          example='The paper is fixed by whoever finds the gap.  —  false (only the prescriber)',
          bank=['named out loud', 'whole and unmarked', 'one question one holder',
                'the safe work moves', 'the answer like evidence'],
          bank_head='The five rules, in five phrases',
          pics=['a line', 'the query desk', 'an item line', 'the signature'],
          pairs=[('The paper is fixed by whoever finds the gap.', 'false — only the prescriber'),
                 ('The paper travels whole and unmarked.', 'true'),
                 ('A small tick on the paper is allowed.', 'false — nothing is added'),
                 ('The safe work moves while the answer is coming.', 'true'),
                 ('A changed order can go straight to the bench.',
                  'false — through the pharmacist first')])),
],

writing=[
 dict(title='Three definitions with their failures', genre='definition',
      rubric='Write one-sentence definitions of three lines, each with what goes '
             'wrong without it.',
      how='Use the frames. Each answer is two sentences: the definition, then the '
          'failure. Choose the three lines whose failures differ most.',
      fig=F.mini_table('DEFINITION PLUS FAILURE', ['Part', 'In the example'],
            [['the definition', 'the signature is the handwritten mark that makes the paper real'],
             ['the failure', 'without it, the paper is a note, and nothing is supplied']],
            highlight=[1]),
      fig_cap='Two sentences per line. The second is what the examiner reads twice.',
      model=['The signature is the prescriber’s handwritten mark that makes the '
             'paper real. Without it, the paper is a note, and nothing is supplied '
             'on it.',
             'The date line says which day the message was sent. Without it, the '
             'paper cannot be aged, and it waits for its writer.',
             'The quantity says how much is to be supplied. Without it, nothing can '
             'leave the shelf, because nobody ordered an amount.'],
      scaffold=['The ____ is …  Without it, …',
                'The ____ says …  Without it, …',
                'The ____ …  Without it, …'],
      checklist=['each definition has a verb and a difference-maker',
                 'each failure says what stops, and why',
                 'the three failures differ from each other',
                 'nothing begins with “it is when”']),
 dict(title='A short examination answer', genre='short exam answer',
      rubric='Answer in four sentences: why must a prescription carry a date?',
      how='Use the lecture and the textbook passage. One sentence of requirement, '
          'two of reasons, one that says who may add a missing date. Twelve '
          'minutes, then swap and mark with the checklist.',
      fig=F.mini_table('THE FOUR-SENTENCE SHAPE', ['Sentence', 'Carries'],
            [['1', 'the requirement, in the passive'],
             ['2', 'the first reason: the law ages the message'],
             ['3', 'the second reason: an old order may be a dead order'],
             ['4', 'who may add a missing date, and who may not']],
            highlight=[3]),
      fig_cap='Four sentences, four jobs. The fourth is the one that shows judgement.',
      model=['A prescription must be dated.',
             'The law ages these messages: a paper lives for a time set by local '
             'law, and the time runs from the date line.',
             'An order also belongs to its day: what the prescriber wanted last '
             'year may not be what they want now.',
             'A missing date is added only by the prescriber; the pharmacy may '
             'ask, but must not write on the paper.'],
      scaffold=['The requirement, with must', 'The first reason',
                'The second reason', 'Who may add it, and who may not'],
      checklist=['sentence one is a requirement in the passive',
                 'both reasons are about the reader and the law, not habit',
                 'sentence four names the prescriber as the only writer',
                 'nothing in it invents a number or a time limit']),
 dict(title='The paper, drawn and labelled', genre='labelled diagram',
      rubric='Draw the paper as a plan, label its six parts, and write one sentence '
             'under three of the labels.',
      how='The drawing is boxes and words: this is not an art task. Label the '
          'heading, the date line, one item line with its four parts, the '
          'signature and the printed name. Under three labels, write what only '
          'that part does. Use the shape of prescriptions in your own country if '
          'it differs, and say where it differs.',
      fig=F.form_annotated('THE PLAN, AS A MARKER READS IT', 'THE SIX LABELS',
            [('the heading', 'top block: name, and address under it'),
             ('the date line', 'small, near the top, easy to miss'),
             ('an item line', 'drawn once, with its four parts named'),
             ('the signature', 'near the bottom, drawn as a mark'),
             ('the printed name', 'directly under the signature'),
             ('the test', 'could a stranger find each part from your plan?')],
            callouts=[(2, 'the four parts earn their own small labels'),
                      (5, 'the marker’s one question')]),
      fig_cap='What a marker looks for: the labels in the right places, and the '
              'item line opened into its four parts.',
      model=['The date line: the paper’s age runs from this day, and only the '
             'prescriber may write it.',
             'The strength: the prescriber’s number — copied and queried, '
             'never invented.',
             'The printed name: the signer, readable by strangers who cannot read '
             'the signature.'],
      scaffold=['Label: …  Sentence: what only this part does.',
                'Label: …  Sentence: …',
                'Label: …  Sentence: …'],
      checklist=['all six labels sit in the right places',
                 'the item line is opened into its four parts',
                 'each sentence says what only that part does',
                 'a reader who has never seen a prescription could follow it']),
],

review_intro='Five activities, one for each skill. None of them repeats a task you have '
             'already done: the terms are the same, the sentences are new. Do them in '
             'order. They take twenty minutes.',
review=[
 dict(skill='reading', title='The validity test, in order',
   kind='order', rubric='Put the six steps of testing a paper in the order they happen.',
   how='Then say which step the prescriptions of your own country make easiest.',
   example='Flatten the paper, all the way.  —  1',
   bank=['flatten', 'the heading', 'the date', 'the items', 'the signature pair', 'the state'],
   bank_head='The six steps these lines name',
   pics=['a prescription', 'the heading', 'the date', 'the signature'],
   pairs=[('Flatten the paper all the way, with your hands.', '1'),
          ('Read the heading: the name, and the address under it.', '2'),
          ('Find the date line, and age the paper from it.', '3'),
          ('Open each item line into its four parts.', '4'),
          ('Find the signature, and the printed name under it.', '5'),
          ('Say the state: valid, or what it waits for.', '6')],
   fig=F.step_sequence('THE TEST, ONCE IT IS IN ORDER',
     ['Hands first: flatten it.', 'The heading, both lines.', 'The date, and the age.',
      'Each item line, four parts.', 'The signature, and the print.', 'The state, with its reason.'],
     stop_points=[1],
     note='The marked step is the one the folded-paper case taught.'),
   fig_cap='The test, once it is in the right order.'),
 dict(skill='listening', title='Four things from 5.3 that you did not write down',
   kind='choice', rubric='Listen to 5.3 once more and circle a, b or c.',
   how='You do not need the transcript. One listening is enough. These are not the '
       'questions you answered in part 5.',
   example='The papers are   a) real   b) practice papers   c) old.   Answer: b',
   bank=['the record', 'the note', 'the dead paper', 'Thursday'],
   bank_head='The four small things to listen for this time',
   pics=['a prescription', 'the strength', 'calendar', 'book'],
   pairs=[('The record shows   a) the present   b) the past   c) the future', 'b'),
          ('An unsigned paper is called   a) a draft   b) a note   c) a copy', 'b'),
          ('Paper four is complete and   a) valid   b) dead   c) new', 'b'),
          ('Thursday’s lesson follows a paper to   a) the bench   b) the query desk   c) the shelf', 'b')],
   fig=F.mini_table('WHAT YOU ARE LISTENING FOR THIS TIME',
     ['Not this', 'But this'],
     [['the four failures', 'what the record can and cannot do'],
      ['the test order', 'what an unsigned paper is called'],
      ['the states', 'where Thursday goes']]),
   fig_cap='The same recording, listened to for different things.'),
 dict(skill='speaking', title='The paper, presented from its failures',
   rubric='Present the whole paper by naming only what goes wrong without each line.',
   how='Thirty seconds: do not define any line — instead say, for each one, '
       'what breaks when it is empty. Your group guesses which line each failure '
       'belongs to. Two minutes to prepare, then run it from memory.',
   model=['Without this, two patients with one name become one patient: the heading.',
          'Without this, the paper cannot be aged: the date line.',
          'Without this, nobody ordered an amount, and the shelf stays shut: the '
          'quantity.',
          'Without this, the paper is a note, and nothing moves at all: the '
          'signature.'],
   checklist=['every failure pointed at exactly one line',
              'the group could name each line from its failure',
              'the signature’s failure came with its hard rule',
              'you kept the order of the paper, top to bottom'],
   fig=F.conversation('THE FAILURE ROUND',
     dict(name='You', role='naming the failures', skin='1', hair='brown', style='tied',
          tunic='teal'),
     dict(name='Your group', role='guessing the lines', skin='5', hair='black',
          style='short', tunic='blue'),
     [('L', 'Without this, the paper cannot be aged.'),
      ('R', 'The date line.'),
      ('L', 'Without this, nobody ordered an amount.'),
      ('R', 'The quantity.'),
      ('L', 'Without this, it is a note, not a prescription.'),
      ('R', 'The signature.')],
     note='A line is truly known when its absence can be described.'),
   fig_cap='The paper, taught backwards: failures first, names second.'),
 dict(skill='writing', title='Two definitions and one difference',
   rubric='Define the signature and the printed name, then write one sentence on '
          'how they differ.',
   how='Use the tutorial from listening 5.2. The difference sentence must use '
       'proves and informs. Ten minutes.',
   model=['The signature is the prescriber’s handwritten mark, which nobody '
          'can make for them.',
          'The printed name is the prescriber’s name in print, which anybody '
          'can read.',
          'The signature proves the order; the printed name informs the reader; '
          'neither can do the other’s job.'],
   scaffold=['The signature is …', 'The printed name is …',
             'The ____ proves …; the ____ informs …'],
   checklist=['both definitions carry a difference-maker',
              'the third sentence uses proves and informs',
              'the sentence says neither can replace the other',
              'an examiner could mark it without asking you anything'],
   fig=F.mini_table('THE PAIR, SIDE BY SIDE',
     ['', 'The signature', 'The printed name'],
     [['Job', 'proves', 'informs'],
      ['Made by', 'only the signer', 'any printer'],
      ['Read by', 'often nobody', 'everybody']],
     highlight=[0]),
   fig_cap='The table to write from. The contrast line is the first row.'),
 dict(skill='reading', title='Which of these is a requirement, and which is a habit?',
   kind='sort', rubric='Write R for a requirement and H for a habit.',
   columns=('R', 'H'),
   how='A requirement holds whoever is standing there; a habit is true until '
       'somebody is tired. Then write one habit of the pharmacies in your own '
       'country, and the requirement hiding inside it.',
   example='The paper must be signed by the prescriber.  —  R',
   bank=['binds everybody', 'in the passive with must', 'true until tired', 'names people'],
   bank_head='The marks of the two kinds',
   pics=['the signature', 'book', 'person', 'tick'],
   pairs=[('The paper must be signed by the prescriber.', 'R'),
          ('We always have a quick look at the date.', 'H'),
          ('A missing line must not be guessed.', 'R'),
          ('Petra usually reads the items twice.', 'H'),
          ('The paper must not be changed by anyone except the prescriber.', 'R'),
          ('Most of us flatten the paper first.', 'H')],
   fig=F.contrast('THE SAME PHARMACY, TWO VOICES',
     'HABITS', ['We always have a quick look.', 'Petra usually reads it twice.',
                'Most of us flatten it first.'],
     'REQUIREMENTS', ['The paper must be dated.',
                      'A missing line must not be guessed.',
                      'The paper must not be changed.'],
     'True of these people, today.', 'True of any people, any day.'),
   fig_cap='Both columns describe good work. Only one survives a staff change.'),
],

fluency=dict(
  title='The paper in forty-five seconds, three times',
  rubric='Walk the whole paper, line by line, faster each time.',
  how='Forty-five seconds with the first partner, forty with the second, '
      'thirty-five with the third. Say the same walk every time. Nothing new '
      'goes in.',
  content=['The heading: who — the name, and the address because names are shared.',
           'The date line: when — and the law ages the message from it.',
           'Each item line: what, how strong, how much, and how to take it.',
           'The strength and quantity: the prescriber’s numbers, never ours.',
           'The signature proves; the printed name informs.',
           'Complete, signed and in date: valid — and the bench may begin.'],
  words=['a prescription', 'a line', 'the prescriber', 'the heading',
         'the signature', 'the strength', 'the quantity', 'valid'],
  fig_title='FORTY-FIVE, THEN FORTY, THEN THIRTY-FIVE',
  point='You can walk the paper in one breath, with every line’s job attached, '
        'which is what an examiner and a supervisor both hear as knowing it.',
  ask='Which line still slows you down on the third run, and what is its missing '
      'word?',
  icons=['speech', 'clock', 'prescription', 'tick']),

cases_intro='Three short cases from the school and the teaching dispensary. Each '
            'one can be answered in more than one way. Work in threes. Say what '
            'you would do, and give a reason every time. The words you need are '
            'under each case.',
cases=[
 dict(tier='B', title='Two students, two answers on valid',
  situation=['Dr Ricci asks what makes a prescription valid. Lina says: the '
             'signature — without it, nothing else matters. Marcus says: '
             'all its lines — a signed paper with no date is still stuck.',
             'Dr Ricci writes both on the board and sets the fourth practice '
             'paper from the supervision beside them: complete, signed, and a '
             'year out of date.'],
  who=['Lina Petrova', 'Marcus Oyelaran'],
  facts=['Lina’s answer makes the signature the whole test.',
         'Marcus’s answer asks for every line.',
         'The fourth paper is complete, signed — and dead.',
         'Valid was defined in the lecture as complete, signed and in date.'],
  question='What does the fourth paper do to each answer, and what survives it?',
  questions=['Which part of valid does each student’s answer forget?',
             'What three-part answer survives the fourth paper, and why?',
             'How would you test any definition of valid against a new paper?'],
  words=['valid', 'complete', 'the signature', 'in date', 'a line'],
  language=[('Testing with a counter-example', ['Does it survive the fourth paper?',
                                                'True of most papers is not a test.']),
            ('Building the three-part answer', ['Valid is complete, signed and in '
                                                'date — all three, or it waits.'])],
  how='In threes. Five minutes. One person writes the surviving answer down.',
  point='You can test a definition against a paper built to break it.',
  ask='Read out the surviving answer, and name the paper that decided it.',
  note='Both students are right about something. Say what each is right about.',
  icons=['signature', 'calendar', 'book', 'tick'],
  guidance=('Examination practice', 'A definition must survive its counter-examples',
            'General academic guidance, 2025–2026.')),
 dict(tier='C', title='The abbreviation nobody could read',
  situation=['On a practice paper, the directions are written as an abbreviation '
             'that two students read two different ways. A reference list on the '
             'dispensary wall shows the abbreviation — with exactly the two '
             'meanings they found.',
             'Marcus says the wall list settles it: the commoner meaning wins. '
             'Lina is not sure a wall can answer for a writer.'],
  who=['Marcus Oyelaran', 'Lina Petrova'],
  facts=['Two students read the abbreviation two different ways.',
         'The wall list carries both meanings.',
         'Marcus wants the commoner meaning to win.',
         'The writer of the line is reachable by telephone.'],
  question='What can the wall list do here, and what can only the writer do?',
  questions=['Why does the list carrying both meanings change what it can prove?',
             'What exactly would you ask the writer, in one answerable line?',
             'When is a reference allowed to settle a reading, if ever?'],
  words=['an abbreviation', 'the directions', 'a query', 'to confirm', 'the prescriber'],
  language=[('Weighing a reference', ['The list shows what it can mean, not what '
                                      'it means here.',
                                      'Two meanings on the wall is the question, '
                                      'not the answer.']),
            ('Raising the right query', ['One line: which of the two did you '
                                         'intend?'])],
  how='In threes. Five minutes. Try Marcus’s side out loud before you answer it.',
  point='You can say what a reference proves and what only a writer can settle.',
  ask='Say the one-line query you would raise, exactly as you would write it.',
  note='The case is hard because the wall list is genuinely useful — for the '
       'wrong question.',
  icons=['book', 'ear', 'phone', 'cross']),
 dict(tier='C', title='The student who helped the paper',
  situation=['A practice paper is missing its date. A student, meaning well, '
             'writes yesterday’s date on the line — the patient said '
             'yesterday, and the surgery stamp looks like yesterday — and '
             'passes the paper on as complete.',
             'The second reader notices the ink is different, and asks. The '
             'student explains, honestly and at once. It is a practice paper; '
             'nothing real could be hurt.'],
  who=['Petra Horakova'],
  facts=['The student wrote on the paper itself.',
         'The guess was probably even right.',
         'The student explained honestly when asked.',
         'It was a practice paper, and nothing real could be hurt.'],
  question='What exactly went wrong here, if the date was probably right?',
  questions=['Why is a probably-right date still not the student’s to write?',
             'What does the different ink show about why the rule exists?',
             'What should happen next — for the paper, and for the student?'],
  words=['the date line', 'to change', 'the prescriber', 'incomplete', 'the query desk'],
  language=[('Naming the real fault', ['The fault is not the date. It is the pen.',
                                       'The paper must not be changed by anyone '
                                       'except the prescriber.']),
            ('Repairing without burning', ['The honest answer is kept. The habit is '
                                           'stopped.',
                                           'The paper goes to the query desk, as '
                                           'it should have at first.'])],
  how='In threes. Five minutes. One person is the student and says how it felt.',
  point='You can separate a right guess from a wrong act, in English.',
  ask='Say the sentence to the student that keeps both the rule and the person.',
  note='The case turns on the pen, not the date. Say that out loud early.',
  icons=['calendar', 'cross', 'person', 'speech']),
],

end_fig_title='THE PAPER, ON ONE PAGE',
end_fig_steps=['A prescription is a message with required parts, written to the pharmacy.',
               'The heading says who; the date says when; the items say what.',
               'Each item line: name, strength, quantity, directions.',
               'The strength and quantity are the prescriber’s numbers, never ours.',
               'The signature proves; the printed name informs; valid needs both.',
               'Incomplete papers travel whole and unmarked, and only the writer fills a gap.'],
end_fig_note='Six lines. The sixth is the one the cases tested three ways.',
end_fig_cap='The whole of Unit 3 on one page.',

p1_recap=['You have said, in English, what is written on a prescription in your '
          'own country, from top to bottom.',
          'You have met the question the unit answers: the paper is written to '
          'the pharmacy, and the patient is its carrier.'],
p1_ask='Which of the three questions was hardest to answer in English?',
p1_icons=['form', 'calendar', 'pillbottle', 'signature'],
p2_recap=['Eight terms you can now define: a prescription, a line, the prescriber, '
          'the heading, the signature, the strength, the quantity, valid.',
          'The frames that carry the rules: must be signed, must not be changed, '
          'need not repeat.',
          'One rule to keep: the strength and the quantity are the prescriber’s '
          'numbers — copied and queried, never invented.'],
p2_ask='Which three of the eight terms name parts of a single item line?',
p3_recap=['You have gone from knowing a line when you see it to defining it '
          'yourself.',
          'Every term in this part comes back in the listening, so say them out '
          'loud now.'],
p3_ask='Define four of the eight terms without looking at the page.',
p3_icons=['form', 'signature', 'calendar', 'tick'],
p4_recap=['Must be says always. Must not be says never. Need not says free.',
          'A requirement names no person, because it is true for every person — '
          'which is why it survives a change of people and a habit does not.'],
p4_ask='Which frame carries the rule about changing the paper, and why that one?',
p10_recap=['You can walk a prescription line by line, giving each line its job, '
           'its requirement and its failure.',
           'You can test a paper — complete, signed, in date — and send '
           'an incomplete one on its journey, whole and unmarked.',
           'Unit 4 takes the directions line and grows it into the label. The '
           'walk you learned here is the first half of that lesson.'],
p10_ask='Walk the paper from memory, in six lines, to the person next to you.',
)

for _i, _pt in enumerate([
    'You now know how a lecture reads a paper: as a message with required '
    'parts, each part answering one question for a reader who was not there.',
    'You now know what a tutorial does with a doubled thing: it splits the '
    'double into two jobs and tests each one alone.',
    'You now know how a completeness round sounds: four papers, four failures, '
    'and the same last answer every time — the writer, never a guess.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Who is the message written to, and what follows from that?'
U['listening'][1]['ask'] = 'What can a signature do that a printed name cannot, and the reverse?'
U['listening'][2]['ask'] = 'Why did the fourth paper fail, in the words Marcus used?'

for _i, _pt in enumerate([
    'You can present a line in four moves: name, definition, requirement, '
    'failure.',
    'You can give the reason with the line, which is what turns the paper '
    'from a form into an argument.',
    'You can run the completeness round at speed, with every answer carrying '
    'its reason.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A textbook passage reads the paper as the dispensary does: in order, '
    'with each part’s reason, and the gate called valid at the end.',
    'A paper’s state is what survives two readings that start from '
    'nothing — and the second reader exists because paper folds.',
    'An incomplete paper travels whole and unmarked, and the pharmacy’s '
    'words live beside it, never on it.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A definition with its failure is two sentences, and the failure is the '
    'one that shows you understand the line’s job.',
    'A four-sentence answer on the date carries the requirement, two reasons '
    'and the one permitted writer.',
    'A labelled plan with the item line opened into four parts is the whole '
    'unit, drawn.']):
    U['writing'][_i]['point'] = _pt
