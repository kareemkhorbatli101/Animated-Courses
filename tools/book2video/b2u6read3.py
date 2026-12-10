# -*- coding: utf-8 -*-
"""Unit 6, Reading 3 — Part 8: two kinds of wrong."""
import common

P = common.paras([
    ("Two reports, and not the same kind of problem",
     "تقريران، وليسا من النوع نفسه من المشاكل", "boardroom", [
        ("On Friday morning Mr. Tarek has two reports in front of him, and "
         "they are not the same kind of problem at all.",
         "صباح الجمعة لدى السيد طارق تقريران أمامه، وهما ليسا من النوع نفسه "
         "من المشاكل أبداً.",
         [{"at": "two", "icon": "two_docs", "label": "two reports, Friday"}]),
    ]),
    ("The first one is somebody else's fault",
     "الأول خطأ شخص آخر", "boardroom", [
        ("The first is Westgate's. One coil short, forty tonnes under gauge.",
         "الأول تقرير ويستغيت. لفّة واحدة ناقصة، وأربعون طناً دون القياس.",
         [{"at": "coil", "icon": "variance", "label": "one short · 40 t under gauge"}]),
        ("It is annoying, it is expensive, and it is somebody else's fault.",
         "إنه مُزعج، وإنه مُكلف، وإنه خطأ شخص آخر.",
         [{"at": "fault", "icon": "flag_alert", "label": "somebody else's fault"}]),
        ("Rami has the photographs, the batch numbers and the goods-received "
         "note which Ms. Dana signed, so the claim is strong and it will "
         "probably be paid.",
         "لدى رامي الصور وأرقام الدفعات وإشعار استلام البضاعة الذي وقّعته "
         "السيدة دانا، فالمطالبة قويّة وستُدفع على الأرجح.",
         [{"at": "photographs", "icon": "audit_trail",
           "label": "photos + batches + a signature"}]),
    ]),
    ("The second one nobody sent from abroad",
     "الثاني لم يرسله أحد من الخارج", "boardroom", [
        ("The second report is the one which should worry him, because "
         "nobody sent it from abroad.",
         "التقرير الثاني هو الذي ينبغي أن يقلقه، لأنّ أحداً لم يرسله من "
         "الخارج.",
         [{"at": "worry", "icon": "globe_scan", "label": "nobody sent this one"}]),
        ("The depot holds four months of steel and nine days of cement. No "
         "supplier did that.",
         "يحتفظ المستودع بأربعة أشهر من الحديد وتسعة أيام من الإسمنت. ولم "
         "يفعل ذلك أيّ مورّد.",
         [{"at": "months", "icon": "cement", "label": "4 months · 9 days"}]),
        ("The Group did it, over several months, with nobody watching a "
         "number that belonged to nobody.",
         "المجموعة فعلته، على مدى أشهر عدّة، ولا أحد يراقب رقماً لا يملكه "
         "أحد.",
         [{"at": "Group", "icon": "no_name",
           "label": "a number that belonged to nobody"}]),
    ]),
    ("The claim takes six weeks; the cement goes on Tuesday",
     "المطالبة تستغرق ستة أسابيع؛ والإسمنت ينفد الثلاثاء", "boardroom", [
        ("“The claim will take six weeks,” says Mr. Tarek, “and we will win "
         "it. The cement will be gone on Tuesday.”",
         "«المطالبة ستستغرق ستة أسابيع»، يقول السيد طارق، «وسنكسبها. "
         "والإسمنت سينفد الثلاثاء».",
         [{"at": "Tuesday", "icon": "clock_late",
           "label": "six weeks against Tuesday"}]),
        ("He turns to Ms. Dana. “The card you asked for — write it today.",
         "يستدير إلى السيدة دانا. «البطاقة التي طلبتِها — اكتبيها اليوم.",
         [{"at": "card", "icon": "role_card", "label": "write the card today"}]),
        ("Every line we sell, a rate, a lead time and a level, and your name "
         "at the bottom of each one.”",
         "كل خطّ نبيعه، معدّل وزمن توريد وحدّ، واسمك في أسفل كل واحد منها».",
         [{"at": "name", "icon": "handwritten",
           "label": "rate · lead time · level · a name"}]),
    ]),
    ("“Then purchasing writes down why, and signs it”",
     "«فيكتب الشراء السبب، ويوقّعه»", "boardroom", [
        ("Ms. Dana asks the only question that matters. “And if the level "
         "says order, and purchasing says wait?”",
         "تسأل السيدة دانا السؤال الوحيد المهم. «وإن قال الحدّ اطلب، وقال "
         "الشراء انتظر؟»",
         [{"at": "wait", "icon": "question", "label": "the only question"}]),
        ("Mr. Tarek does not hesitate. “Then purchasing writes down why, and "
         "signs it.",
         "لا يتردّد السيد طارق. «فيكتب الشراء السبب، ويوقّعه.",
         [{"at": "signs", "icon": "no_edit", "label": "write it down and sign"}]),
        ("A rule that anybody can ignore quietly is not a rule. It is a "
         "decoration.”",
         "فالقاعدة التي يستطيع أي أحد تجاهلها بهدوء ليست قاعدة. إنها "
         "زينة».",
         [{"at": "decoration", "icon": "block_rule",
           "label": "a rule, or a decoration"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[6], number="Reading 3",
    title="Two kinds of wrong",
    titleAr="نوعان من الخطأ", 
    setting="Part 8 · one problem arrived from abroad and one was made at "
            "home, and only one of them can be claimed",
    settingAr="الجزء الثامن · مشكلة وصلت من الخارج ومشكلة صُنعت في البيت، "
              "وواحدة فقط منهما يمكن المطالبة بها",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Why the Westgate claim is strong",
             "ar": "لماذا مطالبة ويستغيت قويّة", "icon": "audit_trail"},
            {"en": "Why the second report is worse",
             "ar": "لماذا التقرير الثاني أسوأ", "icon": "no_name"},
            {"en": "Six weeks against Tuesday",
             "ar": "ستة أسابيع مقابل الثلاثاء", "icon": "clock_late"},
            {"en": "What makes a rule a rule",
             "ar": "ما يجعل القاعدة قاعدة", "icon": "block_rule"},
        ],
        "teaser": {
            "en": "One report will be paid. The other cannot be claimed from "
                  "anybody, because the company caused it itself. Listen to "
                  "which one the chairman spends his Friday on.",
            "ar": "تقرير سيُدفَع. والآخر لا يمكن مطالبة أحد به، لأنّ "
                  "الشركة سبّبته بنفسها. فاستمع أيّهما يُصرف رئيس المجلس "
                  "جمعته عليه."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "under gauge",
             "def": "below the measurement it should be",
             "ar": "دون القياس",
             "arDef": "أقل من القياس الذي يجب أن يكون", "icon": "price_gap"},
            {"term": "to hesitate",
             "def": "to wait before speaking, because you are unsure",
             "ar": "يتردّد",
             "arDef": "ينتظر قبل الكلام، لأنه غير متأكد", "icon": "question"},
            {"term": "a decoration",
             "def": "something put there only to look nice",
             "ar": "زينة",
             "arDef": "شيء وُضع ليبدو جميلاً فقط", "icon": "block_rule"},
            {"term": "a stock card",
             "def": "one line's rate, lead time, level — and an owner",
             "ar": "بطاقة مخزون",
             "arDef": "معدّل خطّ واحد وزمن توريده وحدّه — ومالكه",
             "icon": "role_card"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Separate the problem somebody owes you from the problem you "
              "built yourself. The first needs evidence and patience. The "
              "second needs a number, an owner and a signature — because a "
              "rule anybody can ignore quietly is a decoration.",
        "ar": "افصل المشكلة التي يدين لك بها أحد عن المشكلة التي بنيتها "
              "بنفسك. فالأولى تحتاج دليلاً وصبراً. والثانية تحتاج رقماً "
              "ومالكاً وتوقيعاً — فالقاعدة التي يستطيع أي أحد تجاهلها "
              "بهدوء زينة.",
        "icon": "role_card"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What are the two reports?",
             "ar": "ما التقريران؟"},
            {"en": "Why is the claim strong?",
             "ar": "لماذا المطالبة قويّة؟"},
            {"en": "Why is the second report more worrying?",
             "ar": "لماذا التقرير الثاني أكثر إقلاقاً؟"},
            {"en": "Who caused the stock problem?",
             "ar": "من سبّب مشكلة المخزون؟"},
            {"en": "What does Mr. Tarek ask Ms. Dana to write?",
             "ar": "ماذا يطلب السيد طارق من السيدة دانا أن تكتب؟"},
            {"en": "What must purchasing do if it disagrees with a reorder "
                   "level?",
             "ar": "ماذا يجب أن يفعل الشراء إن اختلف مع حدّ إعادة طلب؟"},
        ],
    },
    discussion={
        "headline": "Over to you",
        "headlineAr": "والآن أنت",
        "en": "Which problem would you fix first, and why? And is “write "
              "down why, and sign it” a fair rule — would it work where you "
              "are?",
        "ar": "أيّ مشكلة ستصلح أولاً، ولماذا؟ وهل «اكتب السبب ووقّعه» قاعدة "
              "عادلة — هل تنجح عندكم؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6read3")
