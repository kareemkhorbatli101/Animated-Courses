# -*- coding: utf-8 -*-
"""Unit 2 case pack, Text 6 — the one-minute signature and what it rests on."""
import common

P = common.paras([
    ("The best sentence anybody said", "أفضل جملة قالها أحد", "boardroom", [
        ("“This is what the rule is for,” Mr. Adnan said in November, signing "
         "the Westgate order in under a minute.",
         "قال السيد عدنان في تشرين الثاني وهو يوقّع طلب ويستغيت في أقل من دقيقة: "
         "«هذا هو الغرض من القاعدة».",
         [{"at": "minute", "icon": "clock_fast", "label": "signed in under a minute"}]),
        ("“Not to slow you down. To let me sign quickly.”",
         "«ليس لتبطئكم. بل لتتيح لي أن أوقّع بسرعة».",
         [{"at": "quickly", "icon": "approve", "label": "to let me sign quickly"}]),
        ("It is the best sentence anybody at Al-Hasan has said about process.",
         "إنها أفضل جملة قالها أحد في الحسن عن الإجراءات.",
         [{"at": "process", "icon": "contract", "label": "the best line on process"}]),
        ("And it describes a trade: the buyer does the work, and the board "
         "spends its attention somewhere else.",
         "وهي تصف مقايضة: المشتري يقوم بالعمل، والمجلس يصرف انتباهه في مكان "
         "آخر.",
         [{"at": "trade", "icon": "swap", "label": "a trade of attention"}]),
    ]),
    ("The unwritten condition", "الشرط غير المكتوب", "boardroom", [
        ("That trade has a condition nobody wrote down.",
         "لتلك المقايضة شرط لم يكتبه أحد.",
         [{"at": "condition", "icon": "no_edit", "label": "a condition nobody wrote"}]),
        ("The minute is only safe while the file is honest.",
         "الدقيقة آمنة فقط ما دام الملف صادقاً.",
         [{"at": "honest", "icon": "shield", "label": "safe only while honest"}]),
        ("Because a board that signs in a minute is not checking the file.",
         "لأن مجلساً يوقّع في دقيقة لا يفحص الملف.",
         [{"at": "checking", "icon": "inspect", "label": "it is not reading it"}]),
        ("It is checking that the file exists and is the right shape.",
         "بل يفحص أن الملف موجود وأن شكله صحيح.",
         [{"at": "shape", "icon": "match_docs", "label": "it checks the shape"}]),
    ]),
    ("Forty seconds in May", "أربعون ثانية في أيار", "boardroom", [
        ("In May a file came up for a generator at sixty-one thousand dollars.",
         "في أيار عُرض ملف لمولّدة بواحد وستين ألف دولار.",
         [{"at": "generator", "icon": "server", "label": "a generator · $61,000"}]),
        ("It had three quotations, four papers from the winning supplier, a "
         "check-list with every box ticked, and a clear one-line reason for the "
         "choice.",
         "كان فيه ثلاثة عروض، وأربع أوراق من المورّد الفائز، وقائمة تحقق كل "
         "مربعاتها مؤشَّرة، وسبب واضح في سطر واحد للاختيار.",
         [{"at": "ticked", "icon": "stamp_ok", "label": "every box ticked"}]),
        ("Mr. Adnan signed it in about forty seconds.",
         "وقّعه السيد عدنان في نحو أربعين ثانية.",
         [{"at": "forty", "icon": "clock_fast", "label": "about forty seconds"}]),
    ]),
    ("The third quotation", "العرض الثالث", "damascus", [
        ("The third quotation was six months old.",
         "كان العرض الثالث عمره ستة أشهر.",
         [{"at": "old", "icon": "history_good", "label": "six months old"}]),
        ("It had been written for a different generator, at a different "
         "capacity, for a different Group company.",
         "كان قد كُتب لمولّدة أخرى، بقدرة أخرى، لشركة أخرى في المجموعة.",
         [{"at": "different", "icon": "variance", "label": "wrong machine · wrong company"}]),
        ("And somebody had put it in the file because the file needed three "
         "quotations and there were only two.",
         "وقد وضعه أحدهم في الملف لأن الملف احتاج ثلاثة عروض ولم يكن هناك إلا "
         "اثنان.",
         [{"at": "needed", "icon": "duplicate", "label": "the file needed three"}]),
        ("Nobody lied in writing. The file was the right shape and the wrong "
         "content.",
         "لم يكذب أحد كتابةً. كان شكل الملف صحيحاً ومحتواه خاطئاً.",
         [{"at": "content", "icon": "no_stamp", "label": "right shape · wrong content"}]),
    ]),
    ("One line above a name", "سطر واحد فوق اسم", "boardroom", [
        ("What Mr. Tarek proposed afterwards is small and slightly "
         "uncomfortable.",
         "ما اقترحه السيد طارق بعد ذلك صغير ومزعج قليلاً.",
         [{"at": "uncomfortable", "icon": "hold_back", "label": "small and uncomfortable"}]),
        ("The board still signs in a minute, on any file where the buyer has "
         "signed a single line above their own name.",
         "لا يزال المجلس يوقّع في دقيقة، على أي ملف وقّع فيه المشتري سطراً "
         "واحداً فوق اسمه.",
         [{"at": "signed", "icon": "handwritten", "label": "one line, above a name"}]),
        ("These three quotations were sought for this purchase.",
         "«هذه العروض الثلاثة طُلبت لهذا الشراء».",
         [{"at": "sought", "icon": "three_docs", "label": "sought for this purchase"}]),
        ("One sentence, one signature, and the person who wrote it cannot later "
         "say that the file wrote itself.",
         "جملة واحدة، وتوقيع واحد، ولا يستطيع من كتبها أن يقول لاحقاً إن الملف "
         "كتب نفسه.",
         [{"at": "itself", "icon": "audit_trail", "label": "the file did not write itself"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[2], number="Case Text 6",
    title="Signed in under a minute",
    titleAr="موقَّع في أقل من دقيقة",
    setting="November and May · a fast signature, and the honest file it "
            "quietly depends on",
    settingAr="تشرين الثاني وأيار · توقيع سريع، والملف الصادق الذي يعتمد عليه "
              "بهدوء",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What Mr. Adnan said the rule was for",
             "ar": "ما قاله السيد عدنان عن الغرض من القاعدة", "icon": "approve"},
            {"en": "The condition on the one-minute signature",
             "ar": "شرط التوقيع في دقيقة واحدة", "icon": "shield"},
            {"en": "What was wrong with the third quotation in May",
             "ar": "ما كان خطأ في العرض الثالث في أيار", "icon": "variance"},
            {"en": "The one line Mr. Tarek now wants signed",
             "ar": "السطر الواحد الذي يريد السيد طارق توقيعه الآن",
             "icon": "handwritten"},
        ],
        "teaser": {
            "en": "A board that signs in forty seconds is not reading the file. "
                  "It is trusting whoever built it.",
            "ar": "المجلس الذي يوقّع في أربعين ثانية لا يقرأ الملف. بل يثق بمن "
                  "بناه."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "a check-list", "def": "a list of checks, ticked one by one",
             "ar": "قائمة تحقق", "arDef": "قائمة فحوص تُؤشَّر واحداً واحداً",
             "icon": "stamp_ok"},
            {"term": "capacity", "def": "the size or output of a machine",
             "ar": "القدرة", "arDef": "حجم الآلة أو ناتجها", "icon": "server"},
            {"term": "to seek / sought", "def": "to look for and ask for",
             "ar": "يطلب / طُلب", "arDef": "يبحث عن شيء ويطلبه", "icon": "three_docs"},
            {"term": "a file", "def": "a set of papers kept together",
             "ar": "ملف", "arDef": "مجموعة أوراق محفوظة معاً", "icon": "two_docs"},
            {"term": "a generator", "def": "a machine that makes electricity",
             "ar": "مولّدة", "arDef": "آلة تنتج الكهرباء", "icon": "server"},
            {"term": "to tick a box", "def": "to mark that something is done",
             "ar": "يؤشّر مربعاً", "arDef": "يعلّم أن شيئاً قد أُنجز",
             "icon": "approve"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Speed above you is paid for by honesty below you. If you want "
              "your decisions signed in a minute, put your name on the line "
              "that says the file is real.",
        "ar": "السرعة فوقك تُدفع بالصدق تحتك. فإن أردت أن تُوقَّع قراراتك في "
              "دقيقة، فضع اسمك على السطر الذي يقول إن الملف حقيقي.",
        "icon": "audit_trail"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did Mr. Adnan say the rule was for?",
             "ar": "ما قاله السيد عدنان عن الغرض من القاعدة؟"},
            {"en": "What is the unwritten condition on the one-minute signature?",
             "ar": "ما الشرط غير المكتوب للتوقيع في دقيقة؟"},
            {"en": "What was wrong with the third quotation in the May file?",
             "ar": "ما كان خطأ في العرض الثالث في ملف أيار؟"},
            {"en": "Why does the writer say nobody lied?",
             "ar": "لماذا يقول الكاتب إن أحداً لم يكذب؟"},
            {"en": "What did Mr. Tarek propose, and what does it make impossible?",
             "ar": "ما اقترحه السيد طارق، وما الذي يجعله مستحيلاً؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "A fast decision is a gift the person below gives the person "
              "above. Where do you receive that gift, and what are you "
              "trusting when you take it?",
        "ar": "القرار السريع هدية يقدّمها من في الأسفل لمن في الأعلى. أين تتلقى "
              "تلك الهدية، وبماذا تثق حين تأخذها؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2ctext6")
