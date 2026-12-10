# -*- coding: utf-8 -*-
"""Unit 4 case pack, Conversation 1 — whose signature will you accept?"""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "the import desk, Damascus", "placeAr": "مكتب الاستيراد، دمشق",
        "backdrop": "damascus", "side": "left", "look": "rami",
        "color": "#6c8cff", "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "haitham": {
        "name": "Mr. Haitham", "role": "relationship officer, the bank",
        "roleAr": "مسؤول العلاقات، البنك",
        "place": "the bank, Damascus", "placeAr": "البنك، دمشق",
        "backdrop": "bank", "side": "right", "look": "bilal",
        "color": "#4fd1a5", "voice": "en-GB-ThomasNeural", "rate": "-6%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("rami", "Mr. Haitham, you are holding four thousand one hundred dollars "
             "of mine and I would like to know why.",
     "سيد هيثم، أنت محتجز أربعة آلاف ومئة دولار لي وأريد أن أعرف لماذا.",
     "firm",
     [{"at": "holding", "icon": "hold_back", "label": "$4,100 on hold"}]),
    ("haitham", "Because your name is not on the mandate for that account. I "
                "am not doubting you. I simply cannot act.",
     "لأنّ اسمك ليس على التفويض الخاص بذلك الحساب. أنا لا أشكّ بك. لكني لا "
     "أستطيع التصرّف ببساطة.",
     "calm",
     [{"at": "mandate", "icon": "no_name", "label": "not on the mandate"}]),
    ("rami", "I have a letter from Mr. Adnan naming me as a signatory.",
     "لديّ كتاب من السيد عدنان يسمّيني مُوقّعاً.",
     "neutral",
     [{"at": "letter", "icon": "role_card", "label": "he has the letter"}]),
    ("haitham", "You do. It is two years old. In April we received a newer "
                "list, and on that one you are registered for Bashak, not "
                "for Al-Hasan.",
     "لديك. وهو عمره سنتان. وفي نيسان استلمنا قائمة أحدث، وعلى تلك أنت "
     "مسجّل لباشاك لا للحسن.",
     "calm",
     [{"at": "April", "icon": "two_docs", "label": "a newer list, April"}]),
    ("rami", "So I will send you the old letter again and you will release "
             "it.",
     "فسأرسل لك الكتاب القديم مرة أخرى فتُفرج عنها.",
     "hopeful",
     [{"at": "send", "icon": "email_doc", "label": "“I will send it again”"}]),
    ("haitham", "No. A newer mandate replaces an older one. I am going to "
                "need a fresh instruction, signed by someone who is on the "
                "current list.",
     "لا. التفويض الأحدث يستبدل الأقدم. سأحتاج تعليمة جديدة، موقّعة من شخص "
     "على القائمة الحالية.",
     "firm",
     [{"at": "replaces", "icon": "no_edit", "label": "newer replaces older"}]),
    ("rami", "Mr. Adnan is here on Tuesday. Will you take it on Tuesday?",
     "السيد عدنان هنا الثلاثاء. هل تأخذه الثلاثاء؟",
     "neutral",
     [{"at": "Tuesday", "icon": "calendar2", "label": "Tuesday?"}]),
    ("haitham", "I will take it on Tuesday and I will register it on "
                "Wednesday. Registration is not same-day, whatever anybody "
                "tells you.",
     "سآخذه الثلاثاء وسأسجّله الأربعاء. والتسجيل ليس في اليوم نفسه، قال لك "
     "من قال.",
     "calm",
     [{"at": "Registration", "icon": "two_clocks",
       "label": "take Tue · register Wed"}]),
    ("rami", "And then the payment goes Wednesday.",
     "ثم تخرج الدفعة الأربعاء.",
     "neutral",
     [{"at": "Wednesday", "icon": "bank_send", "label": "payment goes Wed"}]),
    ("haitham", "Then the payment goes Wednesday. May I say one more thing? "
                "You are going to have this again, on a bigger number, "
                "unless somebody at your end owns the list.",
     "ثم تخرج الدفعة الأربعاء. أتسمح بكلمة أخرى؟ ستقع فيها مرة أخرى، على "
     "رقم أكبر، ما لم يتولَّ أحد عندكم القائمة.",
     "concerned",
     [{"at": "bigger", "icon": "alert_mail", "label": "next time, a bigger number"}]),
    ("rami", "Meaning what, exactly?",
     "بمعنى ماذا، بالضبط؟",
     "neutral",
     [{"at": "Meaning", "icon": "question", "label": "“meaning what?”"}]),
    ("haitham", "Meaning that every time a title changes at your company, "
                "send me the mandate the same week. I am not able to guess "
                "who you have promoted.",
     "بمعنى أنّ كل مرة يتغيّر مسمّى في شركتك، أرسل لي التفويض في الأسبوع "
     "نفسه. أنا لا أقدر أن أخمّن من رقّيتم.",
     "warm",
     [{"at": "week", "icon": "reminder", "label": "the mandate, the same week"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[4], number="Case Conversation 1",
    title="Whose signature will you accept?",
    titleAr="توقيع مَن ستقبل؟",
    mode="phone",
    setting="Case pack · an instruction on hold, a genuine letter, and a "
            "bank that answers with rules and not with promises",
    settingAr="حزمة الحالات · تعليمة محتجزة، وكتاب حقيقي، وبنك يجيب "
              "بالقواعد لا بالوعود",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Why the bank cannot act",
             "ar": "لماذا لا يستطيع البنك التصرّف", "icon": "hold_back"},
            {"en": "What a newer mandate does to an older letter",
             "ar": "ما يفعله تفويض أحدث بكتاب أقدم", "icon": "no_edit"},
            {"en": "Why registration is not same-day",
             "ar": "لماذا التسجيل ليس في اليوم نفسه", "icon": "two_clocks"},
            {"en": "The one thing Mr. Haitham asks for",
             "ar": "الشيء الواحد الذي يطلبه السيد هيثم", "icon": "reminder"},
        ],
        "teaser": {
            "en": "Rami is right and cannot be paid. Listen for how a bank "
                  "refuses: never by doubting the person, always by naming "
                  "the rule and the date it can be met.",
            "ar": "رامي على حق ولا يمكن أن يُدفع له. استمع كيف يرفض البنك: "
                  "لا بالشكّ في الشخص أبداً، بل بتسمية القاعدة والتاريخ "
                  "الذي تُستوفى فيه."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "I am not doubting you — I simply cannot act.",
             "def": "refuse the action, not the person",
             "ar": "أنا لا أشكّ بك — لكني لا أستطيع التصرّف ببساطة",
             "arDef": "ارفض الفعل لا الشخص", "icon": "scale_fair"},
            {"term": "A newer mandate replaces an older one.",
             "def": "state the rule, not an opinion",
             "ar": "التفويض الأحدث يستبدل الأقدم",
             "arDef": "اذكر القاعدة لا رأياً", "icon": "no_edit"},
            {"term": "Registration is not same-day.",
             "def": "correct a wrong assumption early",
             "ar": "التسجيل ليس في اليوم نفسه",
             "arDef": "صحّح افتراضاً خاطئاً مبكراً", "icon": "two_clocks"},
            {"term": "Will you take it on Tuesday?",
             "def": "ask for a date, not for goodwill",
             "ar": "هل تأخذه الثلاثاء؟",
             "arDef": "اطلب تاريخاً لا حسن نيّة", "icon": "calendar2"},
            {"term": "Somebody at your end has to own the list.",
             "def": "give the problem an owner",
             "ar": "على أحد عندكم أن يتولّى القائمة",
             "arDef": "أعطِ المشكلة صاحباً", "icon": "role_card"},
            {"term": "I am not able to guess who you have promoted.",
             "def": "say plainly what you cannot know",
             "ar": "أنا لا أقدر أن أخمّن من رقّيتم",
             "arDef": "قل بوضوح ما لا تستطيع معرفته", "icon": "question"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "When an institution refuses you, do not argue that you are "
              "right. Ask which paper it needs, who may sign it, and on what "
              "day the money will then move. Those three answers are the "
              "whole call.",
        "ar": "حين ترفضك مؤسسة، لا تجادل أنك على حق. اسأل أيّ ورقة تحتاج، "
              "ومن قد يوقّعها، وفي أيّ يوم سيتحرّك المال بعدها. فتلك "
              "الأجوبة الثلاثة هي المكالمة كلها.",
        "icon": "log_list"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why can Mr. Haitham not act on the instruction?",
             "ar": "لماذا لا يستطيع السيد هيثم تنفيذ التعليمة؟"},
            {"en": "What happened in April?",
             "ar": "ما حدث في نيسان؟"},
            {"en": "Does sending the old letter again help? Why not?",
             "ar": "هل يفيد إرسال الكتاب القديم مرة أخرى؟ ولماذا لا؟"},
            {"en": "When will the payment actually go, and why not before?",
             "ar": "متى تخرج الدفعة فعلاً، ولماذا ليس قبل ذلك؟"},
            {"en": "What does Mr. Haitham ask Al-Hasan to do in future?",
             "ar": "ما يطلبه السيد هيثم من الحسن أن تفعله مستقبلاً؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A needs a small payment released today and has a letter "
              "proving the signature is genuine. B works at the bank, "
              "believes A completely, and still cannot move the money. B may "
              "not break a rule; A must leave the call knowing exactly what "
              "to do and by when.",
        "ar": "أ يحتاج إفراج دفعة صغيرة اليوم ولديه كتاب يثبت أنّ التوقيع "
              "حقيقي. وب يعمل في البنك، ويصدّق أ تماماً، ومع ذلك لا يستطيع "
              "تحريك المال. لا يجوز لب خرق قاعدة؛ وعلى أ أن يخرج من "
              "المكالمة عارفاً تماماً ماذا يفعل ومتى."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4cconv1")
