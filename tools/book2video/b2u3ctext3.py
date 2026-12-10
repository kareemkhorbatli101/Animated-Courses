# -*- coding: utf-8 -*-
"""Unit 3 case pack, Text 3 — the cost that was not a bill."""
import common

P = common.paras([
    ("Nothing to choose", "لا شيء للاختيار بينهما", "bank", [
        ("In January two offers for galvanised wire arrived within a day of "
         "each other.",
         "في كانون الثاني وصل عرضان لسلك مجلفن في يوم واحد تقريباً.",
         [{"at": "two", "icon": "two_docs", "label": "two offers, one day apart"}]),
        ("Lina put them through the ladder — unit price, duty, clearance, "
         "inland transport — and they came out within two dollars of each "
         "other.",
         "أدخلتهما لينا في السلّم — سعر الوحدة، والرسم، والتخليص، والنقل "
         "الداخلي — فخرجا بفرق دولارين.",
         [{"at": "ladder", "icon": "ledger", "label": "four rungs · $2 apart"}]),
        ("On the sheet, there was nothing to choose.",
         "وعلى الورقة، لم يكن هناك ما يُختار بينهما.",
         [{"at": "nothing", "icon": "scale_fair", "label": "nothing to choose"}]),
    ]),
    ("The column that did not exist", "العمود الذي لم يوجد", "bank", [
        ("Then Karim noticed what the sheet had no column for.",
         "ثم لاحظ كريم ما لم يكن للورقة عمود له.",
         [{"at": "column", "icon": "variance", "label": "no column for it"}]),
        ("The first supplier wanted thirty per cent before production and the "
         "balance against documents.",
         "أراد المورّد الأول ثلاثين بالمئة قبل الإنتاج والرصيد مقابل الوثائق.",
         [{"at": "thirty", "icon": "money_part", "label": "30% up front"}]),
        ("The second wanted nothing until ninety days after arrival.",
         "وأراد الثاني لا شيء حتى تسعين يوماً بعد الوصول.",
         [{"at": "ninety", "icon": "credit_line", "label": "nothing for 90 days"}]),
        ("The goods were the same, the landed cost was the same, and one of "
         "them was asking Al-Hasan to find money four months earlier than the "
         "other.",
         "كانت البضاعة نفسها، والكلفة الواصلة نفسها، وأحدهما يطلب من الحسن أن "
         "تجد المال أربعة أشهر قبل الآخر.",
         [{"at": "four", "icon": "cash_tight", "label": "four months earlier"}]),
    ]),
    ("Nine dollars a tonne", "تسعة دولارات للطن", "bank", [
        ("Lina did the arithmetic she had done for the warehouse in November, "
         "and did it the same way.",
         "أجرت لينا الحساب الذي أجرته للمخزن في تشرين الثاني، وبالطريقة نفسها.",
         [{"at": "same", "icon": "ledger", "label": "the same arithmetic as the warehouse"}]),
        ("If money costs the Group something to borrow, then paying early has "
         "a price, and the price is the cost of that money for the number of "
         "days you pay it early.",
         "إن كان المال يكلّف المجموعة شيئاً لاستدانته، فللدفع المبكر سعر، "
         "وسعره كلفة ذلك المال لعدد الأيام التي تدفع فيها مبكراً.",
         [{"at": "price", "icon": "credit_line", "label": "days × rate"}]),
        ("On an order of that size, ninety days of credit was worth about nine "
         "dollars a tonne.",
         "وعلى طلب بذلك الحجم، كان أجل تسعين يوماً يساوي نحو تسعة دولارات للطن.",
         [{"at": "nine", "icon": "money_ready", "label": "90 days ≈ $9/t"}]),
    ]),
    ("Not equal at all", "ليسا متساويين إطلاقاً", "bank", [
        ("So the second supplier was not equal. It was nine dollars a tonne "
         "cheaper, on a product where the whole margin was twenty-six.",
         "فالمورّد الثاني لم يكن مساوياً. بل كان أرخص بتسعة دولارات للطن، على "
         "منتج هامشه كله ستة وعشرون.",
         [{"at": "twenty-six", "icon": "growth_arrow", "label": "$9 of a $26 margin"}]),
        ("Nobody had seen it, because the four costs on the ladder are all "
         "bills that arrive with an amount printed on them,",
         "ولم يره أحد، لأن الكلف الأربع على السلّم كلها فواتير تأتي بمبلغ "
         "مطبوع عليها،",
         [{"at": "printed", "icon": "invoice_new", "label": "bills arrive with an amount"}]),
        ("and this one arrives with nothing printed on it at all.",
         "وهذه تأتي بلا شيء مطبوع عليها إطلاقاً.",
         [{"at": "nothing", "icon": "no_name", "label": "this one arrives blank"}]),
    ]),
    ("A ladder of bills", "سلّم من الفواتير", "bank", [
        ("Lina added a fifth line to the bottom of the sheet and called it the "
         "cost of the money.",
         "أضافت لينا سطراً خامساً في أسفل الورقة وسمّته كلفة المال.",
         [{"at": "fifth", "icon": "handwritten", "label": "a fifth line: the cost of the money"}]),
        ("She was careful about what she said next, because Rami had learned "
         "the ladder that autumn and she did not want him to distrust it.",
         "وكانت حذرة فيما قالته بعد ذلك، لأن رامي تعلّم السلّم في ذلك الخريف "
         "ولم تُرِد أن يفقد الثقة به.",
         [{"at": "careful", "icon": "training", "label": "careful not to break his trust in it"}]),
        ("“The ladder is not wrong,” she said. “It is just a ladder of bills. "
         "Not everything you pay arrives as a bill.”",
         "قالت: «السلّم ليس خطأ. إنه فقط سلّم من الفواتير. وليس كل ما تدفعه "
         "يأتي كفاتورة».",
         [{"at": "bill", "icon": "scale_fair", "label": "not everything you pay is a bill"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[3], number="Case Text 3",
    title="The cost that was not a bill",
    titleAr="الكلفة التي لم تكن فاتورة",
    setting="Case pack · two offers two dollars apart, and a nine-dollar "
            "difference the sheet had no column for",
    settingAr="حزمة الحالات · عرضان بفرق دولارين، وفرق تسعة دولارات لم يكن "
              "للورقة عمود له",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What the two offers looked like on the ladder",
             "ar": "كيف ظهر العرضان على السلّم", "icon": "ledger"},
            {"en": "The difference the sheet did not show",
             "ar": "الفرق الذي لم تظهره الورقة", "icon": "credit_line"},
            {"en": "How Lina put a number on ninety days",
             "ar": "كيف وضعت لينا رقماً على تسعين يوماً", "icon": "money_ready"},
            {"en": "Why she says the ladder is not wrong",
             "ar": "لماذا تقول إن السلّم ليس خطأ", "icon": "scale_fair"},
        ],
        "teaser": {
            "en": "Two suppliers, the same landed cost per tonne. The sheet "
                  "says they are identical. One of them is cheaper. How?",
            "ar": "مورّدان، والكلفة الواصلة للطن نفسها. تقول الورقة إنهما "
                  "متماثلان. وأحدهما أرخص. كيف؟"},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "credit (payment terms)",
             "def": "time allowed to pay after delivery",
             "ar": "أجل (شروط الدفع)", "arDef": "وقت مسموح للدفع بعد التسليم",
             "icon": "credit_line"},
            {"term": "the cost of money",
             "def": "what it costs to use money for a period",
             "ar": "كلفة المال", "arDef": "ما يكلّفه استخدام المال لفترة",
             "icon": "cash_tight"},
            {"term": "a deposit",
             "def": "the first part of the money, paid early",
             "ar": "عربون", "arDef": "الجزء الأول من المال، مبكراً",
             "icon": "money_part"},
            {"term": "the balance", "def": "the rest of the money, paid later",
             "ar": "الرصيد", "arDef": "باقي المال، لاحقاً", "icon": "net_balance"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "The landed-cost ladder is a ladder of bills, and it is accurate "
              "about bills. The cost of paying early arrives with no amount "
              "printed on it — so somebody has to write it in.",
        "ar": "سلّم الكلفة الواصلة سلّم من الفواتير، وهو دقيق في الفواتير. "
              "وكلفة الدفع المبكر تأتي بلا مبلغ مطبوع عليها — فعلى أحد أن "
              "يكتبها.",
        "icon": "credit_line"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did the two offers look like on Lina's sheet?",
             "ar": "كيف ظهر العرضان على ورقة لينا؟"},
            {"en": "What was the difference between them that the sheet did "
                   "not show?",
             "ar": "ما الفرق بينهما الذي لم تظهره الورقة؟"},
            {"en": "How did Lina put a number on ninety days of credit?",
             "ar": "كيف وضعت لينا رقماً على أجل تسعين يوماً؟"},
            {"en": "Which supplier was actually cheaper, and by how much a "
                   "tonne?",
             "ar": "أي مورّد كان أرخص فعلاً، وبكم للطن؟"},
            {"en": "Why does she say the ladder in the book is not wrong?",
             "ar": "لماذا تقول إن السلّم في الكتاب ليس خطأ؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Lina added a line that no supplier will ever invoice. How would "
              "you explain it to a manager who says “we only count real "
              "costs”?",
        "ar": "أضافت لينا سطراً لن يُفوتر عليه مورّد أبداً. كيف تفسّره لمدير "
              "يقول «نحن نحسب الكلف الحقيقية فقط»؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3ctext3")
