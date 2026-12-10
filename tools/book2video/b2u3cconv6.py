# -*- coding: utf-8 -*-
"""Unit 3 case pack, Conversation 6 — I want the dearer one."""
import common

SPK = {
    "tarek": {
        "name": "Mr. Tarek", "role": "General Manager, Al-Hasan",
        "roleAr": "المدير العام، الحسن",
        "place": "the boardroom, Damascus", "placeAr": "قاعة المجلس، دمشق",
        "backdrop": "boardroom", "side": "left", "look": "tarek", "color": "#c98b5e",
        "voice": "en-GB-RyanNeural", "rate": "-6%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "lina": {
        "name": "Lina", "role": "Financial Manager, Al-Hasan",
        "roleAr": "المديرة المالية، الحسن",
        "place": "the boardroom, Damascus", "placeAr": "قاعة المجلس، دمشق",
        "backdrop": "boardroom", "side": "right", "look": "lina", "color": "#f5b942",
        "voice": "en-GB-SoniaNeural", "rate": "-5%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
}

T = common.turns([
    ("tarek", "Lina, you are recommending the offer that is fourteen dollars a "
              "tonne higher. Tell me why, in numbers.",
     "لينا، أنت توصين بالعرض الأعلى بأربعة عشر دولاراً للطن. أخبريني لماذا، "
     "بالأرقام.",
     "firm",
     [{"at": "numbers", "icon": "ledger", "label": "+$14/t · tell me why, in numbers"}]),
    ("lina", "Because it lands lower. Their port is four days closer, and "
             "their freight is twenty-two dollars under the other.",
     "لأنه يصل أدنى. فميناؤهم أقرب بأربعة أيام، وشحنهم أقل باثنين وعشرين "
     "دولاراً من الآخر.",
     "firm",
     [{"at": "freight", "icon": "cargo_ship", "label": "freight $22 lower"}]),
    ("tarek", "So the landed cost is eight dollars better.",
     "إذاً الكلفة الواصلة أفضل بثمانية دولارات.",
     "neutral",
     [{"at": "eight", "icon": "crate", "label": "landed cost $8 better"}]),
    ("lina", "Eight on freight, and nine more on the credit. They take ninety "
             "days; the cheaper one wants thirty per cent up front.",
     "ثمانية على الشحن، وتسعة أخرى على الأجل. فهم يأخذون تسعين يوماً، والأرخص "
     "يريد ثلاثين بالمئة مقدّماً.",
     "firm",
     [{"at": "credit", "icon": "credit_line", "label": "+$9 on the credit"}]),
    ("tarek", "The credit line is the new one on your sheet.",
     "سطر الأجل هو الجديد على ورقتك.",
     "neutral",
     [{"at": "new", "icon": "handwritten", "label": "the new line"}]),
    ("lina", "It is. And if you would rather I left it off, the recommendation "
             "changes and I will say so to the board.",
     "هو كذلك. وإن فضّلت أن أحذفه، فالتوصية تتغيّر وسأقول ذلك للمجلس.",
     "firm",
     [{"at": "changes", "icon": "scale_fair", "label": "leave it off → the answer changes"}]),
    ("tarek", "I would not rather. I want to be able to defend it if somebody "
              "asks me in June why we paid fourteen dollars more a tonne.",
     "لا أفضّل ذلك. أريد أن أستطيع الدفاع عنه إن سألني أحد في حزيران لماذا "
     "دفعنا أربعة عشر دولاراً أكثر للطن.",
     "firm",
     [{"at": "defend", "icon": "shield", "label": "defensible in June"}]),
    ("lina", "Then take the sheet with you, not my word. Every line on it has "
             "a source, and the credit line has the formula printed under it.",
     "إذاً خذ الورقة معك، لا كلمتي. فكل سطر فيها له مصدر، وسطر الأجل تحته "
     "الصيغة مطبوعة.",
     "firm",
     [{"at": "source", "icon": "audit_trail", "label": "every line has a source"}]),
    ("tarek", "And if the rate we borrow at changes?",
     "وإن تغيّر المعدّل الذي نستدين به؟",
     "neutral",
     [{"at": "changes", "icon": "variance", "label": "if the borrowing rate moves?"}]),
    ("lina", "Then the credit line changes and so might the answer. I "
             "recalculate on the first Monday of the month.",
     "فيتغيّر سطر الأجل وقد يتغيّر الجواب. وأنا أحسبه من جديد في أول اثنين من "
     "الشهر.",
     "neutral",
     [{"at": "Monday", "icon": "calendar2", "label": "recalculated monthly"}]),
    ("tarek", "Good. Put one sentence at the top in words, for the people who "
              "will not read the columns.",
     "جيد. ضعي جملة واحدة في الأعلى بالكلمات، لمن لن يقرأوا الأعمدة.",
     "warm",
     [{"at": "sentence", "icon": "role_card", "label": "one sentence, in words"}]),
    ("lina", "“We are paying fourteen dollars more a tonne and saving "
             "seventeen.” Will that do?",
     "«ندفع أربعة عشر دولاراً أكثر للطن ونوفّر سبعة عشر». هل يكفي ذلك؟",
     "warm",
     [{"at": "saving", "icon": "scale_fair", "label": "pay 14 more, save 17"}]),
    ("tarek", "That will do.",
     "ذلك يكفي.",
     "warm",
     [{"at": "will", "icon": "approve", "label": "that will do"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[3], number="Case Conversation 6",
    title="I want the dearer one",
    titleAr="أريد الأغلى",
    mode="inPerson",
    setting="Case pack · recommending the higher unit price, entirely in "
            "numbers, and writing it so that it survives June",
    settingAr="حزمة الحالات · التوصية بسعر الوحدة الأعلى، بالأرقام كلها، "
              "وكتابتها بحيث تصمد إلى حزيران",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Two reasons the dearer offer lands cheaper",
             "ar": "سببان يجعلان العرض الأغلى يصل أرخص", "icon": "cargo_ship"},
            {"en": "What the new line on the sheet is worth",
             "ar": "ما يساويه السطر الجديد على الورقة", "icon": "credit_line"},
            {"en": "What Mr. Tarek wants to be able to do in June",
             "ar": "ما يريد السيد طارق أن يستطيع فعله في حزيران", "icon": "shield"},
            {"en": "The one sentence that goes at the top",
             "ar": "الجملة الواحدة التي تذهب إلى الأعلى", "icon": "role_card"},
        ],
        "teaser": {
            "en": "Fourteen dollars a tonne dearer, seventeen dollars a tonne "
                  "better — and the whole argument has to fit in one sentence "
                  "a stranger can read.",
            "ar": "أغلى بأربعة عشر دولاراً للطن، وأفضل بسبعة عشر — وعلى الحجّة "
                  "كلها أن تتّسع في جملة يقرأها غريب."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Tell me why, in numbers.",
             "def": "ask for the reasoning, not the conclusion",
             "ar": "أخبرني لماذا، بالأرقام",
             "arDef": "اطلب التحليل لا النتيجة", "icon": "ledger"},
            {"term": "Because it lands lower.",
             "def": "the landed cost is the comparison",
             "ar": "لأنه يصل أدنى",
             "arDef": "الكلفة الواصلة هي المقارنة", "icon": "crate"},
            {"term": "If you would rather I left it off, the recommendation "
                     "changes.",
             "def": "show what your answer depends on",
             "ar": "إن فضّلت أن أحذفه، فالتوصية تتغيّر",
             "arDef": "أظهر على ماذا يعتمد جوابك", "icon": "scale_fair"},
            {"term": "I want to be able to defend it.",
             "def": "decisions outlive the people who make them",
             "ar": "أريد أن أستطيع الدفاع عنه",
             "arDef": "القرارات تبقى بعد من يتّخذها", "icon": "shield"},
            {"term": "Take the sheet with you, not my word.",
             "def": "hand over the evidence, not the trust",
             "ar": "خذ الورقة معك، لا كلمتي",
             "arDef": "سلّم الدليل لا الثقة", "icon": "audit_trail"},
            {"term": "We are paying fourteen more and saving seventeen.",
             "def": "one sentence for the people who skip the columns",
             "ar": "ندفع أربعة عشر أكثر ونوفّر سبعة عشر",
             "arDef": "جملة واحدة لمن يتخطّون الأعمدة", "icon": "role_card"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "A recommendation that only works while you are in the room is "
              "not finished. Give every line a source, say what the answer "
              "depends on, and put one plain sentence at the top for whoever "
              "reads it in June.",
        "ar": "التوصية التي لا تعمل إلا وأنت في الغرفة غير مكتملة. أعطِ كل "
              "سطر مصدراً، وقل على ماذا يعتمد الجواب، وضع جملة واحدة واضحة في "
              "الأعلى لمن يقرأها في حزيران.",
        "icon": "audit_trail"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Which offer is Lina recommending, and how much higher is "
                   "its unit price?",
             "ar": "بأي عرض توصي لينا، وبكم أعلى سعر وحدته؟"},
            {"en": "What two reasons does she give, with numbers?",
             "ar": "أي سببين تعطيهما، بالأرقام؟"},
            {"en": "What are the payment terms of each supplier?",
             "ar": "ما شروط الدفع لكل مورّد؟"},
            {"en": "What does Mr. Tarek say he wants to be able to do in "
                   "June?",
             "ar": "ما يقول السيد طارق إنه يريد أن يستطيع فعله في حزيران؟"},
            {"en": "What one sentence does Lina put at the top of the sheet?",
             "ar": "أي جملة واحدة تضعها لينا في أعلى الورقة؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A recommends the offer with the higher unit price and must "
              "justify it entirely in numbers. B will have to defend the "
              "decision months later to people who were not in the room. Agree "
              "the one sentence that goes at the top.",
        "ar": "أ يوصي بالعرض الأعلى سعراً وعليه تبريره بالأرقام كلها. وب سيضطرّ "
              "للدفاع عن القرار بعد أشهر أمام من لم يكونوا في الغرفة. اتفقا "
              "على الجملة الواحدة التي تذهب إلى الأعلى."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3cconv6")
