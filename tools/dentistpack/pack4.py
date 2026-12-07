# -*- coding: utf-8 -*-
"""
Source content for the Fairgate dental practice problem pack, built on
Unit 4 of English for Dentists — In the Chair ("Saying What You Are
Going to Do").

CEFR A2+: I am going to, first, then, it will take, I am not going to.
Every term is glossed inside the text the first time it appears, so a
class can read for the story before studying the vocabulary.

The subject is the ninety seconds before the chair goes back: the order
things will happen in, the plain word instead of the right one, the
noise named before it arrives, and the sentence about what will not
happen today.
"""

TITLE = ("Fairgate Dental Practice — Ninety Seconds: "
         "When Saying What Happens Next Goes Wrong")
COURSE = "English for Dentists — In the Chair"
STRAP = ("CEFR A2+ · order and minutes, plain words, warning before the noise, what "
         "will not happen · three texts and three conversations, with comprehension")

TEACHER_NOTE = [
    ("Level.", "CEFR A2+ — one step above the A2 of Unit 4 and in the same grammar: "
     "I am going to, first, then, it will take and I am not going to. Sentences are "
     "short. Every term is explained inside the text the first time it appears, so the "
     "class can read for the story before studying the vocabulary. Teach it alongside "
     "or after Unit 4 as a problem-solving supplement."),
    ("The setting.", "Fairgate, a dental practice with eleven staff and three surgeries, "
     "and the dental group that owns it. The question in every piece is the question "
     "Unit 4 asks: the patient cannot see what you are doing, so what have you told "
     "them, in what order, and when?"),
    ("The people.", "Nadia Haddad (associate dentist) · Mei-Ling Chen (lead dental "
     "nurse) · Beatriz Alves (practice manager) · Lena Brandt (clinical governance lead "
     "for the group) · Hugo Lindqvist (dental hygienist). The patients: Halina Nowak, "
     "who raised her hand four minutes in · Esperanza Cruz, who nodded through two "
     "explanations · Colm Deasy, who has not been to a dentist for six years · Priya "
     "Raman, who may need more done than she has agreed to."),
    ("The six problems, one each.", "A hand raised at a noise nobody had mentioned · a "
     "patient who nodded twice and went home unable to name what was going to happen to "
     "her · six sentences said before a treatment, with no order and no number in any of "
     "them. Then: a frightened patient who needs to hear what will not happen · a nurse "
     "who can say it in nine words and a dentist who used the right one · and the "
     "sentence a dentist must say when she thinks she will find more than she has "
     "described."),
    ("How to run one piece (about 35 minutes).", "Ask the Before you read question with "
     "books closed · read once for the story · read again for the detail · comprehension "
     "in pairs · check as a class · the Words in the text / Useful phrases task · finish "
     "with Talk about it or Role-play, where there is no single right answer and the "
     "class has to decide."),
    ("A note on the rules.", "What a patient must be told before treatment, what counts "
     "as consent and what has to be recorded are set by local law and by each practice’s "
     "own written procedure. No piece in this pack states such a rule as universal, and "
     "in every piece somebody goes and reads the procedure rather than remembering it. "
     "Compare each case with your own practice’s document, which is the point of the "
     "exercise. The figures quoted are Fairgate’s own review of its own appointments, "
     "not published research."),
    ("Answer key.", "At the end, from the Answer Key section onwards."),
]

# --------------------------------------------------------------------------
TEXTS = [
 {
  "n": "Text 1",
  "title": "Seventeen of twenty-two",
  "before": "A patient puts her hand up four minutes into a treatment. Nothing has gone "
            "wrong. What has happened?",
  "body": [
    "Halina Nowak raised her hand four minutes into a filling. The dentist stopped at "
    "once, which is what the raised hand is for. Nothing had gone wrong and nothing had "
    "hurt.",

    "What she said, when she could speak, was: “What is that noise?” It was the suction "
    "— the thin tube that takes the water out of your mouth — and it had started without "
    "anybody saying it was going to. She had been lying flat with her eyes shut and "
    "something had begun making a noise beside her head.",

    "The treatment took another nineteen minutes after that, and she did not put her "
    "hand up again. Afterwards she apologised, twice, for interrupting. Mei-Ling Chen "
    "said the thing worth remembering: “She apologised to us for not having been told "
    "something.”",

    "Fairgate reviewed 150 appointments at which treatment had been started, and what "
    "had been said before the chair went back. In 104 of them the procedure had been "
    "described in under twenty words. In 58 nothing at all had been said about what "
    "would not happen.",

    "Across those same 150 appointments a patient raised a hand to stop treatment 22 "
    "times. In 17 of the 22, the reason given afterwards was a noise or a sensation — a "
    "feeling in the body — that nobody had told the patient to expect. Not pain. A "
    "surprise.",

    "Fairgate’s rule now names both: every noise and every sensation the patient will "
    "notice is said in the sentence before it happens, and never after it. A warning "
    "after the event is not a warning. It is an explanation, and the patient is already "
    "frightened by then.",
  ],
  "comp": [
    "What happened four minutes into Halina Nowak’s filling, and what did the dentist do?",
    "What had actually caused it?",
    "Why does the text point out that nothing had hurt?",
    "What did Halina do afterwards, and what did Mei-Ling say about it?",
    "What did the review of 150 appointments find about what was said beforehand?",
    "Of the 22 raised hands, how many followed a surprise, and what is Fairgate’s rule now?",
  ],
  "words": "a) a feeling in the body, which may not be painful · b) the thin tube that "
           "takes water out of a patient’s mouth · c) telling somebody about something "
           "before it happens · d) to stop somebody in the middle of what they are doing.",
  "talk": "Halina apologised twice for raising her hand. What does a practice do, over "
          "years, that teaches patients to apologise for stopping a treatment? Name two "
          "things, and say what you would say to a patient who apologises.",
  "key": [
    "She raised her hand, and the dentist stopped at once — which is what the raised hand is for.",
    "The suction starting up beside her head without anybody having said it was going to.",
    "Because the interruption was not about pain at all. It was a surprise, which is a different problem with a different fix.",
    "She apologised twice for interrupting. Mei-Ling said: “She apologised to us for not having been told something.”",
    "In 104 of 150 the procedure was described in under twenty words, and in 58 nothing was said about what would not happen.",
    "17 of the 22. The rule now is that every noise and sensation is named in the sentence before it happens, never after.",
  ],
  "wordskey": "a) a sensation · b) the suction · c) a warning · d) to interrupt.",
 },
 {
  "n": "Text 2",
  "title": "Nine words",
  "before": "A patient nods all the way through your explanation, twice. Her daughter "
            "telephones the next morning. What did she go home with?",
  "body": [
    "Esperanza Cruz nodded through the whole explanation. When the dentist was not sure "
    "she had followed it, she explained it a second time, carefully and slowly, and Mrs "
    "Cruz nodded through that too.",

    "Her daughter telephoned the next morning to ask what was going to be done to her "
    "mother. Mrs Cruz had gone home able to say only that it was something beginning "
    "with p, and that it would be on Thursday.",

    "The second explanation had used the same technical word as the first one — a "
    "technical word is the exact professional name for something. Saying it twice does "
    "not teach it. It was the correct word, and it was the only word, and it was the one "
    "word in the sentence she did not have.",

    "Mei-Ling Chen’s version was nine words long: we are going to clean out the soft "
    "part and put a filling in. It is not exactly what the procedure is. It is close "
    "enough for a person who has to make a decision, and the exact word belongs in the "
    "notes, where a colleague will read it.",

    "Of the 150 appointments Fairgate reviewed, 31 used a technical term with a patient "
    "and gave no plain version of it. After the change, the practice says the plain "
    "version first and the technical word after it, for the patients who want it. Nine "
    "patients asked for it in the following 150 appointments, and got it.",

    "The other thing the review found is harder. Mrs Cruz had nodded — and nodding was "
    "read as understanding. Mei-Ling’s sentence about it has gone up in the staff room: "
    "nodding is the opposite of asking.",
  ],
  "comp": [
    "How many times was the explanation given, and what did Mrs Cruz do each time?",
    "What could she tell her daughter the next morning?",
    "What was wrong with the second explanation?",
    "Give Mei-Ling’s nine-word version. Why does the text say it is good enough?",
    "Where does the exact word belong, and who is it for?",
    "What does “nodding is the opposite of asking” mean, in your own words?",
  ],
  "words": "a) the exact professional name for something · b) everyday words that a "
           "person outside the profession already knows · c) to move your head up and "
           "down · d) the written record a colleague will read later.",
  "talk": "Mei-Ling’s nine words are not exactly what the procedure is. Is a slightly "
          "inexact sentence that a patient understands better than an exact one they do "
          "not? Where is the line, and who decides where it is?",
  "key": [
    "Twice. She nodded through both of them.",
    "Only that it was something beginning with p, and that it would be on Thursday.",
    "It used the same technical word as the first one. Saying a word twice does not teach it, and that was the one word in the sentence she did not have.",
    "“We are going to clean out the soft part and put a filling in.” It is close enough for somebody who has to make a decision.",
    "In the notes, where a colleague will read it.",
    "Open — for example: a patient who nods is not telling you they have understood; they are telling you they have stopped asking, which is the opposite signal.",
  ],
  "wordskey": "a) a technical term · b) plain words · c) to nod · d) the notes.",
 },
 {
  "n": "Text 3",
  "title": "Six sentences, no order, no number",
  "before": "Everything a dentist said before one treatment, written down afterwards by "
            "the nurse. Read it and work out what the patient actually knew.",
  "body": [
    "Mei-Ling Chen wrote down, immediately afterwards, everything a dentist had said to "
    "a patient before starting treatment. There were six sentences. The patient raised "
    "a hand four minutes in.",

    "Right, we are going to sort that tooth out for you today. It should not take too "
    "long at all, I should think. You may feel a bit of something now and again. There "
    "is quite a lot we could do in there, really. We will see how we get on and take it "
    "from there. Nothing to worry about, so just relax for me.",

    "It is friendly, and it is meant kindly, and the dentist who said it is good at her "
    "job. Now count what is in it. There is no first and no then, so there is no order. "
    "There is no number anywhere, so there is no length. No noise is named, and no "
    "feeling is named — a bit of something is not a feeling. And there is no sentence "
    "about what will not happen.",

    "Lena Brandt named the faults with the same three words she uses for every document. "
    "An unbounded quantity: too long, quite a lot, a bit, now and again — amounts with "
    "no number in them. An unscoped set: what is the lot we could do, and which teeth? "
    "An unstated criterion: nothing to worry about, decided by whom?",

    "The rewrite is the same length. First I am going to look, for about two minutes. "
    "Then I am going to clean one tooth, and that takes about ten. There will be a "
    "buzzing sound, like a small motor, and cold water on the tooth, and neither of them "
    "should hurt. I will stop halfway and tell you what I can see. I am not going to "
    "take anything out today.",

    "Across the next 150 appointments, hands raised to stop treatment fell from 22 to 7, "
    "and only 2 of those 7 followed a noise or feeling nobody had mentioned. The average "
    "time added per appointment was seventy seconds.",
  ],
  "comp": [
    "Who wrote the six sentences down, and when?",
    "Name the four things the text counts as missing from them.",
    "Why does the text say the dentist is good at her job?",
    "Give Lena’s three names for the faults, with an example of each from the six sentences.",
    "In the rewrite, find the order, the numbers, the two warnings and the last sentence.",
    "What changed over the next 150 appointments, and what did it cost?",
  ],
  "words": "a) an amount with no number stated · b) a group with no edges, so you cannot "
           "tell what is in it · c) a standard nobody has written down · d) a sound or "
           "feeling named in the sentence before it arrives.",
  "talk": "The six sentences were friendly and the rewrite is not unfriendly, but it is "
          "flatter. Does a patient want warmth or information? Try saying the rewrite out "
          "loud in a way that is both, and decide as a class whether it can be done.",
  "key": [
    "Mei-Ling Chen, immediately after the appointment.",
    "No order (no first, no then), no length (no number anywhere), no named noise or feeling, and no sentence about what will not happen.",
    "To make the point that this is not a competence problem. A kind, capable clinician produced it, which is why naming the faults matters more than blaming anybody.",
    "An unbounded quantity (too long, quite a lot, a bit, now and again) · an unscoped set (quite a lot we could do — which teeth?) · an unstated criterion (nothing to worry about — decided by whom?).",
    "Order: first … then … halfway. Numbers: two minutes, about ten. Warnings: a buzzing sound like a small motor, and cold water. Last sentence: I am not going to take anything out today.",
    "Raised hands fell from 22 to 7, with only 2 of the 7 following an unmentioned noise or feeling, at seventy seconds more per appointment.",
  ],
  "wordskey": "a) an unbounded quantity · b) an unscoped set · c) an unstated criterion · "
              "d) a warning.",
 },
]

# --------------------------------------------------------------------------
CONVS = [
 {
  "n": "Conversation 1",
  "title": "First, then, and not today",
  "who": "Nadia Haddad (associate dentist) and Colm Deasy (a patient who has not been to "
         "a dentist for six years), in surgery two, with the chair still up.",
  "lines": [
    ("Colm", "I have not been for six years. I know what you are going to say."),
    ("Nadia", "Then let me tell you what I am going to do, which is a different thing."),
    ("Colm", "Go on."),
    ("Nadia", "First I am going to look, with a mirror and a light. That is all. About four minutes."),
    ("Colm", "And then?"),
    ("Nadia", "Then I am going to stop and tell you what I can see. You will be sitting up."),
    ("Colm", "And then you start drilling."),
    ("Nadia", "No. Today I am not going to do any treatment at all. Nothing is coming out and nothing is going in."),
    ("Colm", "Nothing today."),
    ("Nadia", "Nothing today. Today is looking and talking. The treatment is a decision you make afterwards."),
    ("Colm", "Nobody has ever said that to me."),
    ("Nadia", "Then I will say it again at the end, so that you can tell somebody at home what happened."),
    ("Colm", "And if you find something bad?"),
    ("Nadia", "Then I will tell you what it is, sitting up, in words you can repeat. And it still will not happen today."),
    ("Colm", "Right."),
    ("Nadia", "May I put the chair back now? The light is bright, and it will feel cold where I touch the tooth. Neither of those should hurt."),
  ],
  "comp": [
    "What does Colm think Nadia is going to say to him?",
    "How does Nadia turn that round in her first answer?",
    "List the three steps she gives, in order, with the time.",
    "Which sentence does Colm repeat back to her, and why does that matter?",
    "Why does Nadia say she will say it again at the end?",
    "What two warnings does she give in the last line, and when does she give them?",
  ],
  "phrases": "Let me tell you what I am going to do, which is a different thing. · First "
             "I am going to look … About four minutes. · Then I am going to stop and "
             "tell you what I can see. · I am not going to do any treatment at all. · "
             "The treatment is a decision you make afterwards. · so that you can tell "
             "somebody at home what happened · It will feel cold. Neither of those "
             "should hurt.",
  "role": "Student A is a patient who has not been to a dentist in years and expects to "
          "be told off. Student B must get through ninety seconds without one word of "
          "reproach: three steps in order, a number of minutes on each, one noise, one "
          "feeling, and a last sentence about what will not happen today. Student A may "
          "interrupt once with “and then you start drilling”.",
  "key": [
    "That she is going to tell him off for not having come for six years.",
    "She separates what she might say from what she is going to do, and offers him the second one.",
    "First: look, with a mirror and a light, about four minutes. Then: stop and tell him what she can see, with him sitting up. Today: no treatment at all.",
    "“Nothing today.” It matters because it shows he has actually heard it — the sentence has landed rather than been nodded at.",
    "So that he can tell somebody at home what happened — a sentence he can carry out of the room and repeat.",
    "A bright light and a cold feeling where she touches the tooth, with the reassurance that neither should hurt — given before the chair goes back, not after.",
  ],
 },
 {
  "n": "Conversation 2",
  "title": "Nodding is the opposite of asking",
  "who": "Mei-Ling Chen (lead dental nurse) and Nadia Haddad (associate dentist), in "
         "surgery two, after a patient has left.",
  "lines": [
    ("Mei-Ling", "She did not understand a word of that, and she nodded through all of it."),
    ("Nadia", "I explained it twice."),
    ("Mei-Ling", "You explained it twice using the same word twice. She does not know that word."),
    ("Nadia", "It is the correct word."),
    ("Mei-Ling", "It is. And she will go home and tell her daughter that you are going to do something she cannot name."),
    ("Nadia", "What would you have said?"),
    ("Mei-Ling", "I would have said we are going to clean out the soft part and put a filling in. Nine words."),
    ("Nadia", "That is not exactly what it is."),
    ("Mei-Ling", "It is close enough for a person who has to decide, and the exact word is in your notes, where it belongs."),
    ("Nadia", "Some patients want the proper word."),
    ("Mei-Ling", "Some do, and they ask for it. She nodded. Nodding is the opposite of asking."),
    ("Nadia", "That is a hard sentence."),
    ("Mei-Ling", "It is meant to be. I have watched people nod for eleven years."),
    ("Nadia", "Then I will say the plain version first and the proper word after, for the ones who want it."),
    ("Mei-Ling", "And when somebody nods, ask them to tell you what is going to happen."),
    ("Nadia", "In their words."),
    ("Mei-Ling", "In their words. If they cannot, I have not lost anything and you have found out in ten seconds."),
  ],
  "comp": [
    "What two things does Mei-Ling say the patient did?",
    "Nadia says she explained it twice. What is Mei-Ling’s objection to that?",
    "What will the patient tell her daughter?",
    "Give Mei-Ling’s nine-word version, and her reason for it being good enough.",
    "Where does Mei-Ling say the exact word belongs?",
    "What is the check they agree on at the end, and how long does Mei-Ling say it costs?",
  ],
  "phrases": "You explained it twice using the same word twice. · It is the correct word. "
             "— It is. · something she cannot name · Nine words. · It is close enough for "
             "a person who has to decide. · Nodding is the opposite of asking. · ask them "
             "to tell you what is going to happen — in their words",
  "role": "Student A gives Student B a technical term from their own field. Student B "
          "must say it in nine plain words or fewer, without using any part of the "
          "original word. Then Student A nods — and Student B must run the check: ask "
          "Student A to say back what is going to happen, in their own words.",
  "key": [
    "She did not understand a word of it, and she nodded through all of it.",
    "That she explained it twice using the same word twice — repeating a word the patient does not know does not teach it.",
    "That the dentist is going to do something she cannot name.",
    "“We are going to clean out the soft part and put a filling in.” It is close enough for a person who has to make a decision.",
    "In the notes, where a colleague will read it.",
    "When a patient nods, ask them to say back what is going to happen in their own words. Ten seconds.",
  ],
 },
 {
  "n": "Conversation 3",
  "title": "I may find more than I can see now",
  "who": "Nadia Haddad (associate dentist) and Priya Raman (a patient), in surgery two, "
         "after the plan has been agreed and before the chair goes back.",
  "lines": [
    ("Nadia", "Before I start, there is one more sentence and then I will stop talking."),
    ("Priya", "Go on."),
    ("Nadia", "When I look inside, I may find more than I can see now."),
    ("Priya", "Then do not tell me. I will not get back in the chair if you tell me."),
    ("Nadia", "I understand that. I am still going to tell you, in one sentence, and then you can decide."),
    ("Priya", "Why? You could just get on with it."),
    ("Nadia", "Because if I say nothing now, I will be asking you with your mouth open and my hand in it. You could only nod."),
    ("Priya", "And if I say no?"),
    ("Nadia", "Then you say no, and we do the part you have agreed to, and we talk about the rest when you are sitting up."),
    ("Priya", "So what is the sentence?"),
    ("Nadia", "I may find more. If I do, I will stop, you will sit up, and I will tell you what I have found before I do anything about it."),
    ("Priya", "You will stop."),
    ("Nadia", "I will stop. That is the part that makes the rest of it bearable."),
    ("Priya", "Nobody has offered me that before."),
    ("Nadia", "Then that is the sentence to remember, and you can hold me to it. Shall we start?"),
    ("Priya", "Start."),
  ],
  "comp": [
    "What does Nadia promise before she says the difficult sentence?",
    "What is Priya’s first reaction, and why?",
    "What reason does Nadia give for telling her anyway?",
    "What does Nadia say will happen if Priya says no?",
    "Give the one-sentence version in full.",
    "Which part of the sentence does Priya repeat back, and what does Nadia say about it?",
  ],
  "phrases": "There is one more sentence and then I will stop talking. · I may find more "
             "than I can see now. · I am still going to tell you, in one sentence, and "
             "then you can decide. · I would be asking you with your mouth open. You "
             "could only nod. · If I do, I will stop, you will sit up, and I will tell "
             "you. · That is the part that makes the rest of it bearable. · you can hold "
             "me to it",
  "role": "Student A must tell Student B one piece of unwelcome news about what might "
          "happen, in a single sentence, with a promise attached to it. Student B says "
          "“then do not tell me”. Student A may not drop it and may not argue — they "
          "must say it once, attach the promise, and then stop talking and wait.",
  "key": [
    "That there is one more sentence and then she will stop talking — so Priya knows the end of it is close.",
    "“Then do not tell me.” She is afraid that if she hears it she will not get back in the chair.",
    "That saying nothing now means asking her later with her mouth open and a hand in it, when she could only nod.",
    "They do the part she has already agreed to, and talk about the rest with her sitting up.",
    "“I may find more. If I do, I will stop, you will sit up, and I will tell you what I have found before I do anything about it.”",
    "“You will stop.” Nadia says that is the part that makes the rest of it bearable — the promise, not the warning, is what the patient can hold on to.",
  ],
 },
]
