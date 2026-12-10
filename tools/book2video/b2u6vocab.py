# -*- coding: utf-8 -*-
"""Unit 6, Vocabulary — Part 1: the goods-received note.

Treatment B. Every answer is the Student Book's own (P1 A-H).
"""
import common
from common import teach

Q = common.blocks([
    (teach("Two ways a delivery can be wrong: the count, or the goods "
           "themselves.",
           "طريقتان يكون بهما التسليم خاطئاً: العدد، أو البضاعة نفسها.",
           icon="variance",
           note="a SHORTAGE is less than the agreed quantity · a DEFECT is "
                "something wrong with the goods",
           noteAr="النقص أقلّ من الكمية المتّفق عليها · والعيب شيء خاطئ في "
                  "البضاعة"),
     "Eleven coils arrived instead of twelve. That is a ____.",
     "وصلت إحدى عشرة لفّة بدل اثنتي عشرة. تلك ____.",
     ["defect", "shortage"], 1, 3,
     "A shortage is a quantity problem. Count it and you can see it.",
     "النقص مشكلة كمية. عُدّه فتراه.",
     "variance", True),

    (None,
     "A coil arrives bent and scratched. That is a ____.",
     "تصل لفّة ملتوية ومخدوشة. ذلك ____.",
     ["shortage", "defect"], 1, 3,
     "A defect is something wrong with the goods, not with the number.",
     "العيب شيء خاطئ في البضاعة، لا في العدد.",
     "bottle_bad", True),

    (teach("The exact details, and how much difference is allowed.",
           "التفاصيل الدقيقة، ومقدار الفرق المسموح.",
           icon="contract",
           note="the SPECIFICATION is what the goods must meet · the "
                "TOLERANCE is how much difference is allowed",
           noteAr="المواصفة ما يجب أن تستوفيه البضاعة · والسماحية مقدار "
                  "الفرق المسموح"),
     "The ____ says five millimetre, and this steel is 4.8.",
     "____ تقول خمسة مليمترات، وهذا الحديد أربعة وثمانية من عشرة.",
     ["tolerance", "specification"], 1, 3,
     "The specification is the exact details the goods must meet.",
     "المواصفة هي التفاصيل الدقيقة التي يجب أن تستوفيها البضاعة.",
     "contract", True),

    (None,
     "A ____ of 0.1 mm is normal; 0.2 is not.",
     "____ قدرها عُشر مليمتر عادية؛ وعُشران ليست كذلك.",
     ["specification", "tolerance"], 1, 3,
     "The tolerance is how much difference is allowed before the goods are "
     "a different product.",
     "السماحية هي مقدار الفرق المسموح قبل أن تصير البضاعة منتجاً مختلفاً.",
     "scale_fair", True),

    (teach("Two things you can ask a supplier for — and they are not the "
           "same.",
           "أمران تطلبهما من مورّد — وهما ليسا نفس الشيء.",
           icon="credit_note",
           note="a CREDIT NOTE gives the money back · a REPLACEMENT sends "
                "the goods again",
           noteAr="الإشعار الدائن يعيد المال · والبديل يرسل البضاعة مرة "
                  "أخرى"),
     "We asked Westgate for a ____ for the missing coil.",
     "طلبنا من ويستغيت ____ عن اللفّة المفقودة.",
     ["replacement", "credit note"], 1, 3,
     "A credit note is a paper that gives money back for goods not "
     "received.",
     "الإشعار الدائن ورقة تعيد المال عن بضاعة لم تُستلم.",
     "credit_note", True),

    (None,
     "We also asked for a ____ for the forty tonnes.",
     "وطلبنا أيضاً ____ عن الأربعين طناً.",
     ["credit note", "replacement"], 1, 3,
     "A replacement is goods sent to replace bad ones. Money does not build "
     "anything.",
     "البديل بضاعة تُرسل لتحلّ محل الرديئة. فالمال لا يبني شيئاً.",
     "steel", True),

    (teach("The number that tells you which production run the goods came "
           "from.",
           "الرقم الذي يقول لك من أيّ دفعة إنتاج أتت البضاعة.",
           icon="log_list",
           note="a BATCH is a group of goods made at one time · its number "
                "goes on the goods-received note",
           noteAr="الدفعة مجموعة بضاعة صُنعت في وقت واحد · ورقمها يُكتب على "
                  "إشعار استلام البضاعة"),
     "A group of goods made at one time is a ____.",
     "مجموعة بضاعة صُنعت في وقت واحد هي ____.",
     ["pallet", "batch"], 1, 3,
     "A batch is one production run. Write its number down and a claim "
     "becomes provable.",
     "الدفعة دفعة إنتاج واحدة. اكتب رقمها فتصير المطالبة قابلة للإثبات.",
     "log_list", True),

    (teach("The stock level that places the order for you.",
           "مستوى المخزون الذي يضع الطلب عنك.",
           icon="block_rule",
           note="the REORDER LEVEL is the level at which we order more — "
                "decided in advance, not when somebody complains",
           noteAr="حدّ إعادة الطلب هو المستوى الذي نطلب عنده المزيد — "
                  "يُقرَّر مقدّماً، لا حين يشتكي أحد"),
     "When stock falls to the ____, we place a new order.",
     "حين يهبط المخزون إلى ____، نضع طلباً جديداً.",
     ["minimum stock", "reorder level"], 1, 3,
     "The reorder level is the point at which we order more.",
     "حدّ إعادة الطلب هو النقطة التي نطلب عندها المزيد.",
     "block_rule", True),

    (teach("Four checks at the gate, and each one finds a different thing.",
           "أربع فحوص على البوّابة، وكلٌّ منها يجد شيئاً مختلفاً.",
           icon="inspect",
           note="SEAL · who opened it — COUNT · the quantity — GAUGE · the "
                "grade — BATCH NUMBER · the production run",
           noteAr="الرصاص · من فتحها — العدّ · الكمية — المقياس · الدرجة — "
                  "رقم الدفعة · دفعة الإنتاج"),
     "The seal number tells you ____.",
     "رقم الرصاص يقول لك ____.",
     ["whether the quantity is right", "whether anyone opened it on the way"],
     1, 3,
     "An intact seal means nobody opened the container on the way.",
     "الرصاص السليم يعني أنّ أحداً لم يفتح الحاوية في الطريق.",
     "padlock", True),

    (None,
     "The gauge tells you ____.",
     "المقياس يقول لك ____.",
     ["whether the grade is right", "which production run it came from"],
     0, 3,
     "The gauge finds 4.8 against a 5 mm order — a different product.",
     "المقياس يجد أربعة وثمانية مقابل طلب خمسة مليمترات — منتج مختلف.",
     "price_gap", True),

    (None,
     "The batch number tells you ____.",
     "رقم الدفعة يقول لك ____.",
     ["whether the goods are damaged", "which production run it came from"],
     1, 3,
     "The batch number is how a supplier finds the run that went wrong.",
     "رقم الدفعة هو كيف يجد المورّد الدفعة التي أخطأت.",
     "log_list", True),

    (teach("Two words that describe how stock behaves on the shelf.",
           "كلمتان تصفان كيف يتصرّف المخزون على الرفّ.",
           icon="frozen_proj",
           note="FAST-MOVING sells and becomes money again · SLOW-MOVING "
                "sits, and while it sits it costs",
           noteAr="سريع الحركة يُباع فيعود مالاً · وبطيء الحركة يجلس، "
                  "وبينما يجلس يكلّف"),
     "Steel that sits on the shelf for months is ____.",
     "الحديد الذي يجلس على الرفّ أشهراً ____.",
     ["fast-moving", "slow-moving"], 1, 3,
     "Slow-moving stock is dangerous even in small amounts, because it "
     "costs while it sits.",
     "المخزون بطيء الحركة خطر ولو كان قليلاً، لأنه يكلّف بينما يجلس.",
     "frozen_proj", True),

    (teach("How to say how long the stock will last.",
           "كيف تقول كم سيكفي المخزون.",
           icon="schedule",
           note="WEEKS OF COVER — the quantity divided by the rate of sale",
           noteAr="أسابيع التغطية — الكمية مقسومة على معدّل البيع"),
     "Eleven tonnes at two tonnes a week is five and a half ____.",
     "أحد عشر طناً بمعدّل طنّين أسبوعياً هي خمسة ونصف ____.",
     ["tonnes of cover", "weeks of cover"], 1, 3,
     "Weeks of cover is how long the stock will last — the only honest way "
     "to read a shelf.",
     "أسابيع التغطية هي كم سيكفي المخزون — الطريقة الصادقة الوحيدة لقراءة "
     "رفّ.",
     "schedule", True),

    (teach("One last check: three of these are delivery problems, and one "
           "is a piece of paper.",
           "فحص أخير: ثلاثة من هذه مشاكل تسليم، وواحد ورقة.",
           icon="three_docs",
           note="shortage · surplus · defect — all problems with what "
                "arrived · an INVOICE is a document",
           noteAr="نقص · فائض · عيب — كلها مشاكل في ما وصل · والفاتورة "
                  "وثيقة"),
     "Odd one out: shortage · surplus · defect · invoice.",
     "الشاذّ: نقص · فائض · عيب · فاتورة.",
     ["defect", "invoice"], 1, 3,
     "The other three describe what arrived. An invoice is a document.",
     "الثلاثة الأخرى تصف ما وصل. والفاتورة وثيقة.",
     "invoice", True),
])

LESSON = common.quiz(
    unit=common.UNIT[6], number="Vocabulary",
    title="The goods-received note",
    titleAr="إشعار استلام البضاعة",
    setting="Part 1 · what was expected, what came, and the difference — in "
            "writing",
    settingAr="الجزء الأول · ما كان متوقّعاً، وما جاء، والفرق — مكتوباً",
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
            "en": "A goods-received note answers three questions in one "
                  "page: what was expected, what came, and what the "
                  "difference is. Fourteen words and the page writes "
                  "itself.",
            "ar": "إشعار استلام البضاعة يجيب ثلاثة أسئلة في صفحة واحدة: ما "
                  "كان متوقّعاً، وما جاء، وما الفرق. أربع عشرة كلمة فتكتب "
                  "الصفحة نفسها."},
    },
    vocab={
        "headline": "The six that matter most",
        "headlineAr": "الست الأهم",
        "items": [
            {"term": "a shortage", "def": "less than the agreed quantity",
             "ar": "نقص", "arDef": "أقلّ من الكمية المتّفق عليها",
             "icon": "variance"},
            {"term": "the specification",
             "def": "the exact details goods must meet",
             "ar": "المواصفة",
             "arDef": "التفاصيل الدقيقة التي يجب أن تستوفيها البضاعة",
             "icon": "contract"},
            {"term": "the tolerance",
             "def": "how much difference is allowed",
             "ar": "السماحية", "arDef": "مقدار الفرق المسموح",
             "icon": "scale_fair"},
            {"term": "a credit note", "def": "a paper giving money back",
             "ar": "إشعار دائن", "arDef": "ورقة تعيد المال",
             "icon": "credit_note"},
            {"term": "a batch",
             "def": "a group of goods made at one time",
             "ar": "دفعة", "arDef": "مجموعة بضاعة صُنعت في وقت واحد",
             "icon": "log_list"},
            {"term": "the reorder level",
             "def": "the stock level at which we order more",
             "ar": "حدّ إعادة الطلب",
             "arDef": "مستوى المخزون الذي نطلب عنده المزيد",
             "icon": "block_rule"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Learn each word by the question it answers at the gate: how "
              "many came, what are they made to, who opened the box, and "
              "which run did it come from. Four questions, and a claim that "
              "a stranger can still read in six weeks.",
        "ar": "تعلّم كل كلمة بالسؤال الذي تجيبه على البوّابة: كم جاء، وعلى "
              "أيّ مواصفة صُنع، ومن فتح الصندوق، ومن أيّ دفعة أتى. أربعة "
              "أسئلة، ومطالبة يقرأها غريب بعد ستة أسابيع.",
        "icon": "inspect"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Describe your company's last delivery in four sentences: the "
              "count, the specification, the condition and the batch. Then "
              "say which of the four nobody actually checked.",
        "ar": "صِف آخر تسليم لشركتك في أربع جمل: العدّ، والمواصفة، "
              "والحالة، والدفعة. ثم قل أيّ الأربع لم يتحقّق منها أحد "
              "فعلاً."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6vocab")
