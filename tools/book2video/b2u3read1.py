# -*- coding: utf-8 -*-
"""Unit 3, Reading 1 — the Read passage: the price at the port is not the price."""
import common

P = common.paras([
    ("The machines worked", "الآلات عملت", "plant", [
        ("The packing machines worked.",
         "آلات التعبئة عملت.",
         [{"at": "worked", "icon": "factory", "label": "the machines worked"}]),
        ("Westgate delivered them in sixty days, Chemac installed them, and the "
         "bags stopped waiting.",
         "سلّمتها ويستغيت في ستين يوماً، ونصبتها شيماك، وتوقّفت الأكياس عن "
         "الانتظار.",
         [{"at": "sixty", "icon": "clock_fast", "label": "sixty days, as promised"}]),
        ("So now Rami asks Mr. Delgado a bigger question: what about steel?",
         "فيسأل رامي الآن السيد دلغادو سؤالاً أكبر: وماذا عن الحديد؟",
         [{"at": "steel", "icon": "steel", "label": "what about steel?"}]),
    ]),
    ("Five hundred tonnes, and a line at the bottom",
     "خمسمئة طن، وسطر في الأسفل", "port", [
        ("The offer arrives on Tuesday.",
         "يصل العرض يوم الثلاثاء.",
         [{"at": "offer", "icon": "email_doc", "label": "Tuesday"}]),
        ("Five hundred tonnes of steel coil at 640 dollars a tonne, CFR "
         "Lattakia.",
         "خمسمئة طن من لفائف الحديد بستمئة وأربعين دولاراً للطن، CFR اللاذقية.",
         [{"at": "640", "icon": "price_tag", "label": "500 t · $640/t · CFR Lattakia"}]),
        ("That means the price includes the ship to the Syrian port.",
         "وهذا يعني أن السعر يشمل السفينة إلى الميناء السوري.",
         [{"at": "ship", "icon": "cargo_ship", "label": "ship included"}]),
        ("There is one line at the bottom that interests Rami: “If you take "
         "2,000 tonnes, we will reduce the price by seven per cent.”",
         "وهناك سطر واحد في الأسفل يهمّ رامي: «إن أخذتم ألفي طن، فسنخفّض السعر "
         "سبعة بالمئة».",
         [{"at": "seven", "icon": "price_gap", "label": "2,000 t → −7%"}]),
        ("Seven per cent of 640 dollars is about 45 dollars a tonne. On 2,000 "
         "tonnes that is ninety thousand dollars.",
         "سبعة بالمئة من ستمئة وأربعين دولاراً نحو خمسة وأربعين دولاراً للطن. "
         "وعلى ألفي طن تكون تسعين ألف دولار.",
         [{"at": "ninety", "icon": "windfall", "label": "$90,000"}]),
        ("Rami takes the offer to Lina.",
         "يأخذ رامي العرض إلى لينا.",
         [{"at": "Lina", "icon": "accountant_f", "label": "to the Financial Manager"}]),
    ]),
    ("She does not look at the 640", "هي لا تنظر إلى الستمئة والأربعين",
     "bank", [
        ("Lina is the Financial Manager, and she does not look at the 640.",
         "لينا هي المديرة المالية، وهي لا تنظر إلى الستمئة والأربعين.",
         [{"at": "not", "icon": "no_edit", "label": "not the 640"}]),
        ("She looks at what the steel will cost when it is standing in the "
         "depot outside Damascus.",
         "بل تنظر إلى ما سيكلّفه الحديد وهو واقف في المستودع خارج دمشق.",
         [{"at": "depot", "icon": "crate", "label": "standing in the depot"}]),
        ("“The price at the port is not the price,” she says.",
         "تقول: «السعر في الميناء ليس السعر».",
         [{"at": "not", "icon": "variance", "label": "the port price is not the price"}]),
        ("“Add the customs duty. Add the clearance fee. Add Komosh's trucks "
         "from Lattakia.",
         "«أضف الرسم الجمركي. وأضف أجر التخليص. وأضف شاحنات كوموش من اللاذقية.",
         [{"at": "duty", "icon": "deduct", "label": "duty · clearance · trucks"}]),
        ("Then tell me what a tonne really costs us.”",
         "ثم أخبرني كم يكلّفنا الطن فعلاً».",
         [{"at": "really", "icon": "question", "label": "what does a tonne really cost?"}]),
    ]),
    ("Six forty becomes seven twelve", "الستمئة والأربعون تصبح سبعمئة واثني عشر",
     "bank", [
        ("She builds it up on one sheet of paper.",
         "تبنيها على ورقة واحدة.",
         [{"at": "paper", "icon": "ledger", "label": "one sheet of paper"}]),
        ("Unit price, 640. Duty, a percentage of the value. Clearance, a fixed "
         "fee per container. Inland transport, so much per tonne.",
         "سعر الوحدة، ستمئة وأربعون. الرسم، نسبة من القيمة. التخليص، أجر ثابت "
         "لكل حاوية. النقل الداخلي، مبلغ لكل طن.",
         [{"at": "Clearance", "icon": "net_balance", "label": "four lines, added up"}]),
        ("When she has finished, the real cost is 712 dollars a tonne, not 640.",
         "وحين تنتهي، تكون الكلفة الحقيقية سبعمئة واثني عشر دولاراً للطن، لا "
         "ستمئة وأربعين.",
         [{"at": "712", "icon": "price_gap", "label": "$712, not $640"}]),
        ("“And now,” she says, “we add our margin, and we convert to Syrian "
         "pounds.",
         "وتقول: «والآن نضيف هامشنا، ونحوّل إلى الليرة السورية.",
         [{"at": "margin", "icon": "exchange", "label": "margin, then pounds"}]),
        ("That is the number Maya puts on the shelf.”",
         "وذلك هو الرقم الذي تضعه مايا على الرفّ».",
         [{"at": "shelf", "icon": "shop", "label": "the number on the shelf"}]),
    ]),
    ("Where will we put it?", "وأين سنضعه؟", "damascus", [
        ("Then Karim asks the question nobody wants to hear.",
         "ثم يسأل كريم السؤال الذي لا يريد أحد سماعه.",
         [{"at": "question", "icon": "question", "label": "the question nobody wants"}]),
        ("“If we take 2,000 tonnes, where will we put it? The depot is still "
         "half full from last year.”",
         "«إن أخذنا ألفي طن، فأين سنضعه؟ فالمستودع ما زال نصف ممتلئ من العام "
         "الماضي».",
         [{"at": "half", "icon": "crate", "label": "still half full"}]),
        ("Nobody answers.",
         "لا يجيب أحد.",
         [{"at": "Nobody", "icon": "no_name", "label": "nobody answers"}]),
        ("Unless they can sell it, a discount is not a saving.",
         "وما لم يستطيعوا بيعه، فالخصم ليس وفراً.",
         [{"at": "discount", "icon": "variance", "label": "a discount is not a saving"}]),
        ("It is money sleeping in a warehouse.",
         "بل هو مال نائم في مخزن.",
         [{"at": "sleeping", "icon": "frozen_proj", "label": "money sleeping in a warehouse"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[3], number="Reading 1",
    title="The price at the port is not the price",
    titleAr="السعر في الميناء ليس السعر",
    setting="The Read passage · a seven per cent discount worth ninety "
            "thousand dollars, and the one question that makes it worthless",
    settingAr="نص القراءة · خصم سبعة بالمئة بتسعين ألف دولار، والسؤال الوحيد "
              "الذي يجعله بلا قيمة",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What CFR Lattakia includes, and what it does not",
             "ar": "ما يشمله CFR اللاذقية وما لا يشمله", "icon": "cargo_ship"},
            {"en": "The condition attached to the seven per cent",
             "ar": "الشرط المرتبط بالسبعة بالمئة", "icon": "price_gap"},
            {"en": "The four lines that turn $640 into $712",
             "ar": "الأسطر الأربعة التي تحوّل ٦٤٠ إلى ٧١٢", "icon": "ledger"},
            {"en": "Why Karim's question stops the room",
             "ar": "لماذا يُسكت سؤال كريم الغرفة", "icon": "question"},
        ],
        "teaser": {
            "en": "Ninety thousand dollars of discount, and the Financial "
                 "Manager is not impressed. The depot is half full from last "
                 "year.",
            "ar": "تسعون ألف دولار خصماً، والمديرة المالية غير معجبة. "
                  "فالمستودع نصف ممتلئ من العام الماضي."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "the unit price", "def": "the price of one tonne or item",
             "ar": "سعر الوحدة", "arDef": "سعر طن واحد أو قطعة واحدة",
             "icon": "price_tag"},
            {"term": "customs duty",
             "def": "money paid to the government on imported goods",
             "ar": "الرسم الجمركي", "arDef": "مال يُدفع للحكومة على البضائع "
             "المستوردة", "icon": "deduct"},
            {"term": "the clearance fee",
             "def": "what you pay to get goods out of customs",
             "ar": "أجر التخليص", "arDef": "ما تدفعه لإخراج البضائع من الجمارك",
             "icon": "stamp_ok"},
            {"term": "the landed cost",
             "def": "what the goods really cost us in our own depot",
             "ar": "الكلفة الواصلة", "arDef": "ما تكلّفه البضائع فعلاً في "
             "مستودعنا", "icon": "crate"},
            {"term": "a margin", "def": "the money we add on top of our cost",
             "ar": "الهامش", "arDef": "المال الذي نضيفه فوق كلفتنا",
             "icon": "growth_arrow"},
            {"term": "a volume discount", "def": "money off for a large order",
             "ar": "خصم الكمية", "arDef": "تخفيض مقابل طلب كبير",
             "icon": "price_gap"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A price is not a cost, and a discount is not a saving. The "
              "number that matters is what a tonne costs standing in your own "
              "depot — and only if you can sell it.",
        "ar": "السعر ليس كلفة، والخصم ليس وفراً. الرقم المهم هو ما يكلّفه الطن "
              "واقفاً في مستودعك — وفقط إن استطعت بيعه.",
        "icon": "scale_fair"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What exactly does Westgate offer, and at what price?",
             "ar": "ما تعرضه ويستغيت بالضبط، وبأي سعر؟"},
            {"en": "What does CFR Lattakia include?",
             "ar": "ما يشمله CFR اللاذقية؟"},
            {"en": "What is the condition for the seven per cent?",
             "ar": "ما شرط السبعة بالمئة؟"},
            {"en": "Name three costs Lina adds to the 640 dollars.",
             "ar": "اذكر ثلاث كلف تضيفها لينا إلى الستمئة والأربعين دولاراً."},
            {"en": "Why is Karim worried about the 2,000 tonnes?",
             "ar": "لماذا يقلق كريم من الألفي طن؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Which costs does your company add to a supplier's price? And "
              "who decides the final selling price where you work?",
        "ar": "أي كلف تضيفها شركتك إلى سعر المورّد؟ ومن يقرّر سعر البيع النهائي "
              "في عملك؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3read1")
