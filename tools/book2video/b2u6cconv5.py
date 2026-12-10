# -*- coding: utf-8 -*-
"""Unit 6 case pack, Conversation 5 — one average, two emergencies."""
import common
import _u6spk as S

SPK = S.pair(("karim", S.KARIM_BOARD), ("tarek", S.TAREK_BOARD))

T = common.turns([
    ("karim", "Mr. Tarek, the cover line. Four months. It has said four "
              "months for eight quarters.",
     "سيد طارق، سطر التغطية. أربعة أشهر. قال أربعة أشهر ثمانية أرباع.",
     "neutral",
     [{"at": "Four", "icon": "calendar_q", "label": "four months, eight quarters"}]),
    ("tarek", "Which is why I stopped reading it. A number which never moves "
              "is not telling me anything.",
     "ولهذا توقّفت عن قراءته. فرقمٌ لا يتحرّك أبداً لا يقول لي شيئاً.",
     "firm",
     [{"at": "moves", "icon": "ledger", "label": "not telling me anything"}]),
    ("karim", "It was telling you something and I was averaging it out. Here "
              "is the same tonnage split by grade.",
     "كان يقول لك شيئاً وكنت أنا أُذيبه في المتوسّط. وهذا التونّاج نفسه "
     "مقسوماً بالدرجة.",
     "serious",
     [{"at": "split", "icon": "split", "label": "split by grade"}]),
    ("tarek", "Six lines. Nine days on the 8 mm?",
     "ستة أسطر. تسعة أيام على ثمانية مليمترات؟",
     "concerned",
     [{"at": "Nine", "icon": "cash_tight", "label": "nine days?"}]),
    ("karim", "Nine days on the line that every site in the country buys. "
              "And nineteen hundred tonnes across the 4.8 and the 12, which "
              "at their current rate is about three years.",
     "تسعة أيام على الخطّ الذي يشتريه كل موقع في البلد. وألف وتسعمئة طن على "
     "أربعة وثمانية واثني عشر، وهي بمعدّلهما الحالي نحو ثلاث سنوات.",
     "serious",
     [{"at": "hundred", "icon": "frozen_proj", "label": "1,900 t ≈ three years"}]),
    ("tarek", "So the three years was paying for the nine days, on paper.",
     "فالثلاث سنوات كانت تدفع عن التسعة أيام، على الورق.",
     "serious",
     [{"at": "paying", "icon": "write_off", "label": "dead stock paid the bill"}]),
    ("karim", "On paper. The warehouse averaged to four months. The "
              "warehouse does not have a rate of sale. Only a grade does.",
     "على الورق. بلغ متوسّط المستودع أربعة أشهر. والمستودع ليس له معدّل "
     "بيع. الدرجة وحدها لها.",
     "firm",
     [{"at": "grade", "icon": "factory",
       "label": "only a grade has a rate of sale"}]),
    ("tarek", "The 8 mm is ordered today. What is the fastest?",
     "ثمانية مليمترات يُطلب اليوم. ما الأسرع؟",
     "decisive",
     [{"at": "today", "icon": "po", "label": "ordered today"}]),
    ("karim", "Forty tonnes by air, and the rest by sea behind it. The air "
              "freight is about six thousand dollars.",
     "أربعون طناً جوّاً، والباقي بحراً خلفها. والشحن الجوي نحو ستة آلاف "
     "دولار.",
     "neutral",
     [{"at": "air", "icon": "rush", "label": "40 t by air · $6,000"}]),
    ("tarek", "Order it. Maya's shops standing still for a fortnight costs "
              "more than six thousand and it costs it twice, because the "
              "second time the customer goes somewhere else. Now the 12 mm.",
     "اطلبه. فتوقّف محال مايا أسبوعين يكلّف أكثر من ستة آلاف ويكلّفها "
     "مرّتين، لأنّ العميل في المرة الثانية يذهب إلى مكان آخر. والآن اثنا "
     "عشر مليمتراً.",
     "decisive",
     [{"at": "twice", "icon": "loyalty", "label": "it costs it twice"}]),
    ("karim", "Two fabricators will take it at a discount. It is not a good "
              "price.",
     "مصنّعان سيأخذانه بخصم. وهو ليس سعراً جيداً.",
     "concerned",
     [{"at": "discount", "icon": "price_gap", "label": "not a good price"}]),
    ("tarek", "Three years of storage is not a good price either, and at "
              "least the discount is a number we choose. Approved. And "
              "Karim — six lines from now on. I would rather read something "
              "uncomfortable than something tidy.",
     "وثلاث سنوات من التخزين ليست سعراً جيداً أيضاً، والخصم على الأقل رقم "
     "نختاره نحن. موافَق. وكريم — ستة أسطر من الآن. أفضّل أن أقرأ شيئاً "
     "غير مريح على شيء مرتّب.",
     "firm",
     [{"at": "choose", "icon": "approve",
       "label": "a number we choose"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[6], number="Case Conversation 5",
    title="One average, two emergencies",
    titleAr="متوسّط واحد، وطارئان",
    mode="inPerson",
    setting="Case pack · the boardroom at head office, with the quarterly "
            "stock report on the table",
    settingAr="حزمة الحالات · قاعة المجلس في المكتب الرئيسي، وتقرير المخزون "
              "الربعي على الطاولة",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Why a number that never moves is ignored",
             "ar": "لماذا يُهمَل رقم لا يتحرّك أبداً", "icon": "ledger"},
            {"en": "What Karim admits he was doing",
             "ar": "ما يُقرّ كريم بأنه كان يفعله", "icon": "split"},
            {"en": "Six thousand dollars, approved in one sentence",
             "ar": "ستة آلاف دولار، أُقرّت في جملة واحدة", "icon": "rush"},
            {"en": "Why a chosen loss beats an unchosen one",
             "ar": "لماذا الخسارة المختارة أفضل من غير المختارة",
             "icon": "approve"},
        ],
        "teaser": {
            "en": "An analyst tells a General Manager that a report he has "
                  "produced for two years was calculated at the wrong "
                  "level. Listen to how he does it — and to a manager who "
                  "wants two decisions, not an apology.",
            "ar": "محلّل يقول لمدير عام إنّ تقريراً أنتجه عامين كان يُحسب "
                  "على المستوى الخطأ. فاستمع كيف يفعل ذلك — وإلى مدير يريد "
                  "قرارين، لا اعتذاراً."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "A number which never moves is not telling me "
                     "anything.",
             "def": "why a steady figure is a warning, not comfort",
             "ar": "رقمٌ لا يتحرّك أبداً لا يقول لي شيئاً",
             "arDef": "لماذا الرقم الثابت تحذير لا طمأنة", "icon": "ledger"},
            {"term": "I was averaging it out.",
             "def": "own the method before the finding",
             "ar": "كنت أُذيبه في المتوسّط",
             "arDef": "تحمّل الطريقة قبل النتيجة", "icon": "split"},
            {"term": "The warehouse does not have a rate of sale.",
             "def": "the rule the whole report turns on",
             "ar": "المستودع ليس له معدّل بيع",
             "arDef": "القاعدة التي يدور عليها التقرير كله",
             "icon": "factory"},
            {"term": "It costs it twice.",
             "def": "name the second, invisible cost",
             "ar": "يكلّفها مرّتين",
             "arDef": "سمِّ الكلفة الثانية غير المرئية", "icon": "loyalty"},
            {"term": "At least the discount is a number we choose.",
             "def": "a chosen loss against an imposed one",
             "ar": "الخصم على الأقل رقم نختاره",
             "arDef": "خسارة مختارة مقابل خسارة مفروضة", "icon": "approve"},
            {"term": "I would rather read something uncomfortable than "
                     "something tidy.",
             "def": "ask for the useful report, not the neat one",
             "ar": "أفضّل أن أقرأ شيئاً غير مريح على شيء مرتّب",
             "arDef": "اطلب التقرير النافع، لا الأنيق", "icon": "inspect"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Bring the split figure, the cost of each option and a "
              "recommendation, and own the method before you report the "
              "finding. A loss you choose and size is always better than "
              "one that arrives on its own.",
        "ar": "أحضر الرقم المقسوم، وكلفة كل خيار، وتوصية، وتحمّل الطريقة "
              "قبل أن تبلّغ النتيجة. فالخسارة التي تختارها وتقدّر حجمها "
              "أفضل دائماً من خسارة تأتي بنفسها.",
        "icon": "split"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why had Mr. Tarek stopped reading the cover line?",
             "ar": "لماذا توقّف السيد طارق عن قراءة سطر التغطية؟"},
            {"en": "What does Karim admit he had been doing?",
             "ar": "بماذا يُقرّ كريم أنه كان يفعله؟"},
            {"en": "What does the split by grade show?",
             "ar": "ماذا تُظهر القسمة بالدرجة؟"},
            {"en": "What does Karim mean by “the warehouse does not have a "
                   "rate of sale”?",
             "ar": "ما يعنيه كريم بـ«المستودع ليس له معدّل بيع»؟"},
            {"en": "Why does Mr. Tarek approve six thousand dollars of air "
                   "freight?",
             "ar": "لماذا يُقرّ السيد طارق ستة آلاف دولار شحناً جوّياً؟"},
            {"en": "What is his reasoning on the 12 mm, and what does he ask "
                   "for in future?",
             "ar": "ما منطقه في اثني عشر مليمتراً، وما يطلبه في المستقبل؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A must tell a senior manager that a report A has been "
              "producing for two years was calculated at the wrong level. B "
              "is the manager and wants two decisions out of the meeting, "
              "not an apology. A must bring the split figure, the cost of "
              "each option, and a recommendation.",
        "ar": "على أ أن يقول لمدير كبير إنّ تقريراً كان أ ينتجه عامين "
              "يُحسب على المستوى الخطأ. وب المدير ويريد قرارين من الاجتماع، "
              "لا اعتذاراً. على أ أن يحضر الرقم المقسوم، وكلفة كل خيار، "
              "وتوصية."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6cconv5")
