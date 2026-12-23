# -*- coding: utf-8 -*-
"""Book 2 Companion — Unit 5: Shipping In and Clearing Customs."""

META = {
    "number": "Unit 5",
    "title": "Shipping In and Clearing Customs",
    "course": ("Al-Hasan International — Student Book 2 Companion  ·  "
               "Lower B1 (CEFR A2+/B1)"),
    "sb2": "Companion to Student Book 2, Unit 5: Shipping In and Clearing "
           "Customs",
    "header": ("Grammar: the passive — present simple and past simple · "
               "by + agent   ·   Function: Logistics"),
    "themes": ["At the port", "Customs papers", "Describing a process"],
    "objectives": [
        "Say how goods are shipped and cleared",
        "Use the passive to describe a process",
        "Read shipping and customs papers",
        "Write a clearance update",
    ],
    "opener": [
        "Look at the picture. What is written on the door of a container?",
        "Who opens a container first where you work?",
        "How long does clearance take in your experience?",
    ],
    "figures": [
        "A container door: the number, the seal, the weight, the line.",
        "The papers that travel with goods, and the one that does not.",
    ],
}

STORY = [
    "Two containers arrived at Lattakia on the same ship. They held the same "
    "goods, from the same supplier, on the same bill of lading. One was "
    "cleared in three days. The other took nine.",

    "Mr. Samir read both files twice, and then a third time. The invoices "
    "matched. The weights matched to the kilogram. The packing lists said "
    "the same thing, word for word, down to the last bag. He could find "
    "nothing at all in the papers.",

    "Then he looked at the bottom of the second packing list. It was signed "
    "by the factory manager. It was not stamped. The first list carried a "
    "stamp in blue ink. Nobody at the port looked at that one twice.",

    "A signature is a person. A stamp is a company. At the gate, the clerk is "
    "not allowed to decide whether a person speaks for a company. That is "
    "not his job, and it was never meant to be. He is only allowed to check "
    "whether the stamp is there. It was not there.",

    "So the second container was moved to the inspection bay. It was opened. "
    "The bags were counted by hand, all six hundred and forty of them. "
    "Everything inside was exactly as the list said. Not one carton was "
    "wrong. Six days were spent proving a thing that was already true.",

    "Mr. Samir wrote one line on the wall of the Komosh office, and it is "
    "still there. The stamp is checked at the gate. It is checked by "
    "somebody who will not telephone you about it.",
]

READING = [
    "Open any customs procedure in any country. You will notice something "
    "strange about the language. Almost nobody is named in it. Goods are "
    "inspected. Papers are submitted. Containers are released. The sentences "
    "have no people in them at all.",

    "This is not bad writing. It is the point. A procedure describes what "
    "must happen, not who happens to be on duty. The clerk at the gate may "
    "change three times in a year. The step does not change with him.",

    "Follow one container. It is loaded at the factory and sealed. The seal "
    "number is written on the bill of lading. The container is lifted onto a "
    "ship, and nobody records the name of the crane driver.",

    "At Lattakia it is discharged. The papers are submitted to customs. The "
    "declaration is checked against the bill of lading. Six fields must "
    "match, and they are always the same six. The consignee. The container "
    "number. The seal. The weight. The number of packages. The "
    "description.",

    "If the six fields match, duty is calculated and paid. The container is "
    "then released, and a release note is issued. If one field does not "
    "match, the container is stopped. It is moved to the inspection bay, and "
    "there it waits.",

    "Demurrage begins when the free days end. The shipping line charges for "
    "every day its container is held. It does not matter who is holding it, "
    "or why. Demurrage is not a fine. It is rent, and it is charged by the "
    "day.",

    "At the end the goods are trucked to the depot. They are counted at the "
    "gate, and the count is recorded. Only at that last step does a name "
    "appear again, because somebody signs.",

    "Read the whole process back and you see the design. The steps belong to "
    "the system. Only the counting belongs to a person. That is why the last "
    "step is the one that goes wrong. It is also why it is the only one "
    "with a name on it. The two facts are the same fact.",
]

CASE = [
    "A consignment of valves was shipped from Istanbul to Lattakia. The free "
    "days were seven. The papers were submitted on day two. For three days "
    "everything looked completely ordinary.",

    "On day four the container was stopped. The description on the "
    "declaration said industrial valves. The description on the bill of "
    "lading said brass fittings. Both descriptions were true, and they were "
    "written by two different people in two different offices.",

    "Mr. Samir was told on day five. He was told by telephone, by somebody "
    "who was doing him a favour. He was not told by the system. The system "
    "does not telephone anybody, and it never will. The container sat in the "
    "bay for six more days.",

    "Demurrage was charged for six days. The amount was not large. The time "
    "was. A site in Hama waited eleven days for valves. Nothing was ever "
    "wrong with those valves.",

    "The repair had nothing to do with customs. Komosh now copies the "
    "description from the bill of lading into the declaration. It is copied "
    "word for word, even when a better description exists. A better "
    "description is worth nothing here. A matching one is worth eleven "
    "days.",
]

CONV1 = [
    ("Mr. Samir", "Good morning. I am calling about container TGHU "
                  "4471930."),
    ("Agent", "One moment. Yes. It was stopped at the gate on Tuesday."),
    ("Mr. Samir", "Stopped for what reason?"),
    ("Agent", "The description does not match. It was flagged by the "
              "system, not by an officer."),
    ("Mr. Samir", "Which description?"),
    ("Agent", "The one on the declaration. It says industrial valves."),
    ("Mr. Samir", "And on the bill of lading?"),
    ("Agent", "Brass fittings. They are not the same words, so the file was "
              "held."),
    ("Mr. Samir", "Was the container opened?"),
    ("Agent", "It was moved to the inspection bay on Wednesday. It has not "
              "been opened yet."),
    ("Mr. Samir", "Can it be corrected without an inspection?"),
    ("Agent", "An amendment can be submitted. It is reviewed in about two "
              "days."),
    ("Mr. Samir", "Two working days, or two days?"),
    ("Agent", "Working days. Nothing is reviewed at the weekend."),
    ("Mr. Samir", "And the free days?"),
    ("Agent", "They ended yesterday. Demurrage is being charged from "
              "today."),
    ("Mr. Samir", "By the line, or by the port?"),
    ("Agent", "By the line. The port charges separately for the bay."),
    ("Mr. Samir", "Submit the amendment this morning. Send me the reference "
                  "when it is filed."),
]

FOCUS = [
    ("Officer", "Five steps. Learn them in order and you will never be "
                "lost."),
    ("New colleague", "What is step one?"),
    ("Officer", "The papers are submitted. Usually by the clearing agent, "
                "sometimes by the importer."),
    ("New colleague", "And step two?"),
    ("Officer", "The declaration is checked against the bill of lading. Six "
                "fields must match."),
    ("New colleague", "What happens if one does not?"),
    ("Officer", "The file is held. That is not step three. That is outside "
                "the five steps."),
    ("New colleague", "So step three is for the ones that match."),
    ("Officer", "Step three is the duty. It is calculated and it is paid. "
                "Nothing moves before it is paid."),
    ("New colleague", "Step four?"),
    ("Officer", "The container is released and a release note is issued."),
    ("New colleague", "And step five is the truck."),
    ("Officer", "Step five is the gate. The goods are counted and the count "
                "is recorded. Notice something about all five steps."),
    ("New colleague", "Nobody is named in any of them."),
    ("Officer", "Good. That is the whole idea. The steps do not care who is "
                "working today."),
]

DOCROWS = [
    ("Field", "Bill of lading", "Customs declaration", "Match?"),
    ("Consignee", "Al-Hasan Holding Group", "Al-Hasan Holding Group", "yes"),
    ("Container number", "TGHU 4471930", "TGHU 4471930", "yes"),
    ("Seal number", "SY-884120", "SY-884120", "yes"),
    ("Gross weight", "21,480 kg", "21,480 kg", "yes"),
    ("Packages", "640 cartons", "640 cartons", "yes"),
    ("Description", "brass fittings", "industrial valves", "NO"),
    ("Port of discharge", "Lattakia", "Lattakia", "yes"),
    ("Free days", "7, from 12 May", "Demurrage from", "19 May"),
]

MODEL = [
    "Dear Mr. Haitham,",
    "This is the position on container TGHU 4471930 at close of business "
    "today.",
    "The papers were submitted on 14 May. The file was held on 16 May, "
    "because the description on the declaration does not match the bill of "
    "lading. The container was moved to the inspection bay on 17 May. It has "
    "not been opened.",
    "An amendment is being reviewed now. It was filed this morning, "
    "reference AM-7741.",
    "The container will be released on Thursday if the amendment is "
    "accepted. I will telephone you the same hour.",
    "Kind regards,",
    "Mr. Samir · Clearance, Komosh · Al-Hasan Holding Group",
]

SECTIONS = [
    # ------------------------------------------------------- Lesson 1
    {"head": "Lesson 1 · Vocabulary",
     "intro": ("In this lesson you learn the words of the port and the "
               "papers that travel with goods."),
     "blocks": [
         ("words", "Topic-Specific", [
             ("a bill of lading", "the shipping company's document of what "
                                  "it carries"),
             ("a packing list", "a list of what is inside, carton by "
                                "carton"),
             ("clearance", "getting goods through customs"),
             ("a duty", "the tax paid when goods enter a country"),
             ("an inspection", "an official opening and checking"),
             ("a consignment", "one batch of goods travelling together"),
             ("to discharge", "to take goods off a ship"),
             ("demurrage", "the daily charge for holding a container too "
                           "long"),
         ]),
         ("pairs", "Al-Hasan Connection", [
             ("What is on a container door",
              "the container number · the seal number · the tare weight · "
              "the maximum weight · the shipping line"),
             ("The papers that travel with goods",
              "the bill of lading · the commercial invoice · the packing "
              "list · the certificate of origin · the release note"),
         ]),
         ("words", "Academic language", [
             ("a process", "steps that happen in a fixed order"),
             ("to submit", "to hand in officially"),
             ("to release", "to let goods go"),
         ]),
     ],
     "ex": [
         {"r": ("A. Match each word (1–7) with its meaning (a–h). There is "
                "one meaning you do not need. (0 is done for you.)"),
          "start": 0,
          "left": ["a bill of lading  (c)", "a packing list  ____",
                   "clearance  ____", "a duty  ____", "an inspection  ____",
                   "a consignment  ____", "to discharge  ____",
                   "demurrage  ____"],
          "right": ["a. the tax paid when goods enter a country",
                    "b. a list of what is inside, carton by carton",
                    "c. the shipping company's document of what it carries",
                    "d. one batch of goods travelling together",
                    "e. getting goods through customs",
                    "f. an official opening and checking",
                    "g. the daily charge for holding a container too long",
                    "h. to take goods off a ship"],
          "k": "1 b · 2 e · 3 a · 4 f · 5 d · 6 h · 7 g."},
         {"r": ("B. Complete the sentences with the words in the word bank. "
                "(0 is done for you.)"),
          "bank": ("bill of lading · packing list · clearance · duty · "
                   "inspection · discharged · demurrage"),
          "i": ["0.  The bill of lading carries the seal number.",
                "1.  The ____________ says what is in every carton.",
                "2.  ____________ took three days for the first container.",
                "3.  The ____________ is calculated before the goods are "
                "released.",
                "4.  The container was opened for an ____________ .",
                "5.  The ship was ____________ on Tuesday morning.",
                "6.  ____________ is charged for every day after the free "
                "days."],
          "k": ("1 packing list · 2 Clearance · 3 duty · 4 inspection · "
                "5 discharged · 6 Demurrage.")},
         {"r": "C. Match the paper (1–6) with what it proves (a–f).",
          "left": ["the bill of lading  ____", "the invoice  ____",
                   "the packing list  ____",
                   "the certificate of origin  ____",
                   "the release note  ____", "the delivery note  ____"],
          "right": ["a. what the goods cost",
                    "b. that customs has let the container go",
                    "c. what the shipping line is carrying, and under which "
                    "seal",
                    "d. which country the goods come from",
                    "e. what is inside, carton by carton",
                    "f. what arrived at the depot gate"],
          "k": "1 c · 2 a · 3 e · 4 d · 5 b · 6 f."},
         {"r": "D. Odd one out. Which word is different? Circle it.",
          "i": ["1.  duty · demurrage · freight · Lattakia",
                "2.  submitted · checked · released · telephoned",
                "3.  seal · container number · weight · salary",
                "4.  inspection · clearance · declaration · breakfast",
                "5.  by the line · by the port · by the officer · by "
                "Thursday"],
          "k": ("1 Lattakia (not a charge) · 2 telephoned (the others are "
                "steps in the process) · 3 salary · 4 breakfast · 5 by "
                "Thursday (time, not an agent).")},
         {"r": "E. Choose the best answer.",
          "i": ["1.  To take goods off a ship is to…   (a) discharge   "
                "(b) release",
                "2.  The daily charge for a held container is…   "
                "(a) duty   (b) demurrage",
                "3.  To hand in officially is to…   (a) submit   "
                "(b) inspect",
                "4.  One batch of goods travelling together is a…   "
                "(a) consignment   (b) process"],
          "k": "1 a · 2 b · 3 a · 4 a."},
         {"r": ("F. Classify. Write each one in the correct column. "
                "(0 is done for you.)"),
          "bank": ("the container number · the seal · the gross weight · "
                   "the duty · demurrage · the agent's fee · the packing "
                   "list · the certificate of origin"),
          "i": ["0.  the container number → ON THE DOOR"],
          "cols": ["ON THE DOOR", "A COST", "A PAPER"],
          "k": ("ON THE DOOR: the container number, the seal, the gross "
                "weight · A COST: the duty, demurrage, the agent's fee · "
                "A PAPER: the packing list, the certificate of origin.")},
         {"r": "G. Match the two halves (1–6 with a–f).",
          "left": ["a bill of  ____", "a packing  ____",
                   "an inspection  ____", "a release  ____",
                   "the free  ____", "a certificate of  ____"],
          "right": ["a. bay", "b. note", "c. lading", "d. origin",
                    "e. days", "f. list"],
          "k": "1 c · 2 f · 3 a · 4 b · 5 e · 6 d."},
         {"r": "H. Complete the paragraph with the words in the box.",
          "bank": ("discharged · submitted · checked · duty · released · "
                   "inspection · demurrage · counted"),
          "text": ("The ship is (1)____________ at Lattakia. The papers are "
                   "(2)____________ to customs. The declaration is "
                   "(3)____________ against the bill of lading. If the "
                   "fields match, the (4)____________ is calculated and "
                   "paid, and the container is (5)____________ . If one "
                   "field does not match, the container is held for an "
                   "(6)____________ , and (7)____________ is charged after "
                   "the free days. At the depot the goods are "
                   "(8)____________ at the gate."),
          "k": ("1 discharged · 2 submitted · 3 checked · 4 duty · "
                "5 released · 6 inspection · 7 demurrage · 8 counted.")},
         {"r": "I. Discuss. Talk in pairs or as a class.",
          "i": ["1.  Six fields must match. Which one do you think goes "
                "wrong most, and why?",
                "2.  Demurrage is rent, not a fine. Does that make it "
                "fairer?",
                "3.  Should the shipping line care why a container is "
                "held?"],
          "k": ("Discussion. In 2, rent is owed whoever is at fault, which "
                "is exactly why it is paid without argument.")},
         {"r": "J. Ask your classmates. Ask three people. Write their "
               "answers.",
          "i": ["1.  Have you ever been to a port or a customs office?",
                "2.  Which paper in your work causes the most trouble?",
                "3.  How many free days do your containers get?"],
          "k": "Each learner reports one answer back to the class."},
     ]},

    # ------------------------------------------------------- Lesson 2
    {"head": "Lesson 2 · The Story",
     "blocks": [
         ("title", "Two containers, one form"),
         ("lead", "Two containers, the same goods, and six days between "
                  "them. Read what happened. Then answer the questions."),
         ("prose", STORY),
     ],
     "ex": [
         {"r": ("A. Comprehension. Answer in your own words. "
                "(0 is done for you.)"),
          "i": ["0.  Where did the containers arrive?   (Lattakia)",
                "1.  How long did each container take?",
                "2.  What three things matched in both files?",
                "3.  What was different about the second packing list?",
                "4.  What is the difference between a signature and a "
                "stamp?",
                "5.  What is the clerk at the gate allowed to do, and not "
                "allowed to do?",
                "6.  What did the inspection find?"],
          "k": ["Three days and nine days.",
                "The invoices, the weights and the packing lists.",
                "It was signed by the factory manager but not stamped.",
                "A signature is a person. A stamp is a company.",
                "He is only allowed to check whether the stamp is there. He "
                "is not allowed to decide whether a person speaks for a "
                "company.",
                "Everything inside was exactly as the list said."]},
         {"r": "B. True or False? Write T or F. (0 is done for you.)",
          "i": ["0.  The two containers came on different ships.   (F)",
                "1.  The packing lists said different things.   ____",
                "2.  The second list had no stamp.   ____",
                "3.  The first list was stamped in blue ink.   ____",
                "4.  The second container was opened.   ____",
                "5.  Something inside was wrong.   ____",
                "6.  Mr. Samir wrote one line on the office wall.   ____"],
          "k": "1 F · 2 T · 3 T · 4 T · 5 F · 6 T."},
         {"r": ("C. Find the words. Find a word or phrase in the text that "
                "means: (0 is done for you.)"),
          "i": ["0.  exactly the same, in every word → (word for word)",
                "1.  a mark made by a rubber block and ink → a s________",
                "2.  the coloured liquid in a pen → i____________",
                "3.  the part of a port where goods are examined → the "
                "i____________ bay",
                "4.  to show that something is true → to p____________"],
          "k": "1 stamp · 2 ink · 3 inspection · 4 prove."},
         {"r": "D. Over to you. Answer about yourself.",
          "i": ["1.  Does your company use a stamp, or only signatures?",
                "2.  Have you ever lost days over a small piece of paper?",
                "3.  What is written on the wall of your office?"],
          "k": "Learners' own answers."},
         {"r": "E. Discuss. Talk in pairs or as a class.",
          "i": ["1.  Six days were spent proving something already true. Was "
                "that wasted time?",
                "2.  The clerk followed the rule exactly. Was he right?",
                "3.  Mr. Samir's line ends with “somebody who will not "
                "telephone you”. Why is that the important half?"],
          "k": ("Discussion. In 3, because a rule you will be warned about "
                "is a rule you can forget.")},
         {"r": "F. Ask your classmates. Ask three people. Write their "
               "answers.",
          "i": ["1.  Who checks your papers before they leave the office?",
                "2.  Has a rule ever cost you time but saved somebody "
                "else's?",
                "3.  What would you write on the wall of your office?"],
          "k": "Each learner reports one answer back to the class."},
     ]},

    # ------------------------------------------------------- Lesson 3
    {"head": "Lesson 3 · Grammar — the passive",
     "blocks": [
         ("figure", "The thing first, the person nowhere."),
         ("note", "In the PASSIVE we put the thing first and we do not say "
                  "who did it. The container is inspected. The papers are "
                  "submitted. We use the passive when the person does not "
                  "matter, or when we do not know, or when everybody knows "
                  "already."),
         ("figure", "Present simple passive."),
         ("note", "am / is / are + past participle. The duty is calculated. "
                  "The goods are counted. The ship is discharged. Notice "
                  "that the verb agrees with the thing, not with anybody "
                  "else."),
         ("figure", "Past simple passive."),
         ("note", "was / were + past participle. The container was stopped. "
                  "The bags were counted. The papers were submitted on day "
                  "two. The form is the same; only be changes."),
         ("figure", "Adding the person back, with by."),
         ("note", "BY + AGENT names the person or thing only when it is "
                  "worth naming. It was flagged by the system, not by an "
                  "officer. Demurrage is charged by the line. If the agent "
                  "adds nothing, leave it out."),
         ("box", "Form",
          "present: am / is / are + past participle      ·      past: was / "
          "were + past participle      ·      negative: is not inspected · "
          "were not counted      ·      question: Was it opened?"),
         ("box", "Watch out!",
          "The past participle is not the past simple. Not: it was stop. "
          "Say: it was stopped. And do not add by somebody when nobody "
          "cares: say the papers are submitted, not the papers are submitted "
          "by a person."),
     ],
     "ex": [
         {"r": "A. Complete with IS or ARE. (0 is done for you.)",
          "i": ["0.  The declaration is checked against the bill of lading.",
                "1.  The papers ____________ submitted to customs.",
                "2.  The duty ____________ calculated before release.",
                "3.  The goods ____________ counted at the gate.",
                "4.  Demurrage ____________ charged by the day.",
                "5.  Six fields ____________ compared on every file."],
          "k": "1 are · 2 is · 3 are · 4 is · 5 are."},
         {"r": "B. Write the past participle.",
          "i": ["1.  stop → ____________", "2.  send → ____________",
                "3.  hold → ____________", "4.  pay → ____________",
                "5.  take → ____________", "6.  write → ____________"],
          "k": "1 stopped · 2 sent · 3 held · 4 paid · 5 taken · "
               "6 written."},
         {"r": "C. Complete with WAS or WERE.",
          "i": ["1.  The container ____________ stopped at the gate.",
                "2.  The bags ____________ counted by hand.",
                "3.  The papers ____________ submitted on day two.",
                "4.  Six days ____________ spent on an inspection."],
          "k": "1 was · 2 were · 3 were · 4 were."},
         {"r": "D. Make the sentence passive. (0 is done for you.)",
          "i": ["0.  Customs checks the declaration. → (The declaration is "
                "checked.)",
                "1.  The agent submits the papers. → ____________",
                "2.  They calculate the duty on Monday. → ____________",
                "3.  The gate man counted the bags. → ____________",
                "4.  Somebody stopped the container. → ____________"],
          "k": ("1 The papers are submitted. · 2 The duty is calculated on "
                "Monday. · 3 The bags were counted. · 4 The container was "
                "stopped.")},
         {"r": ("E. Add BY + agent only where it is worth adding. Write "
                "“leave out” if it is not."),
          "i": ["1.  It was flagged ____________ . (the system, not an "
                "officer)",
                "2.  Demurrage is charged ____________ . (the shipping "
                "line)",
                "3.  The papers are submitted ____________ . (a person)",
                "4.  The bags were counted ____________ . (hand)",
                "5.  The goods are counted ____________ . (somebody)"],
          "k": ("1 by the system · 2 by the line · 3 leave out · 4 by hand · "
                "5 leave out.")},
         {"r": "F. Make questions in the passive.",
          "i": ["1.  (?) the container / open → ____________",
                "2.  (?) when / the papers / submit → ____________",
                "3.  (?) the duty / pay / yet → ____________",
                "4.  (?) who / the file / hold / by → ____________"],
          "k": ("1 Was the container opened? · 2 When were the papers "
                "submitted? · 3 Has the duty been paid yet? (or: Is the duty "
                "paid?) · 4 Who was the file held by?")},
         {"r": ("G. Find and correct the mistake in each sentence. "
                "(0 is done for you.)"),
          "i": ["0.  The container was stop at the gate. → (The container "
                "was stopped at the gate.)",
                "1.  The papers is submitted every Monday. → ____________",
                "2.  The bags was counted by hand. → ____________",
                "3.  The duty calculated before release. → ____________",
                "4.  It was flagged from the system. → ____________"],
          "k": ("1 The papers are submitted every Monday. · 2 The bags were "
                "counted by hand. · 3 The duty is calculated before "
                "release. · 4 It was flagged by the system.")},
         {"r": "H. About you. Write two sentences in the passive.",
          "i": ["1.  One about a process at your work (present) → ________",
                "2.  One about something that happened (past) → __________"],
          "k": "Learners' own answers."},
         {"r": "I. Complete the process in the present passive.",
          "i": ["1.  The ship ____________ (discharge) at Lattakia.",
                "2.  The papers ____________ (submit) to customs.",
                "3.  Six fields ____________ (compare) on every file.",
                "4.  The duty ____________ (calculate) and ____________ "
                "(pay).",
                "5.  A release note ____________ (issue)."],
          "k": ("1 is discharged · 2 are submitted · 3 are compared · 4 is "
                "calculated / paid · 5 is issued.")},
         {"r": "J. Rewrite in the past passive.",
          "i": ["1.  The agent submits the papers. → ____________",
                "2.  Customs holds the file. → ____________",
                "3.  They move the container to the bay. → ____________",
                "4.  Somebody counts the bags by hand. → ____________"],
          "k": ("1 The papers were submitted. · 2 The file was held. · "
                "3 The container was moved to the bay. · 4 The bags were "
                "counted by hand.")},
         {"r": "K. Discuss. Talk in pairs or as a class.",
          "i": ["1.  The passive hides who did something. Is that honest?",
                "2.  When would you choose the passive on purpose at work?",
                "3.  “Mistakes were made.” What is wrong with that "
                "sentence?"],
          "k": ("Discussion. In 3, nothing grammatically — and everything "
                "else, because the agent that matters is exactly the one "
                "left out.")},
         {"r": ("L. Ask your classmates. Ask three people, using a passive "
                "in every question. Write their answers."),
          "i": ["1.  How are goods checked when they arrive at your work?",
                "2.  Were you ever told something important too late?",
                "3.  What is recorded at your gate, and by whom?"],
          "k": ("Check the questions, not only the answers: all three must "
                "use a passive.")},
     ]},

    # ------------------------------------------------------- Lesson 4
    {"head": "Lesson 4 · Everyday Conversation at Work",
     "blocks": [
         ("title", "Conversation 1 — It was stopped at the gate"),
         ("lead", "Mr. Samir telephones the clearing agent at the port. "
                  "Listen and read."),
         ("dialogue", CONV1),
     ],
     "ex": [
         {"r": ("A. Comprehension. Answer in your own words. "
                "(0 is done for you.)"),
          "i": ["0.  Which container is it?   (TGHU 4471930)",
                "1.  When was it stopped, and why?",
                "2.  Who or what flagged it?",
                "3.  What do the two descriptions say?",
                "4.  Has the container been opened?",
                "5.  How long does an amendment take, and on which days?",
                "6.  Who is charging demurrage, and who charges for the "
                "bay?"],
          "k": ["On Tuesday, because the description does not match.",
                "The system, not an officer.",
                "The declaration says industrial valves; the bill of lading "
                "says brass fittings.",
                "No. It was moved to the inspection bay but not opened.",
                "About two working days. Nothing is reviewed at the "
                "weekend.",
                "The shipping line charges demurrage; the port charges "
                "separately for the bay."]},
         {"r": "B. True or False? Write T or F.",
          "i": ["1.  An officer stopped the container.   ____",
                "2.  The container was opened on Wednesday.   ____",
                "3.  An amendment can be submitted.   ____",
                "4.  Amendments are reviewed at the weekend.   ____",
                "5.  The free days ended yesterday.   ____",
                "6.  Mr. Samir wants the reference number.   ____"],
          "k": "1 F (the system) · 2 F (moved, not opened) · 3 T · 4 F · "
               "5 T · 6 T."},
         {"r": ("C. Language focus. Find in the conversation: "
                "(0 is done for you.)"),
          "i": ["0.  one past passive   (It was stopped at the gate on "
                "Tuesday.)",
                "1.  two more past passives   → ____________",
                "2.  two present passives   → ____________",
                "3.  one passive with BY   → ____________",
                "4.  one passive question   → ____________",
                "5.  one passive with CAN   → ____________"],
          "k": ["It was moved to the inspection bay on Wednesday. / the file "
                "was held / It has not been opened yet.",
                "It is reviewed in about two days. / Nothing is reviewed at "
                "the weekend. / Demurrage is being charged from today.",
                "It was flagged by the system, not by an officer. / By the "
                "line.",
                "Was the container opened?",
                "Can it be corrected without an inspection? / An amendment "
                "can be submitted."]},
         {"r": ("D. Focused Listening. A customs officer describes the five "
                "steps. Listen and answer in your own words. Do not read the "
                "script first."),
          "i": ["1.  What is step one, and who usually does it?",
                "2.  What is checked at step two, and how many fields must "
                "match?",
                "3.  Why is a held file not step three?",
                "4.  What happens at step four?",
                "5.  What does the new colleague notice about all five "
                "steps?"],
          "k": ["The papers are submitted, usually by the clearing agent.",
                "The declaration against the bill of lading. Six fields.",
                "Because it is outside the five steps; the steps describe "
                "the normal case.",
                "The container is released and a release note is issued.",
                "Nobody is named in any of them."]},
         {"r": "E. Listen again and choose the best answer (A–D).",
          "i": ["1.  Step three is…   A the gate   B the duty   "
                "C the release   D the papers",
                "2.  Nothing moves before…   A the ship sails   "
                "B the duty is paid   C the bay is free   D Thursday",
                "3.  At step five the goods are…   A loaded   B inspected   "
                "C counted and recorded   D weighed",
                "4.  The officer says the steps do not care…   A about "
                "money   B who is working today   C about the weather   "
                "D about the line"],
          "k": "1 B · 2 B · 3 C · 4 B."},
         {"r": ("F. Pronunciation. Listen and repeat. In the passive, IS "
                "and ARE and WAS and WERE are weak. The stress goes on the "
                "participle."),
          "i": ["1.  The papers are subMITTed.  /ə/",
                "2.  The duty is calcuLATed.",
                "3.  It was STOPPED.  /wəz/",
                "4.  The bags were COUNTed.  /wə/",
                "5.  It has not been Opened.",
                "6.  Charged by the LINE."],
          "k": ("are is /ə/, was is /wəz/ and were is /wə/ when they are not "
                "stressed. The loud syllable is in the participle. In a "
                "short answer they become loud: Yes, it WAS.")},
         {"r": ("G. Role-play: the stopped container. Student A is the "
                "clearing agent. Student B is the importer. Swap after four "
                "minutes."),
          "i": ["Student B: ask what happened, when, and whether the "
                "container was opened.",
                "Student A: answer in the passive every time, and name an "
                "agent only once.",
                "Both: end with one action and one reference number."],
          "k": "Speaking task. Listen for was plus the participle, not the "
               "past simple."},
         {"r": "H. Your Role. Describe a process from YOUR work. Use the "
               "phrases.",
          "i": ["First the ____________ is ____________ .",
                "Then the ____________ are ____________ .",
                "If ____________ , the ____________ is held.",
                "Last, the ____________ is ____________ ."],
          "k": "Speaking task. Four passives, no names."},
         {"r": "I. Discuss. Talk in pairs or as a class.",
          "i": ["1.  The system flagged it, not an officer. Is that better "
                "or worse for Al-Hasan?",
                "2.  Both descriptions were true. Should truth not be "
                "enough?",
                "3.  Mr. Samir asks for the reference number before he hangs "
                "up. Why does that matter?"],
          "k": ("Discussion. In 1, a system cannot be persuaded, which is "
                "both the problem and the protection.")},
         {"r": "J. Ask your classmates. Ask three people. Write their "
               "answers.",
          "i": ["1.  Has anything of yours ever been held at a border?",
                "2.  Who tells you when something goes wrong: a person or a "
                "system?",
                "3.  Do you ask for a reference number, or trust the call?"],
          "k": "Each learner reports one answer back to the class."},
     ],
     "after": [("note", "The script for the Focused Listening is at the end "
                        "of the unit, Audio 2.")]},

    # ------------------------------------------------------- Lesson 5
    {"head": "Lesson 5 · Real-Life Reading",
     "blocks": [
         ("title", "Nobody's name on it"),
         ("lead", "Read why customs procedures have no people in them. Then "
                  "answer the questions."),
         ("prose", READING),
     ],
     "ex": [
         {"r": ("A. Comprehension. Answer in your own words. "
                "(0 is done for you.)"),
          "i": ["0.  What is strange about the language of a procedure?   "
                "(almost nobody is named in it)",
                "1.  Why is that not bad writing?",
                "2.  What happens to the container between the factory and "
                "the ship?",
                "3.  Which six fields must match?",
                "4.  What happens if one field does not match?",
                "5.  What is demurrage, and who charges it?",
                "6.  At which step does a name appear again, and why?"],
          "k": ["A procedure describes what must happen, not who is on duty "
                "today.",
                "It is loaded and sealed, the seal number goes on the bill "
                "of lading, and it is lifted onto the ship.",
                "The consignee, the container number, the seal, the weight, "
                "the number of packages and the description.",
                "The container is stopped and moved to the inspection bay.",
                "The daily charge for a held container, charged by the "
                "shipping line.",
                "At the gate, because somebody signs for the count."]},
         {"r": "B. Choose the best answer (A–D).",
          "i": ["1.  The clerk at the gate may change…   A never   "
                "B once   C three times a year   D every day",
                "2.  Nobody records the name of the…   A consignee   "
                "B crane driver   C officer   D agent",
                "3.  Demurrage is described as…   A a fine   B rent   "
                "C duty   D freight",
                "4.  The step that goes wrong is…   A the first   "
                "B the duty   C the last   D the seal",
                "5.  The steps belong to…   A the officer   B the system   "
                "C the line   D the depot"],
          "k": "1 C · 2 B · 3 B · 4 C · 5 B."},
         {"r": "C. Find a word or phrase in the text that means:",
          "i": ["1.  to close with a metal lock that cannot be reused → "
                "to s____________",
                "2.  the company or person the goods are sent to → "
                "the c____________",
                "3.  a box or bundle counted at customs → a p__________",
                "4.  to write something in a book or system → to "
                "r____________",
                "5.  the plan behind how something is built → the "
                "d____________"],
          "k": "1 seal · 2 consignee · 3 package · 4 record · 5 design."},
         {"r": "D. Complete the summary with ONE word in each gap.",
          "i": ["A procedure names almost (1)____________ . That is the "
                "(2)____________ : it describes what must happen, not who "
                "is on (3)____________ . The container is loaded and "
                "(4)____________ . At Lattakia it is (5)____________ , and "
                "the papers are submitted. Six (6)____________ must match. "
                "If they do, the duty is paid and the container is "
                "(7)____________ . At the depot the goods are "
                "(8)____________ , and only then does a name appear."],
          "k": ("1 nobody · 2 point · 3 duty · 4 sealed · 5 discharged · "
                "6 fields · 7 released · 8 counted.")},
         {"r": "E. True, False or NOT GIVEN. Write T, F or NG.",
          "i": ["1.  Procedures are written in the passive on purpose.   "
                "____",
                "2.  The crane driver's name is on the bill of lading.   ___",
                "3.  Demurrage begins when the free days end.   ____",
                "4.  Demurrage is charged only when the importer is at "
                "fault.   ____",
                "5.  Al-Hasan gets seven free days at Lattakia.   ____",
                "6.  The last step is the only one with a name on it.   ____"],
          "k": ("1 T · 2 F · 3 T · 4 F · 5 NG (not in this text) · 6 T.")},
         {"r": "F. Read the document and answer in your own words.",
          "i": ["1.  How many of the seven compared fields match?",
                "2.  Which field does not match, and what does each paper "
                "say?",
                "3.  What is the container number, and what is the seal "
                "number?",
                "4.  When does demurrage start?",
                "5.  Five fields are about numbers and one is about words. "
                "Which kind is harder to match, and why?"],
          "k": ["Six of the seven.",
                "The description: brass fittings on the bill of lading, "
                "industrial valves on the declaration.",
                "TGHU 4471930, and seal SY-884120.",
                "On 19 May, seven days after 12 May.",
                "Words, because two true descriptions of the same goods can "
                "use different words, and a number cannot."]},
         {"r": ("G. Listen and complete. Mr. Samir explains the stamp rule "
                "to a new clerk. Write the missing word."),
          "i": ["Mr. Samir: A signature is a (1)____________ . A stamp is a "
                "(2)____________ . At the gate, nobody is allowed to decide "
                "whether a person speaks for a (3)____________ . The stamp "
                "is (4)____________ , and that is all. If it is not there, "
                "the file is (5)____________ . You will not be "
                "(6)____________ about it. You will find out when the "
                "container does not (7)____________ . So check it before it "
                "(8)____________ the office."],
          "k": ("1 person · 2 company · 3 company · 4 checked · 5 held · "
                "6 telephoned · 7 move · 8 leaves.")},
         {"r": ("H. Practice. Write a process from YOUR work in five "
                "steps, all in the passive, naming nobody. Then read it to "
                "your partner, who must guess which step goes wrong most."),
          "i": ["Five steps, one line each.",
                "No names, and no by unless it changes the meaning.",
                "Then: which step has a person hiding in it?"],
          "k": "Writing and speaking task. The hidden person is the "
               "finding."},
         {"r": "I. Who do you ask? Answer with a name.",
          "i": ["1.  A container has been held at the gate.",
                "2.  You need to know what duty is payable on valves.",
                "3.  The goods have arrived at the depot and must be "
                "counted.",
                "4.  Demurrage has appeared on an invoice.",
                "5.  A packing list has no stamp on it."],
          "k": ("1 Mr. Samir · 2 Mr. Samir · 3 Ms. Dana · 4 Huda · "
                "5 Rami.")},
         {"r": "J. Discuss. Talk in pairs or as a class.",
          "i": ["1.  Is a process that names nobody fairer, or only easier "
                "to run?",
                "2.  The last step is the one with a name on it, and the one "
                "that goes wrong. Are those two facts connected?",
                "3.  Would you rather be judged by a system or by an "
                "officer?"],
          "k": ("Discussion. In 2, yes — a step with a name has judgement in "
                "it, and judgement is where errors live.")},
         {"r": "K. Ask your classmates. Ask three people. Write their "
               "answers.",
          "i": ["1.  Which step of your work has your name on it?",
                "2.  Is there a step nobody owns?",
                "3.  How would you describe your job without naming "
                "yourself?"],
          "k": "Each learner reports one answer back to the class."},
     ],
     "after": [
         ("title", "A bill of lading and a customs declaration"),
         ("lead", "The six fields that must match, side by side. Exercises "
                  "F and G above are about this table."),
         ("table", ["", "", "", ""], DOCROWS, [1.5, 1.9, 1.9, 0.9]),
     ]},

    # ------------------------------------------------------ Teamwork
    {"head": "Teamwork & Language Review",
     "blocks": [
         ("title", "The case: eleven days for valves that were never wrong"),
         ("prose", CASE),
     ],
     "ex": [
         {"r": "A. Read the case. Answer in your own words.",
          "i": ["1.  Where were the valves shipped from, and how many free "
                "days were there?",
                "2.  On which day was the container stopped, and why?",
                "3.  How was Mr. Samir told, and how was he not told?",
                "4.  How many days of demurrage were charged, and what was "
                "the bigger cost?",
                "5.  What does Komosh do differently now?"],
          "k": ["From Istanbul, with seven free days.",
                "On day four, because the two descriptions did not match.",
                "By telephone, by somebody doing him a favour. He was not "
                "told by the system.",
                "Six days. The bigger cost was time: a site in Hama waited "
                "eleven days.",
                "It copies the description from the bill of lading into the "
                "declaration, word for word."]},
         {"r": "B. Complete each sentence with ONE word from the text.",
          "i": ["1.  The papers were ____________ on day two.",
                "2.  Both descriptions were ____________ .",
                "3.  The system does not ____________ anybody.",
                "4.  A better description is worth ____________ .",
                "5.  A matching one is worth eleven ____________ ."],
          "k": "1 submitted · 2 true · 3 telephone · 4 nothing · 5 days."},
         {"r": "C. Find a word from the text that means: "
               "(0 is done for you.)",
          "i": ["0.  one batch of goods travelling together → "
                "(a consignment)",
                "1.  metal parts that join pipes → f____________",
                "2.  something done to help, without being owed → "
                "a f____________",
                "3.  normal, with nothing unusual → o____________",
                "4.  to mend a fault in a system → the r____________"],
          "k": "1 fittings · 2 favour · 3 ordinary · 4 repair."},
         {"r": ("D. Teamwork. In threes, put the eleven clearance steps in "
                "order. Two of them can be done at the same time, and one "
                "cannot be done at all until a payment arrives. Say which, "
                "and why."),
          "bank": ("submit the papers · pay the duty · compare the six "
                   "fields · discharge the ship · book the truck · issue the "
                   "release note · seal the container at the factory · count "
                   "at the depot gate · move to the inspection bay · file an "
                   "amendment · record the count"),
          "i": ["Write the eleven steps in one column.",
                "Mark the two that can run together.",
                "Mark the one that waits for money."],
          "k": ("Order: seal at the factory · discharge the ship · submit "
                "the papers · compare the six fields · (move to the bay and "
                "file an amendment, only if a field fails) · pay the duty · "
                "issue the release note · book the truck · count at the gate "
                "· record the count. Booking the truck can run alongside "
                "paying the duty. The release note cannot be issued until "
                "the duty is paid.")},
         {"r": "E. Vocabulary. Complete the sentence.",
          "i": ["1.  The tax paid when goods enter a country is the "
                "____________ .",
                "2.  To take goods off a ship is to ____________ .",
                "3.  The daily charge for a held container is "
                "____________ .",
                "4.  A list of what is inside, carton by carton, is a "
                "____________ .",
                "5.  To hand in officially is to ____________ ."],
          "k": ("1 duty · 2 discharge · 3 demurrage · 4 packing list · "
                "5 submit.")},
         {"r": "F. Grammar. Complete with the passive.",
          "i": ["1.  The papers ____________ (submit) to customs every "
                "morning.",
                "2.  The container ____________ (stop) at the gate on "
                "Tuesday.",
                "3.  The bags ____________ (count) by hand last week.",
                "4.  Nothing ____________ (review) at the weekend.",
                "5.  Demurrage ____________ (charge) by the line."],
          "k": ("1 are submitted · 2 was stopped · 3 were counted · 4 is "
                "reviewed · 5 is charged.")},
         {"r": "G. Reading. Read the short text and answer.",
          "i": ["The ship was discharged on 12 May. The papers were "
                "submitted on 14 May. The file was held on 16 May. The "
                "amendment was filed on 18 May and accepted on 20 May.",
                "1.  How many days between discharge and submission?",
                "2.  When was the file held?",
                "3.  How long did the amendment take to be accepted?",
                "4.  How many days passed from discharge to acceptance?"],
          "k": "1 Two. · 2 On 16 May. · 3 Two days. · 4 Eight."},
         {"r": "H. Listening. Listen and answer.",
          "i": ["1.  What does Ms. Dana want to know?",
                "2.  What was done to the container on Wednesday?",
                "3.  What has not been done yet?",
                "4.  What will be done tomorrow?"],
          "k": ("1 Whether the container will reach the depot this week. · "
                "2 It was moved to the inspection bay. · 3 It has not been "
                "opened, and the amendment has not been accepted. · 4 The "
                "amendment will be reviewed, and the truck will be booked "
                "for Thursday.")},
         {"r": ("I. Speaking. Work in pairs. Describe how something arrives "
                "at your workplace, in five passive sentences."),
          "i": ["Name nobody in the first four.",
                "Name somebody only in the fifth, and say why."],
          "k": "Speaking task."},
         {"r": "J. Writing. Write two passive sentences.",
          "i": ["1.  One in the present, about a process → ____________",
                "2.  One in the past, about one day → ____________"],
          "k": "Learners' own answers."},
         {"r": "K. Error correction. Find and correct one mistake in each "
               "sentence.",
          "i": ["1.  The container was stop at the gate. → ____________",
                "2.  The papers is submitted every Monday. → ____________",
                "3.  The bags was counted by hand. → ____________",
                "4.  It was flagged from the system. → ____________",
                "5.  The duty calculated before release. → ____________"],
          "k": ("1 was stopped · 2 The papers are submitted · 3 The bags "
                "were counted · 4 flagged by the system · 5 The duty is "
                "calculated before release.")},
         {"r": "L. Match the field (1–5) to what it describes (a–e).",
          "left": ["consignee  ____", "seal number  ____",
                   "gross weight  ____", "packages  ____",
                   "description  ____"],
          "right": ["a. how many cartons are inside",
                    "b. what the goods are, in words",
                    "c. who the goods are sent to",
                    "d. the lock on the container door",
                    "e. the total weight, container included"],
          "k": "1 c · 2 d · 3 e · 4 a · 5 b."},
         {"r": "M. Match the charge (1–4) to who makes it (a–d).",
          "left": ["the duty  ____", "demurrage  ____",
                   "the bay charge  ____", "the agent's fee  ____"],
          "right": ["a. the shipping line", "b. the clearing agent",
                    "c. customs", "d. the port"],
          "k": "1 c · 2 a · 3 d · 4 b."},
         {"r": "N. Can-Do check. Tick what you can do.",
          "i": ["____  I can say how goods are shipped and cleared.",
                "____  I can use the passive to describe a process.",
                "____  I can read shipping and customs papers.",
                "____  I can write a clearance update."],
          "k": "Self-check."},
         {"r": ("O. Think about it. A procedure is written in the passive "
                "because the steps must outlive the people doing them. The "
                "price of that is a system that cannot telephone you. "
                "Discuss."),
          "i": ["1.  Would you add names to your procedures, or keep them "
                "out?",
                "2.  Mr. Samir found out by a favour. Should a system owe "
                "you a warning?",
                "3.  Komosh now copies a worse description on purpose. Is "
                "that a good rule or a surrender?"],
          "k": ("Discussion. In 3, it is a good rule: matching is the thing "
                "being checked, and accuracy is checked elsewhere.")},
         {"r": "P. Ask your classmates. Ask three people. Write their "
               "answers.",
          "i": ["1.  Which system at your work never warns anybody?",
                "2.  Have you ever found out something important by a "
                "favour?",
                "3.  What would you copy word for word rather than "
                "improve?"],
          "k": "Each learner reports one answer back to the class."},
     ]},

    # ------------------------------------------------------- Lesson 6
    {"head": "Lesson 6 · Writing — a clearance update",
     "intro": ("This is the update Mr. Samir sent to the depot. Read it, "
               "then write your own."),
     "blocks": [("model", MODEL)],
     "ex": [
         {"r": "A. Answer about the update. (0 is done for you.)",
          "i": ["0.  Who is it to?   (Mr. Haitham, at the depot)",
                "1.  When were the papers submitted?",
                "2.  Why was the file held?",
                "3.  Where is the container now, and has it been opened?",
                "4.  What is happening with the amendment?",
                "5.  The update has three tenses in it: done, being done, "
                "will be done. Why that order?"],
          "k": ["On 14 May.",
                "Because the description on the declaration does not match "
                "the bill of lading.",
                "In the inspection bay since 17 May. It has not been "
                "opened.",
                "It was filed this morning, reference AM-7741, and it is "
                "being reviewed now.",
                "Because the reader wants the past for the record, the "
                "present for reassurance, and the future for a date."]},
         {"r": "B. Put the update in order (1–6).",
          "i": ["____  An amendment is being reviewed now.",
                "____  Dear Mr. Haitham,",
                "____  The container will be released on Thursday.",
                "____  The papers were submitted on 14 May.",
                "____  Kind regards,",
                "____  This is the position at close of business today."],
          "k": ("Dear Mr. Haitham (1) · This is the position (2) · The "
                "papers were submitted (3) · An amendment is being reviewed "
                "(4) · The container will be released (5) · Kind regards "
                "(6).")},
         {"r": ("C. Now you write. Write the update the depot is waiting "
                "for (70–100 words). Say what has been done, what is being "
                "done now, and what will be done tomorrow. Use the passive "
                "three times."),
          "i": ["Paragraph 1: one line saying what this is.",
                "Paragraph 2: what was done, with dates.",
                "Paragraph 3: what is being done now.",
                "Paragraph 4: what will be done, and when you will call."],
          "k": "Writing task. Mark against the checklist in D."},
         {"r": "D. Checklist. Tick each one when you have checked your "
               "update.",
          "i": ["____  I used the passive at least three times.",
                "____  I gave a date for every step.",
                "____  I said what has NOT been done, as well as what has.",
                "____  I named an agent only where it mattered.",
                "____  I ended with a time, not a hope.",
                "____  My update is between 70 and 100 words."],
          "k": "Self-check."},
         {"r": "E. Discuss. Talk in pairs or as a class.",
          "i": ["1.  Mr. Samir says the container has not been opened. Why "
                "report something that did not happen?",
                "2.  Is “close of business today” a useful phrase, or "
                "padding?",
                "3.  Should an update promise a date it might miss?"],
          "k": ("Discussion. In 1, because the reader is afraid of exactly "
                "that, and silence confirms the fear.")},
         {"r": "F. Ask your classmates. Ask three people. Write their "
               "answers.",
          "i": ["1.  Who waits for updates from you?",
                "2.  Do you report bad news early or completely?",
                "3.  What does a good update have that a bad one does not?"],
          "k": "Each learner reports one answer back to the class."},
     ],
     "after": [
         ("title", "Test Yourself"),
         ("note", "1. Describe three steps of a process in the passive.  "
                  "2. Say one thing that was done yesterday, in the "
                  "passive.  3. Name the six fields that must match.  "
                  "4. Use by + agent once, where it changes the meaning."),
     ]},
]

AUDIO = [
    ("Audio 1 · Lesson 4, Conversation 1 — It was stopped at the gate",
     "A telephone call. Mr. Samir at Komosh and a clearing agent at "
     "Lattakia.", CONV1),
    ("Audio 2 · Lesson 4 D and E, Focused Listening — How a container is "
     "cleared",
     "The customs hall, Lattakia. An officer and a new colleague.", FOCUS),
    ("Audio 3 · Lesson 5 G — Mr. Samir explains the stamp",
     "The Komosh office. Mr. Samir and a new clerk.",
     [("Mr. Samir", "A signature is a person. A stamp is a company."),
      ("Mr. Samir", "At the gate, nobody is allowed to decide whether a "
                    "person speaks for a company."),
      ("Mr. Samir", "The stamp is checked, and that is all."),
      ("Mr. Samir", "If it is not there, the file is held."),
      ("Mr. Samir", "You will not be telephoned about it. You will find out "
                    "when the container does not move."),
      ("Mr. Samir", "So check it before it leaves the office.")]),
    ("Audio 4 · Teamwork H — Will it reach us this week?",
     "A telephone call. Ms. Dana at the depot and Mr. Samir.",
     [("Ms. Dana", "Will the valves reach us this week?"),
      ("Mr. Samir", "I cannot promise. The container was moved to the "
                    "inspection bay on Wednesday."),
      ("Ms. Dana", "Has it been opened?"),
      ("Mr. Samir", "It has not. The amendment has not been accepted "
                    "either."),
      ("Ms. Dana", "What is being done today?"),
      ("Mr. Samir", "Nothing. Nothing is reviewed at the weekend."),
      ("Ms. Dana", "And tomorrow?"),
      ("Mr. Samir", "The amendment will be reviewed. If it is accepted, the "
                    "release note is issued the same day."),
      ("Ms. Dana", "Then I will book the truck for Thursday."),
      ("Mr. Samir", "Book it. If I am wrong, you can cancel it for "
                    "nothing.")]),
]
