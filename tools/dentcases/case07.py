# -*- coding: utf-8 -*-
"""Scenario 7 — Consent."""

TITLE = ("Alder Street Dental Centre — Consent: "
         "Making Sure They Understood What They Agreed To")
COURSE = "English for Dentists · Level 2 · Scenario 7 of 12"
STRAP = ("CEFR A2+ · say it back to me · consent for a child · the carer of a patient "
         "who cannot consent · three study cases, conversation only")

TEACHER_NOTE = [
    ("What this pack is for.",
     "A signature is not consent. Consent is a conversation in which the patient "
     "could have said no, understood what they were agreeing to, and knows what "
     "happens if it goes wrong. These three cases are that conversation with "
     "three different people."),
    ("Who speaks.",
     "Case 1 is a dentist with a competent adult. Case 2 is a parent consenting "
     "for a child, where the child must still be told. Case 3 is a carer, who "
     "cannot consent at all — and the English for saying so without sounding "
     "obstructive."),
    ("The language target.",
     "Teach-back: 'tell me what you think is going to happen.' Naming risks with "
     "numbers rather than adjectives. And the sentence that makes refusal real: "
     "'you can say no today and the appointment still ends normally.'"),
    ("The commonest failure.",
     "Learners list risks at speed and then ask 'is that all right?', which is a "
     "question designed to get a yes. Replace it with a teach-back every time."),
    ("Case 3 is a legal distinction.",
     "A carer or relative does not consent for an adult. Learners should practise "
     "saying that plainly, explaining best interests, and still treating the carer "
     "as a valuable source of information."),
    ("Timing.",
     "One case per class. Case 1's teach-back should be run until learners stop "
     "asking 'is that all right?'"),
    ("What to listen for.",
     "'Is that all right?' and 'sign here'. Any learner in Case 2 who never speaks "
     "to the child. Any learner in Case 3 who asks the carer to sign."),
]

CONVS = [
    {
        "n": "Case 1",
        "title": "Tell me what you think is going to happen",
        "who": "Dr Yusra Demir with Mr Callum Sweeney, who has agreed to an extraction "
               "of a lower wisdom tooth. The consent form is on the side, unsigned, and "
               "the chair is upright.",
        "lines": [
            ["Yusra", "You have said yes. Before I take that as a yes, tell me what you "
                      "think is going to happen."],
            ["Callum", "You are taking out the back bottom tooth on the right."],
            ["Yusra", "Correct. How long do you think you will be numb?"],
            ["Callum", "An hour or two?"],
            ["Yusra", "Three to four. So no hot drinks and nothing chewy until teatime."],
            ["Callum", "Right."],
            ["Yusra", "Now the part people do not hear. There is a nerve that runs "
                      "under that tooth and gives feeling to your lower lip."],
            ["Callum", "And you might hit it."],
            ["Yusra", "In about one person in a hundred the lip stays numb for weeks. "
                      "In about one in a thousand it never fully comes back."],
            ["Callum", "One in a thousand."],
            ["Yusra", "On your picture the root sits close to it, so I would say nearer "
                      "two in a hundred for the temporary kind."],
            ["Callum", "What would numb actually mean? Would I dribble?"],
            ["Yusra", "You might, and you would not feel a hot drink on that side. It "
                      "is not painful. It is just not there."],
            ["Callum", "That is worse than I thought."],
            ["Yusra", "Then it is a good thing we are talking now and not next week. "
                      "You can say no today and the appointment still ends normally."],
            ["Callum", "What is the alternative?"],
            ["Yusra", "Leave it and treat the infections when they come, which is "
                      "roughly twice a year on your history. Or refer you to a surgeon "
                      "who does only these."],
            ["Callum", "Would the surgeon be safer?"],
            ["Yusra", "For a root this close, slightly. That is an honest answer and it "
                      "is not false modesty."],
            ["Callum", "Then refer me. I would rather wait than gamble."],
            ["Yusra", "That is a completely reasonable decision, and I am not "
                      "disappointed. I will write today and you should hear in three "
                      "weeks."],
            ["Callum", "Thank you for telling me the thousand."],
        ],
        "comp": [
            "What does Dr Demir ask before accepting the patient's yes?",
            "What does the patient get wrong, and how is it corrected?",
            "What two numbers does she give for the nerve risk, and how does she adjust "
            "them?",
            "How does she describe what numbness would actually feel like?",
            "What sentence makes refusal genuinely available?",
            "What does the patient decide, and how does she respond to it?",
        ],
        "phrases": "Before I take that as a yes, tell me what you think is going to "
                   "happen. · Now the part people do not hear. · About one in a hundred "
                   "… about one in a thousand. · It is not painful, it is just not "
                   "there. · You can say no today and the appointment still ends "
                   "normally. · That is a completely reasonable decision.",
        "role": "In pairs. The patient has already said yes and will try to keep saying "
                "yes. The dentist must run a teach-back, correct at least one "
                "misunderstanding, give the main risk as two numbers adjusted for this "
                "patient, describe the consequence in everyday terms, offer alternatives "
                "including doing nothing, and make refusal costless. Asking 'is that all "
                "right?' ends the attempt.",
        "key": [
            "She asks him to say what he thinks is going to happen, rather than "
            "accepting the yes on its own.",
            "He thinks he will be numb for an hour or two; it is three to four hours, so "
            "no hot drinks or chewy food until teatime.",
            "About one in a hundred for weeks of numbness and one in a thousand for "
            "permanent numbness — raised to nearer two in a hundred for the temporary "
            "kind because his root sits close to the nerve.",
            "That he might dribble and would not feel a hot drink on that side; it is "
            "not painful, it is simply absent.",
            "That he can say no today and the appointment still ends normally.",
            "He asks to be referred to a surgeon. She calls it completely reasonable, "
            "says she is not disappointed, and gives a timescale.",
        ],
    },
    {
        "n": "Case 2",
        "title": "You sign it, but he gets told first",
        "who": "Dr Tomas Novak with Mrs Bernadette Kelly and her son Ruairi, eight, who "
               "needs two baby teeth extracted under local anaesthetic. Ruairi is in the "
               "chair, upright, and his mother is beside him.",
        "lines": [
            ["Bernadette", "Just tell me where to sign and let us get it over with."],
            ["Tomas", "You will sign, because he is eight. But he gets told first, and "
                      "he gets told by me."],
            ["Bernadette", "He will only get frightened."],
            ["Tomas", "He will get more frightened if something happens that nobody "
                      "mentioned. Ruairi, can I tell you the plan?"],
            ["Ruairi", "All right."],
            ["Tomas", "Two wobbly ones are coming out. Not the big white ones at the "
                      "front — these two at the side."],
            ["Ruairi", "Will it hurt?"],
            ["Tomas", "First I make it go to sleep with some jelly, then a pinch that "
                      "lasts while you count to five. After that you feel pushing and "
                      "no pain."],
            ["Ruairi", "Pushing?"],
            ["Tomas", "Like someone leaning on your shoulder. Odd, not sore."],
            ["Ruairi", "How long?"],
            ["Tomas", "Both of them done before the end of one song. And your hand goes "
                      "up if you want me to stop."],
            ["Ruairi", "Can Mam hold my other hand?"],
            ["Tomas", "She can hold it the whole time. Mrs Kelly, is that all right with "
                      "you?"],
            ["Bernadette", "Of course."],
            ["Tomas", "Ruairi, say the plan back to me so I know I explained it "
                      "properly."],
            ["Ruairi", "Jelly, then a pinch for five, then pushing, then it is out. Hand "
                       "up for stop."],
            ["Tomas", "That is better than most adults manage. Mrs Kelly, now the part "
                      "for you."],
            ["Bernadette", "The risks."],
            ["Tomas", "He will bleed for about twenty minutes and he must not rinse "
                      "tonight. Roughly one child in twenty bleeds again in the evening."],
            ["Bernadette", "And then?"],
            ["Tomas", "A clean handkerchief, bite hard for fifteen minutes by the clock, "
                      "and ring the number on this card if it is still going."],
            ["Bernadette", "Give me the form."],
            ["Tomas", "One more thing first. If he says no when I pick up the syringe, "
                      "we stop and rebook. Your signature does not overrule his hand."],
        ],
        "comp": [
            "Who signs the form, and who is told first?",
            "What reason does Dr Novak give for telling the child?",
            "How does he describe the injection and the extraction to Ruairi?",
            "What does he ask Ruairi to do, and what does he say about the result?",
            "What two things does he tell the mother about afterwards?",
            "What is the last thing he says before giving her the form, and what does it "
            "mean?",
        ],
        "phrases": "You will sign, but he gets told first. · Can I tell you the plan? · "
                   "A pinch that lasts while you count to five. · Like someone leaning "
                   "on your shoulder — odd, not sore. · Say the plan back to me. · Your "
                   "signature does not overrule his hand.",
        "role": "In threes: a dentist, a child of about eight, and a parent who wants to "
                "sign and go. The dentist must explain to the child in child-sized "
                "comparisons, obtain a teach-back from the child, then give the parent "
                "the risks with a number and an action, and finish by stating that the "
                "child's refusal stops the procedure.",
        "key": [
            "The mother signs, because he is eight; but the child is told first, by the "
            "dentist.",
            "That a child is more frightened by something nobody mentioned than by "
            "being told in advance.",
            "The jelly makes it go to sleep, then a pinch lasting while he counts to "
            "five, then pushing like someone leaning on his shoulder — odd rather than "
            "sore.",
            "Say the plan back. He does it accurately, and Dr Novak says it is better "
            "than most adults manage.",
            "That he will bleed about twenty minutes and must not rinse tonight; and "
            "that about one child in twenty bleeds again in the evening, with a "
            "handkerchief, fifteen minutes of biting by the clock, and a number to ring.",
            "That if the child says no when the syringe is picked up, they stop and "
            "rebook — her signature does not overrule his raised hand.",
        ],
    },
    {
        "n": "Case 3",
        "title": "You cannot sign for her, and I still need you",
        "who": "Dr Yusra Demir with Mr Victor Oduya, the paid carer who has brought Mrs "
               "Ivy Trelawney, eighty-six, who has advanced dementia and cannot follow "
               "the conversation. Mrs Trelawney is in the chair, calm.",
        "lines": [
            ["Victor", "I look after her. I can sign the form if you like."],
            ["Yusra", "You cannot, and I want to explain why rather than just refuse."],
            ["Victor", "Go on."],
            ["Yusra", "Nobody signs for an adult who cannot consent — not a carer, not "
                      "a son, not me. That is the law and it protects her from all three "
                      "of us."],
            ["Victor", "So nothing can be done?"],
            ["Yusra", "The opposite. I can treat her in her best interests, but I have "
                      "to decide that, record it, and be able to defend it."],
            ["Victor", "What do you need from me?"],
            ["Yusra", "More than a signature. You are the only person in this room who "
                      "knows her day."],
            ["Victor", "Ask me anything."],
            ["Yusra", "Is she eating?"],
            ["Victor", "Less since Christmas. She leaves the toast and takes the soup."],
            ["Yusra", "Leaving toast is a dental sentence, not a kitchen one. Does she "
                      "hold her face?"],
            ["Victor", "Her left cheek, in the evenings. I thought it was a habit."],
            ["Yusra", "It may be. Does she let you brush her teeth?"],
            ["Victor", "She lets me do the bottom. She clamps on the top."],
            ["Yusra", "That is the most useful thing you have told me, and it probably "
                      "tells me which side hurts."],
            ["Victor", "I did not think any of that counted."],
            ["Yusra", "It is better evidence than she can give me. Here is what I "
                      "propose: I look today, take no pictures, and nothing is done."],
            ["Victor", "And then?"],
            ["Yusra", "I write to her son and to her doctor, with my opinion and two "
                      "options, and we meet with whoever holds her welfare authority."],
            ["Victor", "Her son has papers. I have seen a folder."],
            ["Yusra", "Then that folder is what I need, and it is the one thing you can "
                      "bring me that I cannot get myself."],
            ["Victor", "I will have it on Monday."],
        ],
        "comp": [
            "What does the carer offer, and why does Dr Demir refuse it?",
            "Who, according to her, is allowed to sign for such a patient?",
            "On what basis can she still treat, and what must she do about it?",
            "What three questions does she ask the carer, and what do the answers "
            "suggest?",
            "Why does she say the carer's evidence is better than the patient's?",
            "What does she propose for today, and what is the one thing she asks the "
            "carer to bring?",
        ],
        "phrases": "You cannot, and I want to explain why rather than just refuse. · "
                   "Nobody signs for an adult who cannot consent. · I can treat her in "
                   "her best interests, but I have to record it. · You are the only "
                   "person here who knows her day. · That is better evidence than she "
                   "can give me. · It is the one thing you can bring that I cannot get "
                   "myself.",
        "role": "In threes: a dentist, a carer who offers to sign, and a patient who "
                "cannot take part. The dentist must refuse the signature while "
                "explaining the reason, state the best-interests route, then ask at least "
                "three everyday questions whose answers are clinically useful, and end "
                "by giving the carer one concrete task. The carer must at some point say "
                "that none of it counts.",
        "key": [
            "He offers to sign the consent form. She refuses because nobody may consent "
            "on behalf of an adult who lacks capacity, and she explains rather than "
            "simply declining.",
            "Nobody — not a carer, not a son, not the dentist; she says the rule "
            "protects the patient from all three.",
            "In her best interests, but she must decide that herself, record it, and be "
            "able to defend the decision.",
            "Whether she is eating, whether she holds her face, and whether she allows "
            "tooth-brushing. Leaving toast, holding the left cheek in the evenings, and "
            "clamping shut on the upper arch all point to pain, probably on one side.",
            "Because the patient cannot report her own symptoms, so the carer's "
            "observations of her daily behaviour are the available evidence.",
            "To look today, take no radiographs and do nothing, then write to the son "
            "and the doctor; and to bring the folder of papers showing who holds welfare "
            "authority.",
        ],
    },
]
