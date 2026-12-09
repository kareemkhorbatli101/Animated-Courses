# -*- coding: utf-8 -*-
"""Scenario 12 — When something goes wrong."""

TITLE = ("Alder Street Dental Centre — When Something Goes Wrong: "
         "Telling Her First, Stopping a Colleague, and the Question About Money")
COURSE = "English for Dentists · Level 3 · Scenario 12 of 12"
STRAP = ("CEFR A2+ · sorry with no but in it · stop, the chart says upper right · the "
         "refund question answered first · three study cases, conversation only")

TEACHER_NOTE = [
    ("What this pack is for.",
     "The last scenario of the course, and the one that decides whether a "
     "practice is sued. These three cases are disclosure to a patient, "
     "interruption of a colleague, and the money conversation that follows."),
    ("Who speaks.",
     "Case 1 is a dentist telling a patient before she asks. Case 2 is a nurse "
     "stopping a dentist mid-procedure — junior to senior, in front of a patient. "
     "Case 3 is the practice manager answering a refund demand."),
    ("The language target.",
     "'I am sorry' with a full stop after it and no 'but'. The three sentences: "
     "sorry, what happened, what I am doing now. 'Stop' as one word and never a "
     "question. And answering the money in the first sentence."),
    ("The word 'but'.",
     "'I am sorry, but the laboratory let us down' is not an apology; 'but' "
     "cancels everything in front of it. Learners should hear both versions aloud "
     "and feel the difference."),
    ("Case 2 and hierarchy.",
     "A nurse must be able to stop a dentist in one word, and the dentist's reply "
     "must be hands away before it is a question. Both halves are trained here, "
     "and both are assessable."),
    ("Case 3 and sequence.",
     "The money is answered in the first sentence and the clinical explanation "
     "comes second. Learners instinctively do it the other way round, which reads "
     "as evasion however true it is."),
    ("What to listen for.",
     "Any 'sorry, but'. Any name in a near-miss report. Any learner in Case 2 who "
     "asks 'why?' before moving their hands. Any learner in Case 3 who explains "
     "before answering."),
]

CONVS = [
    {
        "n": "Case 1",
        "title": "I am going to tell you before you ask",
        "who": "Dr Yusra Demir with Mrs Rosalind Enwright, whose crown fitted in June "
               "came away on Saturday. She is sitting upright with her coat on and the "
               "chair has not moved.",
        "lines": [
            ["Yusra", "Keep your coat on a moment. I want to tell you something before "
                      "you ask me."],
            ["Rosalind", "That is not a sentence anybody enjoys hearing."],
            ["Yusra", "No. I am sorry. The crown I fitted in June has come away, and it "
                      "has come away far too early."],
            ["Rosalind", "It came off on Saturday. Into my hand, in a restaurant."],
            ["Yusra", "There is nothing to pay today, and nothing to pay for the new "
                      "one."],
            ["Rosalind", "I have spent four days working out what it would cost me."],
            ["Yusra", "I know. That is precisely why I said it second and not last."],
            ["Rosalind", "So why did it come off? Did you do something wrong?"],
            ["Yusra", "I am not going to guess at you. I will tell you what I know, and "
                      "then what I do not."],
            ["Rosalind", "Go on."],
            ["Yusra", "What I know is that there was less tooth under it than the June "
                      "picture suggested, and I prepared it slightly short at the back."],
            ["Rosalind", "And what you do not know."],
            ["Yusra", "Whether I should have seen that in June. I cannot be the person "
                      "who judges that about myself."],
            ["Rosalind", "So who does?"],
            ["Yusra", "I have asked Dr Novak to look at the June radiographs this week "
                      "and tell me straight."],
            ["Rosalind", "You are allowed to do that? Ask a colleague to check you?"],
            ["Yusra", "I am expected to. And if he tells me I missed it, I will "
                      "telephone you on Friday and say so."],
            ["Rosalind", "And if you did miss it, does the money change?"],
            ["Yusra", "No. The answer about money was already no, and it stays no "
                      "whatever he finds."],
            ["Rosalind", "I had assumed I would have to fight you."],
            ["Yusra", "Most people do. That is why most complaints go somewhere else "
                      "instead of to me."],
            ["Rosalind", "Then take the coat."],
        ],
        "comp": [
            "Who speaks first, and what has not yet happened to the chair?",
            "Which sentence contains the money, and why in that position?",
            "What had the patient been doing for four days?",
            "What does Dr Demir separate, and what does she say she cannot judge?",
            "Who is checking her, and what will she do if she is found at fault?",
            "What does the money answer depend on?",
        ],
        "phrases": "I want to tell you something before you ask me. · I am sorry. (full "
                   "stop) · There is nothing to pay today. · I am not going to guess at "
                   "you. · I cannot be the person who judges that about myself. · It "
                   "stays no whatever he finds.",
        "role": "In pairs. The patient's work has failed early and she is still standing "
                "in her coat. The dentist must speak first: sorry with a full stop, then "
                "the money, then what is known, then what is not known. Name who is "
                "reviewing the case and the day you will telephone. State that the money "
                "does not depend on the verdict. Any 'sorry, but' ends the attempt.",
        "key": [
            "The dentist speaks first, before the patient can ask; the chair has not "
            "been reclined and the patient still has her coat on.",
            "The third thing she says, immediately after the apology — so that the "
            "patient is not negotiating with worry while she listens.",
            "Working out what the replacement would cost her.",
            "What she knows from what she does not know. She says she cannot be the one "
            "to judge whether she should have seen the problem in June.",
            "Dr Novak, who will review the June radiographs that week. If he finds she "
            "missed it, she will telephone the patient on Friday and say so.",
            "Nothing — it was already no, and it stays no whatever the review finds.",
        ],
    },
    {
        "n": "Case 2",
        "title": "Stop. The chart says upper right",
        "who": "Grace Mutale (lead dental nurse) and Dr Tomas Novak in surgery two. The "
               "patient, Mrs Heather Quill, is numb and awake, and the handpiece is "
               "already in his hand.",
        "lines": [
            ["Grace", "Stop."],
            ["Tomas", "Hands away. What is it?"],
            ["Grace", "The chart says upper right. You are at the upper left."],
            ["Tomas", "Say it again, slowly."],
            ["Grace", "Chart, upper right, first molar. Your bur is on her left side."],
            ["Tomas", "She is numb on the left. I anaesthetised the left."],
            ["Grace", "I know. That is why I said it now and not in three minutes."],
            ["Tomas", "Mrs Quill, nothing has been cut. Grace has stopped me and she was "
                      "right to."],
            ["Heather", "Something is wrong?"],
            ["Tomas", "Something was about to be. Give me the chart, Grace."],
            ["Grace", "Here. And here is Dr Demir's note from six weeks ago."],
            ["Tomas", "Upper right first molar, written in words. So the diagnosis was "
                      "never wrong."],
            ["Grace", "No. The appointment was typed as U L instead of U R. Two letters."],
            ["Tomas", "And I read the appointment rather than the note. That is mine to "
                      "own."],
            ["Grace", "It is partly mine. I laid the tray out from the same line."],
            ["Tomas", "Then we both write it up. Mrs Quill, I am going to explain all of "
                      "this to you properly, and then I am going to ask your permission "
                      "to carry on."],
            ["Heather", "You are telling me, even though nothing happened?"],
            ["Tomas", "Even though nothing happened. You are numb on a side that did not "
                      "need it, and you would have worked that out by lunchtime anyway."],
            ["Heather", "And the right one? Can you still do it today?"],
            ["Tomas", "I can, and there will be no charge for the second injection."],
            ["Grace", "Shall I put the near miss in the book?"],
            ["Tomas", "Please. Date, the two teeth, the room, and no name — not yours "
                      "and not mine."],
            ["Grace", "No names."],
            ["Tomas", "And from today we both read the tooth out loud before the chair "
                      "goes back. Both of us saying it — not me saying it and you "
                      "nodding."],
        ],
        "comp": [
            "What is the first word, and what does Dr Novak do before asking why?",
            "What does he ask Grace to do with her warning, and why is that useful?",
            "Where did the error occur, and where did it not?",
            "How do the two of them divide responsibility?",
            "Why is the patient told although nothing was done to her?",
            "What goes in the near-miss book, and what is changed from that day?",
        ],
        "phrases": "Stop. · Hands away. What is it? · Say it again, slowly. · That is "
                   "mine to own. · Date, the two teeth, the room, and no name. · Both of "
                   "us saying it — not me saying it and you nodding.",
        "role": "In threes: a nurse, a dentist and an awake patient. The nurse must stop "
                "the dentist with one word and no explanation. The dentist must move his "
                "hands before asking anything, ask for the warning again slowly, own "
                "only his own share, inform the patient although nothing happened, and "
                "specify a one-line report with no names. Asking 'why?' before moving "
                "the hands ends the attempt.",
        "key": [
            "'Stop.' He takes his hands away from the mouth before asking what the "
            "matter is.",
            "Repeat it slowly. It forces a clear second statement rather than an "
            "argument, and lets him check he heard the tooth correctly.",
            "In typing the appointment as U L instead of U R. The original diagnosis, "
            "written out in words six weeks earlier, was correct.",
            "He owns having read the appointment rather than the note; she owns having "
            "laid out the tray from the same wrong line.",
            "Because she is numb on a side that did not need anaesthetic and would have "
            "worked it out herself by lunchtime.",
            "The date, the two teeth and the room, with no names at all. From that day "
            "both of them read the tooth aloud before the chair is reclined.",
        ],
    },
    {
        "n": "Case 3",
        "title": "Am I getting my money back?",
        "who": "Imelda Byrne (practice manager) with Mr Festus Oyelaran, whose crown "
               "failed five months after fitting. He has come in without an appointment "
               "and has not sat down.",
        "lines": [
            ["Festus", "I will come straight to it. Am I getting my money back?"],
            ["Imelda", "You are not paying anything again, and I will explain why."],
            ["Festus", "That is not what I came in expecting."],
            ["Imelda", "No. Most people expect an argument. Our guarantee on a crown is "
                       "twelve months."],
            ["Festus", "Mine was fitted in July."],
            ["Imelda", "Five months ago, so you are well inside it. There was never a "
                       "question."],
            ["Festus", "Then why did nobody say that when I telephoned on Saturday?"],
            ["Imelda", "They should have. The person on the telephone did not know the "
                       "number and did not want to guess at it."],
            ["Festus", "So I have spent four days thinking it was six hundred pounds."],
            ["Imelda", "I am sorry. Those four days are our fault, separately from the "
                       "crown."],
            ["Festus", "You are counting them as two different things."],
            ["Imelda", "They are two different things. One is a crown that failed. The "
                       "other is four days you should never have had."],
            ["Festus", "And what happens about the second one?"],
            ["Imelda", "The guarantee period goes on the card at reception and into the "
                       "telephone script, by Friday."],
            ["Festus", "That helps the next person, not me."],
            ["Imelda", "It does. For you, there is nothing to pay and Dr Demir will see "
                       "you on Thursday at half past two."],
            ["Festus", "And if the new one fails in March?"],
            ["Imelda", "Then the twelve months runs from the new crown, not from July. "
                       "Let me write that down for you now."],
            ["Festus", "Put it in writing and I have no complaint."],
            ["Imelda", "That is exactly why I am writing it."],
            ["Festus", "Can I ask you something? Why did you answer the money first?"],
            ["Imelda", "Because you were not going to hear a single word about the "
                       "dentistry until you knew."],
            ["Festus", "That is true. I was not listening to anything else."],
            ["Imelda", "Nobody is. That is the whole lesson."],
        ],
        "comp": [
            "What is the patient's first sentence, and what is Imelda's?",
            "How long is the guarantee, and how old was the crown?",
            "Why had nobody told him on Saturday?",
            "Which two faults does Imelda count separately?",
            "What is being changed at the practice, and by when?",
            "What reason does she give for answering the money first?",
        ],
        "phrases": "You are not paying anything again, and I will explain why. · Our "
                   "guarantee is twelve months. · You are well inside it. · Separately "
                   "from the crown. · Let me write that down for you now. · You were not "
                   "going to hear a word until you knew.",
        "role": "In pairs. The patient opens with a demand for a refund and is braced "
                "for a fight. The manager must answer the money in the first sentence "
                "and give the reason in the second, quote the guarantee period from "
                "memory, count the failed work and the days of worry as two separate "
                "faults, fix the second with a dated change, and put the restarted "
                "guarantee in writing. Explaining before answering ends the attempt.",
        "key": [
            "'Am I getting my money back?' — answered with 'you are not paying anything "
            "again, and I will explain why.'",
            "Twelve months; the crown was five months old, so well inside it.",
            "The person answering the telephone did not know the guarantee period and "
            "did not want to guess.",
            "The crown that failed, and the four days he spent believing he owed six "
            "hundred pounds.",
            "The guarantee period goes onto the reception card and into the telephone "
            "script, by Friday.",
            "Because he would not have heard anything about the dentistry until he knew "
            "the answer about money.",
        ],
    },
]
