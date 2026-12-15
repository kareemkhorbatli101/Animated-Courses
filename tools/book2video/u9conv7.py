# -*- coding: utf-8 -*-
"""Book 1, Unit 9, Conversation 7 — the depot asks the freight company why.

Pairs with Text 7. Low B1 from the start; narration speed 0.64.
"""
import common

NARR9 = {"voice": "en-US-AndrewNeural", "rate": "-8%", "look": "narrator_m"}

SPK = {
    "dana": {
        "name": "Ms. Dana", "role": "Depot Supervisor, Chemco",
        "roleAr": "مشرفة المستودع، كيمكو",
        "place": "the depot, outside Damascus",
        "placeAr": "المستودع، خارج دمشق",
        "backdrop": "plant", "side": "left", "look": "huda",
        "color": "#4fd1a5", "voice": "en-GB-SoniaNeural", "rate": "-6%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
    "samir": {
        "name": "Mr. Samir", "role": "Freight and Customs, Komosh",
        "roleAr": "الشحن والجمارك، كوموش",
        "place": "the customs office, Lattakia",
        "placeAr": "مكتب الجمارك، اللاذقية",
        "backdrop": "port", "side": "right", "look": "omar",
        "color": "#f2a65a", "voice": "en-US-BrianNeural", "rate": "-6%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("dana",
     "Mr. Samir, good morning. The container reached Lattakia on the 3rd. "
     "Today is the 12th. My shelves are empty.",
     "صباح الخير يا سيد سمير. وصلت الحاوية إلى اللاذقية في الثالث. واليوم "
     "الثاني عشر. ورفوفي فارغة.",
     "concerned",
     [{"at": "empty", "icon": "empty_account", "label": "depot empty",
       "tone": "bad"}]),
    ("samir",
     "Good morning, Ms. Dana. I know. Nine days is too long. I am not going "
     "to argue with you.",
     "صباح الخير يا سيدة دانا. أعرف. تسعة أيام مدة طويلة جداً. ولن أجادلك.",
     "serious",
     [{"at": "Nine", "icon": "clock_late", "label": "\"nine days is too long\"",
       "tone": "bad", "big": True}]),
    ("dana", "Then tell me what happened.",
     "إذاً أخبرني ماذا حدث.", "neutral", []),
    ("samir",
     "Two of my staff were on leave. And the customs office changed one form "
     "on the 5th. We filled in the old form twice.",
     "كان اثنان من موظفيّ في إجازة. وغيّر مكتب الجمارك استمارة واحدة في "
     "الخامس. فملأنا الاستمارة القديمة مرتين.",
     "neutral",
     [{"at": "leave", "icon": "users_group", "label": "two staff away"},
      {"at": "form", "icon": "no_name", "label": "the form changed on the 5th"}]),
    ("dana", "I believe you. Those are real reasons.",
     "أصدّقك. هذه أسباب حقيقية.", "warm",
     [{"at": "believe", "icon": "thanks", "label": "she accepts the reasons",
       "tone": "good"}]),
    ("samir", "Thank you.", "شكراً لك.", "neutral", []),
    ("dana",
     "But I have one question. Does anybody outside this telephone call know "
     "that it took nine days?",
     "لكن عندي سؤال واحد. هل يعرف أحد خارج هذه المكالمة أنها أخذت تسعة أيام؟",
     "firm",
     [{"at": "question", "icon": "question",
       "label": "\"does anybody know?\"", "tone": "key", "big": True}]),
    ("samir", "No. You never send me a bill.",
     "لا. أنت لا ترسلين لي فاتورة أبداً.", "serious",
     [{"at": "bill", "icon": "invoice", "label": "no invoice inside the group",
       "term": True}]),
    ("dana",
     "I am not asking for money. Komosh and Chemco are in the same group. I "
     "am asking you to write the nine days in your monthly report.",
     "أنا لا أطلب مالاً. كوموش وكيمكو في المجموعة نفسها. أطلب منك أن تكتب "
     "الأيام التسعة في تقريرك الشهري.",
     "decisive",
     [{"at": "write", "icon": "log_list", "label": "write it in the report",
       "tone": "good", "big": True}]),
    ("samir", "And if head office asks me why?",
     "وإن سألني المكتب الرئيسي لماذا؟", "concerned", []),
    ("dana",
     "Then you tell them you were short of two people. That is not a "
     "complaint about you. That is how you get a third person.",
     "حينها تقول لهم إنك كنت ناقصاً شخصين. هذه ليست شكوى عليك. هكذا تحصل على "
     "شخص ثالث.",
     "warm",
     [{"at": "third", "icon": "users_group", "label": "the report asks for help",
       "tone": "good"}]),
    ("samir",
     "I had not thought about it that way. I will put the clearing days in "
     "the report every month. And when a container is going to be late, I "
     "will telephone you the same day.",
     "لم أفكر في الأمر هكذا. سأضع أيام التخليص في التقرير كل شهر. وحين "
     "تتأخر حاوية، سأهاتفك في اليوم نفسه.",
     "decisive",
     [{"at": "telephone", "icon": "phone_early", "label": "a call the same day",
       "tone": "good", "big": True}]),
    ("dana",
     "That second part helps me more than the report. If I know on the 5th, "
     "I can move stock from Homs.",
     "الجزء الثاني يساعدني أكثر من التقرير. إن عرفت في الخامس، أستطيع نقل "
     "بضاعة من حمص.",
     "warm",
     [{"at": "Homs", "icon": "lorry", "label": "early warning → move stock",
       "tone": "good"}]),
])

LESSON = common.dialogue(
    unit="Unit 9 · Problems", number="Conversation 7",
    title="Why nine days?", titleAr="لماذا تسعة أيام؟",
    mode="phone", speechScale=0.64,
    setting="The depot telephones the freight company — not to ask for "
            "money, but to ask for the delay to be written down",
    settingAr="المستودع يهاتف شركة الشحن — لا ليطلب مالاً، بل ليطلب أن "
              "يُكتب التأخير",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What Dana says first, and what she does not say",
             "ar": "ما تقوله دانا أولاً، وما لا تقوله", "icon": "phone_call"},
            {"en": "Two real reasons for nine days",
             "ar": "سببان حقيقيان لتسعة أيام", "icon": "clock_late"},
            {"en": "The one question that changes the call",
             "ar": "السؤال الواحد الذي يغيّر المكالمة", "icon": "question"},
            {"en": "What they agree at the end",
             "ar": "ما يتفقان عليه في النهاية", "icon": "approve"},
        ],
        "teaser": {
            "en": "Dana does not want money and she does not blame anybody. "
                  "She wants one number to leave the room.",
            "ar": "دانا لا تريد مالاً ولا تلوم أحداً. إنها تريد لرقم واحد أن "
                  "يخرج من الغرفة."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "I am not going to argue with you.",
             "def": "accept the problem before you explain it",
             "ar": "لن أجادلك.", "arDef": "اقبل المشكلة قبل أن تشرحها",
             "icon": "handshake"},
            {"term": "Then tell me what happened.",
             "def": "ask for the story, not for an apology",
             "ar": "إذاً أخبرني ماذا حدث.",
             "arDef": "اطلب الحكاية، لا الاعتذار", "icon": "question"},
            {"term": "I believe you. Those are real reasons.",
             "def": "separate the reasons from the problem",
             "ar": "أصدّقك. هذه أسباب حقيقية.",
             "arDef": "افصل الأسباب عن المشكلة", "icon": "thanks"},
            {"term": "Does anybody outside this call know?",
             "def": "ask who else can see the problem",
             "ar": "هل يعرف أحد خارج هذه المكالمة؟",
             "arDef": "اسأل من غيرك يرى المشكلة", "icon": "broadcast"},
            {"term": "I am not asking for money.",
             "def": "say what you do not want, to be clear",
             "ar": "أنا لا أطلب مالاً.",
             "arDef": "قل ما لا تريده، لتكون واضحاً", "icon": "money_part"},
            {"term": "That is not a complaint about you.",
             "def": "make it safe for a colleague to report a problem",
             "ar": "هذه ليست شكوى عليك.",
             "arDef": "اجعل الإبلاغ عن مشكلة آمناً لزميلك",
             "icon": "shield"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "When you ask a colleague to report a problem, say clearly "
              "that you are not blaming them. A report that feels like a "
              "complaint never gets written.",
        "ar": "حين تطلب من زميل أن يبلّغ عن مشكلة، قل بوضوح إنك لا تلومه. "
              "فالتقرير الذي يبدو شكوى لا يُكتب أبداً.",
        "icon": "shield"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What does Mr. Samir say before he gives his reasons?",
             "ar": "ماذا يقول السيد سمير قبل أن يعطي أسبابه؟"},
            {"en": "What were his two reasons for the nine days?",
             "ar": "ما سبباه للأيام التسعة؟"},
            {"en": "What is Dana's one question, and why does it matter?",
             "ar": "ما سؤال دانا الواحد، ولماذا هو مهم؟"},
            {"en": "Why does Dana say she is not asking for money?",
             "ar": "لماذا تقول دانا إنها لا تطلب مالاً؟"},
            {"en": "How does Dana turn the report into something useful for "
                   "Mr. Samir?",
             "ar": "كيف تحوّل دانا التقرير إلى شيء مفيد للسيد سمير؟"},
            {"en": "Which of the two promises helps Dana more, and why?",
             "ar": "أيّ الوعدين يساعد دانا أكثر، ولماذا؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "تمثيل الأدوار",
        "en": "A colleague in another company of your group caused a delay. "
              "Telephone and ask them to record it. You may not ask for "
              "money and you may not blame them.",
        "ar": "زميل في شركة أخرى من مجموعتك سبّب تأخيراً. هاتفه واطلب منه "
              "تسجيله. لا يحق لك طلب مال ولا لومه."},
)

LESSON["narrator"] = NARR9

if __name__ == "__main__":
    common.write(LESSON, "u9conv7")
