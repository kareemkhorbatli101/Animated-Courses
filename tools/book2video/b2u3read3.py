# -*- coding: utf-8 -*-
"""Unit 3, Reading 3 — Part 8 Consolidation: the discount that was not a saving."""
import common

P = common.paras([
    ("Two sheets on one desk", "ورقتان على مكتب واحد", "boardroom", [
        ("On Thursday the two sheets meet on Mr. Tarek's desk.",
         "يوم الخميس تلتقي الورقتان على مكتب السيد طارق.",
         [{"at": "sheets", "icon": "two_docs", "label": "two sheets, one desk"}]),
        ("Rami's sheet says the seven per cent is worth ninety thousand "
         "dollars.",
         "ورقة رامي تقول إن السبعة بالمئة تساوي تسعين ألف دولار.",
         [{"at": "ninety", "icon": "windfall", "label": "the discount: $90,000"}]),
        ("Lina's sheet says that two thousand tonnes will not move until "
         "spring,",
         "وورقة لينا تقول إن ألفي طن لن تتحرّك حتى الربيع،",
         [{"at": "spring", "icon": "frozen_proj", "label": "it won't move until spring"}]),
        ("and that holding them costs storage, insurance, and money that "
         "cannot be used for anything else.",
         "وأن الاحتفاظ بها يكلّف تخزيناً وتأميناً ومالاً لا يمكن استخدامه في "
         "شيء آخر.",
         [{"at": "insurance", "icon": "cash_tight", "label": "storage · insurance · money locked up"}]),
    ]),
    ("And the cost of taking it?", "وكلفة أخذه؟", "boardroom", [
        ("Mr. Tarek reads both.",
         "يقرأ السيد طارق كلتيهما.",
         [{"at": "both", "icon": "inspect", "label": "he reads both"}]),
        ("“So the discount is ninety thousand,” he says, “and the cost of "
         "taking it is?”",
         "يقول: «إذاً الخصم تسعون ألفاً، وكلفة أخذه؟»",
         [{"at": "cost", "icon": "question", "label": "and the cost of taking it?"}]),
        ("Lina has the number ready. “Over six months, about seventy-four "
         "thousand.",
         "لينا لديها الرقم جاهزاً: «على ستة أشهر، نحو أربعة وسبعين ألفاً.",
         [{"at": "seventy-four", "icon": "profit_loss", "label": "$74,000 over six months"}]),
        ("And that is if nothing goes wrong.”",
         "وهذا إن لم يحدث خطأ».",
         [{"at": "wrong", "icon": "flag_alert", "label": "if nothing goes wrong"}]),
    ]),
    ("Rami does not argue", "رامي لا يجادل", "boardroom", [
        ("Rami does not argue. He has learned something this week, and he says "
         "it out loud.",
         "رامي لا يجادل. فقد تعلّم شيئاً هذا الأسبوع، ويقوله بصوت عالٍ.",
         [{"at": "learned", "icon": "training", "label": "he says it out loud"}]),
        ("“Then 1,200 at five per cent is the better deal, even though the "
         "percentage is smaller.",
         "«إذاً ألف ومئتان بخمسة بالمئة هي الصفقة الأفضل، مع أن النسبة أصغر.",
         [{"at": "better", "icon": "scale_fair", "label": "smaller percentage, better deal"}]),
        ("We take what we can sell.”",
         "نأخذ ما نستطيع بيعه».",
         [{"at": "sell", "icon": "shop", "label": "take what you can sell"}]),
    ]),
    ("One line added by hand", "سطر واحد مضاف بخطّ اليد", "boardroom", [
        ("Mr. Tarek signs the 1,200.",
         "يوقّع السيد طارق على الألف والمئتين.",
         [{"at": "signs", "icon": "approve", "label": "signed: 1,200 t"}]),
        ("Then he adds one line to the order by hand: the price is firm until "
         "30 November, unless the market moves more than three per cent.",
         "ثم يضيف سطراً واحداً إلى الطلب بخطّ يده: السعر ثابت حتى الثلاثين من "
         "تشرين الثاني، إلا إذا تحرّك السوق أكثر من ثلاثة بالمئة.",
         [{"at": "firm", "icon": "handwritten", "label": "firm to 30 Nov, unless >3%"}]),
        ("“If the market moves,” he says, “I want to read it in the contract, "
         "not hear it on the telephone in December.”",
         "ويقول: «إن تحرّك السوق، أريد أن أقرأه في العقد، لا أن أسمعه على "
         "الهاتف في كانون الأول».",
         [{"at": "contract", "icon": "contract", "label": "in the contract, not on the phone"}]),
    ]),
    ("The same conversation, for once", "المحادثة نفسها، لمرة واحدة",
     "damascus", [
        ("Rami sends the confirmation at four o'clock.",
         "يرسل رامي التأكيد في الرابعة.",
         [{"at": "four", "icon": "email_confirm", "label": "confirmed at four"}]),
        ("Downstairs, Lina is already converting 712 dollars into Syrian "
         "pounds for Maya's price card.",
         "وفي الأسفل، لينا تحوّل سبعمئة واثني عشر دولاراً إلى ليرات سورية "
         "لبطاقة سعر مايا.",
         [{"at": "converting", "icon": "exchange", "label": "$712 → Syrian pounds"}]),
        ("The deal abroad and the price at home are, for once, the same "
         "conversation.",
         "فالصفقة في الخارج والسعر في الداخل، لمرة واحدة، محادثة واحدة.",
         [{"at": "same", "icon": "partnership", "label": "one conversation, at last"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[3], number="Reading 3",
    title="The discount that was not a saving",
    titleAr="الخصم الذي لم يكن وفراً",
    setting="Consolidation · ninety thousand dollars of discount against "
            "seventy-four thousand of cost, and one line written in by hand",
    settingAr="تثبيت · تسعون ألف دولار خصماً مقابل أربعة وسبعين ألفاً كلفةً، "
              "وسطر واحد مكتوب بخطّ اليد",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What each of the two sheets says",
             "ar": "ما تقوله كل من الورقتين", "icon": "two_docs"},
            {"en": "The cost of holding 2,000 tonnes for six months",
             "ar": "كلفة الاحتفاظ بألفي طن ستة أشهر", "icon": "profit_loss"},
            {"en": "What Rami has learned, in his own words",
             "ar": "ما تعلّمه رامي، بكلماته", "icon": "training"},
            {"en": "The line Mr. Tarek writes in by hand, and why",
             "ar": "السطر الذي يكتبه السيد طارق بيده، ولماذا", "icon": "handwritten"},
        ],
        "teaser": {
            "en": "Seven per cent beats five per cent — until somebody prices "
                  "the warehouse. Then the smaller discount wins.",
            "ar": "سبعة بالمئة تتفوق على خمسة — حتى يحسب أحدهم كلفة المخزن. "
                  "فيفوز الخصم الأصغر."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "storage", "def": "keeping goods in a warehouse",
             "ar": "التخزين", "arDef": "حفظ البضاعة في مخزن", "icon": "crate"},
            {"term": "insurance", "def": "protection you pay for",
             "ar": "التأمين", "arDef": "حماية تدفع ثمنها", "icon": "shield"},
            {"term": "to convert", "def": "to change one currency into another",
             "ar": "يحوّل", "arDef": "يغيّر عملة إلى أخرى", "icon": "exchange"},
            {"term": "firm (of a price)", "def": "not changing",
             "ar": "ثابت (عن سعر)", "arDef": "لا يتغيّر", "icon": "freeze"},
            {"term": "a better deal",
             "def": "the agreement that leaves you better off",
             "ar": "صفقة أفضل", "arDef": "الاتفاق الذي يتركك في حال أفضل",
             "icon": "scale_fair"},
            {"term": "money that cannot be used",
             "def": "cash locked up in stock",
             "ar": "مال لا يمكن استخدامه", "arDef": "نقد محتجز في البضاعة",
             "icon": "cash_tight"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A discount is only a saving if you can sell what it makes you "
              "buy. Price the warehouse before you celebrate the percentage — "
              "and put the condition in the contract, not in a phone call.",
        "ar": "الخصم ليس وفراً إلا إن استطعت بيع ما يجعلك تشتريه. احسب كلفة "
              "المخزن قبل أن تحتفل بالنسبة — وضع الشرط في العقد، لا في مكالمة.",
        "icon": "contract"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What is the cost of holding 2,000 tonnes for six months?",
             "ar": "ما كلفة الاحتفاظ بألفي طن ستة أشهر؟"},
            {"en": "What has Rami learned?",
             "ar": "ما تعلّمه رامي؟"},
            {"en": "What line does Mr. Tarek add by hand, and why?",
             "ar": "أي سطر يضيفه السيد طارق بخطّ يده، ولماذا؟"},
            {"en": "What is Lina doing downstairs?",
             "ar": "ما تفعله لينا في الأسفل؟"},
            {"en": "Why does the writer say the two conversations are “for "
                   "once, the same”?",
             "ar": "لماذا يقول الكاتب إن المحادثتين «لمرة واحدة، واحدة»؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Was Mr. Tarek right to refuse the bigger discount? And how "
              "would you explain “money asleep is money lost” to a new "
              "colleague?",
        "ar": "هل كان السيد طارق محقاً في رفض الخصم الأكبر؟ وكيف تفسّر «المال "
              "النائم مال ضائع» لزميل جديد؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3read3")
