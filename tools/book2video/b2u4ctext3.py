# -*- coding: utf-8 -*-
"""Unit 4 case pack, Text 3 — three hundred and forty dollars nobody agreed."""
import common

P = common.paras([
    ("Seven hundred and twenty-nine thousand, two hundred and sixty",
     "سبعمئة وتسعة وعشرون ألفاً ومئتان وستون", "bank", [
        ("The invoice said seven hundred and twenty-nine thousand six "
         "hundred dollars. Westgate received two hundred and sixty dollars "
         "less than that, and eighty less again.",
         "قالت الفاتورة سبعمئة وتسعة وعشرين ألفاً وستمئة دولار. واستلمت "
         "ويستغيت أقلّ من ذلك بمئتين وستين دولاراً، وبثمانين أخرى.",
         [{"at": "invoice", "icon": "invoice_due", "label": "invoiced $729,600"}]),
        ("The difference was three hundred and forty dollars, taken in the "
         "middle.",
         "وكان الفرق ثلاثمئة وأربعين دولاراً، أُخذت في المنتصف.",
         [{"at": "difference", "icon": "deduct", "label": "$340 short"}]),
        ("Al-Hasan's bank had charged its own fee and deducted it before "
         "sending.",
         "كان بنك الحسن قد اقتطع أجره قبل الإرسال.",
         [{"at": "deducted", "icon": "bank_send", "label": "our bank's fee"}]),
    ]),
    ("Three banks, three fees", "ثلاثة بنوك، ثلاثة أجور", "bank", [
        ("A correspondent bank in Europe had taken a handling fee as the "
         "money passed through.",
         "وأخذ بنك مراسل في أوروبا أجر مناولة وهو يمرّ بالمال.",
         [{"at": "correspondent", "icon": "bank_chain",
           "label": "a correspondent bank"}]),
        ("Westgate's bank had taken a receiving fee at the other end.",
         "وأخذ بنك ويستغيت أجر استلام في الطرف الآخر.",
         [{"at": "receiving", "icon": "swift", "label": "a receiving fee"}]),
        ("Westgate's accounts department recorded the invoice as part-paid "
         "and sent a statement showing three hundred and forty dollars "
         "outstanding.",
         "وسجّلت دائرة حسابات ويستغيت الفاتورة مدفوعة جزئياً وأرسلت كشفاً "
         "يُظهر ثلاثمئة وأربعين دولاراً مستحقّة.",
         [{"at": "part", "icon": "money_part", "label": "recorded part-paid"}]),
        ("Their system would not release the goods against a part-paid "
         "invoice.",
         "ولم يكن نظامهم يُفرج عن البضاعة مقابل فاتورة مدفوعة جزئياً.",
         [{"at": "release", "icon": "block_rule", "label": "no release"}]),
    ]),
    ("Page two, at the bottom", "الصفحة الثانية، في الأسفل", "damascus", [
        ("Karim found the clause that afternoon, in the order confirmation "
         "which Al-Hasan had received and filed and read.",
         "وجد كريم البند بعد الظهر، في تأكيد الطلب الذي كانت الحسن قد "
         "استلمته وأرشفته وقرأته.",
         [{"at": "clause", "icon": "contract", "label": "in the confirmation"}]),
        ("All bank charges are for the account of the remitter.",
         "كل أجور البنوك على حساب المُحوِّل.",
         [{"at": "remitter", "icon": "sha_our",
           "label": "“charges for the remitter”"}]),
        ("It meant Al-Hasan was going to pay every fee on the route, not "
         "only its own. In bank language that instruction has a code, and "
         "nobody had given it.",
         "ومعناه أنّ الحسن ستدفع كل أجر على الطريق، لا أجرها فقط. ولتلك "
         "التعليمة رمز في لغة البنوك، ولم يعطه أحد.",
         [{"at": "code", "icon": "no_stamp", "label": "the code nobody gave"}]),
    ]),
    ("Twenty-eight cents a tonne", "ثمانية وعشرون سنتاً للطن", "damascus", [
        ("Three hundred and forty dollars on a shipment of twelve hundred "
         "tonnes is twenty-eight cents a tonne.",
         "ثلاثمئة وأربعون دولاراً على شحنة ألف ومئتي طن هي ثمانية وعشرون "
         "سنتاً للطن.",
         [{"at": "cents", "icon": "price_tag", "label": "$0.28 a tonne"}]),
        ("Lina paid it the same day and was not troubled by the amount.",
         "دفعتها لينا في اليوم نفسه ولم يقلقها المبلغ.",
         [{"at": "paid", "icon": "paid", "label": "paid the same day"}]),
        ("She was troubled by the two days it took, and by what Karim said "
         "when she asked him how many of their suppliers had the same "
         "clause.",
         "بل أقلقها اليومان الذين استغرقتهما، وما قاله كريم حين سألته كم من "
         "مورّديهم عنده البند نفسه.",
         [{"at": "two", "icon": "clock_late", "label": "two days lost"}]),
    ]),
    ("Seven out of eleven", "سبعة من أحد عشر", "damascus", [
        ("He checked eleven order confirmations that week. Seven had it.",
         "راجع أحد عشر تأكيد طلب ذلك الأسبوع. سبعة عندها البند.",
         [{"at": "Seven", "icon": "audit_trail", "label": "7 of 11"}]),
        ("On four of those seven Al-Hasan had paid charges shared, which "
         "meant four suppliers were carrying small shortfalls on their "
         "statements.",
         "وعلى أربعة من تلك السبعة كانت الحسن تدفع أجوراً مُقسَّمة، ومعناه "
         "أنّ أربعة مورّدين يحملون نقصاً صغيراً على كشوفهم.",
         [{"at": "four", "icon": "statement", "label": "four quiet shortfalls"}]),
        ("Quietly, waiting for the day one of them decided not to ship.",
         "بهدوء، في انتظار يوم يقرّر فيه أحدهم ألّا يشحن.",
         [{"at": "ship", "icon": "hold_back", "label": "until one of them stops"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[4], number="Case Text 3",
    title="Three hundred and forty dollars nobody agreed",
    titleAr="ثلاثمئة وأربعون دولاراً لم يوافق عليها أحد",
    setting="Case pack · three banks, three fees, and a clause on page two "
            "that decides who carries them",
    settingAr="حزمة الحالات · ثلاثة بنوك، وثلاثة أجور، وبند في الصفحة "
              "الثانية يقرّر من يحملها",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Why the invoice was short-paid",
             "ar": "لماذا دُفعت الفاتورة ناقصة", "icon": "deduct"},
            {"en": "Which three banks took a fee",
             "ar": "أيّ ثلاثة بنوك أخذت أجراً", "icon": "bank_chain"},
            {"en": "What the clause on page two said",
             "ar": "ما قاله البند في الصفحة الثانية", "icon": "sha_our"},
            {"en": "What Karim found in eleven files",
             "ar": "ما وجده كريم في أحد عشر ملفاً", "icon": "audit_trail"},
        ],
        "teaser": {
            "en": "The sum is twenty-eight cents a tonne. It stopped a "
                  "shipment for two days — and it is sitting, unpaid, on "
                  "four other suppliers' statements right now.",
            "ar": "المبلغ ثمانية وعشرون سنتاً للطن. أوقف شحنة يومين — وهو "
                  "جالس، غير مدفوع، على كشوف أربعة مورّدين آخرين الآن."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a remitter", "def": "the company sending the money",
             "ar": "مُحوِّل", "arDef": "الشركة التي ترسل المال",
             "icon": "bank_send"},
            {"term": "a correspondent bank",
             "def": "a bank in the middle that passes the money on",
             "ar": "بنك مراسل",
             "arDef": "بنك في المنتصف يمرّر المال", "icon": "bank_chain"},
            {"term": "charges shared",
             "def": "each side pays its own bank's fee",
             "ar": "أجور مُقسَّمة", "arDef": "كل طرف يدفع أجر بنكه",
             "icon": "sha_our"},
            {"term": "part-paid", "def": "paid, but not in full",
             "ar": "مدفوع جزئياً", "arDef": "مدفوع، لكن ليس كاملاً",
             "icon": "money_part"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Decide who pays the bank charges before you send the money, "
              "and give the bank the instruction in its own language. A "
              "shortfall of a few hundred dollars will stop a shipment of "
              "twelve hundred tonnes.",
        "ar": "اقرر من يدفع أجور البنوك قبل أن ترسل المال، وأعطِ البنك "
              "التعليمة بلغته. فنقص بمئات قليلة من الدولارات سيوقف شحنة "
              "ألف ومئتي طن.",
        "icon": "sha_our"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "How much did Westgate receive, and how much was "
                   "invoiced?",
             "ar": "كم استلمت ويستغيت، وكم كانت الفاتورة؟"},
            {"en": "Which three banks took a fee?",
             "ar": "أيّ ثلاثة بنوك أخذت أجراً؟"},
            {"en": "What did Westgate's system do with a part-paid invoice?",
             "ar": "ما فعل نظام ويستغيت بفاتورة مدفوعة جزئياً؟"},
            {"en": "Where was the clause about bank charges?",
             "ar": "أين كان البند عن أجور البنوك؟"},
            {"en": "What did Karim find when he checked eleven "
                   "confirmations?",
             "ar": "ما وجده كريم حين راجع أحد عشر تأكيداً؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "The amount was tiny and the delay was real. Is it worth "
              "reading the second page of every order confirmation? What "
              "would you read first?",
        "ar": "كان المبلغ ضئيلاً والتأخير حقيقياً. فهل تستحقّ الصفحة الثانية "
              "من كل تأكيد طلب القراءة؟ وما الذي تقرأه أولاً؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4ctext3")
