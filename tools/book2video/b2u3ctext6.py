# -*- coding: utf-8 -*-
"""Unit 3 case pack, Text 6 — the price card that was right for eleven days."""
import common

P = common.paras([
    ("Forty copies, twelve shops", "أربعون نسخة، واثنا عشر متجراً", "damascus", [
        ("The price card Lina built in November was accurate the day it was "
         "printed.",
         "كانت بطاقة السعر التي بنتها لينا في تشرين الثاني دقيقة يوم طُبعت.",
         [{"at": "accurate", "icon": "approve", "label": "accurate the day it was printed"}]),
        ("It carried the specification, as Maya had asked, and a price in "
         "Syrian pounds built from a landed cost of 712 dollars a tonne.",
         "حملت المواصفة كما طلبت مايا، وسعراً بالليرة السورية مبنياً على كلفة "
         "واصلة سبعمئة واثني عشر دولاراً للطن.",
         [{"at": "specification", "icon": "role_card", "label": "spec + price from $712/t"}]),
        ("Forty copies went to twelve shops.",
         "وذهبت أربعون نسخة إلى اثني عشر متجراً.",
         [{"at": "Forty", "icon": "duplicate", "label": "40 copies · 12 shops"}]),
    ]),
    ("Eleven days later", "بعد أحد عشر يوماً", "port", [
        ("Eleven days later the customs duty on that tariff line changed.",
         "بعد أحد عشر يوماً تغيّر الرسم الجمركي على ذلك البند التعريفي.",
         [{"at": "changed", "icon": "deduct", "label": "the duty changed"}]),
        ("Nobody in head office was told, because nobody is told;",
         "ولم يُخبر أحد في المكتب الرئيسي، لأن أحداً لا يُخبر؛",
         [{"at": "told", "icon": "no_name", "label": "nobody is told"}]),
        ("the clearance agent mentioned it to Fadi in a sentence at the end of "
         "a call about something else.",
         "ذكره وكيل التخليص لفادي في جملة في نهاية مكالمة عن شيء آخر.",
         [{"at": "mentioned", "icon": "phone_call", "label": "mentioned at the end of a call"}]),
        ("The next consignment landed at 731 dollars a tonne.",
         "ووصلت الشحنة التالية بسبعمئة وواحد وثلاثين دولاراً للطن.",
         [{"at": "731", "icon": "price_gap", "label": "$712 → $731"}]),
    ]),
    ("Five weeks of good sales", "خمسة أسابيع من البيع الجيد", "damascus", [
        ("The cards did not change, because a card is a piece of paper in a "
         "shop in Homs.",
         "لم تتغيّر البطاقات، لأن البطاقة ورقة في متجر في حمص.",
         [{"at": "paper", "icon": "role_card", "label": "a card is paper in a shop"}]),
        ("For five weeks Alten IL sold steel at a price built on a cost that "
         "no longer existed,",
         "فلخمسة أسابيع باعت ألتن إي إل الحديد بسعر مبني على كلفة لم تعد "
         "موجودة،",
         [{"at": "existed", "icon": "variance", "label": "a cost that no longer existed"}]),
        ("at a margin of about six per cent instead of nine,",
         "بهامش نحو ستة بالمئة بدل تسعة،",
         [{"at": "six", "icon": "profit_loss", "label": "9% → 6%"}]),
        ("and every sale looked like a good sale to the man making it.",
         "وكل بيعة كانت تبدو بيعة جيدة للرجل الذي يعقدها.",
         [{"at": "good", "icon": "no_name", "label": "every sale looked good"}]),
    ]),
    ("Not the arithmetic — the ownership", "ليس الحساب — بل المسؤولية",
     "bank", [
        ("What Lina changed afterwards was not the arithmetic. It was the "
         "ownership.",
         "ما غيّرته لينا بعد ذلك لم يكن الحساب. بل المسؤولية.",
         [{"at": "ownership", "icon": "role_card", "label": "not the arithmetic — the ownership"}]),
        ("The card now carries a date and the words valid until, in the same "
         "way an offer does,",
         "فالبطاقة تحمل الآن تاريخاً وعبارة «ساري حتى»، كما يفعل العرض،",
         [{"at": "valid", "icon": "due_date", "label": "a date and “valid until”"}]),
        ("and the landed cost behind it is recalculated on the first Monday of "
         "every month whether anything has moved or not.",
         "والكلفة الواصلة خلفها تُحسب من جديد في أول اثنين من كل شهر، تحرّك شيء "
         "أم لم يتحرّك.",
         [{"at": "Monday", "icon": "calendar2", "label": "recalculated first Monday, always"}]),
        ("Fadi has a short list of four things that must be reported to Lina "
         "on the day they are heard, and the duty is the first of them.",
         "ولفادي قائمة قصيرة بأربعة أمور يجب إبلاغ لينا بها يوم سماعها، والرسم "
         "أولها.",
         [{"at": "four", "icon": "log_list", "label": "four things, reported the same day"}]),
    ]),
    ("How did we find out?", "كيف عرفنا؟", "boardroom", [
        ("Mr. Adnan, when he read the note, asked only one question. “How did "
         "we find out?”",
         "سأل السيد عدنان، حين قرأ المذكّرة، سؤالاً واحداً فقط: «كيف عرفنا؟»",
         [{"at": "find", "icon": "question", "label": "“How did we find out?”"}]),
        ("Fadi said that the agent had mentioned it.",
         "قال فادي إن الوكيل ذكره.",
         [{"at": "mentioned", "icon": "phone_call", "label": "the agent mentioned it"}]),
        ("“Then that is the hole,” Mr. Adnan said. “Not the card.",
         "قال السيد عدنان: «إذاً تلك هي الثغرة. ليست البطاقة.",
         [{"at": "hole", "icon": "flag_alert", "label": "that is the hole"}]),
        ("We found out by accident, and next time the accident might not "
         "happen.”",
         "عرفنا بالحادث، وفي المرة القادمة قد لا يحدث الحادث».",
         [{"at": "accident", "icon": "shield", "label": "the accident might not happen"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[3], number="Case Text 6",
    title="The price card that was right for eleven days",
    titleAr="بطاقة السعر التي كانت صحيحة أحد عشر يوماً",
    setting="Case pack · forty cards, twelve shops, a duty change nobody "
            "reported, and five weeks of sales that all looked good",
    settingAr="حزمة الحالات · أربعون بطاقة، واثنا عشر متجراً، وتغيير رسم لم "
              "يبلّغ عنه أحد، وخمسة أسابيع من بيع بدا كله جيداً",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What the card carried, and how many went out",
             "ar": "ما حملته البطاقة، وكم خرج منها", "icon": "duplicate"},
            {"en": "What changed, and how head office found out",
             "ar": "ما تغيّر، وكيف عرف المكتب الرئيسي", "icon": "phone_call"},
            {"en": "What happened to the margin for five weeks",
             "ar": "ما حدث للهامش خمسة أسابيع", "icon": "profit_loss"},
            {"en": "Mr. Adnan's one question",
             "ar": "سؤال السيد عدنان الوحيد", "icon": "question"},
        ],
        "teaser": {
            "en": "Lina converts a landed cost into Syrian pounds and sends "
                  "it to twelve shops. The number is correct. For how long?",
            "ar": "تحوّل لينا كلفة واصلة إلى ليرات سورية وترسلها إلى اثني عشر "
                  "متجراً. والرقم صحيح. لكن إلى متى؟"},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a tariff line",
             "def": "a goods category in the customs list",
             "ar": "بند تعريفي", "arDef": "فئة بضائع في قائمة الجمارك",
             "icon": "deduct"},
            {"term": "a consignment", "def": "a load of goods sent together",
             "ar": "شحنة", "arDef": "حمل من البضائع يُرسل معاً", "icon": "crate"},
            {"term": "to recalculate", "def": "to work out a figure again",
             "ar": "يحسب من جديد", "arDef": "يستخرج الرقم مرة أخرى",
             "icon": "ledger"},
            {"term": "ownership",
             "def": "being responsible for keeping something right",
             "ar": "المسؤولية", "arDef": "أن تكون مسؤولاً عن صحة شيء",
             "icon": "role_card"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A number that is correct today needs a date and an owner, or it "
              "becomes a quiet lie. And when you learn something by accident, "
              "fix the accident, not just the number.",
        "ar": "الرقم الصحيح اليوم يحتاج تاريخاً ومالكاً، وإلا صار كذبة هادئة. "
              "وحين تعرف شيئاً بالحادث، أصلح الحادث لا الرقم فقط.",
        "icon": "due_date"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did the November price card carry, and how many "
                   "copies went out?",
             "ar": "ما حملته بطاقة سعر تشرين الثاني، وكم نسخة خرجت؟"},
            {"en": "What changed eleven days later, and how did head office "
                   "find out?",
             "ar": "ما تغيّر بعد أحد عشر يوماً، وكيف عرف المكتب الرئيسي؟"},
            {"en": "What happened to the margin during the five weeks, and did "
                   "the salesmen know?",
             "ar": "ما حدث للهامش خلال الخمسة أسابيع، وهل عرف البائعون؟"},
            {"en": "What two things does the card now carry that an offer "
                   "carries?",
             "ar": "أي شيئين تحملهما البطاقة الآن ويحملهما العرض؟"},
            {"en": "What did Mr. Adnan say the real problem was?",
             "ar": "ما قاله السيد عدنان عن المشكلة الحقيقية؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Mr. Adnan says the hole is how they found out, not the card. "
              "Which would you fix first with limited time, and what would go "
              "on Fadi's list of four?",
        "ar": "يقول السيد عدنان إن الثغرة هي كيف عرفوا، لا البطاقة. فأيّهما "
              "تصلح أولاً بوقت محدود، وما يدخل في قائمة فادي الرباعية؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3ctext6")
