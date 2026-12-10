# -*- coding: utf-8 -*-
"""Unit 2, Review — Part 10: review and can-do.

Treatment B. All fourteen answers come from the Student Book's own Answer Key
(P10 A, B, C, D, G, H).
"""
import common
from common import teach

Q = common.blocks([
    (teach("Five words carry this whole unit. Here they are again.",
           "خمس كلمات تحمل هذه الوحدة كلها. وهذه هي مرة أخرى.",
           icon="training",
           note="enquiry · lead time · trial order · certificate · "
                "minimum order",
           noteAr="الاستفسار · مدة التسليم · الطلب التجريبي · الشهادة · "
                  "الحد الأدنى للطلب"),
     "A letter asking a supplier for information is an ____.",
     "الرسالة التي تسأل مورّداً عن معلومات هي ____.",
     ["order", "enquiry"], 1, 3,
     "An enquiry asks for information. It buys nothing.",
     "الاستفسار يطلب معلومات. ولا يشتري شيئاً.",
     "email_doc", True),

    (None,
     "The time between the order and the delivery is the ____.",
     "الوقت بين الطلب والتسليم هو ____.",
     ["deadline", "lead time"], 1, 3,
     "A deadline is a date; a lead time is a length of time.",
     "الموعد النهائي تاريخ، ومدة التسليم طول من الزمن.",
     "two_clocks", True),

    (None,
     "A small first order, to test a supplier, is a ____ order.",
     "الطلب الأول الصغير لاختبار مورّد هو طلب ____.",
     ["minimum", "trial"], 1, 3,
     "You test first with a trial order. Westgate won one.",
     "تختبر أولاً بطلب تجريبي. وقد فازت ويستغيت بواحد.",
     "inspect", True),

    (None,
     "A paper that proves the goods meet a standard is a ____.",
     "الورقة التي تثبت أن البضائع تحقق معياراً هي ____.",
     ["reference", "certificate"], 1, 3,
     "A certificate proves a standard. A reference names a customer.",
     "الشهادة تثبت معياراً. والمرجع يسمّي زبوناً.",
     "stamp_ok", True),

    (None,
     "The smallest amount a supplier will sell is the ____ order.",
     "أصغر كمية يبيعها المورّد هي طلب ____.",
     ["trial", "minimum"], 1, 3,
     "Below the minimum order they will not sell at all.",
     "تحت الحد الأدنى للطلب لن يبيعوا إطلاقاً.",
     "crate", True),

    (teach("Now the modals. One question sorts them: is it forbidden, or "
           "simply not needed?",
           "الآن الأفعال الناقصة. سؤال واحد يرتّبها: هل هو محرَّم أم غير لازم "
           "فقط؟",
           icon="swap",
           note="forbidden → mustn't · not needed → don't have to",
           noteAr="محرَّم → mustn't · غير لازم → don't have to"),
     "“You ____ sign over $50,000 without the board. It is forbidden.”",
     "«لا ____ أن توقّع فوق خمسين ألف دولار دون المجلس. فهذا محرَّم».",
     ["don't have to", "mustn't"], 1, 4,
     "The sentence says forbidden, so mustn't.",
     "الجملة تقول محرَّم، إذاً mustn't.",
     "padlock", True),

    (None,
     "“You ____ take the cheapest offer — you can choose.”",
     "«لا ____ أن تأخذ أرخص عرض — فلك أن تختار».",
     ["mustn't", "don't have to"], 1, 4,
     "You are free to choose, so it is not necessary: don't have to.",
     "أنت حر في الاختيار، إذاً غير ضروري: don't have to.",
     "scale_fair", True),

    (None,
     "“Rami ____ find a supplier for machines.”",
     "«على رامي أن ____ مورّداً للآلات».",
     ["have to", "has to"], 1, 3,
     "Rami is one person — he — so has to.",
     "رامي شخص واحد — he — إذاً has to.",
     "role_card", True),

    (teach("Four papers, four questions. Each paper answers exactly one.",
           "أربع أوراق، وأربعة أسئلة. كل ورقة تجيب سؤالاً واحداً بالضبط.",
           icon="three_docs",
           note="licence → real? · bank details → where? · certificate → "
                "good enough? · references → reliable?",
           noteAr="الرخصة → حقيقية؟ · التفاصيل البنكية → إلى أين؟ · الشهادة → "
                  "جيدة كفاية؟ · المراجع → موثوقة؟"),
     "Which paper answers “Is this a real company?”",
     "أي ورقة تجيب «هل هذه شركة حقيقية؟»",
     ["certificate", "trade licence"], 1, 4,
     "The trade licence proves the company exists and is registered.",
     "الرخصة التجارية تثبت أن الشركة موجودة ومسجّلة.",
     "stamp_ok", True),

    (None,
     "Which paper answers “Do they keep their promises?”",
     "أي ورقة تجيب «هل يحفظون وعودهم؟»",
     ["bank details", "references"], 1, 4,
     "Only another customer can say that — so references.",
     "لا يقول ذلك إلا زبون آخر — إذاً المراجع.",
     "ref_line", True),

    (teach("Read the rule as Al-Hasan writes it.",
           "اقرأ القاعدة كما تكتبها الحسن.",
           icon="ledger",
           note="“You don't have to take the cheapest offer, but you have to "
                "explain your choice.”",
           noteAr="«لا يلزمك أخذ أرخص عرض، لكن عليك أن تفسّر اختيارك»."),
     "What must you do if you don't take the cheapest offer?",
     "ما عليك فعله إن لم تأخذ أرخص عرض؟",
     ["Ask the board to sign it", "Explain your choice"], 1, 4,
     "You explain your choice. The freedom comes with a reason.",
     "تفسّر اختيارك. فالحرية تأتي مع سبب.",
     "handwritten", True),

    (teach("Listen to the supplier on the telephone.",
           "استمع إلى المورّد على الهاتف.",
           icon="phone_call",
           note="“Our lead time is ninety days. But if you order two "
                "machines, I can try for sixty.”",
           noteAr="«مدة تسليمنا تسعون يوماً. لكن إن طلبتم آلتين فأستطيع "
                  "المحاولة لستين»."),
     "The lead time is ninety days. What can it become, and when?",
     "مدة التسليم تسعون يوماً. إلى كم قد تصبح، ومتى؟",
     ["Thirty days, if you pay early", "Sixty days, if you order two"],
     1, 4,
     "Sixty days — but only if two machines are ordered.",
     "ستون يوماً — لكن فقط إن طُلبت آلتان.",
     "two_clocks", True),

    (None,
     "What can't the supplier do until the deposit arrives?",
     "ما لا يستطيع المورّد فعله حتى تصل العربون؟",
     ["Send the quotation", "Start work"], 1, 4,
     "They can't start until the deposit arrives.",
     "لا يستطيعون البدء حتى تصل العربون.",
     "money_part", True),

    (teach("Last, the form. MUST never takes TO, and it has no DON'T form.",
           "أخيراً، الصيغة. «must» لا تأخذ «to» أبداً، ولا صيغة «don't» لها.",
           icon="patch",
           note="must send ✓ · must to send ✗ · don't must ✗",
           noteAr="must send ✓ · must to send ✗ · don't must ✗"),
     "Correct the mistake: “You don't must pay in advance.”",
     "صحّح الخطأ: «You don't must pay in advance».",
     ["You don't have to pay in advance.",
      "You mustn't pay in advance."],
     0, 4,
     "Must has no don't form. The Answer Key gives: you don't have to pay in "
     "advance.",
     "«must» لا صيغة «don't» لها. ومفتاح الأجوبة يعطي: you don't have to pay "
     "in advance.",
     "patch", True),
])

LESSON = common.quiz(
    unit=common.UNIT[2], number="Review",
    title="Review and can-do",
    titleAr="مراجعة وقدرات",
    setting="Part 10 · the five words, the modals, the four papers, and the "
            "two sentences people still get wrong",
    settingAr="الجزء العاشر · الكلمات الخمس، والأفعال الناقصة، والأوراق "
              "الأربع، والجملتان التي ما زال الناس يخطئون فيهما",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "Every answer here is in your Answer Key",
             "ar": "كل جواب هنا موجود في مفتاح الأجوبة", "icon": "log_list"},
            {"en": "Then a question — and the video waits",
             "ar": "ثم سؤال — والفيديو ينتظر", "icon": "question"},
            {"en": "Answer out loud before the ring closes",
             "ar": "أجب بصوت عالٍ قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, with the reason",
             "ar": "ثم الجواب، مع السبب", "icon": "approve"},
        ],
        "teaser": {
            "en": "If you can answer all fourteen without stopping the video, "
                  "you can write an enquiry, read a quotation, and say what a "
                  "supplier must and must not do.",
            "ar": "إن أجبت الأربعة عشر كلها دون إيقاف الفيديو، فأنت تستطيع "
                  "كتابة استفسار وقراءة عرض سعر وقول ما على المورّد وما ليس "
                  "له."},
    },
    vocab={
        "headline": "Can-Do check",
        "headlineAr": "فحص القدرات",
        "items": [
            {"term": "I can write a clear enquiry to a new supplier.",
             "def": "same words, three suppliers, in writing",
             "ar": "أستطيع كتابة استفسار واضح لمورّد جديد",
             "arDef": "الكلمات نفسها، ثلاثة مورّدين، كتابةً",
             "icon": "email_doc"},
            {"term": "I can say what a supplier must and must not do.",
             "def": "must · mustn't · have to · don't have to",
             "ar": "أستطيع قول ما على المورّد وما ليس له",
             "arDef": "must · mustn't · have to · don't have to",
             "icon": "block_rule"},
            {"term": "I can explain our own rules for buying.",
             "def": "three enquiries, four papers, board over $50,000",
             "ar": "أستطيع تفسير قواعدنا في الشراء",
             "arDef": "ثلاثة استفسارات، أربع أوراق، المجلس فوق خمسين ألفاً",
             "icon": "ledger"},
            {"term": "I can compare two suppliers simply.",
             "def": "price, lead time, quality, and the company itself",
             "ar": "أستطيع المقارنة بين مورّدين ببساطة",
             "arDef": "السعر، ومدة التسليم، والجودة، والشركة نفسها",
             "icon": "scale_fair"},
            {"term": "the four papers",
             "def": "trade licence · bank details · certificate · references",
             "ar": "الأوراق الأربع",
             "arDef": "الرخصة التجارية · التفاصيل البنكية · الشهادة · المراجع",
             "icon": "three_docs"},
            {"term": "the one rule to remember",
             "def": "not the cheapest — the one you can explain",
             "ar": "القاعدة الوحيدة التي تُحفظ",
             "arDef": "ليس الأرخص — بل ما تستطيع تفسيره",
             "icon": "shield"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Unit 2 in one line: ask three, in the same words, and keep the "
              "papers — so that when somebody asks why you chose this "
              "supplier, the answer is on the desk and not in your memory.",
        "ar": "الوحدة الثانية في سطر: اسأل ثلاثة بالكلمات نفسها، واحفظ "
              "الأوراق — حتى يكون الجواب على المكتب لا في ذاكرتك حين يسألك "
              "أحد لماذا اخترت هذا المورّد.",
        "icon": "ledger"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Telephone a new supplier with a partner: introduce yourself, "
              "say what you need, and ask for the four papers.",
        "ar": "اتصل بمورّد جديد مع زميل: عرّف بنفسك، وقل ما تحتاج، واطلب "
              "الأوراق الأربع."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2review")
