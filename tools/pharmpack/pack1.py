# -*- coding: utf-8 -*-
"""
Source content for the Millbrook Pharmacy problem pack, built on Unit 1 of
English for Pharmacists — At the Counter ("Good Morning. This Is the
Pharmacy.").

CEFR A2+: can you, would you, I am going to. Every term is glossed inside
the text the first time it appears, so a class can read for the story
before studying the vocabulary.

The subject is the first two minutes at the counter: who the person in
front of you is, who says so, and what a pharmacy does in the moment
before a bag crosses the counter.
"""

TITLE = ("Millbrook Pharmacy — Two Bags Under D: "
         "The Two Minutes Before the Bag Crosses the Counter")
COURSE = "English for Pharmacists — At the Counter"
STRAP = ("CEFR A2+ · who the person is, who says so, and the eight seconds that prove it "
         "· three texts and three conversations, with comprehension")

TEACHER_NOTE = [
    ("Level.", "CEFR A2+ — one step above the A2 of Unit 1 and in the same grammar: can "
     "you, would you and I am going to. Sentences are short. Every term is explained "
     "inside the text the first time it appears, so the class can read for the story "
     "before studying the vocabulary. Teach it alongside or after Unit 1 as a "
     "problem-solving supplement."),
    ("The setting.", "Millbrook Pharmacy: a pharmacist, a technician, two counter "
     "assistants, and the surgery down the road. The question in every piece is the "
     "question Unit 1 asks: the person in front of you says a name, and a bag with that "
     "name on it is on the shelf behind you. What has actually been established?"),
    ("The people.", "Rosa Almeida (pharmacist) · Samir Haddadi (technician) · Grace "
     "Okonkwo (counter assistant, four days in the job). The patients and callers: Ayse "
     "Demir and her sister-in-law Nalan Demir, whose bags sit on the same shelf · a man "
     "collecting for his neighbour Mr Petrov, with a photograph of the label on his "
     "telephone."),
    ("The six problems, one each.", "Two bags under D and one label with a line missing · "
     "a photograph that looks like an answer and is not · a bag already half across the "
     "counter with nothing checked. Then: stopping a handover in mid-air without "
     "embarrassing anybody · saying it to the colleague afterwards, and where · and a "
     "morning handover with one job in it that nobody owns."),
    ("How to run one piece (about 35 minutes).", "Ask the Before you read question with "
     "books closed · read once for the story · read again for the detail · comprehension "
     "in pairs · check as a class · the Words in the text / Useful phrases task · finish "
     "with Talk about it or Role-play, where there is no single right answer and the "
     "class has to decide."),
    ("A note on the rules.", "What must be checked at a handover, who may collect for "
     "somebody else, and what is written down are set by local law and by each pharmacy’s "
     "own written procedure. No piece in this pack states such a rule as universal, and "
     "in every piece somebody goes and reads the procedure rather than remembering it. "
     "Compare each case with your own pharmacy’s document, which is the point of the "
     "exercise. Every patient, colleague and figure here is invented."),
    ("Answer key.", "At the end, from the Answer Key section onwards."),
]

# --------------------------------------------------------------------------
TEXTS = [
 {
  "n": "Text 1",
  "title": "Two bags under D",
  "before": "Ask yourself before you read: how many people in your town could have the "
            "same family name as the next patient at your counter?",
  "body": [
    "Two bags waited on the shelf under D. Both said Demir. One was for Ayse Demir. The "
    "other was for Nalan Demir, her sister-in-law, who lives in the same street.",

    "At nine o’clock on a Tuesday a woman came to the counter and said, “Demir, please.”",

    "Grace Okonkwo put her hand on the first bag. It was the right thing to reach for and "
    "the wrong thing to hand over.",

    "A family name is not an identifier — a thing that belongs to one person and to "
    "nobody else. Two people can share a family name. Two people in one family usually "
    "do. That is the whole of the problem.",

    "So the counter asks for two things: the name and the date of birth. The patient "
    "says them. The counter does not read them out and wait to be agreed with.",

    "There was a second problem that morning, and it was quieter. The label on Nalan "
    "Demir’s bag had no date of birth printed on it at all. Somebody had closed the bag "
    "in a hurry the afternoon before.",

    "A bag with one identifier on it cannot be checked against two. It does not matter "
    "how careful the person at the counter is. The check needs two lines, and one of "
    "them was not there to check against.",

    "Rosa Almeida took that bag off the shelf before the queue moved again. It went back "
    "to the dispensary — the room where medicines are made ready — to have a full label "
    "put on it. That took four minutes. Handing over the wrong bag would have taken a "
    "great deal longer.",
  ],
  "comp": [
    "Whose bags were under D, and how are the two people related?",
    "What did the woman say, and what did Grace do?",
    "Why is a family name not an identifier?",
    "What two things does the counter ask for, and who says them?",
    "What was wrong with the second label, and why does that matter?",
    "What did Rosa do, and how long did it take?",
  ],
  "words": "a) a thing that belongs to one person and to nobody else · b) the room where "
           "medicines are made ready · c) the long desk where you meet the patient · "
           "d) finished, and waiting to be taken away.",
  "talk": "Grace reached for the right bag. Nothing had gone wrong when Rosa stopped her. "
          "Is it fair to call this a mistake? Decide as a class, then write the one "
          "sentence you would want Grace to remember from that morning.",
  "key": [
    "Ayse Demir and Nalan Demir, who are sisters-in-law and live in the same street.",
    "She said “Demir, please.” Grace put her hand on the first bag.",
    "Because two people can share a family name, and two people in one family usually do.",
    "The name and the date of birth. The patient says them; the counter does not read them out and wait to be agreed with.",
    "It had no date of birth on it. A bag with one identifier cannot be checked against two, however careful the person at the counter is.",
    "She took it back to the dispensary to have a full label put on it. Four minutes.",
  ],
  "wordskey": "a) an identifier · b) the dispensary · c) the counter · d) ready.",
 },
 {
  "n": "Text 2",
  "title": "The photograph is not the answer",
  "before": "Somebody shows you a photograph of the bag label on their telephone. What "
            "has it proved?",
  "body": [
    "A man Rosa had never seen came in at half past four. He was collecting for his "
    "neighbour, Mr Petrov.",

    "He had a photograph of the bag label on his telephone. He held it up. He knew the "
    "house number. He did not know Mr Petrov’s date of birth.",

    "There were four people in the queue behind him, and the queue is part of this story.",

    "A photograph of a label shows that somebody has seen the label. It does not show "
    "who sent them. Anybody who has been in the house, or near the shelf, or behind the "
    "right person in a queue, can have that photograph.",

    "When a person collects for somebody else, the two identifiers still belong to the "
    "patient. Not to the person at the counter. Mr Petrov’s name and Mr Petrov’s date of "
    "birth.",

    "Rosa said what she needed, and then she said what he could do. “I need his date of "
    "birth before I can hand this over. Can you telephone him and ask?”",

    "That is two sentences, and the second one is the one that matters. A refusal with "
    "nothing after it sends a person home angry. A refusal with a next step sends them "
    "to the door with their telephone already in their hand.",

    "He rang Mr Petrov from the shop window. It took ninety seconds. The queue of four "
    "watched the whole thing, which Rosa had counted on: four people learned what this "
    "pharmacy asks for, and not one of them had to be told.",
  ],
  "comp": [
    "Who was the man collecting for, and what did he have?",
    "What did he not know?",
    "What does a photograph of a label actually show?",
    "When somebody collects for another person, whose identifiers are needed?",
    "Give Rosa’s two sentences. Which does the text say matters more, and why?",
    "What happened next, and what does the text say the queue got out of it?",
  ],
  "words": "a) to go and get a medicine that is waiting · b) a line of people waiting "
           "their turn · c) what you do next when the answer is no · d) the order a "
           "doctor writes for a medicine.",
  "talk": "Rosa was glad the queue was watching. Some pharmacists would have taken the "
          "man aside. Which would you do, and does it depend on what you are refusing? "
          "Give one case for each answer.",
  "key": [
    "His neighbour, Mr Petrov. He had a photograph of the bag label on his telephone and knew the house number.",
    "Mr Petrov’s date of birth.",
    "That somebody has seen the label — not who sent them. Anybody near the house, the shelf or the right person in a queue could have it.",
    "The patient’s — Mr Petrov’s name and date of birth — not the collector’s.",
    "“I need his date of birth before I can hand this over.” / “Can you telephone him and ask?” The second, because a refusal with no next step sends a person home angry.",
    "He telephoned Mr Petrov from the shop window; ninety seconds. Four people in the queue learned what the pharmacy asks for without being told.",
  ],
  "wordskey": "a) to collect · b) a queue · c) a next step · d) a prescription.",
 },
 {
  "n": "Text 3",
  "title": "Nothing went wrong",
  "before": "A colleague is four days into the job and about to do something you would "
            "stop. The patient is listening. What comes out of your mouth first?",
  "body": [
    "Grace had been at Millbrook for four days. A woman said “Demir” and Grace picked "
    "up the bag, smiled, and held it out across the counter.",

    "Rosa was two steps away at the screen. Nobody had asked the two questions. Nothing "
    "had been checked by anybody. The woman’s hand was already on the bag.",

    "Rosa said, “One moment, please. Can I just check one thing?” She said it to the "
    "woman, not to Grace.",

    "That order is the whole technique. The patient hears a pharmacy being careful. If "
    "Rosa had spoken to Grace first, the patient would have heard a pharmacy that does "
    "not trust itself, and Grace would have been corrected in front of eleven people.",

    "The woman gave her name and her date of birth. She was Ayse Demir, and it was the "
    "right bag. Nothing had gone wrong.",

    "That is the hardest part of the morning to explain, and the most important. The bag "
    "was correct. The check was missing. Those are two different facts, and the first one "
    "is luck.",

    "Rosa spoke to Grace at eleven, in the back, with the door shut. Not at the counter, "
    "and not at the end of the day when Grace had been turning it over for six hours.",

    "What she said was eleven words long. “Could we ask the two questions before the bag "
    "leaves your hand?” A question, not a telling-off — and a question about the next "
    "time, not about the last one.",
  ],
  "comp": [
    "What had Grace done, and where was Rosa?",
    "What did Rosa say, and who did she say it to?",
    "Give the two reasons the text offers for speaking to the patient first.",
    "What did the check turn out to show?",
    "Explain what the text means by “the first one is luck”.",
    "When and where did Rosa speak to Grace, and why not at the end of the day?",
  ],
  "words": "a) a short talk with a colleague about how something was done · b) to stop "
           "something before it goes wrong · c) good fortune, not good practice · "
           "d) the two things that belong to the patient.",
  "talk": "Rosa waited two hours and shut a door. Some managers would say that is slow "
          "and secretive, and that a quick word at the counter is honest. Argue both "
          "sides, then decide what your own pharmacy’s habit actually is.",
  "key": [
    "She had picked up the bag, smiled and held it out across the counter with nothing checked. Rosa was two steps away at the screen.",
    "“One moment, please. Can I just check one thing?” — said to the woman, not to Grace.",
    "The patient hears a pharmacy being careful rather than one that does not trust itself; and Grace is not corrected in front of eleven people.",
    "The woman was Ayse Demir and it was the right bag.",
    "Open — for example: the bag being correct was chance, not the result of anything the counter did. A missing check that happens to end well is still a missing check.",
    "At eleven, in the back, with the door shut — not at the end of the day, when Grace would have been turning it over for six hours.",
  ],
  "wordskey": "a) a word afterwards · b) to stop something in time · c) luck · d) the two identifiers.",
 },
]

# --------------------------------------------------------------------------
CONVS = [
 {
  "n": "Conversation 1",
  "title": "Can I just check one thing?",
  "who": "Rosa Almeida (pharmacist) and a woman at the counter, with Grace Okonkwo "
         "holding the bag and eleven people waiting.",
  "lines": [
    ("Rosa", "One moment, please. Can I just check one thing?"),
    ("Woman", "I have already said the name."),
    ("Rosa", "You have. I would like the date of birth as well. We ask everybody for both."),
    ("Woman", "Every time?"),
    ("Rosa", "Every time. There are two bags on that shelf with your family name on them."),
    ("Woman", "Two?"),
    ("Rosa", "Two. So the name on its own cannot tell me which one is yours."),
    ("Woman", "The second of May, nineteen fifty-eight."),
    ("Rosa", "Thank you. That is what I have here. Ayse Demir, second of May."),
    ("Woman", "So it was the right one."),
    ("Rosa", "It was. And now we both know that, which we did not thirty seconds ago."),
    ("Woman", "You were quick about it."),
    ("Rosa", "It takes about eight seconds. It is the cheapest thing we do all day."),
    ("Woman", "The other bag — is that Nalan?"),
    ("Rosa", "I am not able to tell you whose the other bag is. But I can tell you why I asked."),
    ("Woman", "Fair enough."),
    ("Rosa", "Here you are. There are two items in here. Would you like me to go through them?"),
  ],
  "comp": [
    "What are Rosa’s first words, and why does she not begin with the word “no”?",
    "What does the woman object to, and how does Rosa answer it?",
    "What reason does Rosa give, and why is it a good one to give?",
    "What does Rosa say after the woman gives her date of birth?",
    "Why does Rosa refuse to say whose the other bag is, but still answer?",
    "What does Rosa do at the end, and what does it show about her view of the check?",
  ],
  "phrases": "One moment, please. Can I just check one thing? · We ask everybody for "
             "both. · There are two bags on that shelf with your family name on them. · "
             "Thank you. That is what I have here. · It takes about eight seconds. · I am "
             "not able to tell you whose the other bag is. But I can tell you why I "
             "asked. · Would you like me to go through them?",
  "role": "Student A is a patient who has been coming to the same pharmacy for nine "
          "years and finds the question insulting. Student B must get both identifiers "
          "without once saying “it is the rule” and without apologising for asking. Then "
          "swap, and this time Student A is in a hurry rather than offended.",
  "key": [
    "“One moment, please. Can I just check one thing?” Beginning with “no” would make it a refusal; this makes it a check.",
    "That she has already said the name. Rosa agrees — “you have” — and then asks for the second thing as well.",
    "That there are two bags on the shelf with her family name on them, so the name alone cannot identify the bag. It is a real, specific reason rather than a policy.",
    "“Thank you. That is what I have here” — she confirms the match out loud.",
    "Because the other bag belongs to another patient. She separates what she cannot share from what she can, and gives the woman the reason instead.",
    "He offers to go through the two items. She treats the check as the start of a handover, not as an obstacle got over.",
  ],
 },
 {
  "n": "Conversation 2",
  "title": "Before the bag leaves your hand",
  "who": "Rosa Almeida (pharmacist) and Grace Okonkwo (counter assistant, four days in "
         "the job), in the back room at eleven o’clock, with the door shut.",
  "lines": [
    ("Rosa", "Two minutes. Nothing is wrong. I want to talk about the Demir bag."),
    ("Grace", "I knew as soon as you said it. I am sorry."),
    ("Rosa", "You do not need to be sorry. You need to know what I saw, which is not the same thing."),
    ("Grace", "I had the right bag."),
    ("Rosa", "You did. That is why I waited until now. If it had been the wrong bag we would be having a different conversation, today, at the counter."),
    ("Grace", "So I was lucky."),
    ("Rosa", "You were lucky. The bag was right and the check was missing. Both of those are true at once."),
    ("Grace", "Nobody told me to ask before I pick it up."),
    ("Rosa", "That is fair, and it is my fault, not yours. So let me say it now. Could we ask the two questions before the bag leaves your hand?"),
    ("Grace", "Before it leaves my hand. Not before they take it."),
    ("Rosa", "Before it leaves your hand. Once it is out over the counter, stopping it is a scene. Before that, it is a question."),
    ("Grace", "What do I say if they have already given the name?"),
    ("Rosa", "You say thank you, and ask for the date of birth. You do not start again."),
    ("Grace", "And if they are annoyed?"),
    ("Rosa", "Then you give them the reason, not the rule. Two bags, one name. People forgive a reason."),
    ("Grace", "Could I watch you do it a few times?"),
    ("Rosa", "That is the best question you have asked me this week. Stand with me after lunch."),
  ],
  "comp": [
    "How does Rosa open, and what does she rule out in her first line?",
    "Why does Rosa say Grace does not need to be sorry?",
    "Why did Rosa wait until eleven o’clock?",
    "What two things does Rosa say are true at once?",
    "What does Rosa admit is her own fault?",
    "What is the difference between “before the bag leaves your hand” and “before they take it”?",
  ],
  "phrases": "Two minutes. Nothing is wrong. · You need to know what I saw, which is not "
             "the same thing. · The bag was right and the check was missing. · That is "
             "fair, and it is my fault, not yours. · Could we ask the two questions "
             "before the bag leaves your hand? · You give them the reason, not the rule. "
             "· Could I watch you do it a few times?",
  "role": "Student A has to raise one thing a colleague did, using Rosa’s shape: say how "
          "long it will take, say nothing is wrong, name what you saw, take any part of "
          "it that is yours, and finish with a question about next time. Student B may "
          "apologise twice, and Student A must not accept either apology.",
  "key": [
    "“Two minutes. Nothing is wrong.” She rules out the fear that the colleague is in trouble or that something has gone badly wrong.",
    "Because being sorry is not the point; knowing what Rosa saw is. An apology would close the conversation instead of opening it.",
    "Because the bag was right. Had it been wrong, the conversation would have had to happen at the counter, straight away.",
    "The bag was right, and the check was missing.",
    "That nobody had told Grace to ask before picking the bag up.",
    "Once the bag is out over the counter, stopping it is a scene; before that, it is only a question.",
  ],
 },
 {
  "n": "Conversation 3",
  "title": "Before the doors open",
  "who": "Samir Haddadi (technician) and Rosa Almeida (pharmacist), in the dispensary at "
         "ten to nine, going through the morning.",
  "lines": [
    ("Samir", "Fourteen bags ready on the shelf. Two of them went on late yesterday."),
    ("Rosa", "Which two?"),
    ("Samir", "Both Demir. They went up at six, after you had gone."),
    ("Rosa", "Did they both get a full label?"),
    ("Samir", "I would have to look."),
    ("Rosa", "Then that is the first job of the morning, before the doors open."),
    ("Samir", "The delivery is at half past ten. There are two cold items on it."),
    ("Rosa", "Who is signing for it?"),
    ("Samir", "Whoever is free."),
    ("Rosa", "That is the part I want to change. Whoever is free is nobody."),
    ("Samir", "It has always worked."),
    ("Rosa", "It has always worked and nobody can tell me who did it. Those are not the same."),
    ("Samir", "Then put me down for it. I am here until two."),
    ("Rosa", "Thank you. Samir signs for the delivery, and the cold items go in the fridge first."),
    ("Samir", "The fridge first. Before the paperwork."),
    ("Rosa", "Before the paperwork. And Grace is on the counter from nine — her fifth day."),
    ("Samir", "I will keep an eye out."),
    ("Rosa", "I am going to stand with her after lunch. Until then, if a bag goes out without two questions, I would rather you said so at the time."),
  ],
  "comp": [
    "How many bags are ready, and what is unusual about two of them?",
    "What does Rosa make the first job of the morning, and why?",
    "What is Samir’s answer about who signs for the delivery?",
    "Explain Rosa’s sentence “whoever is free is nobody”.",
    "What does Rosa mean by “it has always worked and nobody can tell me who did it”?",
    "What two things does Rosa settle about the delivery, and what does she ask of Samir about Grace?",
  ],
  "phrases": "Fourteen bags ready on the shelf. · Did they both get a full label? · Then "
             "that is the first job of the morning. · Who is signing for it? · Whoever is "
             "free is nobody. · It has always worked and nobody can tell me who did it. · "
             "The cold items go in the fridge first. · I would rather you said so at the "
             "time.",
  "role": "Student A runs a two-minute morning handover with five things in it. Every "
          "item must have a number and a name on it. Student B listens with a pen and "
          "may interrupt only to ask “who?” — and must ask it at least twice.",
  "key": [
    "Fourteen. Two went up late, after Rosa had left, and both are Demir bags.",
    "Checking whether both late bags got a full label — because they were made ready in a hurry after she had gone.",
    "“Whoever is free.”",
    "Open — for example: a job given to nobody in particular is a job nobody has actually taken, so there is no one to ask about it afterwards.",
    "That a thing going right is not the same as a thing being owned. Without a name on it, there is nobody who can answer a question about it later.",
    "Samir signs for it, and the cold items go in the fridge before the paperwork. She asks him to say so at the time if a bag goes out without the two questions.",
  ],
 },
]
