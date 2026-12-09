# -*- coding: utf-8 -*-
"""Scenario 5 — The treatment plan."""

TITLE = ("Alder Street Dental Centre — The Treatment Plan: "
         "Three Options, One Recommendation, and Who Is Paying")
COURSE = "English for Dentists · Level 2 · Scenario 5 of 12"
STRAP = ("CEFR A2+ · three options and the one you would choose · only the cheapest, "
         "only today · the husband who is paying · three study cases, conversation only")

TEACHER_NOTE = [
    ("What this pack is for.",
     "A plan is not a list of teeth. It is a set of choices with consequences, "
     "put in an order, with a recommendation attached. These cases train the "
     "English of recommending without deciding for the patient."),
    ("Who speaks.",
     "Case 1 is a dentist with a patient who wants to be told what to do. Case 2 "
     "is a patient with very little money, which is the commonest version of this "
     "conversation anywhere. Case 3 is a spouse who holds the money and was not "
     "in the chair."),
    ("The language target.",
     "'You have three choices' then 'the one I would choose is', with a reason. "
     "Sequencing language: first, then, after that. And the sentence that keeps "
     "the decision with the patient: 'it is your mouth and your money'."),
    ("Recommending is not deciding.",
     "Learners either refuse to recommend, which abandons the patient, or "
     "recommend so hard that refusal becomes rude. The target is a clear "
     "recommendation the patient can decline without friction."),
    ("Case 2 and money.",
     "Treating what hurts and sequencing the rest is a clinical skill and a "
     "language skill. Never let learners imply that a patient who cannot pay is "
     "neglecting themselves."),
    ("Case 3 and confidentiality.",
     "Note that the dentist checks the patient is happy for the spouse to hear "
     "the plan, and that the patient stays in the conversation throughout."),
    ("What to listen for.",
     "'You should' with no reason attached. Learners who give three options and "
     "no recommendation. Learners who answer the spouse's question to the spouse "
     "when it belongs to the patient."),
]

CONVS = [
    {
        "n": "Case 1",
        "title": "You have three choices, and I will tell you mine",
        "who": "Dr Yusra Demir with Mr Adrian Kowalski, upper right molar, heavily "
               "broken but not painful. Radiographs are on the screen and the chair is "
               "upright.",
        "lines": [
            ["Yusra", "Chair up first. I do not discuss plans with anybody lying down."],
            ["Adrian", "That is a relief, actually."],
            ["Yusra", "You have three choices for this tooth, and none of them is "
                      "wrong."],
            ["Adrian", "Tell me the best one."],
            ["Yusra", "I will, but you hear all three first, or my recommendation means "
                      "nothing."],
            ["Adrian", "Fair."],
            ["Yusra", "One: leave it, watch it, see me every six months. It costs "
                      "nothing today and it may break further."],
            ["Adrian", "And if it breaks?"],
            ["Yusra", "Then it probably comes out, and we are into a gap. Two: a crown. "
                      "Two appointments, keeps the tooth, four hundred and twenty "
                      "pounds."],
            ["Adrian", "And three?"],
            ["Yusra", "Take it out now, while it is comfortable and I can plan it. "
                      "Ninety pounds, and a gap you may or may not want filling later."],
            ["Adrian", "So what would you do?"],
            ["Yusra", "The crown. Option two."],
            ["Adrian", "Why that one?"],
            ["Yusra", "Because the root is sound, you are forty-one, and that tooth is "
                      "doing real work at the back. A gap there changes how you chew."],
            ["Adrian", "And if I cannot afford four hundred this month?"],
            ["Yusra", "Then option one is not neglect, it is a decision. We watch it, "
                      "and you tell me when you are ready."],
            ["Adrian", "It does not get worse by waiting three months?"],
            ["Yusra", "Probably not three months. Probably yes by three years. I will "
                      "not pretend to know which."],
            ["Adrian", "That is honest."],
            ["Yusra", "It is your mouth and your money. My job is to make sure you know "
                      "what each road looks like."],
            ["Adrian", "Then the crown. Let us book it."],
        ],
        "comp": [
            "What does Dr Demir do before discussing the plan, and why?",
            "Why does she insist on giving all three options before her "
            "recommendation?",
            "What are the three options, with their costs?",
            "Which does she recommend, and what three reasons does she give?",
            "What does she say about option one if the patient cannot afford the crown?",
            "What does she refuse to pretend about, and how does she phrase it?",
        ],
        "phrases": "Chair up first. · You have three choices, and none of them is wrong. "
                   "· You hear all three first, or my recommendation means nothing. · "
                   "What would you do? — The crown. · That is not neglect, it is a "
                   "decision. · It is your mouth and your money.",
        "role": "In pairs. The patient will ask 'what is the best one?' in the first "
                "thirty seconds and must be made to hear all the options first. The "
                "dentist gives three options with a price and a consequence each, then "
                "one clear recommendation with reasons, then makes the cheapest option "
                "respectable. The chair must be upright before any number is said.",
        "key": [
            "She puts the chair up, because she will not discuss a plan with a patient "
            "lying down and at a disadvantage.",
            "Because a recommendation only means something if the patient knows what it "
            "was chosen over.",
            "Watch it, costing nothing now; a crown, two appointments at four hundred "
            "and twenty pounds; or extraction now at ninety pounds.",
            "The crown — the root is sound, he is only forty-one, and the tooth does "
            "real chewing work at the back where a gap would change how he eats.",
            "That it is not neglect but a decision; the tooth is watched and the patient "
            "says when he is ready.",
            "Whether waiting will make it worse — probably not in three months, probably "
            "yes in three years, and she will not pretend to know which.",
        ],
    },
    {
        "n": "Case 2",
        "title": "Treat the one that hurts, and write the rest down",
        "who": "Dr Tomas Novak with Mrs Shamim Qureshi, who has four teeth needing work "
               "and has said at reception that she can pay about sixty pounds today.",
        "lines": [
            ["Shamim", "I will be honest with you. I have sixty pounds, and that is it "
                       "until the end of the month."],
            ["Tomas", "Thank you for telling me straight away. That changes the order, "
                      "not the standard."],
            ["Shamim", "I know I have let things go."],
            ["Tomas", "You have come in. That is the opposite of letting things go."],
            ["Shamim", "There are four, are there not?"],
            ["Tomas", "Four need something. Only one of them is urgent, and it happens "
                      "to be the one that woke you."],
            ["Shamim", "The bottom left."],
            ["Tomas", "That one. Sixty pounds covers it today, completely — not half of "
                      "it."],
            ["Shamim", "And the other three?"],
            ["Tomas", "Go on a written plan, in order, with a price against each. You "
                      "take the paper home."],
            ["Shamim", "So I know what is coming."],
            ["Tomas", "And so nobody can add to it later. The paper protects you as much "
                      "as it reminds you."],
            ["Shamim", "Which is next after today?"],
            ["Tomas", "The upper right, about three months. Not urgent, but it is the "
                      "one most likely to become urgent."],
            ["Shamim", "And the last two?"],
            ["Tomas", "Small. They can wait a year without harm, and I will say so "
                      "again in a year."],
            ["Shamim", "You are not going to tell me to find the money?"],
            ["Tomas", "No. I am going to tell you what is safe to wait for, which is "
                      "the useful half of the answer."],
            ["Shamim", "Nobody has ever sorted it into urgent and not urgent."],
            ["Tomas", "It is the most useful thing I can do today. One more point — if "
                      "the upper right starts waking you, that is not 'wait three "
                      "months'."],
            ["Shamim", "Then I ring you."],
            ["Tomas", "Then you ring me, and we move it to the front."],
        ],
        "comp": [
            "What does the patient say at the start, and how does Dr Novak answer it?",
            "What does he say when she says she has let things go?",
            "What does the sixty pounds buy, and what is important about that?",
            "What happens to the other three teeth?",
            "What two purposes does the written plan serve?",
            "What is the one thing that would change the order, and what should she do "
            "then?",
        ],
        "phrases": "That changes the order, not the standard. · You have come in — that "
                   "is the opposite of letting things go. · Sixty pounds covers it "
                   "completely, not half of it. · The paper protects you as much as it "
                   "reminds you. · What is safe to wait for. · Then you ring me and we "
                   "move it to the front.",
        "role": "In pairs. The patient states a small fixed budget in the first line and "
                "feels ashamed of it. The dentist must remove the shame in one sentence, "
                "treat one thing completely rather than several partly, sort the rest "
                "into urgent and not urgent with prices and rough dates, and name the "
                "one sign that would reorder the plan.",
        "key": [
            "That she has sixty pounds until the end of the month. He thanks her for "
            "saying it immediately and says it changes the order, not the standard.",
            "That she has come in, which is the opposite of letting things go.",
            "The urgent lower left tooth, completely rather than partly — a finished "
            "treatment rather than half of a bigger one.",
            "They go on a written plan in order, each with a price, which she takes "
            "home.",
            "It tells her what is coming and in what order, and it prevents anything "
            "being added later.",
            "If the upper right begins waking her at night, she should ring rather than "
            "wait the three months, and it is moved to the front.",
        ],
    },
    {
        "n": "Case 3",
        "title": "She is in the chair, but you are asking the questions",
        "who": "Dr Yusra Demir with Mrs Nadine Albrecht, who needs a bridge, and her "
               "husband Mr Albrecht, who has come in and is holding the estimate. All "
               "three are in the surgery; the chair is upright.",
        "lines": [
            ["Yusra", "Mrs Albrecht, before we go further — are you happy for your "
                      "husband to hear all of this?"],
            ["Nadine", "Yes, of course. He pays the bills."],
            ["Yusra", "I still have to ask, and I would have asked him to step out if "
                      "you had said no."],
            ["Mr Albrecht", "Eleven hundred pounds. For three teeth."],
            ["Yusra", "For a bridge across three units, yes. Shall I take you through "
                      "where that number comes from?"],
            ["Mr Albrecht", "Please do."],
            ["Yusra", "Two of the three are crowns on her own teeth. The middle one is "
                      "the false tooth that hangs between them."],
            ["Mr Albrecht", "So we are paying for two crowns and a gap."],
            ["Yusra", "You are paying for two crowns, a laboratory-made span and the "
                      "fitting. The laboratory invoice alone is three hundred and "
                      "twenty."],
            ["Mr Albrecht", "Is there a cheaper way?"],
            ["Yusra", "There are two. Mrs Albrecht, you have heard these but your "
                      "husband has not."],
            ["Nadine", "Tell him both."],
            ["Yusra", "A denture — one removable tooth, about two hundred and forty. Or "
                      "nothing, and live with the gap, which is free and perfectly "
                      "legitimate."],
            ["Mr Albrecht", "And what does she want?"],
            ["Yusra", "That is a question for her, not for me."],
            ["Nadine", "I do not want something I take out at night. I have watched my "
                       "mother do that for twenty years."],
            ["Mr Albrecht", "You never said that."],
            ["Nadine", "You never asked. You went straight to the number."],
            ["Yusra", "Then let me put the two things side by side. Eleven hundred, "
                      "fixed, nothing comes out. Two hundred and forty, removable."],
            ["Mr Albrecht", "Put like that, it is not really about the eleven hundred."],
            ["Yusra", "It rarely is. Take the estimate home, both of you, and telephone "
                      "me on Thursday."],
            ["Mr Albrecht", "Thursday. Thank you for not taking my side."],
        ],
        "comp": [
            "What does Dr Demir ask before discussing anything, and why does she ask it "
            "even though the answer is obvious?",
            "How does she break down the eleven hundred pounds?",
            "What two cheaper options does she set out?",
            "What does she say when the husband asks what his wife wants?",
            "What reason does the patient finally give, and why had she not said it "
            "before?",
            "How does Dr Demir reframe the choice at the end?",
        ],
        "phrases": "Are you happy for your husband to hear all of this? · Shall I take "
                   "you through where that number comes from? · That is a question for "
                   "her, not for me. · Let me put the two things side by side. · Take "
                   "the estimate home, both of you. · Telephone me on Thursday.",
        "role": "In threes: a dentist, a patient, and a relative who is paying and will "
                "try to conduct the whole conversation. The dentist must ask the "
                "patient's permission first, break the price into parts, give the "
                "cheaper options honestly, and refuse at least once to answer a question "
                "that belongs to the patient. End with the choice reframed and a day "
                "for the decision.",
        "key": [
            "Whether the patient is happy for her husband to hear it. She asks because "
            "the permission is the patient's to give, whoever pays, and she would have "
            "asked him to leave if the answer had been no.",
            "Two crowns on the patient's own teeth, a false tooth spanning between them, "
            "the laboratory work at three hundred and twenty, and the fitting.",
            "A removable denture at about two hundred and forty pounds, or doing nothing "
            "and living with the gap, which she calls perfectly legitimate.",
            "That it is a question for the patient, not for the dentist.",
            "That she does not want something she takes out at night, having watched her "
            "mother do it for twenty years. Her husband had gone straight to the price "
            "without asking.",
            "As fixed against removable rather than expensive against cheap — so the "
            "decision stops being about the eleven hundred pounds.",
        ],
    },
]
