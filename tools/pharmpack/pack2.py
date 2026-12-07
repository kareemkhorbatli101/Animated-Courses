# -*- coding: utf-8 -*-
"""
Millbrook Pharmacy problem pack, built on Unit 2 of English for Pharmacists
- At the Counter ("Taking In a Prescription").

CEFR A2+: there is, there are, is there ...? Every term is glossed inside
the text the first time it appears.

The subject is the moment a piece of paper is handed across a counter: what
you read first, what you say out loud about it, and what you may promise
about when it will be ready.
"""

TITLE = ("Millbrook Pharmacy — Recently: "
         "What a Prescription Says, and What You May Promise About It")
COURSE = "English for Pharmacists — At the Counter"
STRAP = ("CEFR A2+ · reading the paper in order, naming what is missing calmly, and the "
         "honest time · three texts and three conversations, with comprehension")

TEACHER_NOTE = [
    ("Level.", "CEFR A2+ — one step above the A2 of Unit 2 and in the same grammar: "
     "there is, there are and is there ...? Sentences are short. Every term is explained "
     "inside the text the first time it appears, so the class can read for the story "
     "before studying the vocabulary. Teach it alongside or after Unit 2 as a "
     "problem-solving supplement."),
    ("The setting.", "Millbrook Pharmacy and the surgery down the road. The question in "
     "every piece is the question Unit 2 asks: a paper has been put into your hand, and "
     "somebody is standing there waiting to be told something about it."),
    ("The people.", "Rosa Almeida (pharmacist) · Samir Haddadi (technician) · Grace "
     "Okonkwo (counter assistant) · Petra Novotna (counter assistant, afternoons). The "
     "patients: Mr Oyelaran, who came across town by bus with a paper that has no date "
     "· a woman with a taxi waiting outside and a promise that somebody else made · the "
     "patient by the window while two colleagues read one line two different ways."),
    ("The six problems, one each.", "A prescription with everything on it except a date "
     "· one line that two careful people read differently · a time promised in the "
     "morning by somebody who has gone home. Then: saying what is missing without "
     "frightening anybody · a basket note that has to work when its writer is not there "
     "· and four o’clock, a taxi with its meter running, and a promise that was not "
     "yours."),
    ("How to run one piece (about 35 minutes).", "Ask the Before you read question with "
     "books closed · read once for the story · read again for the detail · comprehension "
     "in pairs · check as a class · the Words in the text / Useful phrases task · finish "
     "with Talk about it or Role-play, where there is no single right answer and the "
     "class has to decide."),
    ("A note on the rules.", "What makes a prescription complete, what may be prepared "
     "while a query is open, and how long a paper is valid are set by local law and by "
     "each pharmacy’s own written procedure. No piece in this pack states such a rule as "
     "universal, and in every piece somebody goes and reads the procedure rather than "
     "remembering it. Compare each case with your own pharmacy’s document, which is the "
     "point of the exercise. Every patient, colleague and figure here is invented."),
    ("Answer key.", "At the end, from the Answer Key section onwards."),
]

# --------------------------------------------------------------------------
TEXTS = [
 {
  "n": "Text 1",
  "title": "Recently",
  "before": "Somebody hands you a paper with one line missing, and they are plainly "
            "telling you the truth. Does that change anything?",
  "body": [
    "Mr Oyelaran put a paper prescription on the counter at twenty past nine. He had "
    "come across town by bus and it had taken him fifty minutes.",

    "Rosa read it in order. There is a name. There is an address. There is one item — "
    "one medicine on the paper. There is a signature. There is a printed name under the "
    "signature.",

    "There is no date anywhere on it.",

    "She asked him when the doctor had written it. He said, “Recently.”",

    "He was not being difficult. He was being honest, and honest is the problem. "
    "Recently is a word, not a date. It means something different to a man who sees his "
    "doctor twice a year and to a man who sees her every month.",

    "A date on a prescription says how long the paper is still good for. Without it, "
    "nobody in the pharmacy can say whether the paper is still good at all — not the "
    "counter, not the technician, and not the pharmacist.",

    "Rosa said what was there before she said what was not. “Everything is on this "
    "except one line. There is no date on it.”",

    "That order matters. The person hears the first sentence loudest. “There is no "
    "date” on its own sounds like a refusal. “Everything is on this except one line” "
    "sounds like a job that is nearly done.",

    "Then she said what she was going to do about it. “I am going to telephone the "
    "surgery now. Would you like to wait while I ask?”",

    "He waited. The surgery answered in six minutes. He was on a bus home before half "
    "past ten, with his medicine, having been told exactly one thing he did not know "
    "when he walked in.",
  ],
  "comp": [
    "What did Rosa read on the paper, in order? Name four things.",
    "What was missing, and what did Mr Oyelaran say when asked?",
    "Why does the text say that honest is the problem?",
    "What does a date on a prescription tell the pharmacy?",
    "Give Rosa’s sentence about what was missing. Why is that order better?",
    "What two things did Rosa say she was going to do, and how did the morning end?",
  ],
  "words": "a) one medicine on a prescription · b) the written mark that shows who wrote "
           "the paper · c) having nothing missing · d) a question sent to the surgery "
           "about something on a paper.",
  "talk": "Mr Oyelaran lost fifty minutes on a bus for a line somebody forgot to write. "
          "Whose fifty minutes were they? Decide as a class whether the pharmacy should "
          "say anything to the surgery about it, and if so, who should say it and in "
          "what words.",
  "key": [
    "A name, an address, one item, a signature, a printed name under the signature. (Any four.)",
    "The date. He said “recently.”",
    "Because he is not hiding anything — he genuinely means it — and “recently” still carries no information. A dishonest answer could be challenged; an honest vague one cannot.",
    "How long the paper is still good for.",
    "“Everything is on this except one line. There is no date on it.” The person hears the first sentence loudest, so it should be the one that says the job is nearly done.",
    "Telephone the surgery, and ask whether he would like to wait. The surgery answered in six minutes and he was on a bus home before half past ten.",
  ],
  "wordskey": "a) an item · b) a signature · c) complete · d) a query.",
 },
 {
  "n": "Text 2",
  "title": "Close is not the same",
  "before": "Two people you trust read the same handwritten line and get two different "
            "answers. Who decides?",
  "body": [
    "Samir read the strength line one way. Grace read the same line the other way. The "
    "writing was small and the two readings were close.",

    "Rosa looked at it and could see both. That is the detail that matters in this "
    "story: not that one of them was careless, but that the line really does support two "
    "readings.",

    "There is a habit in pharmacies of settling this with a third reader. Ask the most "
    "careful person on the team, and whatever they say is what it says.",

    "A third reader cannot decide it. Nor can a fourth. The question is not what the "
    "line looks like. The question is what the person who wrote it meant, and no amount "
    "of looking at the paper will produce that.",

    "The record can help and cannot settle it either. The record shows what this patient "
    "has had before. It does not show what this paper says today, and today is the only "
    "thing being asked.",

    "So it is a query — a question sent to the surgery about something on a paper — and "
    "the surgery’s telephone had been busy for twenty minutes.",

    "Meanwhile there was a patient by the window, and she could see three people looking "
    "at her paper.",

    "Rosa went to her and said two things. “One line on this is being checked.” And: "
    "“I cannot give you a time until it is.”",

    "The second sentence is the hard one. It is also the only honest one. A pharmacy "
    "that says twenty minutes because twenty minutes sounds reassuring has not made a "
    "promise; it has made an appointment to disappoint somebody.",
  ],
  "comp": [
    "What was the disagreement about, and who disagreed?",
    "Why is it important that Rosa could see both readings?",
    "What is the habit the text describes, and why does the text reject it?",
    "What can the record show, and what can it not show?",
    "Give the two sentences Rosa said to the patient by the window.",
    "Why does the text call the second sentence the hard one and the only honest one?",
  ],
  "words": "a) how much medicine is in each dose · b) a question sent to the surgery "
           "about something on a paper · c) the written history of what a patient has "
           "had before · d) a time you give that you are sure you can keep.",
  "talk": "Rosa told the patient she could not give a time. Many counters would have "
          "said twenty minutes to keep the peace. List what the pharmacy gains and loses "
          "from each answer, then decide which one your own counter actually gives.",
  "key": [
    "The strength line. Samir read it one way and Grace read it the other.",
    "Because it shows the problem is in the writing, not in either colleague. Nobody was careless; the line genuinely supports two readings.",
    "Settling it by asking a third, more careful reader. The text rejects it because the question is not what the line looks like but what the writer meant, and looking harder cannot produce that.",
    "It can show what the patient has had before. It cannot show what this paper says today.",
    "“One line on this is being checked.” and “I cannot give you a time until it is.”",
    "Hard because it gives the patient nothing to hold on to; honest because any time offered would be a guess, and a comforting guess is an appointment to disappoint somebody.",
  ],
  "wordskey": "a) the strength · b) a query · c) the record · d) an honest time.",
 },
 {
  "n": "Text 3",
  "title": "A taxi with its meter running",
  "before": "Somebody who has gone home promised a patient a time. The time has come and "
            "the bag is not ready. What is your first sentence?",
  "body": [
    "A woman arrived at four o’clock exactly. Grace had told her that morning that the "
    "bag would be ready after four.",

    "It was not ready. The surgery had answered the query at three, and the bench — the "
    "place in the dispensary where medicines are put together — was still working on it.",

    "Grace had gone home at two. Rosa was at the counter. There was a taxi outside with "
    "its meter running.",

    "There is a sentence that people reach for here, and it is the wrong one: “My "
    "colleague told you that, not me.” It is true. It is also no use to the woman, and "
    "it tells her that this pharmacy is a set of separate people rather than one place.",

    "Rosa said, “We said after four, and it is not ready. I am sorry.” We, not Grace. "
    "A promise made at this counter belongs to this counter.",

    "Then the number. “It needs about twenty more minutes.” Not soon. Not shortly. A "
    "number, because a number can be planned around and soon cannot.",

    "Then something real about the taxi, because sorry does not pay a meter. “We can "
    "deliver it to you this evening, and you keep your taxi now. Or you let the taxi go "
    "and wait here, and we will telephone you a cab when it is ready. Your choice.”",

    "She took the delivery. The bag reached her at seven.",

    "The next morning Rosa spoke to Grace, in the back, with the door shut. Not about "
    "the promise — the promise had been reasonable when it was made. About the handover: "
    "a time promised at nine o’clock has to be written somewhere the two o’clock person "
    "will find it.",
  ],
  "comp": [
    "What had Grace promised, and what was the position at four o’clock?",
    "What sentence does the text call the wrong one, and why?",
    "What did Rosa say first, and what is the point of the word “we”?",
    "Why does the text insist on a number rather than “soon”?",
    "What two real choices did Rosa offer, and which did the woman take?",
    "What did Rosa raise with Grace the next day, and what did she not raise?",
  ],
  "words": "a) the place in the dispensary where medicines are put together · b) to take "
           "a medicine to somebody’s home · c) telling the next person what they need to "
           "know · d) a time somebody has been told to expect.",
  "talk": "Rosa decided the promise itself had been reasonable and only the handover was "
          "at fault. Do you agree? Describe a promise your own counter makes every day "
          "that depends on somebody else being told about it, and say how it gets "
          "passed on.",
  "key": [
    "That the bag would be ready after four. At four it was not ready: the query had been answered at three and the bench was still working on it.",
    "“My colleague told you that, not me.” It is true but useless to the woman, and it tells her the pharmacy is a set of separate people rather than one place.",
    "“We said after four, and it is not ready. I am sorry.” “We” makes the promise belong to the counter rather than to Grace.",
    "Because a number can be planned around and “soon” cannot.",
    "Delivery that evening while she keeps the taxi, or letting the taxi go, waiting, and being telephoned a cab when it is ready. She took the delivery.",
    "The handover — that a time promised at nine has to be written where the two o’clock person will find it. Not the promise itself, which had been reasonable when it was made.",
  ],
  "wordskey": "a) the bench · b) to deliver · c) a handover · d) a promised time.",
 },
]

# --------------------------------------------------------------------------
CONVS = [
 {
  "n": "Conversation 1",
  "title": "There is no date on it",
  "who": "Rosa Almeida (pharmacist) and Mr Oyelaran, who has come across town by bus, at "
         "the counter.",
  "lines": [
    ("Rosa", "Let me read this through with you. There is your name. There is your address."),
    ("Mr Oyelaran", "It is all there. I watched her write it."),
    ("Rosa", "There is one item on it, and there is a signature, and the printed name underneath."),
    ("Mr Oyelaran", "Good."),
    ("Rosa", "Everything is on this except one line. There is no date on it."),
    ("Mr Oyelaran", "Is that bad?"),
    ("Rosa", "It is not bad. It is a job. When did she write it?"),
    ("Mr Oyelaran", "Recently."),
    ("Rosa", "Was it this week?"),
    ("Mr Oyelaran", "I think so. Perhaps last week. I came in on the bus, it takes fifty minutes, so I do not come often."),
    ("Rosa", "I understand. The trouble is that I cannot write recently in the place where a date goes."),
    ("Mr Oyelaran", "You could put today."),
    ("Rosa", "I could not. The date says when the doctor wrote it, not when I read it."),
    ("Mr Oyelaran", "So I came for nothing."),
    ("Rosa", "No. I am going to telephone the surgery now, while you are here. Would you like to wait while I ask?"),
    ("Mr Oyelaran", "How long?"),
    ("Rosa", "I do not know yet. I will come back and tell you within five minutes, even if the answer is that I am still holding."),
    ("Mr Oyelaran", "Then I will sit down."),
  ],
  "comp": [
    "In what order does Rosa read the paper out?",
    "What is Rosa’s sentence about the missing line, and what comes before it?",
    "What does Mr Oyelaran mean by “recently”, when she presses him?",
    "Why does Rosa refuse to write today’s date?",
    "What does Mr Oyelaran fear, and how does Rosa answer it?",
    "What exactly does Rosa promise about the five minutes?",
  ],
  "phrases": "Let me read this through with you. · Everything is on this except one line. "
             "· It is not bad. It is a job. · I cannot write recently in the place where "
             "a date goes. · The date says when the doctor wrote it, not when I read it. "
             "· I am going to telephone the surgery now, while you are here. · I will "
             "come back and tell you within five minutes, even if the answer is that I "
             "am still holding.",
  "role": "Student A hands over a paper with one line missing and is in a hurry. Student "
          "B must say what is there before what is missing, give the reason the line "
          "matters, offer one next step, and promise a time to come back — all without "
          "using the word “cannot” more than once. Then swap, with a different missing "
          "line.",
  "key": [
    "Name, address, item, signature, printed name — and then what is missing.",
    "“There is no date on it,” preceded by “Everything is on this except one line.”",
    "That he thinks it was this week, perhaps last week; he does not come often because the bus takes fifty minutes.",
    "Because the date records when the doctor wrote the paper, not when the pharmacist read it.",
    "That he has come for nothing. She says no, and tells him she is telephoning the surgery now, while he is there.",
    "That she will come back and tell him within five minutes, even if all she has to report is that she is still holding.",
  ],
 },
 {
  "n": "Conversation 2",
  "title": "A note the next person can use",
  "who": "Samir Haddadi (technician) and Petra Novotna (counter assistant, afternoons), "
         "in the dispensary, over a basket with a note in it.",
  "lines": [
    ("Petra", "There is a note in this basket. It says: query — waiting."),
    ("Samir", "That is mine. I wrote it this morning."),
    ("Petra", "Waiting for what?"),
    ("Samir", "The surgery."),
    ("Petra", "Waiting for what, Samir? I am the one standing here at three o’clock."),
    ("Samir", "The strength on the second item."),
    ("Petra", "And who telephoned them?"),
    ("Samir", "I did. At half past nine."),
    ("Petra", "None of that is on the note. The note says four words and two of them are query and waiting."),
    ("Samir", "You could have asked me."),
    ("Petra", "You are here today. On Thursday you are not, and the note is the same note."),
    ("Samir", "Fair."),
    ("Petra", "Write me the one I could use on Thursday."),
    ("Samir", "Query on item two, the strength. Telephoned the surgery 9.30, spoke to nobody, holding. Samir."),
    ("Petra", "Now the time you are waiting to hear back."),
    ("Samir", "They said before one."),
    ("Petra", "Then that goes on it too, because at ten past one somebody has to do something, and the note should be what tells them."),
    ("Samir", "Query item two, strength. Rang 9.30. They will call before one. Samir."),
    ("Petra", "That I can use. I could use that if you were in Lisbon."),
  ],
  "comp": [
    "What did the first note say, and what was wrong with it?",
    "What is Petra’s answer when Samir says she could have asked him?",
    "List the things Samir adds to the note, in the order she asks for them.",
    "Why does Petra want the call-back time on the note?",
    "What does Petra mean by “I could use that if you were in Lisbon”?",
    "Why does the note end with a name?",
  ],
  "phrases": "Waiting for what? · I am the one standing here at three o’clock. · None of "
             "that is on the note. · You are here today. On Thursday you are not, and "
             "the note is the same note. · Write me the one I could use on Thursday. · "
             "Rang 9.30. They will call before one. · That I can use.",
  "role": "Student A writes a four-word note about a job that is waiting. Student B asks "
          "“waiting for what?” and then four more questions, and Student A rewrites the "
          "note after each one. Stop when the note would work for somebody who has never "
          "met either of you.",
  "key": [
    "“Query — waiting.” It did not say what the query was, who had telephoned, when, or when an answer was expected.",
    "That he is there today, but on Thursday he is not, and the note will be the same note.",
    "What the query is (the strength on item two); that he telephoned the surgery; the time, 9.30; that he spoke to nobody and is holding; his name; and the time they will call back.",
    "Because at ten past one somebody has to act, and the note should be the thing that tells them so.",
    "That the note now carries everything a reader needs without its writer being available to ask.",
    "Open — so that the next person knows who to ask, and so that somebody owns the query rather than it belonging to the basket.",
  ],
 },
 {
  "n": "Conversation 3",
  "title": "We said after four",
  "who": "Rosa Almeida (pharmacist) and a woman with a taxi waiting outside, at the "
         "counter at four o’clock.",
  "lines": [
    ("Woman", "Demir. It was promised for after four. It is four."),
    ("Rosa", "We said after four, and it is not ready. I am sorry."),
    ("Woman", "The girl this morning was quite certain."),
    ("Rosa", "She was right to be. The surgery answered us at three, later than we expected, and the bench is still on it."),
    ("Woman", "How long?"),
    ("Rosa", "About twenty more minutes."),
    ("Woman", "About."),
    ("Rosa", "Twenty. I would rather say a number you can be annoyed with than a word you cannot plan around."),
    ("Woman", "I have a taxi outside with the meter running."),
    ("Rosa", "Then let me give you two things to choose between, and neither of them is waiting."),
    ("Woman", "Go on."),
    ("Rosa", "We can deliver it to you this evening, and you keep your taxi and go now."),
    ("Woman", "And the other?"),
    ("Rosa", "You let the taxi go, you sit down, and when it is ready we telephone you a cab and we pay for it."),
    ("Woman", "You would do that?"),
    ("Rosa", "We would. It was our time that slipped, not yours."),
    ("Woman", "The delivery. I would rather be at home."),
    ("Rosa", "Then it will reach you between six and eight, and if anything changes, somebody telephones you before six."),
  ],
  "comp": [
    "What is Rosa’s first sentence, and what does she not do in it?",
    "How does Rosa talk about the colleague who made the promise?",
    "What is Rosa’s answer when the woman repeats the word “about”?",
    "What two choices does Rosa offer, and what do they have in common?",
    "What reason does Rosa give for paying for a cab?",
    "What does Rosa add at the end, and why does it matter?",
  ],
  "phrases": "We said after four, and it is not ready. I am sorry. · She was right to be. "
             "· I would rather say a number you can be annoyed with than a word you "
             "cannot plan around. · Let me give you two things to choose between. · It "
             "was our time that slipped, not yours. · If anything changes, somebody "
             "telephones you before six.",
  "role": "Student A is a patient whose medicine is late and who has somewhere to be. "
          "Student B must own the promise with “we”, give a number, and offer two real "
          "choices — neither of which is waiting. Student A refuses the first offer. "
          "Then swap, and this time Student A has no transport at all.",
  "key": [
    "“We said after four, and it is not ready. I am sorry.” She does not explain, excuse, or push it on to the colleague who promised it.",
    "She defends her — “she was right to be” — and explains what changed afterwards.",
    "She drops the hedge and says “twenty”, preferring a number the woman can be annoyed with to a word she cannot plan around.",
    "Delivery this evening, or letting the taxi go and being sent a paid cab when it is ready. Neither of them is waiting with nothing.",
    "That it was the pharmacy’s time that slipped, not the woman’s.",
    "A window — between six and eight — and a promise that somebody telephones before six if anything changes. It turns an apology into something she can rely on.",
  ],
 },
]
