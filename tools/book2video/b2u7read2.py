# -*- coding: utf-8 -*-
"""Unit 7, Reading 2 — Part 5: the customers who leave without buying."""
import common

P = common.paras([
    ("The number almost nobody counts",
     "الرقم الذي لا يعدّه أحد تقريباً", "damascus", [
        ("Every company counts what it sells. Almost no company counts what "
         "it was asked for and could not supply.",
         "كل شركة تعدّ ما تبيعه. ولا تكاد شركة تعدّ ما سُئلت عنه ولم تستطع "
         "توريده.",
         [{"at": "counts", "icon": "ledger", "label": "we count only sales"}]),
        ("This is strange, because the second number is often more useful "
         "than the first.",
         "وهذا غريب، لأنّ الرقم الثاني أنفع من الأول في الغالب.",
         [{"at": "useful", "icon": "growth_arrow",
           "label": "the second is more useful"}]),
    ]),
    ("The past, and the future", "الماضي، والمستقبل", "damascus", [
        ("What you sold tells you about your past. It is already in the "
         "invoices, it is already money, and it describes a decision you "
         "made months ago when you bought the stock.",
         "ما بعتَه يحدّثك عن ماضيك. فهو في الفواتير سلفاً، وهو مال سلفاً، "
         "ويصف قراراً اتّخذته قبل أشهر حين اشتريت المخزون.",
         [{"at": "past", "icon": "invoice", "label": "already money, already past"}]),
        ("What you were asked for tells you about your future. It is the "
         "market speaking directly, at no cost, in your own shop.",
         "وما سُئلتَ عنه يحدّثك عن مستقبلك. إنه السوق يتحدّث مباشرةً، بلا "
         "كلفة، في محلّك.",
         [{"at": "future", "icon": "broadcast",
           "label": "the market, speaking free"}]),
        ("And in most companies nobody is writing it down.",
         "وفي معظم الشركات لا يكتبه أحد.",
         [{"at": "nobody", "icon": "no_name", "label": "and nobody records it"}]),
    ]),
    ("A “no” feels like a failure", "«لا» تبدو فشلاً", "damascus", [
        ("The reason is simple and human. A “no” feels like a failure, and "
         "nobody wants to record their failures eleven times in a week.",
         "والسبب بسيط وإنساني. فكلمة «لا» تبدو فشلاً، ولا أحد يريد أن يسجّل "
         "فشله أحد عشر مرة في أسبوع.",
         [{"at": "failure", "icon": "profit_loss",
           "label": "a “no” feels like failure"}]),
        ("The shop assistant who says “sorry, we don't stock bar” is having "
         "a small bad moment, not collecting data.",
         "فمساعد المحلّ الذي يقول «آسف، لا نخزّن القضيب» يعيش لحظة سيئة "
         "صغيرة، لا يجمع بيانات.",
         [{"at": "moment", "icon": "clerk", "label": "a bad moment, not data"}]),
        ("And the person who buys the stock is forty kilometres away, "
         "looking at a report which contains only the things that sold.",
         "والشخص الذي يشتري المخزون على بعد أربعين كيلومتراً، ينظر في تقرير "
         "لا يحتوي إلا الأشياء التي بيعت.",
         [{"at": "forty", "icon": "statement",
           "label": "forty km away, reading sales only"}]),
    ]),
    ("The information dies at the counter",
     "تموت المعلومة على المكتب", "damascus", [
        ("So the information dies at the counter. Eleven people ask for the "
         "same product.",
         "فتموت المعلومة على المكتب. أحد عشر شخصاً يسألون عن المنتج نفسه.",
         [{"at": "dies", "icon": "empty_account", "label": "it dies at the counter"}]),
        ("Each one is told no by a different assistant on a different day. "
         "No single person ever knows it was eleven.",
         "ويُقال لكلٍّ منهم لا، من مساعد مختلف في يوم مختلف. ولا يعرف شخص "
         "واحد قطّ أنهم كانوا أحد عشر.",
         [{"at": "different", "icon": "split",
           "label": "different people, different days"}]),
        ("Then at the end of the year somebody looks at the sales figures "
         "and concludes, quite logically and quite wrongly, that there is no "
         "demand for bar.",
         "ثم في آخر السنة ينظر أحدهم في أرقام البيع فيستنتج، بمنطق تام "
         "وخطأ تام، أنه لا طلب على القضيب.",
         [{"at": "wrongly", "icon": "price_gap",
           "label": "“no demand for bar”"}]),
    ]),
    ("A sheet of paper by the till",
     "ورقة بجانب الصندوق", "damascus", [
        ("The fix is not expensive. It is a sheet of paper by the till with "
         "two columns: what they asked for, and whether we had it.",
         "والحلّ غير مكلف. إنه ورقة بجانب الصندوق فيها عمودان: ما سألوا "
         "عنه، وهل كان لدينا.",
         [{"at": "sheet", "icon": "log_list", "label": "two columns"}]),
        ("One line a day, written by the person who heard the question.",
         "سطر واحد في اليوم، يكتبه الشخص الذي سمع السؤال.",
         [{"at": "heard", "icon": "handwritten",
           "label": "written by whoever heard it"}]),
        ("At the end of the month somebody reads it, and for the first time "
         "the company hears the sentence that was said eleven times.",
         "وفي آخر الشهر يقرؤها أحدهم، فتسمع الشركة لأول مرة الجملة التي "
         "قيلت أحد عشر مرة.",
         [{"at": "reads", "icon": "inspect", "label": "and somebody reads it"}]),
    ]),
    ("A company cannot depend on one person",
     "الشركة لا تستطيع الاعتماد على شخص واحد", "damascus", [
        ("Ms. Maya did not need a system. She kept the number in her head "
         "because she was paying attention.",
         "لم تحتج السيدة مايا نظاماً. فقد حفظت الرقم في رأسها لأنها كانت "
         "تنتبه.",
         [{"at": "attention", "icon": "loyalty", "label": "she was paying attention"}]),
        ("But a company cannot depend on one person paying attention. It "
         "needs the question written down by whoever is standing there.",
         "لكنّ الشركة لا تستطيع الاعتماد على انتباه شخص واحد. إنها تحتاج "
         "السؤال مكتوباً بيد من يقف هناك.",
         [{"at": "needs", "icon": "role_card",
           "label": "written by whoever is there"}]),
        ("Because the market only says things once to each person, and then "
         "it walks to Homs.",
         "لأنّ السوق لا يقول الأشياء إلا مرة واحدة لكل شخص، ثم يمشي إلى "
         "حمص.",
         [{"at": "once", "icon": "clock_late", "label": "it says it once"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[7], number="Reading 2",
    title="The customers who leave without buying",
    titleAr="العملاء الذين يخرجون دون شراء",
    setting="Part 5 · why the most valuable information in a company walks "
            "out of the door, and the sheet of paper that keeps it",
    settingAr="الجزء الخامس · لماذا تخرج أثمن معلومة في شركة من الباب، "
              "والورقة التي تحفظها",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "The number almost nobody counts",
             "ar": "الرقم الذي لا يعدّه أحد تقريباً", "icon": "ledger"},
            {"en": "Why a “no” never gets written down",
             "ar": "لماذا لا تُكتب «لا» أبداً", "icon": "profit_loss"},
            {"en": "How eleven becomes nothing",
             "ar": "كيف يصير أحد عشر لا شيء", "icon": "split"},
            {"en": "A sheet of paper, and one line a day",
             "ar": "ورقة، وسطر في اليوم", "icon": "log_list"},
        ],
        "teaser": {
            "en": "At the end of the year the sales figures will say there "
                  "is no demand for bar. They will be arithmetically "
                  "correct, logically sound, and completely wrong — and this "
                  "reading explains exactly how.",
            "ar": "في آخر السنة ستقول أرقام البيع إنه لا طلب على القضيب. "
                  "وستكون صحيحة حسابياً، سليمة منطقياً، وخاطئة تماماً — "
                  "وهذه القراءة تشرح كيف بالضبط."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "demand",
             "def": "how much people want to buy",
             "ar": "الطلب", "arDef": "كم يريد الناس أن يشتروا",
             "icon": "growth_arrow"},
            {"term": "to conclude",
             "def": "to decide something after thinking",
             "ar": "يستنتج", "arDef": "يقرّر شيئاً بعد التفكير",
             "icon": "scale_fair"},
            {"term": "the till",
             "def": "the machine where customers pay in a shop",
             "ar": "الصندوق", "arDef": "الآلة التي يدفع عندها العملاء في محلّ",
             "icon": "shop"},
            {"term": "paying attention",
             "def": "watching and noticing carefully",
             "ar": "الانتباه", "arDef": "المراقبة والملاحظة بعناية",
             "icon": "inspect"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "What you sold describes a decision you already made; what "
              "you were asked for describes the one you have not made yet. "
              "Write the question down at the counter, by whoever heard it "
              "— because the market says it once and then walks to Homs.",
        "ar": "ما بعتَه يصف قراراً اتّخذته سلفاً؛ وما سُئلتَ عنه يصف القرار "
              "الذي لم تتّخذه بعد. فاكتب السؤال على المكتب، بيد من سمعه — "
              "فالسوق يقوله مرة ثم يمشي إلى حمص.",
        "icon": "log_list"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What do almost no companies count?",
             "ar": "ما لا تكاد شركة تعدّه؟"},
            {"en": "What does “what you sold” tell you, and what does “what "
                   "you were asked for” tell you?",
             "ar": "ما يقوله «ما بعتَه»، وما يقوله «ما سُئلتَ عنه»؟"},
            {"en": "Why does nobody write down the “no”?",
             "ar": "لماذا لا يكتب أحد «لا»؟"},
            {"en": "Why does no single person know it was eleven?",
             "ar": "لماذا لا يعرف شخص واحد أنهم كانوا أحد عشر؟"},
            {"en": "What wrong conclusion is reached at the end of the year?",
             "ar": "أيّ استنتاج خاطئ يُتوصَّل إليه في آخر السنة؟"},
            {"en": "What is the fix, and who writes it?",
             "ar": "ما الحلّ، ومن يكتبه؟"},
        ],
    },
    discussion={
        "headline": "Over to you",
        "headlineAr": "والآن أنت",
        "en": "Does your company record what customers ask for and do not "
              "get? What would you find if you recorded it for one month?",
        "ar": "هل تسجّل شركتك ما يسأله العملاء ولا يحصلون عليه؟ وما ستجده "
              "إن سجّلته شهراً واحداً؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u7read2")
