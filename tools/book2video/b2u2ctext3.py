# -*- coding: utf-8 -*-
"""Unit 2 case pack, Text 3 — two of the Group's own rules forbid each other."""
import common

P = common.paras([
    ("The condition in the last line", "الشرط في السطر الأخير", "port", [
        ("Westgate's offer had a condition in the last line, and Rami did not "
         "notice it until the second reading.",
         "كان في السطر الأخير من عرض ويستغيت شرط، ولم يلاحظه رامي إلا في القراءة "
         "الثانية.",
         [{"at": "condition", "icon": "inspect", "label": "the last line"}]),
        ("Sixty days instead of ninety, for an order of two machines, placed "
         "before the end of the month.",
         "ستون يوماً بدل تسعين، لطلب آلتين، يُقدَّم قبل نهاية الشهر.",
         [{"at": "Sixty", "icon": "clock_fast", "label": "60 days · 2 machines · this month"}]),
        ("And a deposit of twenty per cent before the factory starts work.",
         "وعربون بعشرين بالمئة قبل أن يبدأ المصنع العمل.",
         [{"at": "deposit", "icon": "money_part", "label": "20% deposit first"}]),
    ]),
    ("A rule, not a preference", "قاعدة لا تفضيل", "bank", [
        ("Al-Hasan has a rule about deposits, and the rule is not a preference.",
         "لدى الحسن قاعدة بشأن العرابين، وهي ليست تفضيلاً.",
         [{"at": "rule", "icon": "block_rule", "label": "a rule, not a preference"}]),
        ("You mustn't pay a new supplier before the goods arrive.",
         "لا يجوز أن تدفع لمورّد جديد قبل وصول البضائع.",
         [{"at": "mustn", "icon": "no_stamp", "label": "mustn’t pay in advance"}]),
        ("It was written after a year in which the Group lost money twice to "
         "companies that took a payment and then stopped answering.",
         "كُتبت بعد عام خسرت فيه المجموعة مالاً مرتين لشركات أخذت الدفعة ثم "
         "توقفت عن الرد.",
         [{"at": "twice", "icon": "write_off", "label": "lost money twice"}]),
        ("And it has no exceptions in it.",
         "وليس فيها استثناءات.",
         [{"at": "exceptions", "icon": "padlock", "label": "no exceptions"}]),
    ]),
    ("Both right, both impossible", "كلتاهما صحيحة، وكلتاهما مستحيلة", "boardroom", [
        ("So two sentences the Group believes in now point in opposite "
         "directions.",
         "وهكذا صارت جملتان تؤمن بهما المجموعة تشيران إلى اتجاهين متعاكسين.",
         [{"at": "opposite", "icon": "split", "label": "opposite directions"}]),
        ("Chemac must have the machines before the winter, which means ordering "
         "this month, which means a deposit.",
         "على شيماك أن تحصل على الآلات قبل الشتاء، ما يعني الطلب هذا الشهر، ما "
         "يعني عرباناً.",
         [{"at": "must", "icon": "due_date", "label": "must order this month"}]),
        ("And Bashak mustn't send a deposit to a company it has never used.",
         "ولا يجوز لباشاك أن ترسل عرباناً لشركة لم تتعامل معها قطّ.",
         [{"at": "mustn", "icon": "block_rule", "label": "mustn’t pay a stranger"}]),
        ("Both sentences are right. Both cannot be obeyed.",
         "كلتا الجملتين صحيحة. ولا يمكن طاعتهما معاً.",
         [{"at": "obeyed", "icon": "scale_fair", "label": "both right · both impossible"}]),
    ]),
    ("Not an exception", "ليس استثناءً", "bank", [
        ("Rami did not ask for an exception, which would have moved the problem "
         "to somebody else's desk without changing it.",
         "لم يطلب رامي استثناءً، فذلك كان سينقل المشكلة إلى مكتب شخص آخر دون أن "
         "يغيّرها.",
         [{"at": "exception", "icon": "delegate", "label": "an exception moves it"}]),
        ("He looked for a third option, and he found two.",
         "بحث عن خيار ثالث، فوجد خيارين.",
         [{"at": "third", "icon": "split", "label": "he found two"}]),
        ("A bank guarantee: Bashak's bank holds the twenty per cent and releases "
         "it when the machines ship.",
         "ضمان مصرفي: يحتفظ مصرف باشاك بالعشرين بالمئة ويفرج عنها عند شحن "
         "الآلات.",
         [{"at": "guarantee", "icon": "bank_chain", "label": "the bank holds it"}]),
        ("So Westgate is protected and no money leaves the Group early.",
         "فتكون ويستغيت محمية ولا يخرج مال من المجموعة مبكراً.",
         [{"at": "protected", "icon": "shield", "label": "both sides protected"}]),
        ("Or a letter of credit, which does the same thing in a more formal and "
         "slower way.",
         "أو اعتماد مستندي، وهو يفعل الشيء نفسه بطريقة أكثر رسمية وأبطأ.",
         [{"at": "credit", "icon": "lc", "label": "or a letter of credit"}]),
    ]),
    ("Four hundred dollars", "أربعمئة دولار", "boardroom", [
        ("Lina approved the guarantee in an afternoon.",
         "وافقت لينا على الضمان في عصر واحد.",
         [{"at": "approved", "icon": "approve", "label": "approved in an afternoon"}]),
        ("The cost was four hundred dollars, which is what the Group paid to "
         "keep both of its rules.",
         "كانت الكلفة أربعمئة دولار، وهي ما دفعته المجموعة لتحتفظ بقاعدتيها "
         "كلتيهما.",
         [{"at": "hundred", "icon": "money_ready", "label": "$400 to keep both rules"}]),
        ("Mr. Tarek put the case in the procedure afterwards, in one line.",
         "وأدرج السيد طارق الحالة في الإجراء بعد ذلك، في سطر واحد.",
         [{"at": "procedure", "icon": "contract", "label": "into the procedure"}]),
        ("Where two rules collide, the answer is usually an instrument, not an "
         "exception.",
         "حيث تتعارض قاعدتان، يكون الجواب عادةً أداةً مالية، لا استثناءً.",
         [{"at": "instrument", "icon": "lc", "label": "an instrument, not an exception"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[2], number="Case Text 3",
    title="Two rules that forbid each other",
    titleAr="قاعدتان تمنع كلّ منهما الأخرى",
    setting="the last line of an offer · must order this month, mustn’t pay in "
            "advance, and four hundred dollars",
    settingAr="السطر الأخير من عرض · يجب الطلب هذا الشهر، ولا يجوز الدفع "
              "مقدّماً، وأربعمئة دولار",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "The three conditions in Westgate’s offer",
             "ar": "الشروط الثلاثة في عرض ويستغيت", "icon": "clock_fast"},
            {"en": "Why the deposit rule has no exceptions",
             "ar": "لماذا لا استثناءات في قاعدة العربون", "icon": "write_off"},
            {"en": "Why Rami did not ask for an exception",
             "ar": "لماذا لم يطلب رامي استثناءً", "icon": "delegate"},
            {"en": "How a bank guarantee keeps both rules",
             "ar": "كيف يحفظ الضمان المصرفي القاعدتين", "icon": "bank_chain"},
        ],
        "teaser": {
            "en": "Two sentences Al-Hasan believes in, pointing in opposite "
                  "directions. Both are right, and obeying either one breaks "
                  "the other.",
            "ar": "جملتان تؤمن بهما الحسن تشيران إلى اتجاهين متعاكسين. كلتاهما "
                  "صحيحة، وطاعة إحداهما تخرق الأخرى."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "a deposit", "def": "money paid before the work starts",
             "ar": "عربون", "arDef": "مال يُدفع قبل بدء العمل", "icon": "money_part"},
            {"term": "a bank guarantee",
             "def": "a bank’s promise to pay if one side fails",
             "ar": "ضمان مصرفي", "arDef": "وعد من المصرف بالدفع إن أخفق طرف",
             "icon": "bank_chain"},
            {"term": "a letter of credit",
             "def": "a bank document that pays the seller on proof of shipment",
             "ar": "اعتماد مستندي", "arDef": "مستند مصرفي يدفع للبائع عند إثبات "
                                              "الشحن",
             "icon": "lc"},
            {"term": "forbidden", "def": "not allowed, with no exceptions",
             "ar": "محرَّم", "arDef": "غير مسموح، بلا استثناءات", "icon": "block_rule"},
            {"term": "an exception", "def": "a permission to break a rule once",
             "ar": "استثناء", "arDef": "إذن بخرق قاعدة مرة واحدة", "icon": "delegate"},
            {"term": "to release money",
             "def": "to let a payment go to the other side",
             "ar": "يفرج عن المال", "arDef": "يسمح بوصول الدفعة إلى الطرف الآخر",
             "icon": "money_ready"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "When two of your own rules collide, do not ask which to break. "
              "Ask what instrument satisfies both — it usually exists, and it "
              "usually costs less than the argument.",
        "ar": "حين تتعارض قاعدتان من قواعدك، لا تسأل أيّهما تخرق. اسأل أي أداة "
              "تُرضي كلتيهما — فهي موجودة عادةً، وكلفتها أقل من الجدال عادةً.",
        "icon": "lc"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What were the three conditions in Westgate’s offer?",
             "ar": "ما الشروط الثلاثة في عرض ويستغيت؟"},
            {"en": "What is the deposit rule, and why was it written?",
             "ar": "ما قاعدة العربون، ولماذا كُتبت؟"},
            {"en": "Explain how the two rules forbid each other.",
             "ar": "اشرح كيف تمنع كل من القاعدتين الأخرى."},
            {"en": "Why did Rami not simply ask for an exception?",
             "ar": "لماذا لم يطلب رامي استثناءً ببساطة؟"},
            {"en": "What did the whole thing cost, and what did it buy?",
             "ar": "ما كلفة الأمر كله، وما الذي اشتراه؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Mr. Tarek says the answer to two colliding rules is usually an "
              "instrument, not an exception. Name a collision in your own work "
              "and look for the instrument.",
        "ar": "يقول السيد طارق إن جواب تعارض قاعدتين هو أداة عادةً لا استثناء. "
              "اذكر تعارضاً في عملك وابحث عن الأداة."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2ctext3")
