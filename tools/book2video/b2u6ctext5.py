# -*- coding: utf-8 -*-
"""Unit 6 case pack, Text 5 — four months of cover, and nine days of it."""
import common

P = common.paras([
    ("A number which does not move", "رقم لا يتحرّك", "boardroom", [
        ("Karim's quarterly line said what it had said for two years. Total "
         "stock, 6,400 tonnes of steel.",
         "قال سطر كريم الربعي ما قاله عامين. إجمالي المخزون، ستة آلاف "
         "وأربعمئة طن من الحديد.",
         [{"at": "Total", "icon": "steel", "label": "6,400 tonnes"}]),
        ("Rate of sale, sixteen hundred tonnes a quarter. Cover, four "
         "months.",
         "معدّل البيع، ألف وستمئة طن في الربع. التغطية، أربعة أشهر.",
         [{"at": "Cover", "icon": "calendar_q", "label": "cover: four months"}]),
        ("Mr. Tarek had stopped reading that line some time ago, because a "
         "number which does not move is not information.",
         "كان السيد طارق قد توقّف عن قراءة ذلك السطر منذ حين، لأنّ رقماً لا "
         "يتحرّك ليس معلومة.",
         [{"at": "information", "icon": "ledger",
           "label": "not information"}]),
    ]),
    ("The four months disappear", "تختفي الأشهر الأربعة", "boardroom", [
        ("Then Ms. Dana sent him the same figure split into the six grades "
         "the Group actually sells, and the four months disappeared.",
         "ثم أرسلت إليه السيدة دانا الرقم نفسه مقسوماً إلى الدرجات الست "
         "التي تبيعها المجموعة فعلاً، فاختفت الأشهر الأربعة.",
         [{"at": "split", "icon": "split", "label": "split into six grades"}]),
        ("Two of the six lines were healthy: eight and nine weeks of cover, "
         "which is roughly what the business wants.",
         "خطّان من الستة كانا سليمين: ثمانية وتسعة أسابيع تغطية، وهو تقريباً "
         "ما يريده العمل.",
         [{"at": "healthy", "icon": "growth_arrow", "label": "8 and 9 weeks"}]),
        ("One line, the 8 mm rebar that every site in the country uses, held "
         "nine days.",
         "وخطّ واحد، حديد التسليح ثمانية مليمترات الذي يستخدمه كل موقع في "
         "البلد، حمل تسعة أيام.",
         [{"at": "nine", "icon": "cash_tight", "label": "8 mm: nine days"}]),
        ("And two lines — the 4.8 mm which came back from Westgate as a "
         "discount, and the 12 mm the Group stopped quoting eighteen months "
         "ago — together held nineteen hundred tonnes, which at their "
         "current rate of sale is about three years.",
         "وخطّان — أربعة وثمانية مليمترات الذي عاد من ويستغيت كخصم، واثنا "
         "عشر مليمتراً الذي توقّفت المجموعة عن تسعيره قبل ثمانية عشر شهراً — "
         "حملا معاً ألفاً وتسعمئة طن، وهي بمعدّل بيعهما الحالي نحو ثلاث "
         "سنوات.",
         [{"at": "three", "icon": "frozen_proj", "label": "1,900 t ≈ three years"}]),
    ]),
    ("Arithmetically perfect", "كاملٌ حسابياً", "boardroom", [
        ("The average was arithmetically perfect and commercially "
         "meaningless.",
         "كان المتوسّط كاملاً حسابياً وبلا معنى تجارياً.",
         [{"at": "average", "icon": "scale_fair",
           "label": "perfect, and meaningless"}]),
        ("Nineteen hundred tonnes of stock which nobody is asking for had "
         "been quietly subsidising the number that described the stock "
         "everybody is asking for.",
         "ألف وتسعمئة طن من مخزون لا يسأل عنه أحد كانت تدعم بهدوء الرقم "
         "الذي يصف المخزون الذي يسأل عنه الجميع.",
         [{"at": "subsidising", "icon": "write_off", "label": "dead stock, hiding live"}]),
        ("Nobody had hidden anything. The figure had simply been calculated "
         "at the level of the warehouse, and a warehouse does not have a "
         "rate of sale. Only a line does.",
         "لم يُخفِ أحد شيئاً. فالرقم حُسب بسهولة على مستوى المستودع، "
         "والمستودع ليس له معدّل بيع. الخطّ وحده له.",
         [{"at": "warehouse", "icon": "factory",
           "label": "a warehouse has no rate of sale"}]),
    ]),
    ("Two decisions, both easy now",
     "قرارانِ، كلاهما سهل الآن", "boardroom", [
        ("The decisions were not difficult once the figure was honest.",
         "لم تكن القرارات صعبة بعد أن صار الرقم صادقاً.",
         [{"at": "honest", "icon": "approve", "label": "an honest figure first"}]),
        ("The 8 mm was ordered the same afternoon, by air for the first "
         "forty tonnes, which is expensive and was cheaper than Ms. Maya's "
         "shops standing still.",
         "طُلب ثمانية مليمترات بعد الظهر نفسه، جوّاً للأربعين طناً الأولى، "
         "وهو مكلف وكان أرخص من توقّف محال السيدة مايا.",
         [{"at": "air", "icon": "rush", "label": "40 t by air"}]),
        ("The 12 mm was offered to two fabricators at a discount which Mr. "
         "Tarek approved in one line, because stock which takes three years "
         "to sell will cost more in storage than the discount costs now.",
         "وعُرض اثنا عشر مليمتراً على مصنّعَين بخصم أقرّه السيد طارق في سطر "
         "واحد، لأنّ مخزوناً يستغرق ثلاث سنوات ليُباع سيكلّف تخزيناً أكثر "
         "مما يكلّفه الخصم الآن.",
         [{"at": "discount", "icon": "price_gap", "label": "sold at a discount"}]),
    ]),
    ("Six lines instead of one", "ستة أسطر بدل واحد", "boardroom", [
        ("Karim's report has six lines instead of one.",
         "تقرير كريم فيه ستة أسطر بدل واحد.",
         [{"at": "six", "icon": "log_list", "label": "six lines"}]),
        ("It is longer, it is less comfortable, and for the first time in "
         "two years somebody reads it.",
         "إنه أطول، وأقلّ راحة، ولأول مرة في عامين يقرأه أحد.",
         [{"at": "reads", "icon": "inspect", "label": "and somebody reads it"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[6], number="Case Text 5",
    title="Four months of cover, and nine days of it",
    titleAr="أربعة أشهر تغطية، وتسعة أيام منها",
    setting="Case pack · an average that was arithmetically perfect and hid "
            "two emergencies at once",
    settingAr="حزمة الحالات · متوسّط كامل حسابياً أخفى طارئين في وقت واحد",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Why Mr. Tarek had stopped reading the line",
             "ar": "لماذا توقّف السيد طارق عن قراءة السطر", "icon": "ledger"},
            {"en": "The same tonnage, split six ways",
             "ar": "التونّاج نفسه، مقسوماً ستّة أقسام", "icon": "split"},
            {"en": "Nine days on one line, three years on two",
             "ar": "تسعة أيام على خطّ، وثلاث سنوات على اثنين",
             "icon": "frozen_proj"},
            {"en": "Two decisions, taken the same afternoon",
             "ar": "قرارانِ، اتُّخذا بعد الظهر نفسه", "icon": "rush"},
        ],
        "teaser": {
            "en": "The warehouse held four months of cover for eight "
                  "quarters in a row. Split by grade, the same tonnage "
                  "showed nine days of the line everybody buys and three "
                  "years of the lines nobody does.",
            "ar": "حمل المستودع أربعة أشهر تغطية ثمانية أرباع متتالية. وعند "
                  "القسمة بالدرجة، أظهر التونّاج نفسه تسعة أيام من الخطّ "
                  "الذي يشتريه الجميع وثلاث سنوات من الخطوط التي لا "
                  "يشتريها أحد."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "cover",
             "def": "how long the stock will last at the current rate of "
                    "sale",
             "ar": "التغطية",
             "arDef": "كم سيكفي المخزون بمعدّل البيع الحالي",
             "icon": "schedule"},
            {"term": "a line",
             "def": "one grade or product the company sells",
             "ar": "خطّ", "arDef": "درجة أو منتج واحد تبيعه الشركة",
             "icon": "log_list"},
            {"term": "to subsidise",
             "def": "to make another number look better than it is",
             "ar": "يدعم", "arDef": "يجعل رقماً آخر يبدو أفضل مما هو",
             "icon": "write_off"},
            {"term": "dead stock",
             "def": "goods nobody is asking for any more",
             "ar": "مخزون ميت", "arDef": "بضاعة لا يسأل عنها أحد بعد الآن",
             "icon": "frozen_proj"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Cover must be calculated where the rate of sale lives, which "
              "is the line and never the warehouse. One average can hide an "
              "emergency and a graveyard in the same figure, and be "
              "perfectly correct while it does it.",
        "ar": "يجب حساب التغطية حيث يسكن معدّل البيع، وهو الخطّ لا المستودع "
              "أبداً. فمتوسّط واحد يستطيع أن يخفي طارئاً ومقبرة في الرقم "
              "نفسه، وأن يكون صحيحاً تماماً وهو يفعل ذلك.",
        "icon": "split"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What had Karim's quarterly line said, and why had Mr. "
                   "Tarek stopped reading it?",
             "ar": "ما قاله سطر كريم الربعي، ولماذا توقّف السيد طارق عن "
                   "قراءته؟"},
            {"en": "What happened when the figure was split into six "
                   "grades?",
             "ar": "ماذا حدث حين قُسم الرقم إلى ست درجات؟"},
            {"en": "Which line was the emergency, and which two were the "
                   "dead weight?",
             "ar": "أيّ خطّ كان الطارئ، وأيّ خطّين كانا الثقل الميت؟"},
            {"en": "Why was the four-month average “commercially "
                   "meaningless”?",
             "ar": "لماذا كان متوسّط الأشهر الأربعة «بلا معنى تجارياً»؟"},
            {"en": "Why can cover not be calculated at the level of a "
                   "warehouse?",
             "ar": "لماذا لا يمكن حساب التغطية على مستوى المستودع؟"},
            {"en": "What two decisions were taken, and what was the "
                   "reasoning for each?",
             "ar": "أيّ قرارين اتُّخذا، وما المنطق لكلٍّ منهما؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن الأمر",
        "en": "The average was not a lie and nobody was blamed. Yet it cost "
              "the Group two years. What single report in your company is "
              "calculated at the wrong level, and who would have to agree "
              "to split it?",
        "ar": "لم يكن المتوسّط كذبة ولم يُلم أحد. ومع ذلك كلّف المجموعة "
              "عامين. فأيّ تقرير واحد في شركتك يُحسب على المستوى الخطأ، "
              "ومن سيلزم أن يوافق على قسمته؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6ctext5")
