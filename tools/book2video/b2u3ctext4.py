# -*- coding: utf-8 -*-
"""Unit 3 case pack, Text 4 — three per cent of what?"""
import common

P = common.paras([
    ("A letter and a chart", "رسالة ومخطّط", "damascus", [
        ("On 12 February Westgate wrote that the steel market had moved and "
         "that the price of the second tranche would rise by four per cent.",
         "في الثاني عشر من شباط كتبت ويستغيت أن سوق الحديد تحرّك وأن سعر "
         "الدفعة الثانية سيرتفع أربعة بالمئة.",
         [{"at": "four", "icon": "price_gap", "label": "+4% on the second tranche"}]),
        ("They attached a chart.",
         "وأرفقوا مخطّطاً.",
         [{"at": "chart", "icon": "profit_loss", "label": "a chart attached"}]),
        ("Rami read Mr. Tarek's hand-written line again, and found that it did "
         "not help him.",
         "قرأ رامي سطر السيد طارق المكتوب بخطّ اليد مرة أخرى، فوجد أنه لا "
         "يساعده.",
         [{"at": "help", "icon": "handwritten", "label": "the clause did not help"}]),
    ]),
    ("Everything it did not say", "كل ما لم يقله", "boardroom", [
        ("The line said: unless the market moves more than three per cent.",
         "قال السطر: إلا إذا تحرّك السوق أكثر من ثلاثة بالمئة.",
         [{"at": "unless", "icon": "block_rule", "label": "unless the market moves >3%"}]),
        ("It did not say which market. It did not say which index, or who "
         "publishes it,",
         "ولم يقل أي سوق. ولم يقل أي مؤشّر، ولا من ينشره،",
         [{"at": "index", "icon": "no_name", "label": "which index? whose?"}]),
        ("or whether the three per cent is measured from the day of the order "
         "or the day of the offer,",
         "ولا إن كانت الثلاثة بالمئة تُقاس من يوم الطلب أم يوم العرض،",
         [{"at": "measured", "icon": "two_clocks", "label": "measured from when?"}]),
        ("or whether it is an average over a week or the figure on one "
         "morning.",
         "ولا إن كانت متوسّطاً على أسبوع أم رقم صباح واحد.",
         [{"at": "average", "icon": "variance", "label": "an average, or one morning?"}]),
        ("Westgate's chart showed four per cent. A different chart, which "
         "Karim found in an hour, showed two.",
         "أظهر مخطّط ويستغيت أربعة بالمئة. ومخطّط آخر وجده كريم في ساعة أظهر "
         "اثنين.",
         [{"at": "two", "icon": "price_gap", "label": "4% · or 2%"}]),
    ]),
    ("Nobody had been dishonest", "لم يكن أحد غير صادق", "boardroom", [
        ("Nobody had been dishonest.",
         "لم يكن أحد غير صادق.",
         [{"at": "dishonest", "icon": "scale_fair", "label": "nobody was dishonest"}]),
        ("The clause had simply been written in the only form a sentence can "
         "take when it is added by hand at the end of a meeting:",
         "فقد كُتب الشرط ببساطة بالصيغة الوحيدة التي تأخذها جملة تُضاف بخطّ "
         "اليد في نهاية اجتماع:",
         [{"at": "hand", "icon": "handwritten", "label": "added by hand, end of a meeting"}]),
        ("it said what everybody in the room had meant, and nothing that a "
         "stranger could test.",
         "قال ما قصده كل من في الغرفة، ولم يقل شيئاً يستطيع غريب أن يختبره.",
         [{"at": "stranger", "icon": "no_name", "label": "nothing a stranger could test"}]),
    ]),
    ("The clause written out in full", "الشرط مكتوباً بالكامل", "damascus", [
        ("Rami did not argue about the charts, because he could see that the "
         "argument had no end in it.",
         "لم يجادل رامي في المخطّطات، لأنه رأى أن الجدال لا نهاية له.",
         [{"at": "end", "icon": "no_edit", "label": "an argument with no end"}]),
        ("He proposed instead that the clause be replaced for the rest of the "
         "year, and he wrote it out in full:",
         "بل اقترح أن يُستبدل الشرط لبقية العام، وكتبه بالكامل:",
         [{"at": "replaced", "icon": "patch", "label": "replace it, in full"}]),
        ("the published Monday closing index named in the contract, measured "
         "against the index on the date of the order,",
         "مؤشّر إغلاق الاثنين المنشور المسمّى في العقد، مقيساً مقابل المؤشّر في "
         "تاريخ الطلب،",
         [{"at": "named", "icon": "contract", "label": "named index · Monday close · order date"}]),
        ("with the first tranche unaffected in any case.",
         "والدفعة الأولى غير متأثّرة في كل حال.",
         [{"at": "unaffected", "icon": "shield", "label": "first tranche protected"}]),
    ]),
    ("Somebody who was not in the room", "شخص لم يكن في الغرفة", "boardroom", [
        ("Mr. Delgado accepted it in two lines, and said something Rami wrote "
         "down.",
         "قبله السيد دلغادو في سطرين، وقال شيئاً سجّله رامي.",
         [{"at": "accepted", "icon": "approve", "label": "accepted in two lines"}]),
        ("“Your old clause was better for us. We did not use it that way, but "
         "it was.”",
         "«شرطك القديم كان أفضل لنا. لم نستخدمه بتلك الطريقة، لكنه كان كذلك».",
         [{"at": "better", "icon": "handshake", "label": "“it was better for us”"}]),
        ("Mr. Tarek, told about all of it, was not embarrassed. “I wrote it so "
         "that it would be in the contract,” he said.",
         "ولم يُحرج السيد طارق حين أُخبر بكل ذلك. قال: «كتبته ليكون في العقد».",
         [{"at": "contract", "icon": "contract", "label": "“so that it would be in the contract”"}]),
        ("“Now write it so that it can be read by somebody who was not in the "
         "room.”",
         "«والآن اكتبه بحيث يستطيع قراءته شخص لم يكن في الغرفة».",
         [{"at": "room", "icon": "training", "label": "write it for a stranger"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[3], number="Case Text 4",
    title="Three per cent of what?",
    titleAr="ثلاثة بالمئة من ماذا؟",
    setting="Case pack · a hand-written condition that said what everybody "
            "meant and nothing a stranger could test",
    settingAr="حزمة الحالات · شرط مكتوب بخطّ اليد قال ما قصده الجميع ولم يقل "
              "شيئاً يستطيع غريب اختباره",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What Westgate wrote in February, and what they attached",
             "ar": "ما كتبته ويستغيت في شباط، وما أرفقوه", "icon": "price_gap"},
            {"en": "Four things the hand-written clause did not say",
             "ar": "أربعة أمور لم يقلها الشرط المكتوب بخطّ اليد", "icon": "no_name"},
            {"en": "What Karim found in an hour",
             "ar": "ما وجده كريم في ساعة", "icon": "variance"},
            {"en": "The replacement clause, written out in full",
             "ar": "الشرط البديل، مكتوباً بالكامل", "icon": "contract"},
        ],
        "teaser": {
            "en": "Mr. Tarek wrote the condition into the order by hand. In "
                  "February somebody has to use it — and discovers it cannot "
                  "be measured.",
            "ar": "كتب السيد طارق الشرط في الطلب بخطّ يده. وفي شباط يحتاج أحد "
                  "إلى استخدامه — فيكتشف أنه لا يمكن قياسه."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "an index",
             "def": "a published number that shows how prices move",
             "ar": "مؤشّر", "arDef": "رقم منشور يُظهر حركة الأسعار",
             "icon": "profit_loss"},
            {"term": "a tranche",
             "def": "part of a larger order, delivered separately",
             "ar": "دفعة", "arDef": "جزء من طلب أكبر، يُسلّم منفصلاً",
             "icon": "crate"},
            {"term": "firm", "def": "not changing",
             "ar": "ثابت", "arDef": "لا يتغيّر", "icon": "freeze"},
            {"term": "to replace",
             "def": "to put something in place of something else",
             "ar": "يستبدل", "arDef": "يضع شيئاً مكان شيء آخر", "icon": "patch"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A condition nobody can measure is not a condition. Write every "
              "clause so that it can be read by somebody who was not in the "
              "room.",
        "ar": "الشرط الذي لا يستطيع أحد قياسه ليس شرطاً. اكتب كل بند بحيث "
              "يستطيع قراءته شخص لم يكن في الغرفة.",
        "icon": "contract"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did Westgate write on 12 February, and what did they "
                   "attach?",
             "ar": "ما كتبته ويستغيت في الثاني عشر من شباط، وما أرفقوه؟"},
            {"en": "Name three things the hand-written clause did not say.",
             "ar": "اذكر ثلاثة أمور لم يقلها الشرط المكتوب بخطّ اليد."},
            {"en": "What did Karim find in an hour?",
             "ar": "ما وجده كريم في ساعة؟"},
            {"en": "Why does the writer say nobody had been dishonest?",
             "ar": "لماذا يقول الكاتب إن أحداً لم يكن غير صادق؟"},
            {"en": "What did Mr. Delgado admit, and what did Mr. Tarek say?",
             "ar": "بماذا أقرّ السيد دلغادو، وماذا قال السيد طارق؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Mr. Tarek's instinct — get it into the contract — was right, "
              "and his sentence was unusable. Is a rough clause better than "
              "none at all?",
        "ar": "كانت غريزة السيد طارق — أن يُدخله في العقد — صحيحة، وجملته غير "
              "قابلة للاستخدام. فهل الشرط الخشن أفضل من لا شرط؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3ctext4")
