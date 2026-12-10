# -*- coding: utf-8 -*-
"""Unit 2, Vocabulary — Part 1: asking a supplier.

Treatment B. Answers marked fromKey=True come from the Student Book's own
Answer Key (P1 A-H).
"""
import common
from common import teach

Q = common.blocks([
    (teach("An ENQUIRY is a letter asking a supplier for information.",
           "الاستفسار هو رسالة تسأل مورّداً عن معلومات.",
           icon="email_doc",
           note="It asks. It does not order anything.",
           noteAr="هو يسأل. ولا يطلب شيئاً."),
     "A letter asking a supplier for information is an ____.",
     "الرسالة التي تسأل مورّداً عن معلومات هي ____.",
     ["order", "enquiry"], 1, 3,
     "An enquiry asks; an order buys. Nothing is bought yet.",
     "الاستفسار يسأل، والطلب يشتري. ولم يُشترَ شيء بعد.",
     "email_doc", True),

    (teach("A QUOTATION is a written price from a supplier.",
           "عرض السعر هو سعر مكتوب من مورّد.",
           icon="price_tag",
           note="Spoken on the phone is not a quotation. Written is.",
           noteAr="ما يُقال على الهاتف ليس عرض سعر. المكتوب هو."),
     "A written price from a supplier is a ____.",
     "السعر المكتوب من مورّد هو ____.",
     ["catalogue", "quotation"], 1, 3,
     "A quotation is the price in writing. A catalogue is the book of "
     "products.",
     "عرض السعر هو السعر مكتوباً. والكتالوج هو كتاب المنتجات.",
     "price_tag", True),

    (teach("LEAD TIME is the time between the order and the delivery.",
           "مدة التسليم هي الوقت بين الطلب والتسليم.",
           icon="two_clocks",
           note="Not the date you want it. The time they need.",
           noteAr="ليست التاريخ الذي تريده، بل الوقت الذي يحتاجونه."),
     "The time between the order and the delivery is the ____.",
     "الوقت بين الطلب والتسليم هو ____.",
     ["deadline", "lead time"], 1, 3,
     "A deadline is a date. A lead time is a length of time.",
     "الموعد النهائي تاريخ. ومدة التسليم طول من الزمن.",
     "two_clocks", True),

    (None,
     "“Their ____ is ninety days, which is too long for us.”",
     "«إن ____ لديهم تسعون يوماً، وهذا طويل جداً لنا».",
     ["minimum order", "lead time"], 1, 3,
     "Ninety days is a length of time, so it is the lead time.",
     "تسعون يوماً طول من الزمن، فهي مدة التسليم.",
     "clock_late", True),

    (teach("A MINIMUM ORDER is the smallest amount a supplier will sell.",
           "الحد الأدنى للطلب هو أصغر كمية يبيعها المورّد.",
           icon="crate",
           note="Below it, they will not sell to you at all.",
           noteAr="تحتها، لن يبيعوا لك إطلاقاً."),
     "“The ____ is 500 tonnes, so we cannot buy 100.”",
     "«إن ____ خمسمئة طن، فلا نستطيع شراء مئة».",
     ["trial order", "minimum order"], 1, 3,
     "The smallest amount they will sell is the minimum order.",
     "أصغر كمية يبيعونها هي الحد الأدنى للطلب.",
     "crate", True),

    (teach("A TRIAL ORDER is a small first order, to test a supplier.",
           "الطلب التجريبي هو طلب أول صغير، لاختبار مورّد.",
           icon="inspect",
           note="Westgate won a trial order, not the big one.",
           noteAr="فازت ويستغيت بطلب تجريبي، لا بالكبير."),
     "“We never start big. We always place a ____ first.”",
     "«لا نبدأ كبيراً أبداً. بل نضع دائماً ____ أولاً».",
     ["minimum order", "trial order"], 1, 3,
     "A small first order to test a supplier is a trial order.",
     "الطلب الأول الصغير لاختبار مورّد هو طلب تجريبي.",
     "inspect", True),

    (teach("A SHORTLIST is the two or three best, chosen from many.",
           "القائمة المختصرة هي الأفضل اثنين أو ثلاثة، مختارين من كثيرين.",
           icon="log_list",
           note="Rami had three replies and put two on the shortlist.",
           noteAr="كان لدى رامي ثلاثة ردود فوضع اثنين في القائمة المختصرة."),
     "“Three companies replied, and we put two on the ____.”",
     "«ردّت ثلاث شركات، فوضعنا اثنتين في ____».",
     ["catalogue", "shortlist"], 1, 3,
     "The best few chosen from many is the shortlist.",
     "الأفضل القليلون المختارون من كثيرين هم القائمة المختصرة.",
     "log_list", True),

    (teach("A CATALOGUE is a book of all the products a company sells.",
           "الكتالوج هو كتاب بكل المنتجات التي تبيعها شركة.",
           icon="books_close",
           note="“Please send us your catalogue and your price list.”",
           noteAr="«أرسلوا لنا كتالوجكم وقائمة أسعاركم»."),
     "A book of all the products a company sells is a ____.",
     "الكتاب بكل منتجات شركة هو ____.",
     ["certificate", "catalogue"], 1, 3,
     "All the products in one book is a catalogue.",
     "كل المنتجات في كتاب واحد هو كتالوج.",
     "books_close", True),

    (teach("Four papers, four different questions.",
           "أربع أوراق، وأربعة أسئلة مختلفة.",
           icon="three_docs",
           note="licence · bank details · certificate · references",
           noteAr="الرخصة · التفاصيل البنكية · الشهادة · المراجع"),
     "Which paper answers “Is this a real, registered company?”",
     "أي ورقة تجيب «هل هذه شركة حقيقية مسجّلة؟»",
     ["bank details", "trade licence"], 1, 4,
     "The trade licence proves the company is real and registered.",
     "الرخصة التجارية تثبت أن الشركة حقيقية ومسجّلة.",
     "stamp_ok", True),

    (None,
     "Which paper answers “Are the goods good enough?”",
     "أي ورقة تجيب «هل البضائع جيدة كفاية؟»",
     ["references", "certificate"], 1, 4,
     "A certificate proves a standard — that the goods are good enough.",
     "الشهادة تثبت معياراً — أن البضائع جيدة كفاية.",
     "stamp_ok", True),

    (None,
     "Which paper answers “Who else has bought from them?”",
     "أي ورقة تجيب «من اشترى منهم غيرنا؟»",
     ["bank details", "references"], 1, 4,
     "References name other customers. Bank details say where the money "
     "goes.",
     "المراجع تسمّي زبائن آخرين. والتفاصيل البنكية تقول إلى أين يذهب المال.",
     "ref_line", True),

    (teach("Odd one out. Five of these words belong to sourcing. One does "
           "not.",
           "الكلمة الشاذة. خمس من هذه الكلمات تنتمي إلى التوريد، وواحدة لا.",
           icon="question",
           note="licence · certificate · reference · deadline",
           noteAr="الرخصة · الشهادة · المرجع · الموعد النهائي"),
     "Which word is different: licence · certificate · reference · deadline?",
     "أي كلمة مختلفة: الرخصة · الشهادة · المرجع · الموعد النهائي؟",
     ["certificate", "deadline"], 1, 4,
     "The first three are papers a supplier sends. A deadline is a date.",
     "الثلاث الأولى أوراق يرسلها المورّد. والموعد النهائي تاريخ.",
     "due_date", True),

    (teach("Fixed pairs. These words always travel with the same partner.",
           "أزواج ثابتة. هذه الكلمات تسافر دائماً مع الشريك نفسه.",
           icon="match_docs",
           note="place an order · send an enquiry · a trade licence · "
                "the lead time · in writing",
           noteAr="تضع طلباً · ترسل استفساراً · رخصة تجارية · مدة التسليم · "
                  "كتابةً"),
     "You do not “make” an order in trade English. You ____ an order.",
     "لا «تصنع» طلباً في إنجليزية التجارة. بل ____ طلباً.",
     ["write", "place"], 1, 3,
     "You place an order, and you send an enquiry.",
     "تضع طلباً، وترسل استفساراً.",
     "po", True),

    (None,
     "Complete the rule: “The General Manager must ____ the choice.”",
     "أكمل القاعدة: «على المدير العام أن ____ الاختيار».",
     ["compare", "approve"], 1, 3,
     "He approves it. Comparing is the buyer's job; approving is his.",
     "هو يعتمده. المقارنة عمل المشتري، والاعتماد عمله هو.",
     "approve", True),
])

LESSON = common.quiz(
    unit=common.UNIT[2], number="Vocabulary",
    title="Asking a supplier",
    titleAr="سؤال مورّد",
    setting="Part 1 · the words of sourcing, in the order you meet them — and "
            "the four papers a new supplier must show",
    settingAr="الجزء الأول · كلمات التوريد بترتيب لقائك بها — والأوراق الأربع "
              "التي على المورّد الجديد إظهارها",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "A word, a picture, and what it really means",
             "ar": "كلمة وصورة ومعناها الحقيقي", "icon": "training"},
            {"en": "Then a question — and the video waits",
             "ar": "ثم سؤال — والفيديو ينتظر", "icon": "question"},
            {"en": "Answer out loud before the ring closes",
             "ar": "أجب بصوت عالٍ قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, with the reason",
             "ar": "ثم الجواب، مع السبب", "icon": "approve"},
        ],
        "teaser": {
            "en": "Four of these words look alike and mean different things: "
                  "a deadline is not a lead time, and a minimum order is not "
                  "a trial order.",
            "ar": "أربع من هذه الكلمات تتشابه وتعني أموراً مختلفة: الموعد "
                  "النهائي ليس مدة التسليم، والحد الأدنى للطلب ليس الطلب "
                  "التجريبي."},
    },
    vocab={
        "headline": "The six that matter most",
        "headlineAr": "الست الأهم",
        "items": [
            {"term": "an enquiry",
             "def": "a letter asking a supplier for information",
             "ar": "استفسار", "arDef": "رسالة تسأل مورّداً عن معلومات",
             "icon": "email_doc"},
            {"term": "a quotation", "def": "a written price from a supplier",
             "ar": "عرض سعر", "arDef": "سعر مكتوب من مورّد", "icon": "price_tag"},
            {"term": "lead time",
             "def": "the time between the order and the delivery",
             "ar": "مدة التسليم", "arDef": "الوقت بين الطلب والتسليم",
             "icon": "two_clocks"},
            {"term": "a minimum order",
             "def": "the smallest amount a supplier will sell",
             "ar": "حد أدنى للطلب", "arDef": "أصغر كمية يبيعها المورّد",
             "icon": "crate"},
            {"term": "a trial order",
             "def": "a small first order, to test a supplier",
             "ar": "طلب تجريبي", "arDef": "طلب أول صغير لاختبار مورّد",
             "icon": "inspect"},
            {"term": "a shortlist",
             "def": "the two or three best, chosen from many",
             "ar": "قائمة مختصرة", "arDef": "الأفضل اثنان أو ثلاثة من كثيرين",
             "icon": "log_list"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Sourcing words divide into two piles: words about time (lead "
              "time, deadline) and words about proof (licence, certificate, "
              "references). Know which pile a word is in and you will not "
              "confuse it.",
        "ar": "كلمات التوريد تنقسم إلى كومتين: كلمات عن الوقت (مدة التسليم، "
              "الموعد النهائي) وكلمات عن الإثبات (الرخصة، الشهادة، المراجع). "
              "اعرف في أي كومة الكلمة فلن تخلط بينها.",
        "icon": "scale_fair"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Think of the last thing your company bought for the first time. "
              "What was the lead time, and did anybody ask for references?",
        "ar": "فكّر في آخر شيء اشترته شركتك للمرة الأولى. ما كانت مدة التسليم، "
              "وهل سأل أحد عن المراجع؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2vocab")
