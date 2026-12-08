# -*- coding: utf-8 -*-
"""
Millbrook Pharmacy problem pack, built on Unit 7 of English for Pharmacists
— At the Counter ("The Medicine Is Not Here").

CEFR A2+: there is none left · we have none · I can get it by … · would you
rather …? Every term is glossed inside the text the first time it appears.

The subject is the empty shelf: the difference between we have none and there
is none, a medicine that is the same medicine in a different coat, and what
you owe somebody before you send them out into the rain.
"""

TITLE = ("Millbrook Pharmacy — We Have None: "
         "The Empty Shelf, and What You Owe Before You Send Somebody Out")
COURSE = "English for Pharmacists — At the Counter"
STRAP = ("CEFR A2+ · we have none vs there is none · the owing · same medicine, "
         "different coat · three texts and three conversations, with comprehension")

TEACHER_NOTE = [
    ("Level.", "CEFR A2+ — the same step as Units 5 and 6, in the grammar of absence "
     "and alternatives: there is none left, we have none, I can get it by …, and would "
     "you rather …? Sentences are short. Every term is explained inside the text the "
     "first time it appears, so the class can read for the story before studying the "
     "vocabulary. Teach it alongside or after Unit 7 as a problem-solving supplement."),
    ("The setting.", "Millbrook Pharmacy, on the days when the thing on the "
     "prescription is not in the drawer. The question in every piece is the question "
     "Unit 7 asks: the shelf is empty — now what exactly are you promising, and how "
     "do you know it is true?"),
    ("The people.", "Rosa Almeida (pharmacist) · Grace Okonkwo (counter assistant) · "
     "Petra Novotna (counter assistant) · Samir Haddadi (technician). The patients: a "
     "woman sent to four pharmacies in one afternoon for something none of them had · "
     "Mr Lindqvist, who has been given a white tablet where the old one was pink · a "
     "father with a child in the car and twenty minutes of petrol."),
    ("The six problems, one each.", "A promise made before anybody checked which kind "
     "of nothing it was · a medicine that is the same medicine and does not look like "
     "it · four pharmacies in an afternoon because nobody picked up a telephone. Then: "
     "giving an owing with a day attached to it · explaining a different-looking tablet "
     "to somebody who has already decided it is wrong · and a colleague who thinks "
     "ringing round is not the pharmacy's job."),
    ("How to run one piece (about 35 minutes).", "Ask the Before you read question with "
     "books closed · read once for the story · read again for the detail · comprehension "
     "in pairs · check as a class · the Words in the text / Useful phrases task · finish "
     "with Talk about it or Role-play, where there is no single right answer and the "
     "class has to decide."),
    ("A note on the rules.", "What may be substituted for what, who may authorise a "
     "change of brand or of form, how an owing is recorded and what a pharmacy may tell "
     "another pharmacy about a patient are set by local law and by each pharmacy's own "
     "written procedure. No piece in this pack states such a rule as universal, and in "
     "every piece somebody checks rather than remembers. Compare each case with your "
     "own pharmacy's document, which is the point of the exercise. Every patient, "
     "colleague and figure here is invented."),
    ("Answer key.", "At the end, from the Answer Key section onwards."),
]

# --------------------------------------------------------------------------
TEXTS = [
 {
  "n": "Text 1",
  "title": "Which kind of nothing",
  "before": "A patient is told the medicine is unavailable. She goes to four "
            "pharmacies in one afternoon. Only one word was wrong.",
  "body": [
    "There are two sentences that sound the same at a counter and are not the same at "
    "all.",

    "“We have none.” And: “There is none.”",

    "The first one is about this pharmacy, this drawer, this afternoon. The second one "
    "is about the whole country, and it is a much bigger claim.",

    "An out-of-stock is a medicine the pharmacy has run out of and can order. A shortage "
    "is a medicine the manufacturer is not supplying, so nobody can order it. They need "
    "completely different sentences, and almost nobody says which one they mean.",

    "Mrs Sowande was told “we cannot get it”. She heard the second sentence. So she went "
    "to the pharmacy on the hill, and then the supermarket, and then the one by the "
    "station, and then back to the hill because the first one had said come back later.",

    "Four pharmacies in an afternoon, with a bad hip, for something that Millbrook could "
    "have ordered in by Thursday.",

    "The fix is one question asked before the sentence is said: which kind of nothing is "
    "this?",

    "You find out by looking, not by feeling. The wholesaler screen says whether it can "
    "be ordered. The shortage list says whether anybody has it. Thirty seconds at a "
    "screen, before a word is said to the person waiting.",

    "Then the sentence is easy, because it is true. “We have none today, and I can have "
    "it here Thursday morning.” Or: “Nobody can get this one at the moment. That is not "
    "Millbrook, that is everywhere — so walking to the next pharmacy will not help you, "
    "and here is what will.”",

    "That second half matters. If you tell somebody there is none anywhere and stop "
    "there, you have given them nothing to do, and a person with nothing to do walks.",

    "Mrs Sowande came back on the Thursday, and said the walking had been the worst part "
    "of the week. Not the hip. The not knowing which pharmacy to stop at.",
  ],
  "comp": [
    "Write the two sentences, and say what each one is about.",
    "What is the difference between an out-of-stock and a shortage?",
    "What did Mrs Sowande hear, and what did she do?",
    "What is the question that should be asked first, and how do you answer it?",
    "Give the two true sentences from the text, one for each kind of nothing.",
    "Why is it not enough to say “nobody can get this one”?",
  ],
  "words": "a) a medicine the pharmacy has run out of and can order · b) a medicine "
           "nobody can order because it is not being supplied · c) the company the "
           "pharmacy buys its stock from · d) a claim about everywhere, not about here.",
  "talk": "How would somebody at your counter know which kind of nothing they had just "
          "been told about? Write the two sentences your pharmacy would use, and decide "
          "who is allowed to say the second one.",
  "key": [
    "“We have none” — about this pharmacy, this drawer, this afternoon. “There is none” — about the whole country.",
    "An out-of-stock is a medicine the pharmacy has run out of and can order; a shortage is one the manufacturer is not supplying, so nobody can order it.",
    "She heard “there is none anywhere”, and went to four pharmacies in one afternoon with a bad hip.",
    "Which kind of nothing is this? You answer it by looking — the wholesaler screen for whether it can be ordered, the shortage list for whether anybody has it. Thirty seconds.",
    "“We have none today, and I can have it here Thursday morning.” / “Nobody can get this one at the moment. That is not Millbrook, that is everywhere.”",
    "Because it gives the person nothing to do, and somebody with nothing to do walks to the next pharmacy anyway.",
  ],
  "wordskey": "a) an out-of-stock · b) a shortage · c) the wholesaler · d) there is none.",
 },
 {
  "n": "Text 2",
  "title": "The same medicine in a different coat",
  "before": "The tablet in the box is white. The one he has taken for six years is "
            "pink. He has already decided somebody has made a mistake.",
  "body": [
    "Mr Lindqvist opened his bag at the counter and said, “These are the wrong ones.”",

    "They were not the wrong ones. They were the same medicine from a different "
    "manufacturer — the company that makes it. Same drug, same strength, different "
    "colour, different shape, different name on the box.",

    "A generic is a medicine sold under the name of what is in it rather than under a "
    "brand name. Most of what a pharmacy hands over is generic, and which generic "
    "arrives depends on what the wholesaler sent that week.",

    "To the pharmacy this is nothing. To the patient it is everything, because for six "
    "years the pink one has been the proof that he is taking the right thing.",

    "The wrong way to answer is the true one: “It is the same medicine.” He has heard "
    "that. It sounds like being told he is being silly, and it does not explain why the "
    "thing in his hand changed without warning.",

    "What works is to say the change out loud before he does, and to say why.",

    "“You will see these look different. Same medicine, same strength — different "
    "company makes them. The name you want is on the label here, and it is the same name "
    "as last time.”",

    "Then the part that does the real work: show him where to check. If he can verify it "
    "himself at home at ten o'clock at night, he does not need to believe you.",

    "And then the question that is not about belief at all: “Will you be able to tell "
    "these apart from your other ones?” Because a man with four white tablets in four "
    "boxes has a different problem from a man with one pink one, and that problem is "
    "yours to solve, not his.",

    "Mr Lindqvist went home with the white ones and a strip of paper taped to the box "
    "with MORNING on it in Petra's handwriting.",
  ],
  "comp": [
    "What did Mr Lindqvist say, and was he right?",
    "What is a generic, and what decides which one arrives?",
    "Why is “it is the same medicine” the wrong answer, even though it is true?",
    "Write the sentence the text suggests instead, and say what order it puts things in.",
    "Why does the text say to show him where to check?",
    "What is the last question, and why is the problem behind it the pharmacy's?",
  ],
  "words": "a) the company that makes a medicine · b) a medicine sold under the name of "
           "what is in it · c) how much of the drug is in each tablet · d) to check "
           "something for yourself.",
  "talk": "Count the white round tablets in a typical patient's bag. How would somebody "
          "with poor eyesight tell them apart at six in the morning? Design the cheapest "
          "thing your counter could do about it.",
  "key": [
    "“These are the wrong ones.” He was not right — it was the same medicine from a different manufacturer.",
    "A medicine sold under the name of what is in it rather than a brand name. Which one arrives depends on what the wholesaler sent that week.",
    "Because he has heard it before; it sounds like being told he is silly and it does not explain why the thing in his hand changed without warning.",
    "“You will see these look different. Same medicine, same strength — different company makes them. The name you want is on the label here.” It says the change first, then the reason, then where to check.",
    "So that he can verify it himself at home at ten at night, and does not have to believe anybody.",
    "“Will you be able to tell these apart from your other ones?” A man with four white tablets in four boxes has a problem the pharmacy created and should solve.",
  ],
  "wordskey": "a) the manufacturer · b) a generic · c) the strength · d) to verify.",
 },
 {
  "n": "Text 3",
  "title": "Never send anybody anywhere you have not telephoned",
  "before": "A father with a child in the car is told to try the pharmacy by the "
            "station. Nobody rings the pharmacy by the station.",
  "body": [
    "It is the most natural sentence in the trade and it is close to useless: “You could "
    "try the one by the station.”",

    "It sounds helpful. It costs the person who says it nothing at all, and it costs the "
    "person who hears it twenty minutes, a parking space and, quite often, exactly the "
    "same answer at the other end.",

    "A man came in on a Friday evening with a child in the car and a prescription for "
    "something Millbrook did not have. Grace said try the station. He did. They did not "
    "have it either. They told him to try Millbrook.",

    "The rule is one line long: never send anybody anywhere you have not telephoned.",

    "Ringing takes ninety seconds. You ask one question — have you got this, in this "
    "strength, now — and you get one of two answers, and both of them are worth more "
    "than a guess.",

    "If the answer is yes, you do not say “they have it”. You say “I have spoken to "
    "Ayesha at the station branch, she has two boxes, she is putting one behind the "
    "counter in your name, and she closes at seven.” A name, a number, an action and a "
    "deadline. Now the journey is a certainty rather than a hope.",

    "If the answer is no, you have saved him the journey, and you have learned something "
    "about which kind of nothing you are dealing with.",

    "There is one thing you must not do on that telephone call, and it is easy to do by "
    "accident: you are asking about a medicine, not about a patient. The other pharmacy "
    "does not need his name, what it is for, or anything else about him. What may be "
    "shared about a patient, and with whom, is set by law and by your own procedure.",

    "Grace rang the station branch at twenty past six. They had none. She rang the one "
    "on the hill, which had three, and which stayed open until eight.",

    "The father drove once, to the right place, and was home before the child's bedtime.",
  ],
  "comp": [
    "What is the sentence the text calls close to useless, and why?",
    "What happened to the father on the Friday evening?",
    "State the rule, and say how long following it takes.",
    "What four things should the sentence contain when the answer is yes?",
    "What have you gained when the answer is no?",
    "What must you not do on that telephone call, and who decides that?",
  ],
  "words": "a) a branch of a pharmacy in another street · b) a fixed time by which "
           "something must happen · c) saying something about a patient to somebody "
           "else · d) a thing that is certain rather than hoped for.",
  "talk": "Who in your pharmacy is allowed to telephone another pharmacy, and what "
          "exactly may they say? Write the one question and the one sentence, and take "
          "out of them everything that is about the patient rather than the medicine.",
  "key": [
    "“You could try the one by the station.” It sounds helpful, costs the speaker nothing, and costs the patient twenty minutes and often the same answer at the other end.",
    "He was sent to the station branch, which did not have it either, and which sent him back to Millbrook.",
    "Never send anybody anywhere you have not telephoned. Ringing takes ninety seconds.",
    "A name, a number, an action and a deadline — “Ayesha … two boxes … putting one behind the counter in your name … closes at seven.”",
    "You have saved the journey, and learned something about which kind of nothing it is.",
    "You must not share anything about the patient — the call is about a medicine. What may be shared is set by local law and by the pharmacy's own procedure.",
  ],
  "wordskey": "a) a branch · b) a deadline · c) sharing · d) a certainty.",
 },
]

# --------------------------------------------------------------------------
CONVS = [
 {
  "n": "Conversation 1",
  "title": "We have none today, and I can have it Thursday",
  "who": "Samir Haddadi (technician) and Mrs Sowande, who has already been to two other "
         "pharmacies this afternoon.",
  "lines": [
    ("Samir", "Let me check the screen before I say anything. — We have none today."),
    ("Mrs Sowande", "That is what the last two said."),
    ("Samir", "I know. Did either of them say whether it could be ordered?"),
    ("Mrs Sowande", "They said they could not get it."),
    ("Samir", "That is the sentence that sent you walking. It can be ordered. I can have it here Thursday morning."),
    ("Mrs Sowande", "So there is some."),
    ("Samir", "There is plenty. There is none in this drawer, which is a different thing."),
    ("Mrs Sowande", "Nobody said that."),
    ("Samir", "Then I am sorry about the hill and the station. Could I put it on today's order?"),
    ("Mrs Sowande", "How sure is Thursday?"),
    ("Samir", "The order goes at half past five tonight and comes before nine on Thursday. If anything changes I will ring you on Wednesday."),
    ("Mrs Sowande", "And if I run out before then?"),
    ("Samir", "How many have you got left?"),
    ("Mrs Sowande", "Enough for tomorrow and Wednesday."),
    ("Samir", "Then you are covered, and Thursday morning is before your next one is due."),
    ("Mrs Sowande", "I would rather not come back for nothing again."),
    ("Samir", "You will not. I will ring you when it is on the shelf, not when it is on the van."),
    ("Mrs Sowande", "That is a different thing too, I suppose."),
    ("Samir", "It is. On the van is a hope. On the shelf is a fact."),
  ],
  "comp": [
    "What does Samir do before he says anything, and why does that matter?",
    "What does he say was “the sentence that sent you walking”?",
    "How does he explain the difference between the two kinds of nothing?",
    "What exactly does he promise about Thursday, and what will he do if it changes?",
    "What does he check before he agrees that she is covered?",
    "What is the difference between ringing when it is on the van and on the shelf?",
  ],
  "phrases": "Let me check the screen before I say anything. · We have none today. · It "
             "can be ordered. · There is none in this drawer, which is a different "
             "thing. · Could I put it on today's order? · If anything changes I will "
             "ring you on Wednesday. · On the van is a hope. On the shelf is a fact.",
  "role": "Student A has already been refused twice and is not in the mood. Student B "
          "must check before speaking, must distinguish the two kinds of nothing in "
          "plain words, must give a day and an hour, and must find out whether Student A "
          "has enough to last until then — without once saying “unfortunately”.",
  "key": [
    "He checks the screen. It means the sentence he then says is a fact rather than a feeling, and it takes thirty seconds.",
    "“They could not get it” — which she heard as nobody anywhere, and which sent her to two more pharmacies.",
    "“There is plenty. There is none in this drawer, which is a different thing.”",
    "The order goes at half past five and arrives before nine on Thursday; if anything changes he will ring her on Wednesday.",
    "How many she has left — enough for tomorrow and Wednesday, so Thursday morning is before her next one is due.",
    "On the van is a hope; on the shelf is a fact. He will only ring when it is actually there.",
  ],
 },
 {
  "n": "Conversation 2",
  "title": "It is the same medicine, in a different coat",
  "who": "Petra Novotna (counter assistant) and Mr Lindqvist, who has opened his bag at "
         "the counter and found white tablets where the pink ones used to be.",
  "lines": [
    ("Mr Lindqvist", "These are the wrong ones."),
    ("Petra", "You are right that they are different. May I show you why?"),
    ("Mr Lindqvist", "They have always been pink."),
    ("Petra", "They have. A different company makes these — same medicine, same strength, different coat."),
    ("Mr Lindqvist", "That is what they say."),
    ("Petra", "Then do not take my word for it. Look here, on the label — that is the name of the medicine. Now the old box."),
    ("Mr Lindqvist", "The same."),
    ("Petra", "The same word, and the same number after it. That is the part that matters. The colour is the box, not the medicine."),
    ("Mr Lindqvist", "Why does it change at all?"),
    ("Petra", "Because we buy from whoever has it that week. I would rather it did not, and I cannot promise the next lot will be white either."),
    ("Mr Lindqvist", "So next month it could be blue."),
    ("Petra", "It could. The name and the number will not change, and those are the two things to check."),
    ("Mr Lindqvist", "I take four things in the morning."),
    ("Petra", "That is the part I would worry about. Are any of the others white and round?"),
    ("Mr Lindqvist", "Two of them."),
    ("Petra", "Then let us fix that now rather than at six tomorrow morning. Would you rather I wrote on the boxes, or made you a card?"),
    ("Mr Lindqvist", "On the boxes."),
    ("Petra", "Big letters. MORNING on this one. And shall I put the strength on as well, so you have two things to look at?"),
    ("Mr Lindqvist", "Go on, then."),
    ("Petra", "And if you open it tonight and it worries you, ring us. That is not a nuisance, that is the number being for something."),
  ],
  "comp": [
    "What is the first thing Petra agrees with?",
    "What two things does she tell him to compare, and what does she say about colour?",
    "Why does she say she cannot promise the next ones will be white?",
    "What problem does she find by asking a question, and what was the question?",
    "What two choices does she offer him, and what does she add to the label?",
    "What does she say about ringing in the evening?",
  ],
  "phrases": "You are right that they are different. · May I show you why? · Same "
             "medicine, same strength, different coat. · Then do not take my word for "
             "it. · The colour is the box, not the medicine. · Would you rather I wrote "
             "on the boxes, or made you a card? · That is not a nuisance.",
  "role": "Student A has had the same tablet for six years and is sure a mistake has "
          "been made. Student B may not say “it is the same medicine” as a first "
          "sentence, must show rather than tell, must find out what else Student A takes "
          "in the morning, and must offer two choices rather than one solution.",
  "key": [
    "That they are different — “you are right that they are different” — before explaining anything.",
    "The name of the medicine and the number after it, on the new label and the old box. The colour is the box, not the medicine.",
    "Because the pharmacy buys from whichever company has it that week, so the next lot may be different again.",
    "That he takes four things in the morning and two of the others are also white and round. The question was “are any of the others white and round?”",
    "Writing on the boxes or making him a card. She adds MORNING in big letters and the strength, so he has two things to look at.",
    "That ringing is not a nuisance — it is what the number is for.",
  ],
 },
 {
  "n": "Conversation 3",
  "title": "Just tell him to try the station",
  "who": "Grace Okonkwo (counter assistant) and Rosa Almeida (pharmacist), on a Friday "
         "evening with a father waiting and a child in the car outside.",
  "lines": [
    ("Grace", "We have none. Shall I tell him to try the station?"),
    ("Rosa", "Have you rung the station?"),
    ("Grace", "No, but they usually keep it."),
    ("Rosa", "Usually is doing a lot of work in that sentence. He has a child in the car."),
    ("Grace", "It is twenty past six, they shut at seven."),
    ("Rosa", "Then ringing takes ninety seconds and saves him the forty minutes he has not got."),
    ("Grace", "And if they have it, I tell him to go."),
    ("Rosa", "You tell him more than that. Who you spoke to, how many they have, that it is behind the counter in his name, and what time they close."),
    ("Grace", "What do I say about him on the phone?"),
    ("Rosa", "Nothing about him. You are asking about a medicine, not about a patient. The strength, the quantity, and have you got it now."),
    ("Grace", "Not even his name?"),
    ("Rosa", "Not even his name. If they are putting one aside, say it is for a customer coming from Millbrook."),
    ("Grace", "And if the station has none?"),
    ("Rosa", "Then you ring the hill before you tell him anything at all, because a second wrong address is worse than the first."),
    ("Grace", "He is standing there watching me."),
    ("Rosa", "Tell him what you are doing while you do it. I am ringing two pharmacies, it will take me three minutes, please do not go anywhere yet."),
    ("Grace", "The hill shuts at eight."),
    ("Rosa", "Then start with the station, because it shuts first. — And Grace. If both have none, that is not a failure, that is an answer, and he still needs one."),
  ],
  "comp": [
    "What does Grace want to do, and what does Rosa ask her first?",
    "What does Rosa say about the word “usually”?",
    "What four things must Grace tell the father if the station has it?",
    "What may Grace say about the patient on the telephone, and what may she not?",
    "What should Grace do if the station has none, and why?",
    "Why does Rosa say to start with the station rather than the hill?",
  ],
  "phrases": "Have you rung the station? · Usually is doing a lot of work in that "
             "sentence. · You are asking about a medicine, not about a patient. · A "
             "customer coming from Millbrook. · A second wrong address is worse than the "
             "first. · Tell him what you are doing while you do it. · That is not a "
             "failure, that is an answer.",
  "role": "Student A wants to send a patient to another pharmacy on a guess and is in a "
          "hurry. Student B must insist on the telephone call, must say exactly what may "
          "and may not be said about the patient, and must give the waiting person a "
          "sentence to hold on to while the calls are made.",
  "key": [
    "She wants to send him to the station branch. Rosa asks whether she has rung it.",
    "That “usually” is doing a lot of work — it is a guess, and he has a child in the car.",
    "Who she spoke to, how many they have, that one is behind the counter in his name, and what time they close.",
    "Nothing about him — only the medicine, the strength, the quantity and whether they have it now. If something is being put aside, “a customer coming from Millbrook”.",
    "Ring the pharmacy on the hill before telling him anything, because a second wrong address is worse than the first.",
    "Because the station closes first, at seven, and the hill stays open until eight.",
  ],
 },
]
