# -*- coding: utf-8 -*-
"""Scenario 4 — Telling the patient what you are about to do."""

TITLE = ("Alder Street Dental Centre — Before You Do It, Say It: "
         "The Sentence That Comes Before the Instrument")
COURSE = "English for Dentists · Level 1 · Scenario 4 of 12"
STRAP = ("CEFR A2+ · the warning before the needle · what the nurse hears the patient "
         "hear · who the extra person in the room is · three study cases, conversation "
         "only")

TEACHER_NOTE = [
    ("What this pack is for.",
     "Everything a dentist does to a patient happens to someone who cannot see it "
     "and cannot speak while it is happening. These three cases are about the "
     "sentence that goes in front of the act."),
    ("Who speaks.",
     "Case 1 is a dentist with a frightened adult. Case 2 is a dentist and a nurse "
     "talking to each other with the patient awake between them — the hardest "
     "listening in dentistry. Case 3 is about a student in the room, and the "
     "patient's right to know who is watching."),
    ("The language target.",
     "Naming the sensation rather than the instrument. 'You will feel pressure, "
     "not pain.' Giving a stop signal and honouring it. And in Case 2, the rule "
     "that nothing is said over a patient that cannot be said to them."),
    ("Why Case 2 matters.",
     "Patients decode tone perfectly and vocabulary not at all. A nurse asked for "
     "'the other one' hears nothing; the patient hears that something has gone "
     "wrong. Learners must learn to narrate neutrally and out loud."),
    ("Consent is not a form here.",
     "Case 3 is permission, asked properly, with a real option to refuse and no "
     "cost to refusing. Learners often ask in a way that makes no impossible."),
    ("Timing.",
     "Case 1 in one class. Case 2 needs three learners and a mirror of the room. "
     "Case 3 is short and can close a session."),
    ("What to listen for.",
     "'This will not hurt' — forbidden. Any learner who says 'just' before a "
     "procedure. Any learner in Case 3 who asks permission while already seating "
     "the student."),
]

CONVS = [
    {
        "n": "Case 1",
        "title": "You will feel pressure, and then nothing",
        "who": "Dr Yusra Demir with Ms Fiona Dunbar, who is having a lower filling. She "
               "has gripped the arms of the chair and has not let go.",
        "lines": [
            ["Yusra", "Before I pick anything up, I am going to tell you the order of "
                      "the next ten minutes."],
            ["Fiona", "Please do. It is the not knowing."],
            ["Yusra", "First, cold jelly on the gum with a cotton bud. That tastes "
                      "unpleasant and does nothing else."],
            ["Fiona", "Fine."],
            ["Yusra", "Then the injection. You will feel pressure for about five "
                      "seconds, and then the whole corner goes heavy."],
            ["Fiona", "Will it hurt?"],
            ["Yusra", "The pressure is uncomfortable. I am not going to tell you it is "
                      "nothing, because then you would not believe the rest of what I "
                      "say."],
            ["Fiona", "Thank you for that, actually."],
            ["Yusra", "After that we wait four minutes. I will leave you alone and come "
                      "back — I am not disappearing."],
            ["Fiona", "And then the drill."],
            ["Yusra", "Then the noise. The noise is the worst part for most people and "
                      "it is not a sign of anything."],
            ["Fiona", "What if I need you to stop?"],
            ["Yusra", "Left hand up, like that. Not a word, not a noise — the hand. I "
                      "stop within a second."],
            ["Fiona", "And if I put it up for no reason?"],
            ["Yusra", "Then I stop for no reason, and we start again when you are "
                      "ready. There is no wrong time to use it."],
            ["Fiona", "Nobody has ever given me that before."],
            ["Yusra", "Then let us test it now. Put your hand up."],
            ["Fiona", "Like this?"],
            ["Yusra", "Exactly. And you saw that I stopped. Now you know it works."],
            ["Fiona", "That is better than anything you could have said."],
            ["Yusra", "It usually is. Cold jelly first. Here it comes."],
        ],
        "comp": [
            "What does Dr Demir do before picking up any instrument?",
            "Why does she refuse to say the injection will not hurt?",
            "What does she say about the noise of the drill?",
            "What is the stop signal, and what happens if the patient uses it for no "
            "reason?",
            "Why does she ask the patient to test the signal?",
            "Which three sensations does she name in advance, and in what order?",
        ],
        "phrases": "I am going to tell you the order of the next ten minutes. · You will "
                   "feel pressure for about five seconds. · I am not going to tell you "
                   "it is nothing. · Left hand up — not a word, the hand. · There is no "
                   "wrong time to use it. · Let us test it now.",
        "role": "In pairs. The patient is frightened and will ask 'will it hurt?'. The "
                "dentist must narrate the whole procedure in order before touching "
                "anything, name each sensation honestly, refuse to promise no pain, "
                "give a stop signal and then test it. Saying 'this will not hurt' or "
                "'just a little' ends the attempt.",
        "key": [
            "She describes the order of the next ten minutes before touching anything.",
            "Because if she claims the injection is nothing, the patient will not "
            "believe anything else she says.",
            "That it is the worst part for most people and that it is not a sign of "
            "anything being wrong.",
            "The left hand raised. She stops within a second, and if it is raised for "
            "no reason she stops anyway and restarts when the patient is ready.",
            "So the patient has seen it work, which reassures far more than a promise "
            "that it will.",
            "The unpleasant taste of the jelly, the pressure of the injection and the "
            "heaviness after it, and then the noise of the drill.",
        ],
    },
    {
        "n": "Case 2",
        "title": "Say it so she can hear it",
        "who": "Dr Tomas Novak and Grace Mutale (lead dental nurse) mid-procedure, with "
               "Mrs Edith Lowry awake in the chair. The margin of the cavity is deeper "
               "than the picture suggested.",
        "lines": [
            ["Tomas", "Grace, stop the suction a moment. Mrs Lowry, I am going to talk "
                      "to Grace, and I want you to hear all of it."],
            ["Edith", "That sounds ominous."],
            ["Tomas", "It is not, and that is exactly why I am saying it out loud. The "
                      "hole is deeper at the back than the picture showed."],
            ["Edith", "Is that bad?"],
            ["Tomas", "It is common. Grace, I want the glass ionomer rather than the "
                      "composite for the base."],
            ["Grace", "The glass ionomer. Shall I open a new capsule?"],
            ["Tomas", "A new one, please. Mrs Lowry, that is a different lining "
                      "material, kinder to the nerve underneath."],
            ["Edith", "And the filling still happens today?"],
            ["Tomas", "It does. One extra step, about three minutes."],
            ["Grace", "Capsule is ready. Do you want the matrix band changed as well?"],
            ["Tomas", "Yes — the wider one. Mrs Lowry, that is a little metal band that "
                      "holds the shape while it sets."],
            ["Edith", "You are explaining everything to her and to me at once."],
            ["Tomas", "I am. It costs me four words a sentence and it saves you ten "
                      "minutes of worrying."],
            ["Edith", "I was already worrying when you said stop."],
            ["Tomas", "I know. That is my fault for the word. Grace, from now on say "
                      "'pause' rather than 'stop'."],
            ["Grace", "Noted."],
            ["Tomas", "Mrs Lowry, here is where we are. Deeper than expected, one extra "
                      "lining, three more minutes, same outcome, same cost."],
            ["Edith", "Same cost? You have not slipped something in?"],
            ["Tomas", "Nothing is added to the bill. If anything ever is, you will hear "
                      "the number before I do it, not afterwards."],
            ["Edith", "Then carry on."],
            ["Tomas", "Thank you. Grace — wider band, then the ionomer. Mrs Lowry, "
                      "pressure for a few seconds."],
        ],
        "comp": [
            "What does Dr Novak tell the patient before he speaks to the nurse?",
            "What has he found, and how does he describe it to the patient?",
            "How does he translate each instruction he gives Grace?",
            "What does the patient say about the word 'stop', and what changes as a "
            "result?",
            "What four things does he summarise near the end?",
            "What does he promise about anything added to the bill?",
        ],
        "phrases": "I am going to talk to Grace, and I want you to hear all of it. · It "
                   "is common. · That is a different lining material, kinder to the "
                   "nerve. · It costs me four words a sentence. · Here is where we are. "
                   "· You will hear the number before I do it.",
        "role": "In threes: a dentist, a nurse and a patient who is awake and listening. "
                "The dentist must give the nurse at least four real instructions and "
                "translate every one for the patient in the same breath. The patient's "
                "job is to react to tone and to interrupt whenever something sounds "
                "alarming. Finish with a four-part summary and a statement about cost.",
        "key": [
            "That he is about to speak to the nurse and that he wants the patient to "
            "hear all of it.",
            "That the cavity is deeper at the back than the radiograph suggested, and "
            "he immediately says that this is common.",
            "He adds a short plain-English explanation for the patient straight after "
            "each instruction — what the material or instrument is for.",
            "That the word sounded ominous. He takes responsibility for it and asks "
            "Grace to say 'pause' instead of 'stop' in future.",
            "Deeper than expected, one extra lining, three more minutes, and the same "
            "outcome and cost.",
            "That nothing is added to the bill, and that if anything ever is, the "
            "patient will hear the number before it is done rather than afterwards.",
        ],
    },
    {
        "n": "Case 3",
        "title": "There will be a third person in the room",
        "who": "Dr Yusra Demir with Mr Gareth Pryce, before an appointment at which a "
               "final-year student, Noor, is observing. Noor is outside the door and the "
               "chair is empty.",
        "lines": [
            ["Yusra", "Before you come in — there is something to ask you, and no is a "
                      "perfectly good answer."],
            ["Gareth", "Go on."],
            ["Yusra", "We teach here. A final-year student, Noor, would like to watch "
                      "your appointment."],
            ["Gareth", "Watch, or do?"],
            ["Yusra", "Watch. She will not touch you and she will not hold anything. "
                      "She stands behind my right shoulder."],
            ["Gareth", "And if I say no?"],
            ["Yusra", "Then she waits in the staff room and nothing else changes. Not "
                      "the appointment, not the time, not the cost."],
            ["Gareth", "You are sure? She will not be annoyed?"],
            ["Yusra", "She will not know which patient said no. I do not tell her."],
            ["Gareth", "That is fair. What does she actually get out of watching?"],
            ["Yusra", "She has done forty of these on a plastic model and none on a "
                      "person who can talk back."],
            ["Gareth", "That is the part they cannot practise."],
            ["Yusra", "It is the only part that cannot be practised."],
            ["Gareth", "All right. She can watch."],
            ["Yusra", "Thank you. Two things, then. If at any point you want her out, "
                      "say the word 'alone' and she leaves without discussion."],
            ["Gareth", "Just the word?"],
            ["Yusra", "Just the word. You will not have to explain it, to her or to me."],
            ["Gareth", "And the second thing?"],
            ["Yusra", "She may ask me a question about your mouth while you are lying "
                      "there. You will hear the answer. Interrupt if you want to."],
            ["Gareth", "I probably will."],
            ["Yusra", "Good. Patients who interrupt teach her more than I do. I will "
                      "bring her in."],
        ],
        "comp": [
            "When does Dr Demir ask, and where is the patient at that moment?",
            "What exactly will the student do and not do?",
            "What happens if the patient refuses, and what does not change?",
            "Why does the patient not need to worry about offending the student?",
            "What is the stop word, and what does the patient not have to do?",
            "What does Dr Demir say about the patient interrupting?",
        ],
        "phrases": "No is a perfectly good answer. · She will watch, not touch. · "
                   "Nothing else changes — not the time, not the cost. · She will not "
                   "know which patient said no. · Say the word 'alone' and she leaves "
                   "without discussion. · Interrupt if you want to.",
        "role": "In pairs. One asks permission for an observer; the other is inclined to "
                "agree only out of politeness and must be given a real way out. The ask "
                "must happen before the patient is seated, state precisely what the "
                "observer will and will not do, make refusal costless and anonymous, and "
                "provide a one-word stop signal. Then run it again with the patient "
                "refusing, and keep it comfortable.",
        "key": [
            "Before the appointment, while the patient is still outside the room and the "
            "chair is empty — so agreeing is not a social obligation.",
            "She will watch from behind the dentist's right shoulder; she will not touch "
            "the patient or hold any instrument.",
            "The student waits in the staff room. The appointment, the time and the cost "
            "all stay the same.",
            "Because the dentist does not tell the student which patient refused.",
            "The word 'alone'. He does not have to explain it to anyone.",
            "That patients who interrupt teach the student more than the dentist does.",
        ],
    },
]
