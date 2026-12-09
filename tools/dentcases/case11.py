# -*- coding: utf-8 -*-
"""Scenario 11 — Afterwards: instructions, and the telephone call."""

TITLE = ("Alder Street Dental Centre — Afterwards: "
         "Three Things, Eleven at Night, and the Person Who Will Actually Do It")
COURSE = "English for Dentists · Level 3 · Scenario 11 of 12"
STRAP = ("CEFR A2+ · three instructions before the chair comes up · bleeding restarted "
         "at eleven · the carer who will do the rinsing · three study cases, "
         "conversation only")

TEACHER_NOTE = [
    ("What this pack is for.",
     "Post-operative instructions are given to a numb, relieved person who will "
     "remember one thing. These cases are about choosing which one, putting a "
     "time in it, and giving it to whoever will actually carry it out."),
    ("Who speaks.",
     "Case 1 is a patient still in the chair. Case 2 is the same patient on the "
     "telephone at eleven at night, which tests whether Case 1 worked. Case 3 "
     "gives the instructions to a carer, because the patient will not be doing "
     "them."),
    ("The language target.",
     "Three instructions and no more. One with a clock time. One prohibition with "
     "its reason attached. Teach-back from the patient. And on the telephone: "
     "'you were right to ring' before anything else."),
    ("Why three.",
     "Nine instructions produce one remembered instruction, chosen at random. "
     "Three produce three. Learners must choose and defend their three, and put "
     "the rest on a card."),
    ("Case 2 and the opening line.",
     "A patient who rings out of hours has already decided they are being a "
     "nuisance. 'You were right to ring' is said first, before any triage, and it "
     "is said even when the answer turns out to be reassurance."),
    ("Case 3 and the real audience.",
     "Instructions given to a patient who cannot follow them are decoration. "
     "Learners should notice that the carer is asked what is realistic before "
     "anything is prescribed."),
    ("What to listen for.",
     "More than three instructions. Any instruction without a reason. Any learner "
     "in Case 2 who starts with questions instead of reassurance."),
]

CONVS = [
    {
        "n": "Case 1",
        "title": "Three things, and one of them is a time",
        "who": "Dr Yusra Demir with Mr Harold Pinkney, who has just had a lower molar "
               "extracted. He is still lying back, numb, and his coat is on the hook.",
        "lines": [
            ["Yusra", "Before I sit you up — three things. Not nine, three."],
            ["Harold", "Go on."],
            ["Yusra", "One. Bite on this gauze for one hour. Bite, not chew, and do not "
                      "keep looking at it."],
            ["Harold", "Why not look?"],
            ["Yusra", "Because every look lifts the clot and restarts the clock. That is "
                      "the reason, and it is why the instruction is worth following."],
            ["Harold", "One hour, biting, no peeking."],
            ["Yusra", "Two. Take two paracetamol at four o'clock, whether it hurts or "
                      "not."],
            ["Harold", "Even if it does not hurt?"],
            ["Yusra", "Especially then. You are numb until about four. Catching up with "
                      "pain is much harder than staying ahead of it."],
            ["Harold", "Four o'clock, whatever happens."],
            ["Yusra", "Three. No rinsing at all today — not water, not salt water, not "
                      "mouthwash."],
            ["Harold", "I thought salt water was the thing."],
            ["Yusra", "From tomorrow it is. Today it washes out the clot, and the clot is "
                      "the dressing your body made."],
            ["Harold", "Tomorrow, not today."],
            ["Yusra", "Now say the three back to me."],
            ["Harold", "Bite one hour, no peeking. Paracetamol at four whatever. No "
                       "rinsing until tomorrow."],
            ["Yusra", "Exactly right. There are six other things, and they are on this "
                      "card."],
            ["Harold", "Why not tell me those too?"],
            ["Yusra", "Because then you would remember one of nine. I would rather you "
                      "remembered three of three."],
            ["Harold", "Fair enough."],
            ["Yusra", "The card has a number on it. If something on the card happens, "
                      "you ring that number — and you will not be bothering anybody."],
            ["Harold", "At any hour?"],
            ["Yusra", "At any hour. Now I will sit you up slowly."],
        ],
        "comp": [
            "When are the instructions given, and why then?",
            "What is the first instruction, and what reason is attached to it?",
            "Why must the painkiller be taken at four o'clock whether it hurts or not?",
            "Why no rinsing today, and when does that change?",
            "What does Dr Demir ask him to do, and what does she say about the other six "
            "instructions?",
            "What is on the card, and what is the patient told about using it?",
        ],
        "phrases": "Before I sit you up — three things. Not nine, three. · Bite, not "
                   "chew. · Every look lifts the clot and restarts the clock. · Whether "
                   "it hurts or not. · Catching up with pain is harder than staying ahead "
                   "of it. · Now say the three back to me.",
        "role": "In pairs, with the patient lying back. Give exactly three "
                "post-operative instructions before the chair comes up: one must contain "
                "a clock time, one must be a prohibition with its reason attached, and "
                "one must correct something the patient believes. Get all three repeated "
                "back. A fourth instruction is a fail; put it on the card.",
        "key": [
            "Before the chair is raised, while the patient is still lying down — so he "
            "is not half standing up and already leaving.",
            "Bite on the gauze for one hour without chewing or looking at it, because "
            "every look lifts the clot and restarts the bleeding.",
            "Because he is numb until about four, and catching up with pain is harder "
            "than staying ahead of it.",
            "Because rinsing washes out the clot, which is the dressing the body has "
            "made. From tomorrow salt water is correct.",
            "Repeat the three back. The other six are on a card, because nine "
            "instructions would leave him remembering only one.",
            "The six other instructions and a telephone number, to be rung at any hour "
            "without worrying about being a nuisance.",
        ],
    },
    {
        "n": "Case 2",
        "title": "You were right to ring",
        "who": "Dr Tomas Novak on the out-of-hours line at eleven at night. Caller: Mr "
               "Harold Pinkney, whose socket has started bleeding again.",
        "lines": [
            ["Harold", "I am very sorry to telephone at this hour."],
            ["Tomas", "You were right to ring. Say that back to yourself and then tell "
                      "me what is happening."],
            ["Harold", "It has started bleeding again. About an hour ago."],
            ["Tomas", "Thank you. First question — are you spitting blood, or is your "
                      "mouth filling up and you are swallowing it?"],
            ["Harold", "Spitting. Into a bowl."],
            ["Tomas", "Good, that is the better answer. How much, in something I can "
                      "picture? A teaspoon, an eggcup, a mug?"],
            ["Harold", "Less than an eggcup, over the hour. But it looks like gallons in "
                       "the sink."],
            ["Tomas", "It always does. Blood mixed with spit looks like ten times what "
                      "it is."],
            ["Harold", "So it is not an emergency."],
            ["Tomas", "It is not, on what you have told me. Did you rinse at all?"],
            ["Harold", "I did. I know you said not to. It felt horrible and I rinsed "
                       "twice."],
            ["Tomas", "That is almost certainly why. I am not cross — I am relieved, "
                      "because it means we know the cause."],
            ["Harold", "What do I do?"],
            ["Tomas", "Roll a clean handkerchief into a sausage, put it straight onto the "
                      "socket, and bite hard for fifteen minutes by the clock."],
            ["Harold", "Fifteen. Not checking."],
            ["Tomas", "Not once. Sit upright, not lying down, and do not talk to anybody "
                      "while you do it."],
            ["Harold", "And if it is still going?"],
            ["Tomas", "Repeat it once. If it is still going after the second fifteen "
                      "minutes, telephone me again and I will meet you at the practice."],
            ["Harold", "You would come out?"],
            ["Tomas", "I would. That is what this number is for. Two other things — if "
                      "you feel faint, or if you are swallowing rather than spitting, do "
                      "not wait for the fifteen minutes."],
            ["Harold", "Then it is the hospital."],
            ["Tomas", "Then it is the hospital, and ring me from the car. Telephone me "
                      "either way before midnight so I know."],
            ["Harold", "I will. Thank you for not making me feel foolish."],
        ],
        "comp": [
            "What is the first thing Dr Novak says, and what does he ask the patient to "
            "do with it?",
            "What two questions does he ask to judge the severity?",
            "Why does blood look like more than it is?",
            "What had the patient done against instructions, and how does Dr Novak "
            "react?",
            "What are the exact instructions, including posture and timing?",
            "What two things mean the patient should not wait, and what should he do "
            "then?",
        ],
        "phrases": "You were right to ring. · Are you spitting, or swallowing it? · In "
                   "something I can picture — a teaspoon, an eggcup, a mug? · I am not "
                   "cross, I am relieved. · Bite hard for fifteen minutes by the clock. "
                   "· Ring me from the car.",
        "role": "In pairs, back to back, late at night. The caller must apologise first "
                "and admit to having broken one instruction. The clinician must say 'you "
                "were right to ring' before any question, quantify the bleeding using "
                "household comparisons, respond to the broken instruction without "
                "reproach, give a timed action with a posture, and set two conditions "
                "that override the plan.",
        "key": [
            "'You were right to ring' — and he asks the patient to repeat it to himself "
            "before describing the problem.",
            "Whether he is spitting or swallowing the blood, and how much there has been "
            "measured against a teaspoon, an eggcup or a mug.",
            "Because blood mixed with saliva looks like about ten times its actual "
            "volume.",
            "He rinsed twice, having been told not to. Dr Novak says he is not cross but "
            "relieved, because it identifies the cause.",
            "Roll a clean handkerchief into a sausage, place it on the socket, bite hard "
            "for fifteen minutes by the clock without checking, sitting upright and not "
            "talking.",
            "Feeling faint, or swallowing rather than spitting. Then he should go to "
            "hospital rather than wait, and telephone from the car.",
        ],
    },
    {
        "n": "Case 3",
        "title": "She will not be doing any of this, you will",
        "who": "Grace Mutale (lead dental nurse) with Mrs Josephine Achterberg, the "
               "daughter and full-time carer of Mrs Greta Achterberg, ninety-one, who "
               "has had two extractions and is dozing in the chair.",
        "lines": [
            ["Grace", "Before I give you any instructions — she will not be doing any of "
                      "this, will she?"],
            ["Josephine", "No. I do everything. She forgets within the hour."],
            ["Grace", "Then I am going to tell you what is realistic, not what is "
                      "printed."],
            ["Josephine", "That would be a first."],
            ["Grace", "What does her evening actually look like?"],
            ["Josephine", "Soup at six, television, bed at half past eight. She dozes in "
                          "the chair from seven."],
            ["Grace", "Then the gauze will not stay in for an hour. She will doze and it "
                      "will fall out."],
            ["Josephine", "That is exactly what happens with everything."],
            ["Grace", "So we change the plan. Twenty minutes of gauze now, with you "
                      "holding her jaw closed, before you leave the building."],
            ["Josephine", "Here? Now?"],
            ["Grace", "Here, now, where I can see it stop. Then nothing in her mouth at "
                      "home at all."],
            ["Josephine", "And the painkillers? She will not swallow tablets."],
            ["Grace", "Then not tablets. Does she take the liquid paracetamol for her "
                      "hip?"],
            ["Josephine", "She does, in blackcurrant."],
            ["Grace", "Then the same liquid, the same dose, at four and again at nine. "
                      "Nothing new to learn."],
            ["Josephine", "That I can do."],
            ["Grace", "Soup at six is fine, but lukewarm rather than hot, and no straw."],
            ["Josephine", "She has used a straw for two years."],
            ["Grace", "Then use a spoon tonight only, and tell me if that is impossible "
                      "rather than agreeing and failing."],
            ["Josephine", "A spoon for one night is possible."],
            ["Grace", "Good. Now the one thing I need you to watch for, and it is only "
                      "one."],
            ["Josephine", "Go on."],
            ["Grace", "If she starts swallowing repeatedly while she dozes, look in her "
                      "mouth. That is bleeding she cannot tell you about."],
            ["Josephine", "Swallowing in her sleep. I will watch for that."],
            ["Grace", "Ring the number at any hour. And Mrs Achterberg — you have done "
                      "this longer than I have. If I have given you something that will "
                      "not work, say so now."],
        ],
        "comp": [
            "What does Grace establish before giving any instructions?",
            "Why will the standard gauze instruction not work, and what replaces it?",
            "How is the painkiller problem solved, and what principle is behind the "
            "solution?",
            "What two changes are made to the evening meal, and what does Grace ask about "
            "one of them?",
            "What is the single thing the carer is asked to watch for, and why that?",
            "What does Grace say at the very end, and why does it matter?",
        ],
        "phrases": "She will not be doing any of this, will she? · I am going to tell you "
                   "what is realistic, not what is printed. · What does her evening "
                   "actually look like? · Nothing new to learn. · Tell me if that is "
                   "impossible rather than agreeing and failing. · If I have given you "
                   "something that will not work, say so now.",
        "role": "In pairs: a clinician and a full-time carer of a patient who cannot "
                "follow instructions. The clinician must first establish who will carry "
                "them out, ask what the patient's evening actually looks like, adapt at "
                "least two standard instructions to that reality, name exactly one thing "
                "to watch for, and invite the carer to reject anything unworkable. The "
                "carer should raise one practical obstacle.",
        "key": [
            "That the patient will not be following the instructions herself and the "
            "daughter does everything, because the patient forgets within the hour.",
            "The patient dozes from seven, so gauze will fall out. Instead, twenty "
            "minutes of gauze at the practice with the daughter holding the jaw closed, "
            "and nothing in her mouth at home.",
            "The patient will not swallow tablets, so the liquid paracetamol she already "
            "takes for her hip is used at four and nine. The principle is nothing new to "
            "learn.",
            "Lukewarm soup instead of hot, and a spoon instead of her usual straw. Grace "
            "asks her to say if the spoon is impossible rather than agreeing and failing.",
            "Repeated swallowing while she dozes, because that is bleeding the patient "
            "cannot report herself.",
            "She invites the carer to say if anything she has suggested will not work, "
            "acknowledging that the carer has more experience of this patient than she "
            "has.",
        ],
    },
]
