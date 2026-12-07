# -*- coding: utf-8 -*-
"""
Source content for the Fairgate dental practice problem pack, built on
Unit 3 of English for Dentists — In the Chair ("Taking a History Before
You Look").

CEFR A2+: have you ever / when did / does it / what do you call that, in
the present and past simple. Every term is glossed inside the text the
first time it appears, so a class can read for the story before studying
the vocabulary.

The subject is the four minutes before the mirror goes in: the form that
is not a history, the date that is not a feeling, the patient’s own word,
and what the word "fine" actually means.
"""

TITLE = ("Fairgate Dental Practice — Before the Mirror: "
         "When a History Goes Into the Notes Wrong")
COURSE = "English for Dentists — In the Chair"
STRAP = ("CEFR A2+ · the form and the history, onset as a date, the patient’s own "
         "words, the second ask · three texts and three conversations, with comprehension")

TEACHER_NOTE = [
    ("Level.", "CEFR A2+ — one step above the A2 of Unit 3 and in the same grammar: "
     "have you ever, when did, does it, and what do you call that, in the present and "
     "past simple. Sentences are short. Every term is explained inside the text the "
     "first time it appears, so the class can read for the story before studying the "
     "vocabulary. Teach it alongside or after Unit 3 as a problem-solving supplement."),
    ("The setting.", "Fairgate, a dental practice with eleven staff and three surgeries, "
     "and the dental group that owns it. The question in every piece is the question "
     "Unit 3 asks: a form tells you what a patient ticked, so what do you still not know "
     "when you pick up the mirror?"),
    ("The people.", "Nadia Haddad (associate dentist) · Hugo Lindqvist (dental "
     "hygienist) · Beatriz Alves (practice manager) · Lena Brandt (clinical governance "
     "lead for the group) · Mei-Ling Chen (dental nurse). The patients: Teodor Varga, a "
     "new patient who ticked three weeks · Daniel Kovac, whose word was not the word "
     "that went into his notes · Iris Penhale, twenty years at Fairgate, who says "
     "everything is fine."),
    ("The six problems, one each.", "A form that says three weeks and a patient who says "
     "Easter · a patient’s own word replaced by the dentist’s, and a reader a year later "
     "who cannot tell · six lines of a history that will mean nothing to anybody by next "
     "spring. Then: getting a month out of a patient who only has a feeling · a "
     "hygienist who gets the second version of every answer six months later · and a "
     "manager who has worked out what asking properly costs per session."),
    ("How to run one piece (about 35 minutes).", "Ask the Before you read question with "
     "books closed · read once for the story · read again for the detail · comprehension "
     "in pairs · check as a class · the Words in the text / Useful phrases task · finish "
     "with Talk about it or Role-play, where there is no single right answer and the "
     "class has to decide."),
    ("A note on the rules.", "What must be recorded in a dental history, in what form, "
     "and how long records are kept are set by local law and by each practice’s own "
     "written procedure. No piece in this pack states such a rule as universal, and in "
     "every piece somebody goes and reads the procedure rather than remembering it. "
     "Compare each case with your own practice’s document, which is the point of the "
     "exercise. The figures quoted are Fairgate’s own audit of its own records, not "
     "published research."),
    ("Answer key.", "At the end, from the Answer Key section onwards."),
]

# --------------------------------------------------------------------------
TEXTS = [
 {
  "n": "Text 1",
  "title": "Three weeks or four months",
  "before": "A patient ticks three weeks on the form at the desk, and then tells you it "
            "started at Easter. Neither of them is a lie. Which one goes in the notes?",
  "body": [
    "Teodor Varga filled in the form at the desk, the way every new patient at Fairgate "
    "does. Against the question about how long the problem had lasted he wrote: three "
    "weeks.",

    "Nadia Haddad read the form before she called him in. Then she asked him the same "
    "thing out loud, because a form tells you what a patient ticked and a history tells "
    "you what a patient says when somebody asks them and waits. “When did it start?”",

    "“Oh, a while now,” he said. A while is not a date. In a year’s time it will mean "
    "nothing to anybody reading it. So she asked again: “Can you give me a month?” He "
    "thought about it. “Around Easter. Yes — Easter, because we were away.”",

    "That is four months, and the form said three weeks. He had not got it wrong. He had "
    "written down when it got bad; she had asked when it started. Two different "
    "questions, two true answers, eleven weeks apart.",

    "Nadia wrote both, and she wrote them as two sentences rather than one, so that "
    "nobody reading it later would have to guess which number answered which question. "
    "Four months, worse for three weeks. Then she asked the thing the form had no box "
    "for: what he had stopped doing since Easter. He had stopped chewing on that side, "
    "without ever deciding to.",

    "Fairgate then compared the forms with the histories for 90 new patients in a row. In 61 of the 90 the dentist "
    "had recorded nothing that was not already on the form. In 24 the two disagreed "
    "about how long a problem had lasted, by eleven weeks on average — and in 21 of "
    "those 24 it was the spoken answer that was the longer one.",
  ],
  "comp": [
    "What did Teodor write on the form, and what question was he answering?",
    "Why did Nadia ask him the same thing out loud?",
    "What was wrong with his first answer, “a while now”?",
    "What made him able to give a month in the end?",
    "Why does the text say that neither answer was wrong?",
    "What did the audit of 90 new patients find?",
  ],
  "words": "a) the spoken questions and answers a clinician takes before examining · "
           "b) the moment a problem began · c) the sheet of boxes a patient ticks at the "
           "desk · d) the usual size of a set of numbers, found by adding and dividing.",
  "talk": "Sixty-one of ninety histories added nothing to the form. What would a dentist "
          "have to believe about forms for that to happen without anybody being lazy? "
          "And what one question would you add to break the habit?",
  "key": [
    "Three weeks. He was answering when it got bad, which is not the same as when it started.",
    "Because a form only tells you what the patient ticked; a history is what they say when somebody asks them a question and waits for the answer.",
    "“A while” is a feeling, not a date. Written in the notes it would tell a later reader nothing at all.",
    "She asked for a month specifically, and he anchored it to something he remembered — Easter, because the family were away.",
    "He wrote down when it got bad; she asked when it started. Two different questions, and both answers were true.",
    "61 of 90 histories added nothing beyond the form; 24 disagreed with the form by eleven weeks on average; and in 21 of those 24 the spoken answer gave the longer duration.",
  ],
  "wordskey": "a) a history · b) the onset · c) a form · d) a mean (an average).",
 },
 {
  "n": "Text 2",
  "title": "Grumbles",
  "before": "The patient said it grumbles. You wrote that it aches. In a year somebody "
            "else will read your sentence and not know that you changed the word.",
  "body": [
    "In March, Daniel Kovac told a dentist at Fairgate exactly what his tooth did. “It "
    "grumbles when I bite on it,” he said, “and then it stops.”",

    "What went into the notes was: patient reports aching in the upper right.",

    "Those are not the same complaint. Grumbles, as he used it, came and went and "
    "arrived when he bit on something. Aching sits there. Nobody had decided to change "
    "anything — the dentist had simply written it in the words she would have used "
    "herself, which is what almost everybody does.",

    "A locum saw him the following February — a locum is a dentist who works for a few "
    "days to cover somebody who is away — and read the note before the appointment. She "
    "read aching, and she asked the questions you ask about aching. The thing that had "
    "been coming and going for eleven months did not come up, because the sentence in "
    "front of her described something else.",

    "He told her about it in the end, in February, when she asked him what he had "
    "stopped eating. It had been eleven months by then, and the first eight of those "
    "months were in the notes already — under somebody else’s word for it.",

    "Beatriz Alves went through the same 90 records and found 12 in which the dentist’s "
    "own word had replaced the patient’s. Fairgate’s rule now is the one the guidance "
    "gives: the patient’s own description goes in their own words, and what the clinician "
    "makes of it is recorded separately, so that whoever reads the notes in a year can "
    "tell which is which.",
  ],
  "comp": [
    "What did Daniel Kovac actually say, and what was written down?",
    "Explain the difference between the two words, as the text explains it.",
    "Why does the text say nobody had decided to change anything?",
    "What is a locum?",
    "What happened at the appointment the following February, and why?",
    "What is Fairgate’s rule now, and what does it make possible for a later reader?",
  ],
  "words": "a) a word a patient uses for how something feels, kept exactly as they said "
           "it · b) word for word, exactly as spoken · c) what a clinician concludes from "
           "what they are told · d) a dentist or nurse who works for a few days to cover "
           "somebody who is away.",
  "talk": "The dentist wrote the word she would have used herself, which the text says is "
          "what almost everybody does. Is writing a patient’s exact word always possible? "
          "What would you do with a patient whose description takes four sentences, or "
          "who is describing it in their second language?",
  "key": [
    "He said “It grumbles when I bite on it, and then it stops.” The notes said: patient reports aching in the upper right.",
    "Grumbles, as he used it, came and went and happened when he bit on something. Aching sits there constantly. They describe two different complaints.",
    "Because the dentist was not editing him — she wrote it in the words she would have used herself, which is what almost everybody does without thinking.",
    "A dentist who works for a few days to cover somebody who is away.",
    "The locum read “aching” and asked the questions that go with aching, so the problem that came and went for eleven months never came up — the note described something else.",
    "The patient’s own description goes in their own words, and the clinician’s interpretation is recorded separately from it, so a later reader can tell which is which.",
  ],
  "wordskey": "a) the patient’s own word · b) verbatim · c) interpretation · d) a locum.",
 },
 {
  "n": "Text 3",
  "title": "Six lines that will mean nothing in a year",
  "before": "Open your own notes from a year ago. How many of the sentences still tell "
            "you anything at all?",
  "body": [
    "This is a real history from Fairgate, recorded for a new patient, with the name "
    "taken off. It is six lines long and it took about forty seconds to write.",

    "Patient reports some discomfort in the upper right for a while. Several teeth are "
    "sensitive according to the patient. No significant problems reported otherwise. "
    "Form completed and checked at reception. Patient takes a few things for a "
    "long-standing condition. Generally fine and happy to proceed today.",

    "Nothing in it is untrue. That is what makes it hard to fix: there is no error in it "
    "for anybody to correct. But read it as a stranger in a year. For a while is not a "
    "date. Several teeth does not say which. A few things is not a list of what the "
    "patient takes. No significant problems does not say who decided what was "
    "significant. And generally fine is the word the patient used to close the "
    "conversation, written down as though it were an answer.",

    "Lena Brandt gave the practice three names for what is wrong with those phrases, and "
    "the same three cover almost every one. An unbounded quantity: a while, a few, "
    "several — a number nobody has stated. An unscoped set: which teeth, which "
    "conditions. An unstated criterion: significant to whom, fine by whose standard.",

    "The rewrite took ninety seconds. It gave a season for the onset, named the teeth, "
    "listed what he takes, and put his own word in quotation marks. Across the next 90 "
    "new patients, histories that added nothing beyond the form fell from 61 to 9, and "
    "onsets written as a feeling rather than a date fell from 38 to 3. The average time "
    "added per new patient was three minutes.",
  ],
  "comp": [
    "How long is the history, and how long did it take to write?",
    "Why does the text say that nothing in it being untrue makes it hard to fix?",
    "Take any three phrases from the six lines and say exactly what a stranger would not learn from them.",
    "What does Lena mean by an unbounded quantity? Give an example from the text.",
    "What four things did the rewrite put in, and how long did it take?",
    "What changed across the next 90 new patients, and at what cost in time?",
  ],
  "words": "a) an amount with no number stated · b) a group with no edges, so you cannot "
           "tell who or what is in it · c) a standard nobody has written down, so each "
           "reader supplies their own · d) inside quotation marks, exactly as somebody "
           "said it.",
  "talk": "The rewrite cost ninety seconds and three minutes per new patient. Where in "
          "your own working day would those three minutes have to come from? Name the "
          "thing you would stop doing, not the thing you would do faster.",
  "key": [
    "Six lines, and about forty seconds.",
    "Because there is no error in it to point at. A wrong sentence gets corrected; a true but empty one is approved by everybody and quietly passed on.",
    "Open — for example: “for a while” gives no month; “several teeth” does not say which teeth; “a few things” does not say what he takes; “no significant problems” does not say who judged significance; “generally fine” was the patient’s closing word, not an answer.",
    "An amount with no number stated — a while, a few, several. Any of those three counts.",
    "A season for the onset, the names of the teeth, a list of what he takes, and the patient’s own word in quotation marks. Ninety seconds.",
    "Empty histories fell from 61 to 9 and feelings-as-dates from 38 to 3, at an average of three minutes more per new patient.",
  ],
  "wordskey": "a) an unbounded quantity · b) an unscoped set · c) an unstated criterion · "
              "d) verbatim (in the patient’s own words).",
 },
]

# --------------------------------------------------------------------------
CONVS = [
 {
  "n": "Conversation 1",
  "title": "Can you give me a month?",
  "who": "Nadia Haddad (associate dentist) and Teodor Varga (a new patient), in surgery "
         "two, in the four minutes before the mirror goes in.",
  "lines": [
    ("Nadia", "Before I look at anything, may I ask you a few things? Four minutes, and then I will have a look."),
    ("Teodor", "I filled in the form outside."),
    ("Nadia", "You did, and I have read it. The form tells me what you ticked. I would like to hear it from you."),
    ("Teodor", "All right."),
    ("Nadia", "Have you ever had trouble on that side before?"),
    ("Teodor", "Once. Years ago. It settled by itself."),
    ("Nadia", "And this time — when did it start?"),
    ("Teodor", "Oh, a while now."),
    ("Nadia", "Can you give me a month?"),
    ("Teodor", "I could not say really. It has just been there."),
    ("Nadia", "Then try it the other way round. What were you doing, the first time you noticed it?"),
    ("Teodor", "We were away. So — Easter. It was Easter, because I remember the hotel."),
    ("Nadia", "Thank you. That is four months, and the form says three weeks."),
    ("Teodor", "I put three weeks because that is when it got bad."),
    ("Nadia", "Then I will write both. Four months, worse for three weeks. Those are two different things and I want them both in there."),
    ("Nadia", "One more. Does it hurt when you bite on it?"),
    ("Teodor", "Not hurt, exactly. It is more that it complains."),
    ("Nadia", "Complains. I am going to write that word down, because it is better than mine."),
  ],
  "comp": [
    "How much time does Nadia ask for, and what does she promise at the end of it?",
    "What does she say the form does, and what does she want instead?",
    "What does Teodor answer when she first asks when it started?",
    "When he cannot give a month, what does Nadia do differently?",
    "Why does she write down both three weeks and four months?",
    "What does she do with the word “complains”, and why?",
  ],
  "phrases": "Before I look at anything, may I ask you a few things? · The form tells me "
             "what you ticked. I would like to hear it from you. · Have you ever had "
             "trouble on that side before? · Can you give me a month? · What were you "
             "doing, the first time you noticed it? · Then I will write both. · I am "
             "going to write that word down, because it is better than mine.",
  "role": "Student A is a patient who answers every question about time with a feeling — "
          "a while, ages, not long, on and off. Student B must get a month or a season "
          "out of them without ever saying that their answer is not good enough. Student "
          "B may ask what the patient was doing, where they were, or what the weather "
          "was like — anything but “be more specific”.",
  "key": [
    "Four minutes — and she promises that then she will have a look.",
    "The form tells her what he ticked; she wants to hear it from him, in his own words.",
    "“Oh, a while now.” — a feeling, not a date.",
    "She stops asking for the date directly and asks what he was doing when he first noticed it, which lets him anchor it to the holiday.",
    "Because they answer two different questions: four months is when it started, three weeks is when it got worse, and both belong in the notes.",
    "She writes it down exactly, because it is his word and she says it is better than hers — her own word would be her interpretation, not his description.",
  ],
 },
 {
  "n": "Conversation 2",
  "title": "Fine is a polite word",
  "who": "Hugo Lindqvist (dental hygienist) and Nadia Haddad (associate dentist), in the "
         "staff room, after a morning list.",
  "lines": [
    ("Hugo", "Your patient at ten told me three things she did not tell you."),
    ("Nadia", "Mrs Penhale? She told me everything was fine."),
    ("Hugo", "She tells everybody that. I see her every six months, so I get the second version."),
    ("Nadia", "Then I should ask twice."),
    ("Hugo", "You should ask differently. Fine is a polite word, not an answer."),
    ("Nadia", "What do you ask?"),
    ("Hugo", "I ask what she has stopped doing. People do not say it hurts. They say they have stopped eating apples."),
    ("Nadia", "And she had?"),
    ("Hugo", "Since about June. On that side only. She had not thought it was worth mentioning, because she can still eat everything else."),
    ("Nadia", "That is a very good question."),
    ("Hugo", "It is a question for a hygienist with a half hour. You have twenty minutes and a tray."),
    ("Nadia", "Then I will take one of your questions and lose one of mine."),
    ("Hugo", "Which one will you lose?"),
    ("Nadia", "I do not know yet. I would rather think about that properly than pretend I have time for both."),
    ("Hugo", "Tell me when you decide. And write the apples down in her words, not as reduced function on the left."),
    ("Nadia", "Right side."),
    ("Hugo", "Right side. That is my point exactly."),
  ],
  "comp": [
    "What had the patient told Nadia, and what had she told Hugo?",
    "Why does Hugo get what he calls the second version?",
    "Hugo corrects Nadia’s plan to ask twice. What does he say instead?",
    "What is his question, and why does it work on people who do not complain?",
    "What had Mrs Penhale stopped doing, since when, and why had she not mentioned it?",
    "What does Hugo catch at the very end of the conversation, and what is his point?",
  ],
  "phrases": "I get the second version. · Fine is a polite word, not an answer. · You "
             "should ask differently. · I ask what she has stopped doing. · They say they "
             "have stopped eating apples. · I will take one of your questions and lose "
             "one of mine. · I would rather think about that properly than pretend I have "
             "time for both.",
  "role": "Student A is a patient who does not like to make a fuss and says everything is "
          "fine. Student B may not ask whether anything hurts. Student B must find out "
          "what has changed by asking only about what the patient does — what they eat, "
          "which side they chew on, what they have stopped. Three questions, then swap.",
  "key": [
    "That everything was fine. She had told Hugo three things she had not told Nadia.",
    "Because he sees her every six months for a longer appointment, so by the time she reaches him she will say what she would not say at the first ask.",
    "Not to ask twice but to ask differently — because “fine” is a polite word, not an answer, and asking the same question again just gets the same politeness.",
    "He asks what she has stopped doing. People who do not complain will not say that something hurts, but they will tell you what they no longer eat.",
    "Eating apples, since about June, on one side only. She had not mentioned it because she can still eat everything else, so it did not feel like a problem worth raising.",
    "Nadia says “left” and the patient’s side is the right. His point is that the moment you translate a patient’s words into your own description, you can get it wrong and nobody can check you.",
  ],
 },
 {
  "n": "Conversation 3",
  "title": "Twenty-four minutes a session",
  "who": "Beatriz Alves (practice manager) and Lena Brandt (clinical governance lead for "
         "the group), in the Fairgate office, with the audit on the screen.",
  "lines": [
    ("Beatriz", "Four minutes a new patient. Six new patients in a session. That is twenty-four minutes a session we do not have."),
    ("Lena", "That is the right way to put it. Say the other number too."),
    ("Beatriz", "Which other number?"),
    ("Lena", "In 24 of 90 cases the form and the spoken history disagreed about how long a problem had lasted. The mean gap was eleven weeks."),
    ("Beatriz", "Eleven weeks either way?"),
    ("Lena", "No. In 21 of those 24 the spoken answer was the longer one. The form is not just different from the history. It is shorter, nearly every time."),
    ("Beatriz", "Because people tick when it got bad."),
    ("Lena", "Because people tick when it got bad. And 38 of the 90 had the onset written as a feeling — a while, ages, some months. Those are not records. They are placeholders."),
    ("Beatriz", "I am not disputing the numbers. I am telling you what the four minutes costs, because somebody has to say it out loud and it is my job."),
    ("Lena", "It is, and I would rather hear it from you than find it in a year as a reason nobody does it."),
    ("Beatriz", "Then give me something I can put in a rota."),
    ("Lena", "Three minutes, not four. The four was the first week. Once the questions are a habit it settles at three, and 52 of the 61 empty histories go away."),
    ("Beatriz", "Three minutes I can find. Where does it come from?"),
    ("Lena", "From the form being read before the patient comes in, instead of in front of them. You are already paying for those ninety seconds twice."),
    ("Beatriz", "That I did not know."),
    ("Lena", "Nobody did. It is the only part of this that is free."),
  ],
  "comp": [
    "How does Beatriz work out twenty-four minutes a session?",
    "What is the first number Lena gives her, and what does it mean?",
    "Why does Lena say the form is not just different from the history?",
    "What does Lena mean by calling 38 of the records placeholders?",
    "Why does Lena say she would rather hear the objection from Beatriz?",
    "Where do the three minutes come from in the end?",
  ],
  "phrases": "That is the right way to put it. Say the other number too. · The mean gap "
             "was eleven weeks. · I am not disputing the numbers. I am telling you what "
             "it costs. · somebody has to say it out loud and it is my job · Then give me "
             "something I can put in a rota. · You are already paying for those ninety "
             "seconds twice.",
  "role": "Student A has a change that is clearly right and adds time to every "
          "appointment. Student B runs the diary and must say what it costs. Neither may "
          "give way completely. Together, find the time from somewhere that is already "
          "being wasted — and if you cannot, agree out loud on what will be dropped "
          "instead.",
  "key": [
    "Four minutes for each new patient, six new patients in a session: four times six is twenty-four minutes.",
    "In 24 of 90 cases the form and the spoken history disagreed about duration, by a mean — an average — of eleven weeks.",
    "Because the disagreement goes one way: in 21 of the 24 the spoken answer was longer, so the form is shorter nearly every time, because people tick when it got bad rather than when it started.",
    "They record that there is an answer without recording the answer. “A while” holds the space where a date should be and tells a later reader nothing.",
    "Because an objection said out loud can be answered now; an objection nobody says becomes, a year later, the unexplained reason the rule is not being followed.",
    "From reading the form before the patient comes in rather than in front of them — ninety seconds the practice was already paying for twice.",
  ],
 },
]
