# -*- coding: utf-8 -*-
"""Unit 4 case pack, Conversation 6 — the price is not the one we agreed."""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "left", "look": "rami",
        "color": "#6c8cff", "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "tarek": {
        "name": "Mr. Tarek", "role": "General Manager",
        "roleAr": "المدير العام",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "tarek",
        "color": "#f5b942", "voice": "en-US-GuyNeural", "rate": "-6%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("rami", "Mr. Tarek, the confirmation came. The tonnage is right. The "
             "price is eleven dollars a tonne higher.",
     "سيد طارق، وصل التأكيد. الكمية صحيحة. والسعر أعلى بأحد عشر دولاراً "
     "للطن.",
     "serious",
     [{"at": "higher", "icon": "price_gap", "label": "+$11 a tonne"}]),
    ("tarek", "On twelve hundred tonnes that is thirteen thousand two "
              "hundred dollars. Our margin on Maham is fifty-one. Why?",
     "على ألف ومئتي طن تلك ثلاثة عشر ألفاً ومئتا دولار. وهامشنا على مهام "
     "واحد وخمسون. لماذا؟",
     "firm",
     [{"at": "margin", "icon": "profit_loss", "label": "$13,200 of $51,000"}]),
    ("rami", "A mill surcharge effective the first. They say it applies to "
             "every order confirmed after that date.",
     "رسم مصنع سارٍ من الأول. يقولون إنه يسري على كل طلب مؤكّد بعد ذلك "
     "التاريخ.",
     "neutral",
     [{"at": "surcharge", "icon": "factory", "label": "a mill surcharge"}]),
    ("tarek", "And we ordered on Wednesday.",
     "ونحن طلبنا الأربعاء.",
     "neutral",
     [{"at": "Wednesday", "icon": "po", "label": "ordered Wednesday"}]),
    ("rami", "We ordered on Wednesday and they confirmed on Friday. They are "
             "counting from their confirmation. I am counting from our "
             "order.",
     "طلبنا الأربعاء وأكّدوا الجمعة. هم يعدّون من تأكيدهم. وأنا أعدّ من "
     "طلبنا.",
     "firm",
     [{"at": "counting", "icon": "two_clocks", "label": "two starting points"}]),
    ("tarek", "Where is the deposit?",
     "وأين العربون؟",
     "serious",
     [{"at": "deposit", "icon": "question", "label": "“where is the deposit?”"}]),
    ("rami", "In their account. I sent it Thursday morning, because the "
             "offer was firm until Thursday.",
     "في حسابهم. أرسلته صباح الخميس، لأنّ العرض كان ثابتاً حتى الخميس.",
     "quiet",
     [{"at": "account", "icon": "empty_account", "label": "already theirs"}]),
    ("tarek", "So we have no position. Rami, do you see it? If the money "
              "were still here, we would be negotiating. It is there, so we "
              "are asking.",
     "فإذن لا موقف لنا. يا رامي، أترى؟ لو كان المال هنا، لكنّا نتفاوض. وهو "
     "هناك، فنحن نسأل.",
     "serious",
     [{"at": "asking", "icon": "scale_fair", "label": "negotiating · asking"}]),
    ("rami", "I know. I am going to call Mr. Delgado this afternoon.",
     "أعرف. سأتّصل بالسيد دلغادو بعد الظهر.",
     "resolved",
     [{"at": "call", "icon": "phone_call", "label": "a call this afternoon"}]),
    ("tarek", "Call him. Ask for the eleven and expect six. Thirteen "
              "thousand is not worth the supplier and he knows it.",
     "اتّصل به. اطلب الأحد عشر وتوقّع ستة. فثلاثة عشر ألفاً لا تستحقّ "
     "المورّد وهو يعرف ذلك.",
     "firm",
     [{"at": "expect", "icon": "handshake", "label": "ask 11, expect 6"}]),
    ("rami", "And if he says eleven or nothing?",
     "وإن قال أحد عشر أو لا شيء؟",
     "neutral",
     [{"at": "nothing", "icon": "block_rule", "label": "“eleven or nothing?”"}]),
    ("tarek", "Then we pay eleven and I write one line into the ordering "
              "procedure on Monday. No deposit before confirmation. It is "
              "going to cost us a good offer one day, and it is going to "
              "save us this.",
     "فندفع أحد عشر وأكتب سطراً واحداً في إجراء الطلب الاثنين. لا عربون قبل "
     "التأكيد. سيكلّفنا عرضاً جيداً يوماً، وسينقذنا من هذا.",
     "decisive",
     [{"at": "line", "icon": "handwritten",
       "label": "“no deposit before confirmation”"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[4], number="Case Conversation 6",
    title="The price is not the one we agreed",
    titleAr="السعر ليس الذي اتّفقنا عليه",
    setting="Case pack · the Friday the confirmation arrived, eleven dollars "
            "a tonne higher, with the deposit already gone",
    settingAr="حزمة الحالات · الجمعة التي وصل فيها التأكيد، أعلى بأحد عشر "
              "دولاراً للطن، والعربون قد ذهب أصلاً",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What the confirmation changed",
             "ar": "ما غيّره التأكيد", "icon": "price_gap"},
            {"en": "Why both sides count from different dates",
             "ar": "لماذا يعدّ الطرفان من تاريخين مختلفين", "icon": "two_clocks"},
            {"en": "The difference between negotiating and asking",
             "ar": "الفرق بين التفاوض والسؤال", "icon": "scale_fair"},
            {"en": "The line that goes into the procedure",
             "ar": "السطر الذي يدخل الإجراء", "icon": "handwritten"},
        ],
        "teaser": {
            "en": "Rami did something defensible and destroyed his own "
                  "bargaining position with it. Listen to a manager fix the "
                  "number without breaking the person.",
            "ar": "فعل رامي شيئاً يمكن الدفاع عنه وهدم به موقفه التفاوضي. "
                  "استمع لمدير يصلح الرقم دون أن يكسر الشخص."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "A mill surcharge effective the first.",
             "def": "quote their reason before you answer it",
             "ar": "رسم مصنع سارٍ من الأول",
             "arDef": "اقتبس سببهم قبل أن تردّ عليه", "icon": "factory"},
            {"term": "They are counting from their confirmation. I am "
                     "counting from our order.",
             "def": "name the disagreement exactly",
             "ar": "هم يعدّون من تأكيدهم. وأنا أعدّ من طلبنا",
             "arDef": "سمِّ الخلاف بالضبط", "icon": "two_clocks"},
            {"term": "If the money were still here, we would be negotiating.",
             "def": "explain a lost position in one sentence",
             "ar": "لو كان المال هنا، لكنّا نتفاوض",
             "arDef": "اشرح موقفاً مفقوداً بجملة واحدة", "icon": "scale_fair"},
            {"term": "Ask for the eleven and expect six.",
             "def": "set the opening and the landing before the call",
             "ar": "اطلب الأحد عشر وتوقّع ستة",
             "arDef": "حدّد الافتتاح والهبوط قبل المكالمة", "icon": "handshake"},
            {"term": "Thirteen thousand is not worth the supplier.",
             "def": "price the relationship, out loud",
             "ar": "ثلاثة عشر ألفاً لا تستحقّ المورّد",
             "arDef": "سعّر العلاقة، بصوت عالٍ", "icon": "partnership"},
            {"term": "No deposit before confirmation.",
             "def": "turn one loss into one rule",
             "ar": "لا عربون قبل التأكيد",
             "arDef": "حوّل خسارة واحدة إلى قاعدة واحدة", "icon": "handwritten"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "The moment your money is in their account you are no longer "
              "negotiating — you are asking. Keep the deposit until the "
              "confirmation is in your hand and the price on it is the one "
              "you ordered.",
        "ar": "في اللحظة التي يصير مالك في حسابهم لم تعد تتفاوض — بل تسأل. "
              "فاحفظ العربون حتى يكون التأكيد في يدك والسعر عليه هو الذي "
              "طلبته.",
        "icon": "scale_fair"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What was right and what was wrong in the confirmation?",
             "ar": "ما كان صحيحاً وما كان خطأً في التأكيد؟"},
            {"en": "Why do the two companies disagree about the date?",
             "ar": "لماذا تختلف الشركتان على التاريخ؟"},
            {"en": "Why does Mr. Tarek say they have no position?",
             "ar": "لماذا يقول السيد طارق إنه لا موقف لهم؟"},
            {"en": "What does he tell Rami to ask for, and what does he "
                   "expect?",
             "ar": "بماذا يأمر رامي أن يطلب، وما يتوقّعه؟"},
            {"en": "What line will go into the ordering procedure?",
             "ar": "أيّ سطر سيدخل إجراء الطلب؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A has done something defensible that destroyed their own "
              "bargaining position. B must fix the number without destroying "
              "the person, and must leave the room with a rule, not a "
              "complaint.",
        "ar": "أ فعل شيئاً يمكن الدفاع عنه وهدم موقفه التفاوضي. وعلى ب أن "
              "يصلح الرقم دون أن يهدم الشخص، وأن يخرج من الغرفة بقاعدة لا "
              "بشكوى."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4cconv6")
