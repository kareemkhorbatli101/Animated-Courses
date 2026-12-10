# -*- coding: utf-8 -*-
"""Unit 6, Review — Part 10: review and can-do.

Treatment B. Every answer is the Student Book's own (P10 A-I).
"""
import common
from common import teach

Q = common.blocks([
    (teach("Five words from this unit, and the question each one answers.",
           "خمس كلمات من هذه الوحدة، والسؤال الذي تجيبه كلٌّ منها.",
           icon="training",
           note="SHORTAGE · how many came — TOLERANCE · how much difference "
                "is allowed — CREDIT NOTE · the money back",
           noteAr="النقص · كم جاء — السماحية · مقدار الفرق المسموح — "
                  "الإشعار الدائن · المال المُعاد"),
     "Less than the agreed quantity is a ____.",
     "أقلّ من الكمية المتّفق عليها هو ____.",
     ["surplus", "shortage"], 1, 3,
     "A shortage. Container seventeen held eleven coils instead of twelve.",
     "نقص. فالحاوية السابعة عشرة حملت إحدى عشرة لفّة بدل اثنتي عشرة.",
     "variance", True),

    (None,
     "How much difference is allowed is the ____.",
     "مقدار الفرق المسموح هو ____.",
     ["specification", "tolerance"], 1, 3,
     "The tolerance. The specification is the details themselves.",
     "السماحية. أما المواصفة فهي التفاصيل نفسها.",
     "scale_fair", True),

    (None,
     "A paper that gives money back is a ____.",
     "ورقة تعيد المال هي ____.",
     ["goods-received note", "credit note"], 1, 3,
     "A credit note. Rami asked for one for the missing coil.",
     "إشعار دائن. وقد طلب رامي واحداً عن اللفّة المفقودة.",
     "credit_note", True),

    (None,
     "The stock level at which we order more is the ____.",
     "مستوى المخزون الذي نطلب عنده المزيد هو ____.",
     ["weeks of cover", "reorder level"], 1, 3,
     "The reorder level — decided in advance, not when the shop telephones.",
     "حدّ إعادة الطلب — يُقرَّر مقدّماً، لا حين يهاتف المحلّ.",
     "block_rule", True),

    (None,
     "Goods that sit on the shelf for months are ____-moving.",
     "البضاعة التي تجلس على الرفّ أشهراً ____ الحركة.",
     ["fast", "slow"], 1, 3,
     "Slow-moving — and it costs storage, insurance and interest while it "
     "sits.",
     "بطيئة الحركة — وتكلّف تخزيناً وتأميناً وفائدة بينما تجلس.",
     "frozen_proj", True),

    (teach("The four relative words, one more time.",
           "الكلمات الوصلية الأربع، مرة أخرى.",
           icon="match_docs",
           note="WHO people · WHICH things · THAT either · WHERE a place "
                "you would say “in it” about",
           noteAr="who للأشخاص · which للأشياء · that للاثنين · where لمكان "
                  "تقول «فيه» عنه"),
     "The note ____ Ms. Dana signed lists every shortage.",
     "الإشعار ____ وقّعته السيدة دانا يسرد كل نقص.",
     ["who", "which"], 1, 3,
     "A note is a thing, so which or that.",
     "الإشعار شيء، فتكون which أو that.",
     "handwritten", True),

    (None,
     "The shop ____ sold out twice is in Rural Damascus.",
     "المحلّ ____ نفد مخزونه مرّتين في ريف دمشق.",
     ["where", "which"], 1, 3,
     "Here the shop is the subject of “sold out”, not a place you are in — "
     "so which or that.",
     "هنا المحلّ فاعل «نفد»، لا مكاناً أنت فيه — فتكون which أو that.",
     "shop", True),

    (teach("Two mistakes everybody makes, and the fix for each.",
           "خطآن يرتكبهما الجميع، وتصحيح كلٍّ منهما.",
           icon="no_edit",
           note="people are never WHICH · things are never WHO · and never "
                "say the pronoun twice",
           noteAr="الأشخاص ليسوا which أبداً · والأشياء ليست who أبداً · "
                  "ولا تقل الضمير مرّتين أبداً"),
     "Correct this: “The coils who measure 4.8 were rejected.”",
     "صحّح هذه: «اللفّات who تقيس أربعة وثمانية رُفضت».",
     ["The coils which measure 4.8 were rejected.",
      "The coils where measure 4.8 were rejected."], 0, 3,
     "Coils are things, so which — or that.",
     "اللفّات أشياء، فتكون which — أو that.",
     "crate", True),

    (None,
     "Correct this: “The person which signed the note is Ms. Dana.”",
     "صحّح هذه: «الشخص which وقّع الإشعار هو السيدة دانا».",
     ["The person where signed the note is Ms. Dana.",
      "The person who signed the note is Ms. Dana."], 1, 3,
     "A person takes who — or that.",
     "الشخص يأخذ who — أو that.",
     "clerk", True),

    (teach("The numbers of this unit, in one paragraph.",
           "أرقام هذه الوحدة، في فقرة واحدة.",
           icon="ledger",
           note="48 containers · container 17 one coil short · containers "
                "31–34 at 4.8 mm ≈ 40 t · 6,400 t steel = 4 months · 11 t "
                "cement = 9 days",
           noteAr="ثمانٍ وأربعون حاوية · الحاوية السابعة عشرة ناقصة لفّة · "
                  "الحاويات ٣١–٣٤ بأربعة وثمانية ≈ أربعون طناً · ٦٤٠٠ طن "
                  "حديد = أربعة أشهر · ١١ طن إسمنت = تسعة أيام"),
     "How much steel was below specification?",
     "كم حديداً كان دون المواصفة؟",
     ["about forty tonnes", "about four hundred tonnes"], 0, 3,
     "About forty tonnes — four containers, 31 to 34.",
     "نحو أربعين طناً — أربع حاويات، من الحادية والثلاثين إلى الرابعة "
     "والثلاثين.",
     "steel", True),

    (None,
     "How many days of cement cover does the depot hold?",
     "كم يوماً من تغطية الإسمنت يحتفظ المستودع بها؟",
     ["nine days", "nine weeks"], 0, 3,
     "Nine days — eleven tonnes, against four months of steel.",
     "تسعة أيام — أحد عشر طناً، مقابل أربعة أشهر من الحديد.",
     "cement", True),

    (teach("How a reorder level is actually calculated.",
           "كيف يُحسب حدّ إعادة الطلب فعلاً.",
           icon="scale_fair",
           note="RATE OF SALE × LEAD TIME, plus safety — two tonnes a week "
                "× six weeks = twelve",
           noteAr="معدّل البيع × زمن التوريد، زائداً الأمان — طنّان "
                  "أسبوعياً × ستة أسابيع = اثنا عشر"),
     "Two tonnes a week and a six-week lead time. Where do the twelve "
     "tonnes come from?",
     "طنّان أسبوعياً وزمن توريد ستة أسابيع. من أين تأتي الاثنا عشر طناً؟",
     ["two multiplied by six", "two added to six, doubled"], 0, 3,
     "The rate of sale multiplied by the lead time: two times six.",
     "معدّل البيع مضروباً بزمن التوريد: اثنان في ستة.",
     "scale_fair", True),

    (None,
     "Add two weeks of safety. What is the reorder level?",
     "أضف أسبوعين من الأمان. فما حدّ إعادة الطلب؟",
     ["fourteen tonnes", "sixteen tonnes"], 1, 3,
     "Sixteen tonnes. The shelf shows eleven, so we order today.",
     "ستة عشر طناً. والرفّ يُظهر أحد عشر، فنطلب اليوم.",
     "cement", True),

    (teach("Goods in, in the right order.",
           "البضاعة الداخلة، بالترتيب الصحيح.",
           icon="queue",
           note="1 check the seal · 2 count what is inside · 3 measure the "
                "grade · 4 record what is short or wrong · 5 put it on the "
                "shelf",
           noteAr="١ تحقّق من الرصاص · ٢ عُدّ ما في الداخل · ٣ قِس الدرجة "
                  "· ٤ سجّل ما هو ناقص أو خاطئ · ٥ ضعه على الرفّ"),
     "Which comes first: measure the grade, or check the seal number?",
     "أيّهما أولاً: قياس الدرجة، أم التحقّق من رقم الرصاص؟",
     ["measure the grade", "check the seal number"], 1, 3,
     "The seal first — if it is broken, everything after it is in doubt.",
     "الرصاص أولاً — فإن كان مكسوراً، صار كل ما بعده مشكوكاً فيه.",
     "padlock", True),
])

LESSON = common.quiz(
    unit=common.UNIT[6], number="Review",
    title="Review and can-do",
    titleAr="المراجعة وما أستطيع",
    setting="Part 10 · the words, the four relative pronouns, the numbers "
            "and the order of the checks",
    settingAr="الجزء العاشر · الكلمات، والضمائر الوصلية الأربع، والأرقام، "
              "وترتيب الفحوص",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "A reminder, a picture, and the rule",
             "ar": "تذكير وصورة والقاعدة", "icon": "reminder"},
            {"en": "Then a question — and the video waits",
             "ar": "ثم سؤال — والفيديو ينتظر", "icon": "question"},
            {"en": "Answer out loud before the ring closes",
             "ar": "أجب بصوت عالٍ قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, with the reason",
             "ar": "ثم الجواب، مع السبب", "icon": "approve"},
        ],
        "teaser": {
            "en": "Fourteen questions over the whole unit: the five words, "
                  "the four relative pronouns, the two mistakes, the "
                  "numbers, and the five checks at the gate in the right "
                  "order.",
            "ar": "أربعة عشر سؤالاً على الوحدة كلها: الكلمات الخمس، "
                  "والضمائر الوصلية الأربعة، والخطآن، والأرقام، والفحوص "
                  "الخمسة على البوّابة بالترتيب الصحيح."},
    },
    vocab={
        "headline": "Can-do check",
        "headlineAr": "اختبار ما أستطيع",
        "items": [
            {"term": "I can check goods against the order.",
             "def": "count, measure, and compare with the specification",
             "ar": "أستطيع مطابقة البضاعة بالطلب",
             "arDef": "أعُدّ وأقيس وأقارن بالمواصفة", "icon": "inspect"},
            {"term": "I can describe a product with which, who or where.",
             "def": "one sentence instead of two",
             "ar": "أستطيع وصف منتج بـ which أو who أو where",
             "arDef": "جملة واحدة بدل اثنتين", "icon": "match_docs"},
            {"term": "I can report what is short, damaged or missing.",
             "def": "the number, the measurement and the photograph",
             "ar": "أستطيع الإبلاغ عمّا هو ناقص أو متضرّر أو مفقود",
             "arDef": "الرقم والقياس والصورة", "icon": "variance"},
            {"term": "I can write a goods-received note and a claim.",
             "def": "expected, received, difference — then what you want",
             "ar": "أستطيع كتابة إشعار استلام ومطالبة",
             "arDef": "المتوقّع، والمستلَم، والفرق — ثم ما تريده",
             "icon": "alert_mail"},
            {"term": "I can turn a quantity into weeks of cover.",
             "def": "divide by the rate of sale",
             "ar": "أستطيع تحويل كمية إلى أسابيع تغطية",
             "arDef": "اقسم على معدّل البيع", "icon": "schedule"},
            {"term": "I can set and own a reorder level.",
             "def": "rate × lead time + safety, and my name under it",
             "ar": "أستطيع وضع حدّ إعادة طلب وملكيته",
             "arDef": "معدّل × زمن توريد + أمان، واسمي تحته",
             "icon": "role_card"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Goods-in is five checks in a fixed order, a note that records "
              "the difference, and a claim that names what you want. Stock "
              "is the same discipline a month later: a rate, a lead time, a "
              "level — and a name.",
        "ar": "استلام البضاعة خمسة فحوص بترتيب ثابت، وإشعار يسجّل الفرق، "
              "ومطالبة تسمّي ما تريده. والمخزون الانضباط نفسه بعد شهر: "
              "معدّل، وزمن توريد، وحدّ — واسم.",
        "icon": "role_card"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "In pairs: one reports a short or wrong delivery; the other "
              "asks what evidence was taken and where the goods are now. "
              "Then each of you sets a reorder level for one line you "
              "actually sell.",
        "ar": "في أزواج: أحدكما يبلّغ عن تسليم ناقص أو خاطئ؛ والآخر يسأل ما "
              "الدليل الذي أُخذ وأين البضاعة الآن. ثم يضع كلٌّ منكما حدّ "
              "إعادة طلب لخطّ تبيعونه فعلاً."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6review")
