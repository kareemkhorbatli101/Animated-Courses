# -*- coding: utf-8 -*-
"""Scenario 10 — Talking to other professionals."""

TITLE = ("Alder Street Dental Centre — Talking to Other Professionals: "
         "The Physician, the Hygienist and the Orthodontist")
COURSE = "English for Dentists · Level 3 · Scenario 10 of 12"
STRAP = ("CEFR A2+ · a drug that changes your plan · handing the patient over · asking "
         "a specialist whether to wait · three study cases, conversation only")

TEACHER_NOTE = [
    ("What this pack is for.",
     "Dentists are trained to talk to patients and left to improvise with "
     "colleagues. These three cases are professional-to-professional English, "
     "where the other person is busy, equally qualified, and not obliged to agree "
     "with you."),
    ("Who speaks.",
     "Case 1 is a physician, where the dentist needs information and must not "
     "appear to be prescribing. Case 2 is a hygienist in the same building — a "
     "handover, which is the most frequently botched conversation in any clinic. "
     "Case 3 is an orthodontist, where the dentist asks for an opinion and must "
     "accept one he did not want."),
    ("The language target.",
     "Asking without instructing: 'I am not asking you to change it, I am asking "
     "what it is.' Handover structure: who, what, what I have already said, what "
     "I want you to do, what to watch for. And disagreeing upwards: 'can I tell "
     "you why I hesitated?'"),
    ("The handover rule in Case 2.",
     "A handover is not a summary. It ends with a specific instruction and a "
     "specific thing to watch for, and the receiving clinician repeats both back."),
    ("Case 3 and accepting advice.",
     "Learners often ask for an opinion and then argue. The target is to state "
     "the hesitation once, hear the answer, and change the plan without "
     "resentment or face-saving."),
    ("Timing.",
     "Cases 1 and 3 are telephone classes, run back to back. Case 2 is "
     "face-to-face and should be timed: ninety seconds maximum."),
    ("What to listen for.",
     "Any learner who tells a physician what to prescribe. Any handover without a "
     "repeat-back. Any learner in Case 3 who keeps arguing after the answer."),
]

CONVS = [
    {
        "n": "Case 1",
        "title": "I am not asking you to change it",
        "who": "Dr Tomas Novak telephoning Dr Alison Fry about Mr Eamon Brady, who needs "
               "immediate extraction of an infected molar and is on methotrexate.",
        "lines": [
            ["Alison", "Dr Fry."],
            ["Tomas", "Tomas Novak, dentist at Alder Street. Eamon Brady, born the "
                      "twelfth of July nineteen fifty-nine. Two minutes?"],
            ["Alison", "Two minutes exactly."],
            ["Tomas", "He has an infected lower molar that needs to come out this week. "
                      "His list shows methotrexate, weekly."],
            ["Alison", "Fifteen milligrams, Mondays. Rheumatoid."],
            ["Tomas", "Thank you. I am not asking you to change it — I am asking what it "
                      "is and whether his counts are current."],
            ["Alison", "Bloods were a fortnight ago. White cells were at the lower end "
                       "but within range."],
            ["Tomas", "Lower end but in range. Would you be comfortable with an "
                      "extraction on Thursday?"],
            ["Alison", "Clinically, yes. I would not delay an infected tooth for a "
                       "methotrexate dose."],
            ["Tomas", "That is my view too, and I wanted it to be yours as well before I "
                      "booked him."],
            ["Alison", "Is there anything you want me to do?"],
            ["Tomas", "One thing. If he develops a fever after Thursday, he may read it "
                      "as his arthritis."],
            ["Alison", "And it would be the socket."],
            ["Tomas", "It might be. Could your reception flag him for a week, so a call "
                      "from him is not triaged as a flare?"],
            ["Alison", "I can put a note on his record until the following Friday."],
            ["Tomas", "That is exactly what I wanted. I will send you a line after the "
                      "extraction saying what I did and what I prescribed."],
            ["Alison", "Please do. What are you giving him?"],
            ["Tomas", "Amoxicillin before, and nothing after unless there is spreading "
                      "swelling."],
            ["Alison", "Sensible. No interaction with the methotrexate at that dose."],
            ["Tomas", "To confirm: extraction Thursday, note on his record until the "
                      "following Friday, my letter to you that evening."],
            ["Alison", "Agreed. Good of you to check the counts."],
        ],
        "comp": [
            "How does Dr Novak open the call, and in what order?",
            "What is the sentence that makes clear he is not prescribing?",
            "What does he learn about the blood counts?",
            "What risk does he identify about a fever after the extraction?",
            "What does he ask the physician's practice to do, and for how long?",
            "How does he close the call?",
        ],
        "phrases": "Two minutes? · I am not asking you to change it — I am asking what it "
                   "is. · Would you be comfortable with an extraction on Thursday? · I "
                   "wanted it to be your view as well before I booked him. · Could your "
                   "reception flag him for a week? · To confirm: …",
        "role": "In pairs, back to back, strictly two minutes. The dentist must identify "
                "self and patient, state the clinical need, ask about a medication "
                "without appearing to instruct, obtain one piece of test information, "
                "identify a risk the other clinician can mitigate, request one specific "
                "action with a time limit, and close by repeating the agreement. The "
                "physician should try to end the call at ninety seconds.",
        "key": [
            "His own name and practice, the patient's name and date of birth, and then "
            "a check on how much time is available.",
            "'I am not asking you to change it — I am asking what it is and whether his "
            "counts are current.'",
            "They were taken a fortnight ago; the white cell count was at the lower end "
            "of normal but within range.",
            "That the patient may interpret a post-extraction fever as a flare of his "
            "arthritis rather than a socket infection.",
            "Put a note on his record so that a call from him is not triaged as a flare "
            "— until the following Friday.",
            "By repeating the three agreed points: extraction Thursday, the record note "
            "until Friday, and his letter that evening.",
        ],
    },
    {
        "n": "Case 2",
        "title": "Ninety seconds, and then she is yours",
        "who": "Dr Yusra Demir handing Mrs Katarzyna Nowak over to Petra Lindgren "
               "(dental hygienist) in the corridor between surgeries. The patient is "
               "already in Petra's chair.",
        "lines": [
            ["Yusra", "Ninety seconds, and then she is yours. Katarzyna Nowak, "
                      "fifty-two, first time with you."],
            ["Petra", "Go on."],
            ["Yusra", "Generalised pocketing, four to five millimetres, worst upper "
                      "right. No mobility anywhere."],
            ["Petra", "Smoker?"],
            ["Yusra", "Twelve a day, and she has not been asked about it kindly before. "
                      "She bristled when I raised it."],
            ["Petra", "Noted. So I do not open with the cigarettes."],
            ["Yusra", "Please do not. Second thing — she is on apixaban, five "
                      "milligrams twice daily. It is in the record with the date."],
            ["Petra", "Then I split it. Two quadrants today, two in three weeks."],
            ["Yusra", "That is what I would do. Third thing, and this is what I actually "
                      "need from you."],
            ["Petra", "Go ahead."],
            ["Yusra", "The upper right second molar bled on probing from a single deep "
                      "spot, not generally. I want your opinion on whether that is "
                      "periodontal or a cracked root."],
            ["Petra", "You want me to probe it specifically and tell you."],
            ["Yusra", "Specifically, and tell me today rather than in the notes."],
            ["Petra", "And what have you already told her?"],
            ["Yusra", "That she has gum disease, that it is treatable, that today is "
                      "cleaning and not surgery, and that I will see her again in six "
                      "weeks."],
            ["Petra", "Nothing about losing teeth?"],
            ["Yusra", "Nothing, and I would rather that came from me once we know about "
                      "that molar."],
            ["Petra", "Understood. Let me say it back. Pocketing four to five, worst "
                      "upper right, no mobility. Apixaban, so two quadrants today. Do "
                      "not lead with smoking. Probe the upper right second molar "
                      "specifically and report to you today. She has been told "
                      "treatable, not surgery, six weeks, nothing about loss."],
            ["Yusra", "All correct. One addition — if she raises smoking herself, take "
                      "it."],
            ["Petra", "If she raises it, I take it. Thank you."],
            ["Yusra", "Eighty seconds. She is yours."],
        ],
        "comp": [
            "What five pieces of clinical information does Dr Demir hand over?",
            "What does she say about the smoking, and what does she ask Petra not to do?",
            "What does she describe as the thing she actually needs?",
            "Why does she want the answer today rather than in the notes?",
            "What has the patient already been told, and what has been withheld?",
            "What does Petra do at the end, and what is added after it?",
        ],
        "phrases": "Ninety seconds, and then she is yours. · She has not been asked about "
                   "it kindly before. · This is what I actually need from you. · What "
                   "have you already told her? · Let me say it back. · If she raises it "
                   "herself, take it.",
        "role": "In pairs, timed at ninety seconds. The handover must contain: who the "
                "patient is, the clinical findings, one thing not to do and why, one "
                "specific task with a reporting deadline, and what the patient has "
                "already been told. The receiving clinician must repeat all of it back "
                "and the sender must add exactly one thing. Going over time is a fail.",
        "key": [
            "The patient's name and age, generalised pocketing of four to five "
            "millimetres worst in the upper right, no mobility, twelve cigarettes a day, "
            "and apixaban five milligrams twice daily.",
            "That the patient bristled when it was raised and has never been asked "
            "kindly; she asks Petra not to open with it.",
            "An opinion on whether a single deep bleeding point at the upper right "
            "second molar is periodontal or a cracked root.",
            "Because the answer changes what Dr Demir tells the patient about possibly "
            "losing the tooth, and she wants to say that herself.",
            "That she has gum disease, that it is treatable, that today is cleaning "
            "rather than surgery, and that she will be reviewed in six weeks. Nothing "
            "has been said about losing teeth.",
            "She repeats the entire handover back. Dr Demir adds that if the patient "
            "raises smoking herself, Petra should take the opening.",
        ],
    },
    {
        "n": "Case 3",
        "title": "You are asking me whether to wait",
        "who": "Dr Tomas Novak telephoning Dr Mei Sun, orthodontist, about Ciara "
               "Donnelly, eleven, with a crowded upper arch and a tooth he is minded to "
               "extract.",
        "lines": [
            ["Tomas", "Dr Sun, Tomas Novak at Alder Street. Can I borrow three minutes "
                      "of opinion?"],
            ["Mei", "You can. Which patient?"],
            ["Tomas", "Ciara Donnelly, eleven. Severe upper crowding, and the upper "
                      "right first premolar is already heavily broken down."],
            ["Mei", "And you are minded to take it out."],
            ["Tomas", "I am. It is the worst tooth and it is in the most useful place."],
            ["Mei", "You are asking me whether to wait."],
            ["Tomas", "I am asking exactly that."],
            ["Mei", "Then wait. Do not take it."],
            ["Tomas", "Can I tell you why I hesitated before you answer further?"],
            ["Mei", "Go on."],
            ["Tomas", "It will need a filling that may not last two years, and she is "
                      "frightened of the chair. I did not want to spend her goodwill on "
                      "a tooth you may remove anyway."],
            ["Mei", "That is a good reason and it is still wrong, and I will tell you "
                     "why."],
            ["Tomas", "Please."],
            ["Mei", "At eleven I cannot tell you which premolar I will want. If you take "
                    "that one and I need the other, I have lost a choice I cannot get "
                    "back."],
            ["Tomas", "So the asymmetry is the problem, not the tooth."],
            ["Mei", "The asymmetry is the whole problem. Patch it, keep it, and send her "
                    "to me."],
            ["Tomas", "How long do you need the patch to last?"],
            ["Mei", "Fourteen months. I will see her in nine and decide in twelve."],
            ["Tomas", "Fourteen months I can do, with a glass ionomer rather than "
                      "anything ambitious."],
            ["Mei", "That is all I need. And tell her nothing is coming out this year."],
            ["Tomas", "She will be relieved. May I put in the referral that you advised "
                      "retention?"],
            ["Mei", "Put it in, and copy me your filling note so I know what is in "
                    "there."],
            ["Tomas", "Thank you. That saved me a decision I would have regretted."],
        ],
        "comp": [
            "How does Dr Novak open the call, and what does he ask for?",
            "What does the orthodontist say before he has finished explaining?",
            "What reasons had he had for wanting to extract?",
            "What is the orthodontist's reason for refusing, and what does she say the "
            "real problem is?",
            "What specific requirement does she give, with dates?",
            "What does she ask him to send her, and why?",
        ],
        "phrases": "Can I borrow three minutes of opinion? · You are asking me whether to "
                   "wait. · Can I tell you why I hesitated? · That is a good reason and "
                   "it is still wrong. · I have lost a choice I cannot get back. · That "
                   "is all I need.",
        "role": "In pairs, back to back. One asks a specialist whether to proceed, having "
                "already decided; the specialist says no in the first thirty seconds. The "
                "asker must state the hesitation once, hear the reasoning without "
                "arguing, extract a concrete requirement with a timescale, and change the "
                "plan. Continuing to argue after the explanation ends the attempt.",
        "key": [
            "By name and practice, asking to borrow three minutes of opinion, then "
            "identifying the patient and the finding.",
            "That he is asking whether to wait — and then simply 'wait, do not take it'.",
            "The tooth is the most broken down and in the most useful position; the "
            "filling may not last two years, and the child is frightened, so he did not "
            "want to spend her goodwill on a tooth that might be removed anyway.",
            "At eleven she cannot yet say which premolar she will want; removing the "
            "wrong one destroys a choice that cannot be recovered. The real problem is "
            "the asymmetry, not the tooth.",
            "The patch must last fourteen months; she will review at nine months and "
            "decide at twelve.",
            "A copy of the filling note, so she knows what material is in the tooth when "
            "she plans treatment.",
        ],
    },
]
