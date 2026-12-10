# -*- coding: utf-8 -*-
"""Unit 4, Reading 1 — the Read passage: turning a price into money."""
import common

P = common.paras([
    ("From a conversation to an order", "من محادثة إلى طلب", "damascus", [
        ("The price is agreed: 1,200 tonnes of steel coil, five per cent off, "
         "firm until the end of November.",
         "اتُّفق على السعر: ألف ومئتا طن من لفائف الحديد، بخصم خمسة بالمئة، "
         "ثابت حتى نهاية تشرين الثاني.",
         [{"at": "agreed", "icon": "handshake", "label": "1,200 t · −5% · firm to 30 Nov"}]),
        ("Now Rami has to turn a conversation into an order, and an order into "
         "money.",
         "والآن على رامي أن يحوّل محادثة إلى طلب، وطلباً إلى مال.",
         [{"at": "money", "icon": "bank_send", "label": "conversation → order → money"}]),
    ]),
    ("One page, every line matching", "صفحة واحدة، وكل سطر مطابق", "damascus", [
        ("He starts with the purchase order. It is one page, and every line on "
         "it has to match the offer exactly:",
         "يبدأ بأمر الشراء. وهو صفحة واحدة، وكل سطر فيه يجب أن يطابق العرض "
         "بالضبط:",
         [{"at": "match", "icon": "match_docs", "label": "every line must match"}]),
        ("the product, the quantity, the unit price, the total, the terms, and "
         "the payment schedule.",
         "المنتج، والكمية، وسعر الوحدة، والإجمالي، والشروط، وجدول الدفع.",
         [{"at": "schedule", "icon": "po", "label": "six lines on one page"}]),
        ("Thirty per cent on order, seventy per cent before shipment.",
         "ثلاثون بالمئة عند الطلب، وسبعون بالمئة قبل الشحن.",
         [{"at": "seventy", "icon": "money_part", "label": "30% on order · 70% before shipment"}]),
        ("Thirty per cent of 729,600 dollars is about 219,000 dollars.",
         "وثلاثون بالمئة من سبعمئة وتسعة وعشرين ألفاً وستمئة دولار نحو مئتين "
         "وتسعة عشر ألف دولار.",
         [{"at": "219,000", "icon": "price_tag", "label": "deposit ≈ $219,000"}]),
    ]),
    ("The number changes who signs", "الرقم يغيّر من يوقّع", "boardroom", [
        ("That number changes who can sign.",
         "ذلك الرقم يغيّر من يستطيع التوقيع.",
         [{"at": "sign", "icon": "approve", "label": "the number decides the signature"}]),
        ("Up to fifty thousand dollars, Mr. Tarek signs alone. Above it, the "
         "board has to approve.",
         "حتى خمسين ألف دولار، يوقّع السيد طارق وحده. وفوقها، على المجلس أن "
         "يعتمد.",
         [{"at": "board", "icon": "meeting_table", "label": "over $50,000 → the board"}]),
        ("So the order goes to Fadi, who prepares the file: the three "
         "enquiries, the check-list, the price build-up and the counter-offer.",
         "فيذهب الطلب إلى فادي، الذي يعدّ الملف: الاستفسارات الثلاثة، وقائمة "
         "التحقق، وبناء السعر، والعرض المقابل.",
         [{"at": "file", "icon": "log_list", "label": "four things in the file"}]),
        ("Then it goes to Karim, who checks the budget, and finally to Ms. "
         "Rania.",
         "ثم يذهب إلى كريم، الذي يتحقق من الموازنة، وأخيراً إلى السيدة رانيا.",
         [{"at": "budget", "icon": "ledger", "label": "budget, then Ms. Rania"}]),
    ]),
    ("Not today", "ليس اليوم", "boardroom", [
        ("“I am going to sign it,” she says, “but not today.",
         "تقول: «سأوقّعه، لكن ليس اليوم.",
         [{"at": "going", "icon": "approve", "label": "“I am going to sign it”"}]),
        ("I am seeing the auditors this afternoon, and I want to ask them one "
         "question about the currency.”",
         "سألتقي المراجعين بعد الظهر، وأريد أن أسألهم سؤالاً واحداً عن العملة».",
         [{"at": "auditors", "icon": "auditor", "label": "seeing the auditors this afternoon"}]),
        ("Rami's stomach turns over. The price is firm only until 30 November.",
         "تتقلّب معدة رامي. فالسعر ثابت حتى الثلاثين من تشرين الثاني فقط.",
         [{"at": "firm", "icon": "clock_late", "label": "firm only to 30 November"}]),
    ]),
    ("At the bank on Thursday", "في البنك يوم الخميس", "bank", [
        ("She signs on Thursday morning. By Thursday afternoon Rami is at the "
         "bank with Mr. Haitham.",
         "توقّع صباح الخميس. وبعد ظهر الخميس يكون رامي في البنك مع السيد هيثم.",
         [{"at": "Thursday", "icon": "approve", "label": "signed Thursday morning"}]),
        ("“We are sending two hundred and nineteen thousand dollars to "
         "Westgate Metals,” he says. “When will it arrive?”",
         "يقول: «نرسل مئتين وتسعة عشر ألف دولار إلى ويستغيت ميتالز. فمتى تصل؟»",
         [{"at": "sending", "icon": "swift", "label": "$219,000 to Westgate"}]),
        ("“It will leave here on Sunday,” says Mr. Haitham. “It usually "
         "arrives two working days later, so Tuesday.",
         "يقول السيد هيثم: «ستخرج من هنا الأحد. وتصل عادةً بعد يومي عمل، أي "
         "الثلاثاء.",
         [{"at": "Tuesday", "icon": "two_clocks", "label": "leaves Sunday, arrives Tuesday"}]),
        ("But I am going to tell you something people forget. Write the "
         "purchase order number in the payment reference.",
         "لكني سأخبرك بشيء ينساه الناس. اكتب رقم أمر الشراء في مرجع الدفع.",
         [{"at": "reference", "icon": "ref_line", "label": "put the PO number in the reference"}]),
        ("If you don't, their accounts department will not know what the money "
         "is for, and nobody will start the production.”",
         "وإن لم تفعل، فقسم حساباتهم لن يعرف لماذا المال، ولن يبدأ أحد "
         "الإنتاج».",
         [{"at": "production", "icon": "frozen_proj", "label": "no reference, no production"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[4], number="Reading 1",
    title="Turning a price into money",
    titleAr="تحويل السعر إلى مال",
    setting="The Read passage · one page that must match the offer, a "
            "signature that waits a day, and the one line on a transfer that "
            "starts a factory",
    settingAr="نص القراءة · صفحة واحدة يجب أن تطابق العرض، وتوقيع ينتظر "
              "يوماً، والسطر الوحيد في الحوالة الذي يُشغّل مصنعاً",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "The six lines on a purchase order",
             "ar": "الأسطر الستة في أمر الشراء", "icon": "po"},
            {"en": "The amount that changes who may sign",
             "ar": "المبلغ الذي يغيّر من يحقّ له التوقيع", "icon": "approve"},
            {"en": "Why Ms. Rania does not sign on the first day",
             "ar": "لماذا لا توقّع السيدة رانيا في اليوم الأول", "icon": "auditor"},
            {"en": "What Mr. Haitham says people forget",
             "ar": "ما يقول السيد هيثم إن الناس ينسونه", "icon": "ref_line"},
        ],
        "teaser": {
            "en": "Two hundred and nineteen thousand dollars can arrive on "
                  "time and still start nothing, if one line on the transfer "
                  "is empty.",
            "ar": "مئتان وتسعة عشر ألف دولار قد تصل في الوقت ولا تُشغّل شيئاً، "
                  "إن كان سطر واحد في الحوالة فارغاً."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "a purchase order",
             "def": "the paper that places an order with a supplier",
             "ar": "أمر شراء", "arDef": "الورقة التي تضع طلباً عند مورّد",
             "icon": "po"},
            {"term": "the payment schedule",
             "def": "when and how much we will pay",
             "ar": "جدول الدفع", "arDef": "متى وكم سندفع", "icon": "calendar2"},
            {"term": "the payment reference",
             "def": "the number the supplier uses to find our payment",
             "ar": "مرجع الدفع", "arDef": "الرقم الذي يجد به المورّد دفعتنا",
             "icon": "ref_line"},
            {"term": "a deposit",
             "def": "the money we send before the goods are made",
             "ar": "عربون", "arDef": "المال الذي نرسله قبل صناعة البضاعة",
             "icon": "money_part"},
            {"term": "to approve",
             "def": "to agree officially that something may happen",
             "ar": "يعتمد", "arDef": "يوافق رسمياً على حدوث شيء",
             "icon": "approve"},
            {"term": "working days",
             "def": "days the banks are open",
             "ar": "أيام العمل", "arDef": "الأيام التي تفتح فيها البنوك",
             "icon": "two_clocks"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "An agreed price is not an order, and a sent payment is not a "
              "started factory. Each step has a form, a signature and a "
              "reference — and the smallest of the three can stop everything.",
        "ar": "السعر المتّفق عليه ليس طلباً، والدفعة المرسلة ليست مصنعاً بدأ. "
              "فلكل خطوة نموذج وتوقيع ومرجع — وأصغر الثلاثة قد يوقف كل شيء.",
        "icon": "ref_line"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What must every line of the purchase order match?",
             "ar": "ما يجب أن يطابقه كل سطر في أمر الشراء؟"},
            {"en": "What is the payment schedule, and how much is the "
                   "deposit?",
             "ar": "ما جدول الدفع، وكم العربون؟"},
            {"en": "Who can sign up to fifty thousand dollars, and who signs "
                   "above it?",
             "ar": "من يستطيع التوقيع حتى خمسين ألف دولار، ومن يوقّع فوقها؟"},
            {"en": "Why does Ms. Rania not sign on the first day?",
             "ar": "لماذا لا توقّع السيدة رانيا في اليوم الأول؟"},
            {"en": "What does Mr. Haitham say people forget, and why does it "
                   "matter?",
             "ar": "ما يقول السيد هيثم إن الناس ينسونه، ولماذا يهمّ؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "What is the approval limit in your company, and who signs above "
              "it? How long does an international payment take from your bank?",
        "ar": "ما حدّ الاعتماد في شركتك، ومن يوقّع فوقه؟ وكم تستغرق حوالة "
              "دولية من بنكك؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4read1")
