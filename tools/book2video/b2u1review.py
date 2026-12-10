# -*- coding: utf-8 -*-
"""Unit 1, Review — Part 10: Review and Can-Do.

Treatment B. Every answer here is from the Student Book's own Answer Key
(P10 A-I), so fromKey is True throughout.
"""
import common
from common import teach

Q = common.blocks([
    (teach("First, the words. Five gaps, five terms from Part 1.",
           "أولاً الكلمات. خمس فجوات وخمسة مصطلحات من الجزء الأول.",
           icon="ledger",
           note="subsidiary · supplier · import · depot · retail",
           noteAr="شركة تابعة · مورّد · استيراد · مستودع · تجزئة"),
     "A company inside a bigger group is a ____.",
     "الشركة داخل مجموعة أكبر هي ____.",
     ["branch", "subsidiary"], 1, 3,
     "A subsidiary is a company of its own, owned by the group.",
     "الشركة التابعة شركة قائمة بذاتها تملكها المجموعة.",
     "partnership", True),

    (None,
     "A company that sells to us is a ____.",
     "الشركة التي تبيع لنا هي ____.",
     ["supplier", "customer"], 0, 3,
     "It sells to us and we pay it — a supplier.",
     "تبيع لنا وندفع لها — مورّد.",
     "buyer", True),

    (None,
     "Selling in small amounts in a shop is ____.",
     "البيع بكميات صغيرة في متجر هو ____.",
     ["wholesale", "retail"], 1, 3,
     "Shops sell small amounts to people — that is retail.",
     "المتاجر تبيع كميات صغيرة للناس — تلك هي التجزئة.",
     "shop", True),

    (teach("Now the grammar. One question decides it: is the time finished?",
           "والآن القواعد. سؤال واحد يحسم: هل انتهى الزمن؟",
           icon="split",
           note="Finished → past simple. Open → present perfect.",
           noteAr="منتهٍ ← الماضي البسيط. مفتوح ← المضارع التام."),
     "We ____ eleven orders so far this year.",
     "____ أحد عشر طلباً حتى الآن هذا العام.",
     ["placed", "have placed"], 1, 4,
     "So far this year is still open, so the present perfect.",
     "«حتى الآن هذا العام» ما زال مفتوحاً، لذلك المضارع التام.",
     "po", True),

    (None,
     "Ms. Chen ____ Damascus in April 2024.",
     "السيدة تشن ____ دمشق في نيسان 2024.",
     ["visited", "has visited"], 0, 4,
     "April 2024 is finished, so the past simple.",
     "نيسان 2024 زمن منتهٍ، لذلك الماضي البسيط.",
     "history_good", True),

    (None,
     "Rami ____ here since March.",
     "رامي ____ هنا منذ آذار.",
     ["worked", "has worked"], 1, 4,
     "Since March reaches up to now, so the present perfect.",
     "«منذ آذار» تمتد حتى الآن، لذلك المضارع التام.",
     "calendar2", True),

    (None,
     "They ____ the catalogue yet.",
     "____ الكتالوج بعد.",
     ["haven’t sent", "didn’t send"], 0, 4,
     "Yet means the waiting is still going on — present perfect.",
     "yet تعني أن الانتظار ما زال مستمراً — المضارع التام.",
     "clock_late", True),

    (teach("Error correction. Each sentence has exactly one mistake.",
           "تصحيح الأخطاء. في كل جملة خطأ واحد بالضبط.",
           icon="flag_alert",
           note="Look at the time word first — it is almost always the clue.",
           noteAr="انظر إلى كلمة الزمن أولاً — فهي الدليل في الغالب."),
     "We have opened the shop last May.",
     "We have opened the shop last May.",
     ["We opened the shop last May.", "We have opened the shop in May."],
     0, 5,
     "Last May is finished, so the verb must be the past simple.",
     "«أيار الماضي» منتهٍ، فالفعل يجب أن يكون ماضياً بسيطاً.",
     "approve", True),

    (None,
     "He has worked here since three years.",
     "He has worked here since three years.",
     ["He has worked here for three years.", "He worked here since three years."],
     0, 5,
     "Three years is a length, so it takes for, not since.",
     "ثلاث سنوات مدة، فتأخذ for لا since.",
     "two_clocks", True),

    (None,
     "Have you ever went to Lattakia?",
     "Have you ever went to Lattakia?",
     ["Have you ever been to Lattakia?", "Did you ever been to Lattakia?"],
     0, 5,
     "After have we need the past participle: been, not went.",
     "بعد have نحتاج التصريف الثالث: been لا went.",
     "globe_scan", True),

    (teach("Reading check. One short text, three facts.",
           "فحص القراءة. نص قصير وثلاث حقائق.",
           icon="three_docs",
           note="Bashak buys abroad · Komosh moves and clears · "
                "Chemco and Alten IL sell inside Syria",
           noteAr="باشاك تشتري من الخارج · كوموش تنقل وتخلّص · شيمكو وألتن إي إل "
                  "تبيعان داخل سوريا"),
     "Which company clears customs?",
     "أي شركة تخلّص الجمارك؟",
     ["Bashak", "Komosh", "Chemco"], 1, 3,
     "Komosh moves the goods and clears them at customs.",
     "كوموش تنقل البضائع وتخلّصها في الجمارك.",
     "bill_lading", True),

    (None,
     "How much steel has the Group sold this year?",
     "كم طناً من الحديد باعت المجموعة هذا العام؟",
     ["7,000 tonnes", "9,000 tonnes", "11,000 tonnes"], 1, 3,
     "The depot has sold 9,000 tonnes of steel this year.",
     "باع المستودع تسعة آلاف طن من الحديد هذا العام.",
     "steel", True),

    (None,
     "Which company has not reached its target?",
     "أي شركة لم تبلغ هدفها؟",
     ["Alten IL", "Altintash", "Chemac"], 1, 4,
     "Altintash has not reached its target yet, but it is close.",
     "لم تبلغ ألتنتاش هدفها بعد، لكنها قريبة.",
     "flag_alert", True),

    (teach("Listening check. The numbers from the annual review.",
           "فحص الاستماع. أرقام المراجعة السنوية.",
           icon="meeting_table",
           note="Eleven orders · two new accounts since March · "
                "seven orders last year",
           noteAr="أحد عشر طلباً · حسابان جديدان منذ آذار · سبعة طلبات العام الماضي"),
     "How many orders have been placed so far this year?",
     "كم طلبية قُدّمت حتى الآن هذا العام؟",
     ["Nine", "Eleven", "Seven"], 1, 3,
     "Eleven have been placed; nine of them have shipped.",
     "قُدّم أحد عشر طلباً، شُحن منها تسعة.",
     "po", True),

    (None,
     "How many orders were placed last year?",
     "كم طلبية قُدّمت العام الماضي؟",
     ["Seven", "Nine", "Eleven"], 0, 3,
     "Seven — and that finished year takes the past simple.",
     "سبعة — وذلك العام المنتهي يأخذ الماضي البسيط.",
     "history_good", True),

    (teach("Last, the people and their companies.",
           "أخيراً، الأشخاص وشركاتهم.",
           icon="role_card",
           note="Rami → Bashak · Mr. Samir → Komosh · Ms. Maya → Alten IL · "
                "Ms. Dana → the Chemco depot",
           noteAr="رامي ← باشاك · السيد سمير ← كوموش · السيدة مايا ← ألتن إي إل "
                  "· السيدة دانا ← مستودع شيمكو"),
     "Ms. Maya works at ____.",
     "السيدة مايا تعمل في ____.",
     ["Bashak", "Alten IL", "Komosh"], 1, 3,
     "Ms. Maya runs the retail shops at Alten IL.",
     "تدير السيدة مايا متاجر التجزئة في ألتن إي إل.",
     "shop", True),
])

LESSON = common.quiz(
    unit=common.UNIT[1], number="Review",
    title="Can you do these five things?",
    titleAr="هل تستطيع فعل هذه الأمور الخمسة؟",
    setting="Part 10 · the whole unit in sixteen questions — words, grammar, "
            "reading, listening and the people",
    settingAr="الجزء العاشر · الوحدة كلها في ستة عشر سؤالاً — كلمات وقواعد "
              "وقراءة واستماع وأشخاص",
    preview={
        "headline": "What this video checks",
        "headlineAr": "ما يفحصه هذا الفيديو",
        "lines": [
            {"en": "The five words of the unit",
             "ar": "كلمات الوحدة الخمس", "icon": "ledger"},
            {"en": "Present perfect against past simple",
             "ar": "المضارع التام في مواجهة الماضي البسيط", "icon": "two_clocks"},
            {"en": "Five sentences with one mistake each",
             "ar": "خمس جمل في كل منها خطأ واحد", "icon": "flag_alert"},
            {"en": "The figures from the annual review",
             "ar": "أرقام المراجعة السنوية", "icon": "meeting_table"},
        ],
        "teaser": {
            "en": "Every answer in this video is the book’s own answer. If you "
                  "get fourteen of the sixteen, the unit is yours.",
            "ar": "كل جواب في هذا الفيديو هو جواب الكتاب نفسه. إن أصبت أربعة عشر "
                  "من ستة عشر، فالوحدة لك."},
    },
    vocab={
        "headline": "The five you must know",
        "headlineAr": "الخمس التي يجب أن تعرفها",
        "items": [
            {"term": "a subsidiary", "def": "a company inside a bigger group",
             "ar": "شركة تابعة", "arDef": "شركة داخل مجموعة أكبر", "icon": "partnership"},
            {"term": "a supplier", "def": "a company that sells to us",
             "ar": "مورّد", "arDef": "شركة تبيع لنا", "icon": "buyer"},
            {"term": "to import", "def": "to bring goods into a country",
             "ar": "يستورد", "arDef": "يُدخل البضائع إلى بلد", "icon": "cargo_ship"},
            {"term": "the depot", "def": "the building where we keep our stock",
             "ar": "المستودع", "arDef": "المبنى الذي نحفظ فيه بضاعتنا", "icon": "steel"},
            {"term": "retail", "def": "selling in small amounts, in a shop",
             "ar": "بيع بالتجزئة", "arDef": "البيع بكميات صغيرة في متجر", "icon": "shop"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "You can say what your company has done this year, say what it "
              "buys and what it sells, and explain which company in a group "
              "does what. That is Unit 1.",
        "ar": "تستطيع أن تقول ماذا أنجزت شركتك هذا العام، وماذا تشتري وماذا "
              "تبيع، وأن تشرح أي شركة في المجموعة تفعل ماذا. تلك هي الوحدة الأولى.",
        "icon": "approve"},
    discussion={
        "headline": "Can-Do check",
        "headlineAr": "فحص القدرة",
        "en": "Say out loud: two things your company has done this year, and "
              "one thing it has not done yet. Then write the same two sentences.",
        "ar": "قل بصوت عالٍ: أمران أنجزتهما شركتك هذا العام، وأمر لم تنجزه بعد. "
              "ثم اكتب الجملتين نفسيهما."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u1review")
