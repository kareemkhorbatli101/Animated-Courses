# -*- coding: utf-8 -*-
"""Book 2 Companion — Unit 1: The Group and Its Companies.

The pilot unit. Lower B1, Step Forward 3 framework, writing last, every audio
script printed inside the unit. Written to the syllabus in
tools/companion2plan/plan.py: 61 lettered exercises, 11 teaching sections,
4 pieces of audio.
"""

NUMBER = "Unit 1"
TITLE = "The Group and Its Companies"
COURSE = ("Al-Hasan International — Student Book 2 Companion  ·  "
          "Lower B1 (CEFR A2+/B1)")
SB2 = "Companion to Student Book 2, Unit 1: The Group and Its Companies"
HEADER = ("Grammar: present perfect (for / since · already / yet / just · "
          "ever / never) vs past simple   ·   Function: Trade + Admin")

THEMES = ["Who does what", "Buying and selling", "Saying how long"]

OBJECTIVES = [
    "Say what your company has done this year",
    "Say what your company buys and what it sells",
    "Say which company in the Group does what",
    "Write a short email to a new colleague",
]

OPENER = [
    "Look at the picture. What is this company buying? What is it selling?",
    "Does your company buy from other countries? Which ones?",
    "How long have you worked there?",
]

# ---------------------------------------------------------------- LESSON 1
L1_INTRO = ("In this lesson you learn the words for buying, selling and the "
            "companies of the Group.")

L1_TOPIC = [
    ("import", "to bring goods into a country"),
    ("export", "to send goods out of a country"),
    ("a supplier", "a company that sells to us"),
    ("a customer", "a person or company that buys from us"),
    ("wholesale", "selling in large amounts, to other businesses"),
    ("retail", "selling in small amounts, in a shop"),
    ("a depot", "a building where we keep goods"),
    ("a subsidiary", "a company inside a bigger group"),
]

L1_CONNECT = [
    ("The companies of the Group",
     "Bashak · Komosh · Chemco · Chemac · Alten IL · Maham · Altintash · "
     "the two Khalifa factories"),
    ("The people at head office",
     "Mr. Adnan (Founder) · Mr. Tarek (General Manager) · Lina (Finance "
     "Manager) · Karim (Finance & Accounts) · Huda (Accountant) · Fadi "
     "(Admin) · Rana (Assistant)"),
]

L1_ACADEMIC = [
    ("a structure", "the way the parts of something fit together"),
    ("a target", "the number we want to reach"),
    ("annual", "happening once a year"),
]

L1_A = {
    "rubric": ("A. Match each word (1–7) with its meaning (a–h). There is one "
               "meaning you do not need. (0 is done for you.)"),
    "left": ["import  (c)", "export  ____", "a supplier  ____",
             "a customer  ____", "wholesale  ____", "retail  ____",
             "a depot  ____", "a subsidiary  ____"],
    "right": ["a. a company that sells to us",
              "b. a person or company that buys from us",
              "c. to bring goods into a country",
              "d. selling in small amounts, in a shop",
              "e. a building where we keep goods",
              "f. to send goods out of a country",
              "g. selling in large amounts, to other businesses",
              "h. a company inside a bigger group"],
    "key": "1 f · 2 a · 3 b · 4 g · 5 d · 6 e · 7 h.  (Nobody needs c again.)",
}

L1_B = {
    "rubric": ("B. Complete the sentences with the words in the word bank. "
               "(0 is done for you.)"),
    "bank": "import · supplier · subsidiary · depot · retail · customer",
    "items": [
        "0.  Westgate Metals is a new supplier of ours.",
        "1.  Bashak is the company that ____________ steel and fuel.",
        "2.  Maham is a ____________ of Al-Hasan.",
        "3.  We keep 4,000 tonnes of steel in the ____________.",
        "4.  Alten IL is a ____________ business. It sells to ordinary "
        "people.",
        "5.  NorthBridge is a ____________ of ours. It buys our cement.",
        "6.  Komosh is also a ____________ of the Group.",
    ],
    "key": ("1 imports · 2 subsidiary · 3 depot · 4 retail · 5 customer · "
            "6 subsidiary."),
}

L1_C = {
    "rubric": "C. Match the person (1–6) with what they do (a–f).",
    "left": ["Rami  ____", "Mr. Samir  ____", "Ms. Dana  ____",
             "Ms. Maya  ____", "Eng. Bilal  ____", "Mr. Haitham  ____"],
    "right": ["a. clears the goods at customs and books the trucks",
              "b. serves customers in the shop",
              "c. buys from suppliers abroad",
              "d. buys steel for a building site",
              "e. counts the goods at the gate",
              "f. runs the depot outside Damascus"],
    "key": "1 c · 2 a · 3 f · 4 b · 5 d · 6 e.",
}

L1_D = {
    "rubric": "D. Odd one out. Which word is different? Circle it.",
    "items": [
        "1.  supplier · customer · depot · partner",
        "2.  import · buy · order · sell",
        "3.  depot · warehouse · shop · Tuesday",
        "4.  for · since · already · Damascus",
        "5.  Bashak · Komosh · Chemco · Lattakia",
    ],
    "key": ("1 depot (it is a place, the others are companies or people) · "
            "2 sell (the others bring goods in) · 3 Tuesday (it is not a "
            "place) · 4 Damascus (it is not a time word) · 5 Lattakia (it is "
            "a city, not a company)."),
}

L1_E = {
    "rubric": "E. Choose the best answer.",
    "items": [
        "1.  A company that sells to us is a…   (a) supplier   (b) customer",
        "2.  Selling in large amounts to other businesses is…   "
        "(a) retail   (b) wholesale",
        "3.  A company inside a bigger group is a…   "
        "(a) subsidiary   (b) branch",
        "4.  The number we want to reach is the…   (a) target   (b) structure",
    ],
    "key": "1 a · 2 b · 3 a · 4 a.",
}

L1_F = {
    "rubric": ("F. Classify. Write each company in the correct column. "
               "(0 is done for you.)"),
    "bank": ("Bashak · Komosh · Alten IL · Chemac · Maham · Altintash · "
             "Chemco · Khalifa 1"),
    "cols": ["BUYS", "MOVES or KEEPS", "SELLS or MAKES"],
    "example": "0.  Bashak → BUYS",
    "key": ("BUYS: Bashak · MOVES or KEEPS: Komosh, Chemco · "
            "SELLS or MAKES: Alten IL, Chemac, Maham, Altintash, Khalifa 1. "
            "(Accept Maham under either, and say why.)"),
}

L1_G = {
    "rubric": "G. Match the two halves (1–6 with a–f).",
    "left": ["a new  ____", "the head  ____", "customs  ____",
             "a product  ____", "a holding  ____", "the annual  ____"],
    "right": ["a. office", "b. clearance", "c. supplier", "d. group",
              "e. line", "f. review"],
    "key": "1 c · 2 a · 3 b · 4 e · 5 d · 6 f.",
}

L1_H = {
    "rubric": "H. Complete the paragraph with the words in the box.",
    "bank": ("group · subsidiaries · imports · abroad · depot · shops · "
             "customers · annual"),
    "text": ("Al-Hasan is a holding (1)____________ with twelve "
             "(2)____________. Bashak (3)____________ steel and fuel from "
             "(4)____________. Komosh moves the goods and clears them at "
             "customs. Chemco keeps them in the (5)____________ outside "
             "Damascus. Alten IL sells to ordinary people in its three "
             "(6)____________. Maham and Altintash sell to business "
             "(7)____________. Every year the Group holds an "
             "(8)____________ review."),
    "key": ("1 group · 2 subsidiaries · 3 imports · 4 abroad · 5 depot · "
            "6 shops · 7 customers · 8 annual."),
}

# ---------------------------------------------------------------- LESSON 2
L2_TITLE = "Rana's first week"
L2_LEAD = ("Rana is new at head office. Read about her first week. "
           "Then answer the questions.")
L2_BODY = [
    "Rana started at head office in Damascus on a Sunday. Her desk was next "
    "to Fadi's. Her job was simple: take questions and pass them on. In her "
    "first week she learned something. Passing them on was the hard part.",

    "On Monday a question came about a container at Lattakia. Somebody "
    "wanted to know when it would reach the depot. Rana sent the question to "
    "Finance. Finance sent it to Komosh. Komosh sent it back to Rana. By "
    "then it was four o'clock. The container left the port that afternoon "
    "without anybody answering. Nobody was wrong. The question simply went "
    "round the building and came home.",

    "On Wednesday Huda asked her about an order for a shop. Rana did not "
    "know which company sells to shops. She asked four people. The first "
    "three told her who to ask next. The fourth was Ms. Maya at Alten IL, "
    "and Ms. Maya answered in nine seconds. Alten IL has sold to shops since "
    "2019. Rana wrote the answer in her notebook. Then she wrote down the "
    "other three names too, because she knew she would need them again.",

    "On Friday Rana stopped asking and started drawing. She took one sheet "
    "of paper and drew twelve boxes in four columns: buy, move, sell, make. "
    "Bashak buys. Komosh moves. Alten IL sells. Chemac makes. Under every "
    "box she wrote one name, because a company cannot answer a telephone. It "
    "took her an hour. Mr. Tarek saw the sheet on her desk on Sunday "
    "morning. \"Who drew this?\" he asked. \"I have worked here for nine "
    "years. Nobody has ever drawn it.\" He asked for 20 copies, and he "
    "asked her to keep it up to date.",
]

L2_A = {
    "rubric": ("A. Comprehension. Answer in your own words. "
               "(0 is done for you.)"),
    "items": [
        "0.  Where does Rana work?   (at head office in Damascus)",
        "1.  What was Rana's job?",
        "2.  What happened to the Monday question? Give the three steps.",
        "3.  Why could Rana not answer Huda's question on Wednesday?",
        "4.  How long has Alten IL sold to shops?",
        "5.  What did Rana draw on Friday? Describe it in two sentences.",
        "6.  Why was Mr. Tarek surprised?",
    ],
    "key": [
        "To take questions and pass them on.",
        "She sent it to Finance. Finance sent it to Komosh. Komosh sent it "
        "back to her.",
        "She did not know which company sells to shops.",
        "Since 2019.",
        "One sheet of paper with twelve boxes and four columns: buy, move, "
        "sell and make. Under every box she wrote one name.",
        "He has worked there for nine years, and nobody has ever drawn the "
        "Group on one page.",
    ],
}

L2_B = {
    "rubric": "B. True or False? Write T or F. (0 is done for you.)",
    "items": [
        "0.  Rana started on a Monday.   (F)",
        "1.  Rana sits next to Fadi.   ____",
        "2.  Finance answered the Monday question.   ____",
        "3.  Rana asked four people on Wednesday.   ____",
        "4.  Alten IL sells to shops.   ____",
        "5.  Rana drew four boxes.   ____",
        "6.  Mr. Tarek wanted copies of the sheet.   ____",
    ],
    "key": "1 T · 2 F · 3 T · 4 T · 5 F (twelve boxes) · 6 T.",
}

L2_C = {
    "rubric": ("C. Find the words. Find a word or phrase in the text that "
               "means: (0 is done for you.)"),
    "items": [
        "0.  the main office of a company → (head office)",
        "1.  a large metal box for shipping goods → a c____________",
        "2.  the place where ships arrive → the p____________",
        "3.  a small book for writing notes → a n____________",
        "4.  a flat piece of paper → a s____________",
    ],
    "key": "1 container · 2 port · 3 notebook · 4 sheet.",
}

L2_D = {
    "rubric": "D. Over to you. Answer about yourself.",
    "items": [
        "1.  Who do you ask when you do not know the answer at work?",
        "2.  Has anyone ever drawn your company on one page?",
        "3.  How long have you worked in your job?",
    ],
    "key": "Learners' own answers. Check for for / since in question 3.",
}

# ---------------------------------------------------------------- LESSON 3
L3_BOXES = [
    ("We use the PRESENT PERFECT for the past inside the present.",
     "We use it when we do not say exactly when something happened, or when "
     "it is still true now. We have opened two new accounts. Rana has "
     "joined head office."),
    ("FOR and SINCE.",
     "FOR goes with a length of time: for nine years, for three weeks. "
     "SINCE goes with a point in time: since 2019, since March, since "
     "Sunday."),
    ("ALREADY, YET and JUST.",
     "ALREADY means earlier than we expected. It goes before the main verb. "
     "YET means not until now. It goes at the end, in questions and "
     "negatives. JUST means a very short time ago."),
    ("The PAST SIMPLE is for finished time.",
     "Use it when the time is over: last year, in May, two days ago, on "
     "Friday. The time word decides, not the action."),
]

L3_FORM = ("present perfect:  have / has + past participle      ·      "
           "past simple:  verb + -ed, or the irregular form      ·      "
           "negative:  have not / has not + past participle")

L3_WATCH = ("Watch out!  Never use the present perfect with a finished time. "
            "Not: We have sold it last year. Say: We sold it last year.")

L3_EX = [
    {"r": "A. Complete with HAVE or HAS. (0 is done for you.)",
     "i": ["0.  We have opened two new accounts.",
           "1.  Rana ____________ joined head office.",
           "2.  The factories ____________ worked all month.",
           "3.  Alten IL ____________ opened a third shop.",
           "4.  I ____________ never visited that supplier.",
           "5.  Our customers ____________ paid on time."],
     "k": "1 has · 2 have · 3 has · 4 have · 5 have."},
    {"r": "B. Write the past participle.",
     "i": ["1.  buy → ____________", "2.  send → ____________",
           "3.  pay → ____________", "4.  sell → ____________",
           "5.  make → ____________", "6.  draw → ____________"],
     "k": "1 bought · 2 sent · 3 paid · 4 sold · 5 made · 6 drawn."},
    {"r": "C. Complete with FOR or SINCE.",
     "i": ["1.  Mr. Tarek has worked here ____________ nine years.",
           "2.  Alten IL has sold to shops ____________ 2019.",
           "3.  The depot has been full ____________ three weeks.",
           "4.  Rana has been at head office ____________ Sunday."],
     "k": "1 for · 2 since · 3 for · 4 since."},
    {"r": "D. Complete with ALREADY, YET or JUST.",
     "i": ["1.  Good news — the ship has ____________ reached Lattakia. "
           "(one minute ago)",
           "2.  We have ____________ paid the deposit, so we can order now.",
           "3.  They have not sent the packing list ____________.",
           "4.  Has the container cleared customs ____________?"],
     "k": "1 just · 2 already · 3 yet · 4 yet."},
    {"r": ("E. Present perfect or past simple? Choose the correct form. "
           "(0 is done for you.)"),
     "i": ["0.  We (sell / have sold) 7,000 tonnes last year.   (sold)",
           "1.  We ____________ (sell) 9,000 tonnes so far this year.",
           "2.  Ms. Chen ____________ (visit) Damascus in April 2024.",
           "3.  Rana ____________ (work) here since Sunday.",
           "4.  The ship ____________ (arrive) two days ago.",
           "5.  I ____________ (not / see) the new price list yet."],
     "k": ("1 have sold · 2 visited · 3 has worked · 4 arrived · "
           "5 have not seen.")},
    {"r": "F. Make questions with HAVE / HAS.",
     "i": ["1.  (?) you / ever / buy / from Westgate → ____________",
           "2.  (?) the goods / arrive / yet → ____________",
           "3.  (?) how long / she / work / in the depot → ____________",
           "4.  (?) we / pay / the invoice → ____________"],
     "k": ("1 Have you ever bought from Westgate? · 2 Have the goods arrived "
           "yet? · 3 How long has she worked in the depot? · 4 Have we paid "
           "the invoice?")},
    {"r": ("G. Find and correct the mistake in each sentence. "
           "(0 is done for you.)"),
     "i": ["0.  We have sold it last year. → (We sold it last year.)",
           "1.  He has been here since three months. → ____________",
           "2.  Have you saw the report? → ____________",
           "3.  They have already not paid. → ____________",
           "4.  When have you ordered it? → ____________"],
     "k": ("1 for three months · 2 Have you seen the report? · 3 They have "
           "not paid yet. · 4 When did you order it?")},
    {"r": "H. About you. Write two sentences.",
     "i": ["1.  One with “I have…”  → ____________",
           "2.  One with “I worked…”  → ____________"],
     "k": "Learners' own answers."},
    {"r": "I. Complete with the present perfect.",
     "i": ["1.  Rana ____________ (draw) the Group on one page.",
           "2.  Mr. Tarek ____________ (ask) for 20 copies.",
           "3.  We ____________ (not / order) the bags since March.",
           "4.  Huda ____________ (just / send) the invoice.",
           "5.  ____________ you ____________ (ever / visit) the depot?"],
     "k": ("1 has drawn · 2 has asked · 3 have not ordered · 4 has just sent "
           "· 5 Have … ever visited.")},
    {"r": "J. Rewrite in the past simple, using the time in brackets.",
     "i": ["1.  Rana has joined head office.  (last Sunday) → ____________",
           "2.  We have opened a third shop.  (in June) → ____________",
           "3.  The ship has reached Lattakia.  (two days ago) → __________",
           "4.  I have spoken to Ms. Maya.  (on Wednesday) → ____________"],
     "k": ("1 Rana joined head office last Sunday. · 2 We opened a third "
           "shop in June. · 3 The ship reached Lattakia two days ago. · "
           "4 I spoke to Ms. Maya on Wednesday.")},
]

# ---------------------------------------------------------------- LESSON 4
L4_C1_TITLE = "Conversation 1 — Who orders the bags?"
L4_C1_SET = ("Rana needs 200 packing bags for the depot. She does not know "
             "who orders them. Listen and read.")
L4_C1 = [
    ("Rana", "Good morning, Mr. Haitham. It's Rana, from head office."),
    ("Mr. Haitham", "Good morning, Rana. How is the first week?"),
    ("Rana", "Long. I have a small question. Who orders the packing bags?"),
    ("Mr. Haitham", "Not the depot. We have never ordered them."),
    ("Rana", "Never?"),
    ("Mr. Haitham", "Never. Bashak has always ordered them, I think."),
    ("Rana", "Thank you. I'll call Rami."),
    ("Mr. Haitham", "Ask him about the blue ones too. We have 200 left."),
    ("Rana", "Mr. Rami? It's Rana. Does Bashak order the packing bags?"),
    ("Rami", "We did. We stopped in March."),
    ("Rana", "Why did you stop?"),
    ("Rami", "The depot asked us to. They wanted their own supplier."),
    ("Rana", "Mr. Haitham says the depot has never ordered them."),
    ("Rami", "Then nobody has ordered them since March."),
    ("Rana", "And there are 200 left."),
    ("Rami", "How many do we use in a month?"),
    ("Rana", "About 300."),
    ("Rami", "So we have already run out. Order them today, Rana. "
             "I'll sign it."),
    ("Rana", "I'll put your name on the form. And I'll write this one down."),
]
L4_C1_EX = [
    {"r": "A. Comprehension. Answer in your own words. (0 is done for you.)",
     "i": ["0.  How many bags does Rana need?   (200)",
           "1.  Who does Rana telephone first?",
           "2.  What does Mr. Haitham say about the depot and the bags?",
           "3.  When did Bashak stop ordering the bags?",
           "4.  Why did Bashak stop?",
           "5.  How many bags does the Group use in a month?",
           "6.  What does Rami tell Rana to do?"],
     "k": ["Mr. Haitham, at the depot.",
           "The depot has never ordered them.",
           "In March.",
           "The depot asked them to stop. The depot wanted its own supplier.",
           "About 300.",
           "Order the bags today. He will sign the order."]},
    {"r": "B. True or False? Write T or F.",
     "i": ["1.  The depot ordered the bags last year.   ____",
           "2.  Bashak ordered the bags before March.   ____",
           "3.  There are 300 bags left.   ____",
           "4.  Nobody has ordered bags since March.   ____",
           "5.  Rami will sign the order.   ____",
           "6.  Rana writes the answer down.   ____"],
     "k": "1 F · 2 T · 3 F (200) · 4 T · 5 T · 6 T."},
    {"r": "C. Language focus. Find in the conversation: (0 is done for you.)",
     "i": ["0.  one sentence with NEVER   (We have never ordered them.)",
           "1.  one sentence with ALREADY   → ____________",
           "2.  one sentence with SINCE   → ____________",
           "3.  two sentences in the past simple   → ____________",
           "4.  one question in the past simple   → ____________",
           "5.  two sentences with I'LL   → ____________"],
     "k": ["So we have already run out.",
           "Then nobody has ordered them since March.",
           "We did. / We stopped in March. / The depot asked us to.",
           "Why did you stop?",
           "I'll call Rami. / I'll sign it. / I'll put your name on the "
           "form. / And I'll write this one down."]},
]

L4_FL_TITLE = "Focused Listening — Mr. Tarek explains the Group"
L4_FL_SET = ("A visitor from a bank asks Mr. Tarek about Al-Hasan. "
             "Listen. Do not read first.")
L4_FL = [
    ("Visitor", "Mr. Tarek, how many companies are there in the Group?"),
    ("Mr. Tarek", "Twelve. But there are only four jobs."),
    ("Visitor", "Only four?"),
    ("Mr. Tarek", "Four. Buy, move, sell, make. Every company does one."),
    ("Visitor", "Give me one of each."),
    ("Mr. Tarek", "Bashak buys. It imports steel and fuel. Komosh moves: it "
                  "clears customs and books the trucks."),
    ("Visitor", "And selling?"),
    ("Mr. Tarek", "Alten IL sells to ordinary people, in three shops. "
                  "Altintash sells to businesses."),
    ("Visitor", "So what do you make?"),
    ("Mr. Tarek", "Cement, in Aleppo, at Chemac. And two Khalifa factories."),
    ("Visitor", "Which job earns the most?"),
    ("Mr. Tarek", "Making. Which job is the biggest? Buying. That is our "
                  "problem, and we have known it for a year."),
]
L4_FL_EX = [
    {"r": "D. Focused Listening. Answer in your own words.",
     "i": ["1.  How many companies are in the Group? How many jobs?",
           "2.  What are the four jobs?",
           "3.  Which company buys, and what does it buy?",
           "4.  What is the difference between Alten IL and Altintash?",
           "5.  Which job earns the most, and which one is the biggest?"],
     "k": ["Twelve companies and four jobs.",
           "Buy, move, sell and make.",
           "Bashak. It imports steel and fuel.",
           "Alten IL sells to ordinary people in shops. Altintash sells to "
           "businesses.",
           "Making earns the most. Buying is the biggest."]},
    {"r": "E. Listen again and choose the best answer (A–D).",
     "i": ["1.  Komosh…   A buys steel   B clears customs   C sells cement   "
           "D makes bags",
           "2.  Alten IL has…   A one shop   B two shops   C three shops   "
           "D no shops",
           "3.  Chemac makes…   A steel   B fuel   C cement   D bags",
           "4.  Mr. Tarek calls the size of the buying job…   A a target   "
           "B a problem   C a success   D a structure"],
     "k": "1 B · 2 C · 3 C · 4 B."},
    {"r": ("F. Pronunciation. Listen and repeat. In the present perfect we "
           "say HAVE and HAS quickly. Mark the word we say loudly."),
     "i": ["1.  We have ORDERED them.", "2.  I have NEVER seen it.",
           "3.  She has JUST called.", "4.  They have not PAID yet.",
           "5.  Have you EVER bought from them?",
           "6.  He has worked here for NINE years."],
     "k": ("The loud word is the one in capitals. have and has are weak: "
           "/həv/ and /həz/. In short answers they become loud again: "
           "Yes, I HAVE.")},
]
L4_SPEAK = [
    {"r": ("G. Role-play: the missing order. Student A is Rana and asks the "
           "questions. Student B works at the depot. Swap after four "
           "minutes."),
     "i": ["Student A: find out who orders something, when they stopped, and "
           "how much is left.",
           "Student B: you have never ordered it. Say who you think does.",
           "Both: end by agreeing who will order it today, and who will "
           "sign."],
     "k": "Speaking task. Listen for present perfect with never and since."},
    {"r": "H. Your Role. Report your year from YOUR job. Use the phrases.",
     "i": ["This year we have ____________ .",
           "We have not ____________ yet.",
           "I have worked here for / since ____________ .",
           "Last year we ____________ ."],
     "k": "Speaking task. Each learner must produce one of each."},
    {"r": "I. Ask your partner. Walk around and ask three people.",
     "i": ["1.  How long have you worked here?",
           "2.  What has your team done this month?",
           "3.  Have you ever worked in another company of the Group?"],
     "k": "Speaking task."},
    {"r": "J. Discuss. Ask and answer.",
     "i": ["1.  Rana drew the Group on one page. Why had nobody done it?",
           "2.  Who should keep that page up to date?",
           "3.  What would you draw for your own team?"],
     "k": "Discussion. No single right answer."},
]

# ---------------------------------------------------------------- LESSON 5
L5_TITLE = "One group, four jobs"
L5_LEAD = "Read about the shape of the business. Then answer the questions."
L5_BODY = [
    "Al-Hasan Holding Group has twelve companies. Every one of them is a "
    "subsidiary, which means a company inside a bigger group. Twelve sounds "
    "large. It is easier than it sounds. There are only four jobs, and every "
    "company does one of them. The four jobs are: buy, move, sell and make.",

    "Buying brings goods into the country. Bashak does this. It imports "
    "steel and fuel from three countries. Money goes out when Bashak buys. "
    "Nothing comes back for weeks. This is the slowest part of the year, and "
    "it is also the biggest.",

    "Moving does not change the goods at all. Komosh clears them at customs "
    "and books the trucks. Chemco keeps them in the depot. These companies "
    "earn nothing on their own, and that is easy to forget. They are still "
    "expensive. A container that waits at the port costs money every day. "
    "And while it sits there, nobody is selling anything.",

    "Selling brings the money back. Alten IL sells retail, in small amounts, "
    "in three shops, to ordinary people. Altintash and Maham sell wholesale, "
    "in large amounts, to businesses and building sites. The shops earn more "
    "on every bag. The businesses buy far more bags.",

    "Making is the fourth job, and it is the quietest. Chemac makes cement "
    "in Aleppo. Two Khalifa factories make other goods. Making earns the "
    "most on every tonne. It also needs the most patience. A factory cannot "
    "start and stop like an order. You decide in January what you will make "
    "in June. Then you live with the decision. Al-Hasan does not export much "
    "yet. Almost everything it makes stays in Syria.",

    "Most people in the Group see one job. The person at the shop counter "
    "sees customers all day, and the business looks like selling. Rami sees "
    "suppliers all day, and it looks like buying. Both are right about their "
    "own desk. Neither is right about the Group. That is why Rana's sheet "
    "of paper was useful. It showed all four jobs at once, and it showed "
    "them on one page.",
]
L5_EX = [
    {"r": "A. Comprehension. Answer in your own words. (0 is done for you.)",
     "i": ["0.  How many companies are there?   (twelve)",
           "1.  What are the four jobs?",
           "2.  Why is buying the slowest part of the year?",
           "3.  What do the moving companies change about the goods?",
           "4.  What is the difference between Alten IL and Altintash?",
           "5.  Why does making need the most patience?",
           "6.  Why was Rana's sheet of paper useful?"],
     "k": ["Buy, move, sell and make.",
           "Money goes out when Bashak buys, and nothing comes back for "
           "weeks.",
           "Nothing. They do not change the goods at all.",
           "Alten IL sells in small amounts to ordinary people. Altintash "
           "sells in large amounts to businesses.",
           "A factory cannot start and stop like an order.",
           "It showed all four jobs at once, on one page."]},
    {"r": "B. Choose the best answer (A–D).",
     "i": ["1.  Bashak imports from…   A one country   B two countries   "
           "C three countries   D four countries",
           "2.  A container waiting at the port…   A earns money   "
           "B costs money   C is free   D is safe",
           "3.  Alten IL has…   A one shop   B three shops   C ten shops   "
           "D no shops",
           "4.  Making earns the most on every…   A order   B shop   "
           "C tonne   D truck",
           "5.  The shop counter makes the business look like…   A buying   "
           "B moving   C selling   D making"],
     "k": "1 C · 2 B · 3 B · 4 C · 5 C."},
    {"r": "C. Find a word or phrase in the text that means:",
     "i": ["1.  to bring goods into the country → to i____________",
           "2.  the place where we keep goods → the d____________",
           "3.  a place where goods are made → a f____________",
           "4.  a place where building happens → a b____________ s________",
           "5.  waiting quietly without complaining → p____________"],
     "k": ("1 import · 2 depot · 3 factory · 4 building site · "
           "5 patience.")},
    {"r": "D. Complete the summary with ONE word in each gap.",
     "i": ["Al-Hasan has twelve companies and only four (1)____________ : "
           "buy, move, sell and (2)____________ . Bashak (3)____________ "
           "steel and fuel. Komosh clears goods at (4)____________ and "
           "Chemco keeps them in the (5)____________ . Alten IL sells in "
           "three (6)____________ , and Altintash sells to "
           "(7)____________ . Chemac makes (8)____________ in Aleppo."],
     "k": ("1 jobs · 2 make · 3 imports · 4 customs · 5 depot · 6 shops · "
           "7 businesses · 8 cement.")},
    {"r": "E. Discuss. Talk in pairs.",
     "i": ["1.  Which of the four jobs is your own work closest to?",
           "2.  Which job would you not want to run, and why?",
           "3.  The text says moving earns nothing and still costs money. "
           "Is that a reason to do less of it?"],
     "k": "Discussion. In 3, the point is that moving is not optional."},
    {"r": "F. True, False or NOT GIVEN. Write T, F or NG.",
     "i": ["1.  Every company in the Group does one of the four jobs.   ____",
           "2.  Bashak imports from Turkey.   ____",
           "3.  Chemco keeps goods in the depot.   ____",
           "4.  Alten IL earns more on every bag than Altintash.   ____",
           "5.  Chemac is the oldest company in the Group.   ____",
           "6.  Rana's sheet showed all four jobs.   ____"],
     "k": ("1 T · 2 NG (three countries, not named) · 3 T · 4 T · "
           "5 NG · 6 T.")},
]

L5_DOC_TITLE = "The who-to-call list"
L5_DOC_LEAD = ("This is the list Rana made after her first week. It is now "
               "on the wall at head office. Read it and answer.")
L5_DOC = [
    ("Bashak", "Rami", "orders from abroad · supplier prices · lead times",
     "anything after the goods land"),
    ("Komosh", "Mr. Samir", "customs · clearance papers · trucks",
     "what is inside the container"),
    ("Chemco", "Ms. Dana / Mr. Haitham", "stock in the depot · counts at the "
     "gate · damage on arrival", "when the ship sails"),
    ("Alten IL", "Ms. Maya", "shop orders · retail prices · what customers "
     "ask for", "wholesale prices"),
    ("Maham", "Eng. Bilal", "steel for sites · site deliveries",
     "shop stock"),
    ("Head office", "Lina / Karim / Huda", "payments · credit · invoices",
     "where the goods are"),
]
L5_DOC_EX = [
    {"r": "G. Read the document and answer in your own words.",
     "i": ["1.  Who do you ask about a lead time?",
           "2.  Who do you ask about damage on arrival?",
           "3.  What should you NOT ask Mr. Samir?",
           "4.  Two people are named for Chemco. Why, do you think?",
           "5.  Why does the list have a 'do not ask' column at all?"],
     "k": ["Rami, at Bashak.",
           "Ms. Dana or Mr. Haitham, at Chemco.",
           "What is inside the container.",
           "One runs the depot and one counts at the gate. They do different "
           "jobs.",
           "Open answer. The useful point: it stops a question going round "
           "three people, which is what happened to Rana on Monday."]},
    {"r": ("H. Listen and complete. Fadi explains the list to a new member "
           "of staff. Write the missing word."),
     "i": ["Fadi: This list has saved us a lot of (1)____________ . Rana "
           "made it in her first (2)____________ . Read the second column "
           "first: that is the (3)____________ . The third column is what "
           "they (4)____________ about. The fourth column is the important "
           "one. It says what they do (5)____________ know. Nobody likes "
           "that column. It has stopped about ten (6)____________ a week. "
           "Before the list, a question went round (7)____________ people "
           "before it found an answer. Now it goes to (8)____________ ."],
     "k": ("1 time · 2 week · 3 name · 4 know · 5 not · 6 emails · "
           "7 three · 8 one.")},
    {"r": ("I. Practice. Make the same list for YOUR company or team. Use "
           "the four columns. Then tell your partner about it."),
     "i": ["Column 1: the company or team.",
           "Column 2: one name — not a department.",
           "Column 3: three things they know about.",
           "Column 4: one thing people wrongly ask them."],
     "k": "Writing and speaking task. Column 4 is the one that teaches."},
    {"r": "J. Who do you ask? Answer with a name.",
     "i": ["1.  The container is at the port and nobody has cleared it.",
           "2.  A shop customer wants 40 lengths of bar for Thursday.",
           "3.  An invoice is 11 days overdue.",
           "4.  Six bags are missing from a delivery.",
           "5.  A supplier abroad has raised its price."],
     "k": ("1 Mr. Samir · 2 Ms. Maya · 3 Huda (or Karim) · "
           "4 Ms. Dana or Mr. Haitham · 5 Rami.")},
]

# ------------------------------------------------------ TEAMWORK & REVIEW
TW_CASE_TITLE = "The case: 200 bags and nobody's name"
TW_CASE = [
    "The bags ran out because of a gap, not a mistake. In March the depot "
    "asked Bashak to stop ordering them. The depot wanted its own supplier. "
    "Then the depot never started. Nobody checked.",

    "Three people could have seen it. Rami stopped and did not ask who "
    "would start instead. Mr. Haitham waited for bags that were not coming, "
    "and waiting felt normal. Bags always arrived in the end. Fadi signed "
    "the stock report every month. The bag line fell every month. It fell "
    "slowly, so nobody noticed one month against the last.",

    "Nobody did anything wrong. That is the point of the case, and it is "
    "the uncomfortable part. The job had no name on it for six months. Six "
    "months is long enough to run out of anything. Rana found it in one "
    "week, because she was new and had to ask. A new person asks the "
    "question that everybody else stopped asking years ago.",

    "The repair was not a new rule, and it cost nothing. It was one line in "
    "the stock report. Beside every item, the name of the person who orders "
    "it. "
    "Not a department. A person. Three items had no name at all. Two of "
    "those three have run low since then, and somebody saw both in time. "
    "Neither ran out.",
]
TW_EX = [
    {"r": "A. Read the case. Answer in your own words.",
     "i": ["1.  Why did Bashak stop ordering the bags?",
           "2.  What did the depot do after that?",
           "3.  Name the three people who could have seen the problem.",
           "4.  How long did the job have no name on it?",
           "5.  What was the repair?"],
     "k": ["The depot asked them to stop. The depot wanted its own supplier.",
           "Nothing. It never started ordering.",
           "Rami, Mr. Haitham and Fadi.",
           "Six months.",
           "One line in the stock report: the name of the person who orders "
           "each item."]},
    {"r": "B. Complete each sentence with ONE word from the text.",
     "i": ["1.  The bags ran out because of a ____________ , not a mistake.",
           "2.  Nobody ____________ .",
           "3.  The job had no ____________ on it for six months.",
           "4.  Rana found it because she was ____________ .",
           "5.  Three items had no name at ____________ ."],
     "k": "1 gap · 2 checked · 3 name · 4 new · 5 all."},
    {"r": "C. Find a word from the text that means: (0 is done for you.)",
     "i": ["0.  a space where something is missing → (a gap)",
           "1.  to look and make sure → to c____________",
           "2.  goods a company keeps → s____________",
           "3.  a thing on a list → an i____________",
           "4.  to mend something → to r____________ it"],
     "k": "1 check · 2 stock · 3 item · 4 repair."},
    {"r": ("D. Teamwork. In groups of three, take the stock report for YOUR "
           "work. List every item that comes back every month. Put one name "
           "beside each. Report back: how many items had no name?"),
     "i": ["Decide together, not alone.",
           "A department is not a name.",
           "Report one number and one example."],
     "k": "Team task. The number is the finding, not the list."},
    {"r": "E. Vocabulary. Complete the sentence.",
     "i": ["1.  A company that sells to us is a ____________ .",
           "2.  Selling in large amounts is ____________ .",
           "3.  A building where we keep goods is a ____________ .",
           "4.  A company inside a bigger group is a ____________ .",
           "5.  The number we want to reach is the ____________ ."],
     "k": "1 supplier · 2 wholesale · 3 depot · 4 subsidiary · 5 target."},
    {"r": "F. Grammar. Complete with the present perfect or the past simple.",
     "i": ["1.  We ____________ (not / order) bags since March.",
           "2.  Bashak ____________ (stop) in March.",
           "3.  Rana ____________ (work) here for one week.",
           "4.  Mr. Tarek ____________ (ask) for 20 copies on Sunday.",
           "5.  ____________ you ____________ (ever / see) the list?"],
     "k": ("1 have not ordered · 2 stopped · 3 has worked · 4 asked · "
           "5 Have … ever seen.")},
    {"r": "G. Reading. Read the short text and answer.",
     "i": ["Alten IL has sold to shops since 2019. It opened its third shop "
           "in June. Last year it sold 7,000 bags. This year it has sold "
           "9,000 so far.",
           "1.  How long has Alten IL sold to shops?",
           "2.  When did it open the third shop?",
           "3.  How many bags did it sell last year?",
           "4.  How many has it sold this year?"],
     "k": "1 Since 2019. · 2 In June. · 3 7,000. · 4 9,000 so far."},
    {"r": "H. Listening. Listen and answer.",
     "i": ["1.  How long has Rana worked at head office now?",
           "2.  What is on the wall at head office?",
           "3.  How many items had no name?",
           "4.  What does Mr. Tarek want Rana to do next?"],
     "k": ("1 Three weeks. · 2 The who-to-call list. · 3 Three. · "
           "4 Do the same for the Aleppo factory.")},
    {"r": ("I. Speaking. Work in pairs. Report your month: two things you "
           "have done, and one thing you have not done yet."),
     "i": ["Use the present perfect for all three.",
           "Then say when you did one of them, in the past simple."],
     "k": "Speaking task."},
    {"r": "J. Writing. Write two sentences with the unit's form.",
     "i": ["1.  One with “We have… since…”  → ____________",
           "2.  One with “Last year we…”  → ____________"],
     "k": "Learners' own answers."},
    {"r": "K. Error correction. Find and correct one mistake in each "
          "sentence.",
     "i": ["1.  I work here since 2021. → ____________",
           "2.  We have bought it last month. → ____________",
           "3.  Has she ever went to the depot? → ____________",
           "4.  They have not already paid. → ____________",
           "5.  How long do you work here? → ____________"],
     "k": ("1 I have worked here since 2021. · 2 We bought it last month. · "
           "3 Has she ever been to the depot? · 4 They have not paid yet. · "
           "5 How long have you worked here?")},
    {"r": "L. Match the company (1–5) to what it does (a–e).",
     "left": ["Bashak  ____", "Komosh  ____", "Chemco  ____",
              "Alten IL  ____", "Chemac  ____"],
     "right": ["a. keeps the stock in the depot", "b. imports steel and fuel",
               "c. makes cement in Aleppo", "d. clears goods at customs",
               "e. sells in three shops"],
     "k": "1 b · 2 d · 3 a · 4 e · 5 c."},
    {"r": "M. Match the person (1–4) to their company (a–d).",
     "left": ["Rami  ____", "Mr. Samir  ____", "Ms. Maya  ____",
              "Eng. Bilal  ____"],
     "right": ["a. Alten IL", "b. Maham", "c. Bashak", "d. Komosh"],
     "k": "1 c · 2 d · 3 a · 4 b."},
]
TW_CANDO = [
    "I can say what my company has done this year.",
    "I can say what we buy and what we sell.",
    "I can say which company in the Group does what.",
    "I can write a short email to a new colleague.",
]
TW_THINK = {
    "title": "O. Think about it.",
    "lead": ("Every business runs in two directions. Money goes out to buy, "
             "and money comes back from selling. Most people only see one "
             "direction, because most people sit at one desk."),
    "items": [
        "1.  Which direction do you see from your desk? Which one do you not "
        "see?",
        "2.  Rana was useful because she was new. What else can a new person "
        "see that you cannot?",
        "3.  Someone will say this unit is obvious. Companies still run out "
        "of bags. Why?",
    ],
    "k": ("Discussion. In 3, the useful answer is that knowing a thing and "
          "writing it down are different, and only the written one survives "
          "a change of staff."),
}

# ---------------------------------------------------------------- LESSON 6
L6_TITLE = "Lesson 6 · Writing — an email to a new colleague"
L6_LEAD = ("This is the email Rana sent to Ms. Chen at NorthBridge in her "
           "third week. Read it, then write your own.")
L6_MODEL = [
    "Dear Ms. Chen,",
    "My name is Rana. I have joined head office in Damascus as an "
    "assistant. I started three weeks ago, and I now look after questions "
    "about orders.",
    "Al-Hasan Holding Group has twelve companies. We buy, move, sell and "
    "make. Bashak imports our steel and fuel, and Chemac makes cement in "
    "Aleppo.",
    "We have worked with NorthBridge since last year. Last April you visited "
    "Damascus, before I started.",
    "If you need anything about an order, please write to me.",
    "Kind regards,",
    "Rana · Assistant, Head Office · Al-Hasan Holding Group",
]
L6_EX = [
    {"r": "A. Answer about the email. (0 is done for you.)",
     "i": ["0.  Who is the email to?   (Ms. Chen, at NorthBridge)",
           "1.  What is Rana's job?",
           "2.  When did she start?",
           "3.  What does she say the Group does? Give the four words.",
           "4.  How long have the two companies worked together?",
           "5.  Find the one sentence in the past simple. Why is it past "
           "simple and not present perfect?"],
     "k": ["She is an assistant at head office, and she looks after "
           "questions about orders.",
           "Three weeks ago.",
           "Buy, move, sell and make.",
           "Since last year.",
           "“Last April you visited Damascus.” The time is finished, so it "
           "takes the past simple."]},
    {"r": "B. Put the email in order (1–6).",
     "i": ["____  We have worked with NorthBridge since last year.",
           "____  Dear Ms. Chen,",
           "____  If you need anything about an order, please write to me.",
           "____  My name is Rana. I have joined head office in Damascus.",
           "____  Kind regards,",
           "____  Al-Hasan Holding Group has twelve companies."],
     "k": "2, 1, 5, 6 → order: Dear (1), My name (2), Al-Hasan has (3), "
          "We have worked (4), If you need (5), Kind regards (6)."},
    {"r": ("C. Now you write. Write an email to a new colleague abroad "
           "(70–100 words). Say who you are, what your company does, and how "
           "long you have worked there. Use the present perfect once and the "
           "past simple once."),
     "i": ["Paragraph 1: who you are and when you started.",
           "Paragraph 2: what your company buys, sells or makes.",
           "Paragraph 3: how long you have worked together, or one thing "
           "that happened last year.",
           "Paragraph 4: one line offering help."],
     "k": "Writing task. Mark against the checklist in D."},
    {"r": "D. Checklist. Tick each one when you have checked your email.",
     "i": ["____  I used the present perfect at least once.",
           "____  I used the past simple with a finished time.",
           "____  I did not use the present perfect with a finished time.",
           "____  I used for with a length of time, or since with a point in "
           "time.",
           "____  My email is between 70 and 100 words.",
           "____  I wrote my job and my company under my name."],
     "k": "Self-check."},
]

TEST_YOURSELF = [
    "Say three things your company has done this year.",
    "Say one thing it has not done yet.",
    "Name the four jobs of the Group.",
    "Say how long you have worked in your job, with for and with since.",
]

# ------------------------------------------------------------ audio scripts
AUDIO = [
    ("Audio 1 · Lesson 4, Conversation 1 — Who orders the bags?",
     "Three telephone calls, on one morning. Rana at head office, "
     "Mr. Haitham at the depot, Rami at Bashak.", L4_C1),
    ("Audio 2 · Lesson 4, Focused Listening — Mr. Tarek explains the Group",
     "Head office, Damascus. A visitor from a bank.", L4_FL),
    ("Audio 3 · Lesson 5 H — Fadi explains the who-to-call list",
     "Head office. Fadi is showing the wall to a new member of staff.",
     [("Fadi", "This list has saved us a lot of time. Rana made it in her "
               "first week."),
      ("Fadi", "Read the second column first: that is the name. The third "
               "column is what they know about."),
      ("Fadi", "The fourth column is the important one. It says what they do "
               "not know."),
      ("Fadi", "Nobody likes that column. It has stopped about ten emails a "
               "week."),
      ("Fadi", "Before the list, a question went round three people before "
               "it found an answer. Now it goes to one.")]),
    ("Audio 4 · Teamwork H — Three weeks in",
     "Head office. Mr. Tarek and Rana.",
     [("Mr. Tarek", "Rana, how long have you been with us now?"),
      ("Rana", "Three weeks."),
      ("Mr. Tarek", "And your sheet is on the wall."),
      ("Rana", "Fadi put it there. He added a fourth column."),
      ("Mr. Tarek", "I saw. What did the stock report say?"),
      ("Rana", "Three items had no name on them. The bags were one."),
      ("Mr. Tarek", "Three. In twelve companies."),
      ("Rana", "I have not checked Aleppo yet."),
      ("Mr. Tarek", "Do that next. Same four columns.")]),
]
