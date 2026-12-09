# -*- coding: utf-8 -*-
"""Scenario 8 — Writing it down: notes, referrals, laboratory instructions."""

TITLE = ("Alder Street Dental Centre — Writing It Down: "
         "Notes, Referrals and Laboratory Instructions")
COURSE = "English for Dentists · Level 2 · Scenario 8 of 12"
STRAP = ("CEFR A2+ · dictating the laboratory instruction out loud · the technician "
         "who rings about a shade · the surgeon who sends the referral back · three "
         "study cases, conversation only")

TEACHER_NOTE = [
    ("What this pack is for.",
     "This is the scenario most dental English courses leave out. Writing is "
     "where a dentist's English is read by strangers, weeks later, with nobody "
     "available to explain what was meant. All three cases are spoken "
     "conversations about written documents."),
    ("Who speaks.",
     "Case 1 is a dentist dictating to a nurse. Case 2 is a laboratory technician "
     "telephoning the practice. Case 3 is an oral surgeon ringing back about an "
     "incomplete referral — a consultant correcting a colleague, politely."),
    ("The language target.",
     "Unambiguous written English spoken aloud: words in full rather than "
     "letters, tooth notation said as words, shade and material named exactly, "
     "and a date on every request. Learners also practise reading a draft back."),
    ("The rule in Case 1.",
     "Nothing goes to a laboratory that has not been said out loud by one person "
     "and repeated by another. It is the same two-person check used for the tooth "
     "before treatment."),
    ("Case 3 and status.",
     "A specialist correcting a general dentist is a delicate register. Learners "
     "should notice that Dr Pillai never says the referral was bad; he says what "
     "is missing and what he will do once he has it."),
    ("Timing.",
     "Case 1 suits a class with a whiteboard — write the instruction up as it is "
     "dictated. Cases 2 and 3 are telephone classes."),
    ("What to listen for.",
     "'UR6' said as letters. 'A nice natural shade.' 'As soon as possible' "
     "instead of a date. Any learner who ends Case 2 without changing the written "
     "instruction."),
]

CONVS = [
    {
        "n": "Case 1",
        "title": "Say it in words, and I will read it back",
        "who": "Dr Tomas Novak dictating a crown instruction to Grace Mutale (lead "
               "dental nurse), who is typing it. The impression is taken and the patient "
               "has left.",
        "lines": [
            ["Tomas", "Crown instruction for Mrs Delaney. I will say it in words and you "
                      "read it back to me before it goes."],
            ["Grace", "Ready."],
            ["Tomas", "Tooth: upper right first molar. Words in full, not U R six."],
            ["Grace", "Upper right first molar."],
            ["Tomas", "Material: full gold crown. Not porcelain, and if the laboratory "
                      "proposes porcelain they telephone me first."],
            ["Grace", "Full gold crown. Laboratory to telephone before any change."],
            ["Tomas", "Shade: not applicable, because it is gold. Write not applicable "
                      "rather than leaving it blank."],
            ["Grace", "Why does a blank matter?"],
            ["Tomas", "A blank looks like somebody forgot. Not applicable looks like "
                      "somebody decided."],
            ["Grace", "Noted. Not applicable."],
            ["Tomas", "Margin: supragingival on the cheek side, subgingival between the "
                      "teeth. Those are opposite instructions and they are deliberate."],
            ["Grace", "Shall I add the word deliberate?"],
            ["Tomas", "Add 'intentional — do not correct'. That stops a helpful "
                      "technician tidying it up."],
            ["Grace", "Done. Contacts?"],
            ["Tomas", "Light contact on the tooth in front, firm behind. And the "
                      "opposing model is the one with the blue base, not the white."],
            ["Grace", "Blue base. Return date?"],
            ["Tomas", "Required in the practice by Thursday the twenty-second, because "
                      "she is fitted on the twenty-fourth. Not 'as soon as possible'."],
            ["Grace", "Twenty-second for the twenty-fourth."],
            ["Tomas", "Now read the whole thing back."],
            ["Grace", "Upper right first molar. Full gold crown, laboratory to telephone "
                      "before any change. Shade not applicable. Margin supragingival "
                      "buccally, subgingival interproximally, intentional, do not "
                      "correct. Light contact in front, firm behind. Opposing model with "
                      "the blue base. Required in the practice by Thursday the "
                      "twenty-second."],
            ["Tomas", "One correction. Put the return date at the top, not the bottom."],
            ["Grace", "Moving it up."],
            ["Tomas", "Then it goes. That is four minutes that saves a remake."],
        ],
        "comp": [
            "Why does Dr Novak insist on words rather than U R six?",
            "What must the laboratory do before changing the material?",
            "Why write 'not applicable' instead of leaving the shade blank?",
            "Which instruction is deliberately contradictory, and what is added to "
            "protect it?",
            "What is specified about the opposing model, and why would that matter?",
            "What is the final correction, and why move that line?",
        ],
        "phrases": "I will say it in words and you read it back. · Words in full, not U "
                   "R six. · Laboratory to telephone before any change. · A blank looks "
                   "like somebody forgot. · Intentional — do not correct. · Required in "
                   "the practice by Thursday the twenty-second.",
        "role": "In pairs with one writing on a board. The dentist dictates a complete "
                "laboratory instruction: tooth in words, material, shade or 'not "
                "applicable', margins, contacts, which model, and a return date tied to "
                "a fitting date. The writer must read the whole thing back and the "
                "dentist must find one thing to correct. 'As soon as possible' is an "
                "automatic fail.",
        "key": [
            "Because letters and numbers are easily mistyped or misread, while words in "
            "full cannot be confused for another tooth.",
            "Telephone him first — no substitution without a call.",
            "Because a blank looks like an omission, while 'not applicable' shows a "
            "decision was made.",
            "Supragingival on the cheek side but subgingival between the teeth. 'Intentional "
            "— do not correct' is added so a technician does not tidy it into "
            "consistency.",
            "That it is the model with the blue base rather than the white one, so the "
            "crown is built against the right bite.",
            "Put the return date at the top rather than the bottom, so it is seen "
            "immediately rather than after the work is scheduled.",
        ],
    },
    {
        "n": "Case 2",
        "title": "Your note says a nice natural shade",
        "who": "Lukas Weber, senior technician at Crown Lane Laboratory, telephoning Dr "
               "Yusra Demir about an instruction he will not guess at.",
        "lines": [
            ["Lukas", "Dr Demir? Lukas at Crown Lane. I have your case for Mr Ferreira "
                      "and I am not going to guess."],
            ["Yusra", "Then you are already doing me a favour. What is wrong with it?"],
            ["Lukas", "Your note says 'a nice natural shade to match'. I cannot make "
                      "nice."],
            ["Yusra", "No, and that is my fault entirely. I wrote it in a hurry."],
            ["Lukas", "Match to what? The tooth beside it, or the one on the other "
                      "side?"],
            ["Yusra", "The tooth beside it — the upper left central. The other side has "
                      "an old crown that is too grey."],
            ["Lukas", "Then say that in the note, because I would have matched the "
                      "crown. It is the more obvious reference."],
            ["Yusra", "You would have been right to. Shade A two, body, with the incisal "
                      "third slightly more translucent."],
            ["Lukas", "A two. Did you take it in daylight or under the chair light?"],
            ["Yusra", "Chair light. I know what you are going to say."],
            ["Lukas", "Chair light runs warm. Would you take it again by the window and "
                      "photograph the tab against the tooth?"],
            ["Yusra", "I will bring him in on Tuesday morning for five minutes."],
            ["Lukas", "That saves a remake. One more thing — your note says no metal "
                      "showing."],
            ["Yusra", "It does."],
            ["Lukas", "With the space you have given me I can do that, or I can give "
                      "you strength. Not both."],
            ["Yusra", "Then strength. He grinds, and the aesthetic is second."],
            ["Lukas", "Say that in the note too. 'Patient grinds — strength over "
                      "aesthetics.' Then whoever builds it after me knows."],
            ["Yusra", "I will rewrite the whole instruction and email it this afternoon. "
                      "Hold the case until you have it."],
            ["Lukas", "I will. And Dr Demir — I would rather ring and annoy you than "
                      "guess and remake."],
            ["Yusra", "Ring and annoy me every time. I will put that in writing to your "
                      "manager."],
        ],
        "comp": [
            "What phrase in the written instruction cannot be worked with, and why?",
            "What ambiguity is there about what to match, and which would the "
            "technician have chosen?",
            "What is wrong with how the shade was taken, and what is agreed instead?",
            "Which two things cannot both be achieved, and which does the dentist "
            "choose?",
            "What sentence does the technician ask to be added, and for whose benefit?",
            "What does Dr Demir ask the technician to do with the case meanwhile?",
        ],
        "phrases": "I am not going to guess. · I cannot make 'nice'. · Match to what? · "
                   "Chair light runs warm. · I can do that, or I can give you strength — "
                   "not both. · Hold the case until you have it.",
        "role": "In pairs, back to back. One is a technician who has an ambiguous "
                "written instruction and refuses to guess; the other is the dentist who "
                "wrote it. The technician must identify at least three ambiguities and "
                "offer the choice they would otherwise have made. The dentist must "
                "accept the fault, give exact values, and commit to rewriting the "
                "instruction with a deadline.",
        "key": [
            "'A nice natural shade to match' — 'nice' is not a value a technician can "
            "build to.",
            "Whether to match the adjacent upper left central or the crown on the other "
            "side. The technician would have matched the crown, as the more obvious "
            "reference, and it is too grey.",
            "It was taken under the chair light, which runs warm. They agree to retake "
            "it by a window and photograph the shade tab against the tooth.",
            "No metal showing and full strength, given the space available. The dentist "
            "chooses strength because the patient grinds.",
            "'Patient grinds — strength over aesthetics', so that anyone who works on "
            "the case after him understands the decision.",
            "Hold the case until the rewritten instruction arrives by email that "
            "afternoon.",
        ],
    },
    {
        "n": "Case 3",
        "title": "I am not sending it back, I am asking for two lines",
        "who": "Dr Raj Pillai, oral surgeon at the hospital, telephoning Dr Tomas Novak "
               "about a referral for Mr Hamid Rafiq that he cannot yet accept.",
        "lines": [
            ["Raj", "Dr Novak? Raj Pillai, oral surgery. Your referral for Hamid Rafiq."],
            ["Tomas", "Is there a problem with it?"],
            ["Raj", "Nothing wrong with your reasoning. I am missing two lines and I "
                    "would rather telephone than post it back."],
            ["Tomas", "Go ahead."],
            ["Raj", "You have written that he is on an anticoagulant. You have not "
                    "written which one or since when."],
            ["Tomas", "Apixaban. I rang his physician — I have the date in the notes."],
            ["Raj", "That is exactly what I need, and it decides which list he goes on."],
            ["Tomas", "I should have put it in the letter rather than in my own notes."],
            ["Raj", "Most people do the same. The second thing is the tooth."],
            ["Tomas", "Lower right second molar."],
            ["Raj", "Your letter says lower right. The radiograph you attached shows two "
                    "candidates and one of them has a post in it."],
            ["Tomas", "The second molar. Not the first."],
            ["Raj", "Then write it in words in the first line, not in the third "
                    "paragraph."],
            ["Tomas", "Understood. Anything else?"],
            ["Raj", "One courtesy. Tell me what you have already told him, so I do not "
                    "contradict you."],
            ["Tomas", "I told him it is probably a surgical extraction, that it will be "
                      "done awake with an injection, and that it is not urgent."],
            ["Raj", "Good — all three are true. Had you told him sedation, I would have "
                    "had to unpick it."],
            ["Tomas", "I deliberately did not promise sedation."],
            ["Raj", "That is the right instinct. Send me the two lines by email today "
                    "and he goes on next month's list."],
            ["Tomas", "Today. And may I have your direct line for the next one?"],
            ["Raj", "You may. Half of what gets posted back could have been two "
                    "minutes on the telephone."],
            ["Tomas", "Thank you for not simply returning it."],
        ],
        "comp": [
            "What does Dr Pillai say about the referral's reasoning?",
            "What two pieces of information are missing about the medication?",
            "Why is 'lower right' not specific enough, and what is he asked to do?",
            "What courtesy does the surgeon ask for, and why?",
            "Which thing had the dentist deliberately not promised, and why does that "
            "matter?",
            "What happens once the two lines arrive?",
        ],
        "phrases": "Nothing wrong with your reasoning. · I am missing two lines and I "
                   "would rather telephone than post it back. · Which one, and since "
                   "when? · Write it in words in the first line. · Tell me what you have "
                   "already told him, so I do not contradict you. · Send me the two "
                   "lines by email today.",
        "role": "In pairs, back to back. One is a specialist who needs two specific "
                "additions to a referral; the other is the referring dentist. The "
                "specialist must praise the reasoning, name exactly what is missing, say "
                "where in the letter it should go, and ask what the patient has already "
                "been told. Neither may criticise the other. End with a deadline and an "
                "outcome.",
        "key": [
            "That there is nothing wrong with it — he is only missing two lines, and he "
            "would rather telephone than return the letter.",
            "Which anticoagulant it is and since when the patient has been taking it.",
            "Because the attached radiograph shows two possible teeth, one with a post "
            "in it. He is asked to name the tooth in words in the first line rather than "
            "in the third paragraph.",
            "To be told what the patient has already been told, so that the surgeon does "
            "not contradict the referring dentist.",
            "Sedation. Had it been promised, the surgeon would have had to unpick it, "
            "because the plan is treatment awake under local anaesthetic.",
            "The two lines are emailed that day and the patient goes on the following "
            "month's list.",
        ],
    },
]
