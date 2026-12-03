# -*- coding: utf-8 -*-
T = dict(
aims=['Read a bank statement line aloud, in the order a customer can follow.',
      'Build and unpack noun phrases of the kind data uses: the opening balance for the period.',
      'Hold the rule that the reference wins: it names the source of an entry when nothing else does.',
      'Separate the value date from the posting date, and the balance from the available balance.',
      'CEFR B1: can find and report specific information in a structured document and explain it to '
      'somebody who cannot read it.'],
recycles='Unit 2, where a customer asked about a charge and the teller could see the entry but not '
         'the reason. This unit is the page that entry sits on.',
prepares='Unit 4, where each of these entries turns out to have arrived by a different instrument '
         'and along a different rail.',
core_route='Ninety minutes: warm-up (5), preview (20), vocabulary 3.1 and 3.3 (10), grammar rule and '
           '4.1 (10), listening 2 only (15), speaking 1 and 2 (15), reading 2 only (10), review (5). '
           'Set reading 3 and writing 8.1 for homework. Listening 2 is the one to keep: the gap '
           'between the balance and the available balance is the single commonest argument at a '
           'Syrian counter.',
route_steps=['Warm-up: three questions, three minutes on the board (5).',
             'Preview: the eight terms, their sentences, task 2.1 (20).',
             'Vocabulary 3.1 and 3.3, against a real statement if you have one (10).',
             'Grammar: the rule, the two-column figure, 4.1 orally (10).',
             'Listening 2, twice, then the transcript (15).',
             'Speaking 1, modelled; then speaking 2 in pairs (15).',
             'Reading 2, with the pre-task written first (10).',
             'Review 10.1 and 10.2 as a race (5).',
             'Homework: reading 3 and writing 8.1.'],
route_stops=[2],
board=['Money in is a ____________ to the customer’s account.   (credit)',
       'Money out is a ____________ .   (debit)',
       'The balance at the start of the period is the ____________ balance.   (opening)',
       'When nothing else explains an entry, the ____________ does.   (reference)'],
procedure=[
 ('1 · Before you start (5 minutes)',
  ['Put the three warm-up questions on the board and leave them up.',
   'Bring a real statement if you possibly can — your own, with the numbers covered. One real '
   'page is worth twenty minutes of description.',
   'The first question — why a customer with money in the account cannot have it — is the '
   'engine of the unit. Collect the guesses; listening 2 settles it.']),
 ('2 · The preview (20 minutes — the stage not to cut)',
  ['Read the eight terms aloud. The class repeats. Then individuals, in random order.',
   'Debit and credit are the pair that will cost you the lesson if you rush them. Teach them from '
   'the customer’s side first, because that is the side the statement is printed from, and say '
   'plainly that the bank’s ledger reverses them. Unit 6 does the reversal properly.',
   'The value date is the hardest term on the page. Say the sentence once, slowly: the posting date '
   'is when we wrote it down, the value date is when it counts.',
   'The reference looks like the least interesting term and is the most useful. Promise them that '
   'by Thursday it will be the first thing they look at.',
   'Do task 2.1 in pairs against the plate. Check as a class.']),
 ('3 · Vocabulary (10 minutes on the core route)',
  ['3.1 and 3.3 carry production. 3.2 and 3.4 are good homework.',
   'In 3.3, the word pairs are what a customer actually hears: the opening balance, the value date, '
   'the available balance. Drill them as single units.',
   'Watch for the entry being used for the whole line including the balance. An entry is one '
   'movement; the balance is the running total after it.']),
 ('4 · Grammar: the noun phrase (10 minutes)',
  ['Teach it from the figure: short modifiers before the noun, long ones after it. The opening '
   'balance for the period, not the for the period opening balance.',
   'The error to drill out is the stacked chain: the account opening balance closing date. Learners '
   'build these because data looks like that in Arabic documents. Break every chain into two phrases '
   'with of or for.',
   'The second error is dropping the article. Balance for period is not English and it is what '
   'learners write when they are copying a column heading.',
   '4.1 orally, round the class, fast. 4.2 and 4.4 are homework.']),
 ('5 · Listening (15 minutes on the core route)',
  ['Listening 2 is the one to teach. Do the pre-task before any audio.',
   'Play it twice without the transcript and once with it. The sentence to hold is that the money is '
   'there and is not yours yet, and that both halves are true.',
   'Listening 3 — the entry nobody recognises — is the best one if your group already work '
   'in branches, because it is the week’s most common telephone call.']),
 ('6 · Speaking (15 minutes)',
  ['Speaking 1 is reading a line aloud in the order a customer can follow: date, what it was, which '
   'way the money went, what the balance then was. Model it and then make them do it from the plate.',
   'Speaking 2 is the role-play about the available balance. Run it twice and swap. The rule is that '
   'nobody may say the money is not there.',
   'Speaking 3 is the drill on references. Keep it for the full route.']),
 ('7 · Reading (10 minutes on the core route, the rest for homework)',
  ['Reading 2 — why the reference wins — is the one to do in class, because it is the '
   'habit you want installed this week.',
   'Set the pre-task in writing before they read, and collect it.',
   'Reading 1 is the eight columns, systematically. It is good homework and it is what they will '
   'come back to all year.']),
 ('8 · Writing (homework)',
  ['8.1 is the four statement lines written out properly. Mark the noun phrases and the dates.',
   '8.2 is the explanation to a customer in writing. Mark it once, properly: the sentence that the '
   'money is there and not available is the one that earns the marks.']),
 ('9 · The three cases (the full route, or a second lesson)',
  ['Work in threes. Read the situation aloud yourself; the figures matter and silent readers lose '
   'them.',
   'Case 3 — the balance he was shown against the balance he needed — is the one that '
   'produces the real argument. Do not let them settle it by blaming the customer.']),
 ('10 · The review and the fluency task (5 minutes)',
  ['Run 10.1 and 10.2 as a race. The fluency task is the sixty-second statement reading and it '
   'belongs at the end of the next lesson.']),
],
glossary=[
 ['the statement', 'كشف الحساب',
  'The standard term and the one printed on the document. Note that in English it takes the article: '
  'the statement, not statement.'],
 ['an entry', 'حركة / قيد',
  'حركة is what branch staff say to customers; قيد is the accounting word and it returns in Unit 6. '
  'Teach both and keep them apart.'],
 ['a debit', 'مدين / خصم',
  'From the customer’s side a debit is money out. Say once that the bank’s own ledger '
  'reverses this, and promise Unit 6.'],
 ['a credit', 'دائن / إيداع',
  'Money in, from the customer’s side. The pair debit/credit is the one to drill hardest in '
  'this unit.'],
 ['the opening balance', 'الرصيد الافتتاحي',
  'Exact and uncontroversial. Drill it as one unit of sound rather than three words.'],
 ['the closing balance', 'الرصيد الختامي',
  'The pair with the opening balance. Teach them together and never apart.'],
 ['the reference', 'الرقم المرجعي / المرجع',
  'Branch staff often say just المرجع. This is the term the unit wants them to reach for first, so '
  'drill it beyond the point of comfort.'],
 ['the value date', 'تاريخ الاستحقاق / تاريخ القيمة',
  'تاريخ القيمة is the precise translation and many staff use تاريخ الاستحقاق loosely. Say the '
  'distinction out loud: when we wrote it down, and when it counts.'],
],
expansion=[
 ('the statement', 'a mini statement, an e-statement',
  'Both appear on Syrian bank screens in English. Thirty seconds each.'),
 ('an entry', 'a transaction, a movement, a line',
  'Four words for the same thing, and customers use all four. Worth naming so learners are not '
  'thrown.'),
 ('the reference', 'a transaction reference, a narrative field',
  'The narrative field is where the free text sits, and it returns in Unit 8. Mention it once.'),
 ('the value date', 'the posting date, the booking date, back-valued',
  'Back-valued is the verb form branch staff hear from head office. Offer it to strong groups.'),
],
engagement=[
 ('One line, out loud',
  'Write a single statement line on the board with all eight fields. Each learner in turn reads it '
  'aloud in the customer’s order. Thirty seconds each, round the room, and it fixes part 6.'),
 ('There and not yours',
  'Hold up a note. Say it is in the room and it is not theirs until Thursday. Let them argue for a '
  'minute, then ask which of the two balances they were each arguing about.'),
 ('Chain breaking',
  'Write the account opening balance closing date on the board. Learners break it into two phrases '
  'with of or for. Ninety seconds, and the stacked chain dies.'),
 ('Find the reference',
  'Give four one-line entries with vague descriptions and four references with prefixes. They match '
  'them. Two minutes, and the habit of looking at the reference is installed.'),
 ('Two dates, one argument',
  'You are a customer whose payment was posted Monday and valued Thursday. Each learner has one '
  'sentence to explain the difference. Anybody who says there is no difference sits down.'),
],
sample_answers=[
 ('1.1  “Why can a customer with money in the account not have it?”',
  'Because the amount has been credited and not yet cleared. The entry is on the page and the funds '
  'have not finished arriving, so the balance and the available balance are different numbers. Both '
  'are true at the same time and the statement shows both.', None),
 ('6.1  Reading a line aloud',
  'On the second of March a transfer of nine hundred thousand lira went out of the account, '
  'reference TRF-4419, and the balance after it was two million one hundred thousand. Four facts, in '
  'that order, and the reference last so he can quote it.', None),
 ('6.2  The available balance, at the window',
  'The money is in your account and it is not available until Thursday, and both of those sentences '
  'are true. The cheque has been credited; it has not finished clearing. On Thursday the two numbers '
  'will be the same.', None),
 ('6.3  The reference drill',
  'The description says payment. The reference says TRF, which is a transfer, and the digits after '
  'it tell me which branch keyed it. The description is what somebody typed; the reference is what '
  'the system knows.', None),
 ('7.1a  Before you read: what are the eight columns for?',
  'Four of them identify the entry — the dates, the reference and the description. Two give the '
  'amount and its direction. Two give the balance before and after. Nothing on the page is '
  'decoration.', None),
 ('7.2a  Before you read: why does the reference win?',
  'Because the description was typed by a person and the reference was generated by a system. Only '
  'one of the two can be traced back to the desk that made the entry.', None),
 ('7.3a  Before you read: can a right balance give a wrong answer?',
  'Yes. If the customer asked what he could spend and was told what the account held, the figure was '
  'correct and the answer was not.', None),
 ('8.1  Four statement lines',
  '02/03 TRF-4419 transfer out 900,000 — balance 2,100,000. / 04/03 CHQ-2210 cheque in '
  '1,400,000, value date 08/03 — balance 3,500,000, available 2,100,000. / 05/03 FEE-0031 '
  'maintenance fee 9,000 — balance 3,491,000. / 08/03 CHQ-2210 cleared — available '
  '3,491,000.', None),
 ('8.2  The explanation to a customer, in writing',
  'Your cheque for 1,400,000 lira was credited on 4 March with a value date of 8 March. The amount '
  'appears in your balance from the fourth and becomes available on the eighth. Reference CHQ-2210. '
  'Nothing is being held back from you; the clearing period is four working days for every customer.', None),
 ('8.3  The examination paragraph',
  'A statement lists entries between an opening and a closing balance. Each entry carries a date, a '
  'description, a reference, an amount and a direction. A debit takes money out and a credit puts it '
  'in, read from the customer’s side. The value date says when an amount counts, which is why '
  'a balance and an available balance can differ.', None),
 ('9.1  The entry nobody recognises',
  'Start from the reference, not from the customer’s memory. The prefix names the kind of entry '
  'and the digits name the desk. Then tell him what you have found and what you are asking, with a '
  'date, and do not ask him to remember harder.', None),
 ('9.2  Two dates, one argument',
  'He is right that the money arrived on the fourth and the bank is right that it counted on the '
  'eighth. The honest answer names both dates and says which one his question was about. The error '
  'was telling him one number when he had asked about the other.', None),
 ('9.3  The balance he was shown, and the balance he needed',
  'He asked what he could spend and was given what the account held. Both figures were correct and '
  'the answer was wrong, because the question was about availability. The remedy is a habit: when '
  'somebody asks what they have, give both numbers.', None),
 ('10.5  Read your own statement aloud',
  'On the eleventh a card payment of forty-one thousand went out, reference POS-8832, and the '
  'balance after it was six hundred and twelve thousand — and the test is that a listener could '
  'write the line down from what I said.', None),
 ('10.6  One line for a colleague',
  'CHQ-2210, 1,400,000 credited 04/03, value date 08/03: customer told available only, please confirm '
  'he was given both figures before he left.', None),
],
difficulties=[
 ('Debit and credit reversed',
  'Learners who have done any bookkeeping reverse them, because the ledger reverses them. Say once, '
  'clearly, that this unit reads from the customer’s side and Unit 6 reads from the bank’s, '
  'and that both are right.'),
 ('The stacked noun chain',
  'The account opening balance closing date. It comes from reading column headings as sentences. '
  'Break every chain with of or for and mark it every time.'),
 ('The missing article',
  'Balance for period. Learners copy column headings, which are abbreviated English. Insist on the '
  'article whenever the phrase is spoken in a sentence.'),
 ('The value date treated as a formality',
  'It is the single most argued-about field at a counter. Make them say the two-date sentence out '
  'loud three times in the first half of the lesson.'),
 ('The description trusted over the reference',
  'Learners read the description because it is in words. Run the find-the-reference drill until they '
  'look at the reference first.'),
],
pronunciation=[
 ('the statement', 'STATE-ment. Two beats, stress first.'),
 ('an entry', 'EN-tree. Two beats, stress first, and the final sound is a clean ee.'),
 ('a debit', 'DEB-it. Two beats, stress first, short e. Not de-BIT.'),
 ('a credit', 'KRED-it. Two beats, stress first. The pair debit/credit share the same shape.'),
 ('the opening balance', 'OPE-ning BAL-ance. Two stresses, one on each word.'),
 ('the closing balance', 'CLOSE-ing BAL-ance. Same pattern; the s in closing is a z sound.'),
 ('the reference', 'REF-er-ence. Three beats, stress first, middle beat almost swallowed.'),
 ('the value date', 'VAL-you date. Stress on VAL; the date is a full second beat.'),
],
figures=[
 ('FIG 3.1 one page, eight columns',
  'The anchor figure and the one to keep visible all lesson. Every task refers to it.'),
 ('FIG 3.2 the eight terms as cards',
  'Photocopy, cut, rematch in pairs. Thirty seconds a round.'),
 ('FIG 3.4 short before, long after',
  'Teach the noun phrase entirely from this figure. Do not write a grammar rule first.'),
 ('FIG 3.6 the balance and the available balance',
  'The figure behind listening 2. Point at the two numbers while the recording plays.'),
 ('FIG 3.10 one line, read in order',
  'The closing figure. Leave it up for the review race and for the fluency task next lesson.'),
],
domain_notes=[
 ('Is the debit/credit reversal between customer and bank real?',
  'It is, and it confuses professionals as well as students. A customer’s deposit is a credit on '
  'their statement and a credit in the bank’s ledger too — but a credit to a liability, '
  'which is why the arithmetic feels backwards. The unit deliberately teaches the customer’s '
  'side first and hands the ledger to Unit 6.'),
 ('Do Syrian statements really carry a value date column?',
  'Most core banking systems produce one, and many printed statements show it; some show it only on '
  'request or only in the branch view. The teaching point survives either way, because the gap '
  'between a posting and availability exists whether or not a column names it.'),
 ('How long is clearing in practice?',
  'It varies by instrument and by drawee bank, and it has varied a great deal in Syria in recent '
  'years. The unit uses four working days as an example and says so; what matters is that the '
  'learner can explain a gap rather than quote a number.'),
 ('Is the unrecognised entry in case 9.1 common?',
  'It is one of the two or three most common branch telephone calls anywhere. The reference-first '
  'habit the unit teaches is exactly what experienced staff do, and it is the reason reading 2 is an '
  'argued text rather than a description.'),
],
cases_intro='Three situations from one teaching seminar, all about a page of figures and a customer '
            'who cannot read it. Work in threes: two argue, one reads the figures aloud after every '
            'claim. Ten minutes each for the first two, fifteen for the third.',
case_notes=[
 dict(first='The class will try to help the customer remember. The case is built so that memory is '
            'the wrong tool and the reference is the right one. Watch for the learner who reads the '
            'prefix out loud before saying anything else.',
      poles=['Ask him to remember harder', 'Start from the reference'],
      positions=[('Read the reference, name the kind of entry, then tell him what you will check.',
                  'The full answer. It replaces his memory with a trace and gives him a date.'),
                 ('Go through his week with him until something fits.',
                  'Ask how long that takes with a queue behind him, and what it produces.'),
                 ('Tell him the description and leave it there.',
                  'The commonest real answer. Ask what the word payment tells either of them.')],
      push=['“Who typed the description?” — a person, which is why it may be no '
            'help.',
            '“What does the prefix tell you?” — the kind of entry, before you '
            'know anything else.',
            '“What does he leave with?” — a reference he can quote and a day.'],
      marks=['Reference first + a day given', 'Searched his memory',
             'Read the description only', 'Told him to come back'],
      arabic='لو توقف الحوار: اسأل بالعربي — "الوصف مين كتبه، والمرجع مين طلّعه؟" خلّيهم يجاوبوا، '
             'بعدين ارجع للإنكليزي.',
      wrap='Close on the line: the reference wins — and ask what each of them looks at first '
           'on a statement today.'),
 dict(first='Both sides are right and the class will want one of them to be wrong. Hold them to the '
            'two dates in the situation. The case is built so the answer names both dates and says '
            'which one his question was about.',
      poles=['The money arrived on the fourth', 'It counted on the eighth'],
      positions=[('Name both dates and say which one answers the question he asked.',
                  'The full answer. Nothing is denied and the right number is identified.'),
                 ('Insist on the value date, because that is the rule.',
                  'Correct and useless. Ask what he heard, and what he does next.'),
                 ('Apologise and reverse the charge to end the conversation.',
                  'Ask what has been taught to him, and what he expects the next time.')],
      push=['“Which question did he actually ask?” — almost always what can I '
            'spend.',
            '“Say both numbers in one sentence.” — the balance is this and the '
            'available balance is this.',
            '“Whose error was it?” — the bank’s, for answering a different '
            'question.'],
      marks=['Both dates + the right question identified', 'Value date only',
             'Reversed the charge', 'Argued about who was right'],
      arabic='لو توقف الحوار: اسأل — "سأل شو عندي ولا شو فيني أصرف؟" الفرق بين السؤالين هو كل الحالة.',
      wrap='Close on the line: he asked what he could spend — and ask how many times a week '
           'each of them answers a different question from the one asked.'),
 dict(first='This is the one with no clean answer, because the figure given was correct. The class '
            'will blame the customer for asking badly. Do not let them. The case is built so the '
            'remedy is a habit rather than a rule.',
      poles=['The figure was right, so nothing went wrong',
             'The answer was wrong, because the question was different'],
      positions=[('Give both numbers, always, when somebody asks what they have.',
                  'The full answer. It costs four words and removes the whole class of error.'),
                 ('Train customers to ask for the available balance.',
                  'Ask how many customers that is, and who trains them.'),
                 ('Record that the figure given was correct and close the matter.',
                  'Defensible on the paper and indefensible on the outcome. Ask what happens the '
                  'next time.')],
      push=['“What did the figure answer?” — a question he did not ask.',
            '“What does the habit cost?” — four words, every time.',
            '“Who else does this affect?” — everybody who has ever asked what '
            'they have.'],
      marks=['Both numbers as a habit', 'Blamed the question',
             'Closed it as correct', 'Changed the rule instead of the habit'],
      arabic='لو توقف الحوار: اسأل — "الجواب كان غلط ولا الرقم؟" خلّيهم يفرقوا بين الاثنين بالعربي، '
             'بعدين يقولوها بالإنكليزي.',
      wrap='Close on the line: a right number can be a wrong answer — and ask which of the '
           'two a customer complains about.'),
],
extension=['Fast finishers: give them speaking 6.3 and run it with eight references and no '
           'descriptions at all.',
           'Weaker groups: cut the preview to six terms. Let the value date and the reference stay '
           'receptive this week, and do them properly next week. Do not cut debit, credit or the two '
           'balances.',
           'Groups already working in branches: have them bring one real anonymised statement line '
           'each and read it aloud at the start of the next lesson. It is the best ten minutes '
           'available in this unit.',
           'Mixed-level rooms: in the role-play, give the weaker learner the customer’s part. '
           'Asking what can I spend is one sentence and it teaches the same point by ear.'],
marking=[['The customer’s order is kept',
          'date, what it was, which way, the balance — out of order loses the line'],
         ['Debit and credit from the customer’s side',
          'one reversal loses the line'],
         ['Both balances given',
          'an answer with one number where the question was about spending loses the line'],
         ['The reference quoted',
          'an explanation with no reference in it is half a line at most'],
         ['The noun phrase is not a chain',
          'any stack of three or more nouns loses the line']],
homework='Reading 1 and 3, writing 8.1 and 8.3, and vocabulary 3.2 and 3.4. Reading 3 is the one to '
         'mark properly: it is the balance that was right and the answer that was wrong, and it is '
         'where the class sees that accuracy and usefulness are two different things. Set speaking '
         '6.2 as a pair task for the start of the next lesson.',
defects=['The first draft taught the bank’s debit and credit alongside the customer’s. '
         'Field teachers separated them: a first-year class that meets both in one lesson learns '
         'neither, and Unit 6 is the right place for the ledger.',
         'An early version treated the reference as a minor field. Reviewers promoted it to a core '
         'term and gave it an argued reading of its own, because every real branch problem in this '
         'unit is solved by it.',
         'The available balance was first explained as money the bank is holding. Reviewers changed '
         'the wording: the money is there and is not yet yours, because the first version made it '
         'sound like a decision somebody had taken.',
         'The third case originally ended with the customer being told to ask better questions. Every '
         'reviewer objected, and the remedy became a habit of the staff rather than a duty of the '
         'customer.'],
l1_traps=[
 ('the balance of the running after that line',
  'the running balance after that line',
  'Arabic builds every modifier after the noun, with إضافة. English puts the short modifier in front and keeps only the long one behind. This is the whole grammar of the unit in one phrase.'),
 ('the date of the value',
  'the value date',
  'An إضافة reversed. Two nouns together in English read right to left: the second is the thing, the first describes it.'),
 ('This is the statement of the month of November.',
  'This is the November statement.',
  'Three of-phrases where English wants none. Make them say it the short way before they write it.'),
 ('the number of the reference',
  'the reference number',
  'The same reversal, and it matters: the reference number is on every form the learner will ever fill in.'),
],

)
