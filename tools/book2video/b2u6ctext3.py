# -*- coding: utf-8 -*-
"""Unit 6 case pack, Text 3 — the second count that was not a second count."""
import common

P = common.paras([
    ("576, and two signatures", "٥٧٦، وتوقيعان", "plant", [
        ("The goods-received note for the Westgate delivery said 576 coils, "
         "and it carried two signatures.",
         "قال إشعار استلام البضاعة لتسليم ويستغيت خمسمئة وستاً وسبعين لفّة، "
         "وحمل توقيعين.",
         [{"at": "576", "icon": "log_list", "label": "576 coils · two signatures"}]),
        ("Fadi had counted, and then Hani had counted, and the two of them "
         "had agreed, which is exactly what the procedure asks for.",
         "كان فادي قد عدّ، ثم عدّ هاني، واتّفق الاثنان، وهو بالضبط ما يطلبه "
         "الإجراء.",
         [{"at": "agreed", "icon": "approve", "label": "both agreed"}]),
        ("The true figure was 575.",
         "والرقم الحقيقي كان خمسمئة وخمساً وسبعين.",
         [{"at": "575", "icon": "variance", "label": "the true figure: 575"}]),
    ]),
    ("A question nobody asks", "سؤال لا يسأله أحد", "plant", [
        ("Ms. Dana worked out how in about four minutes, because she asked a "
         "question nobody asks.",
         "عرفت السيدة دانا كيف في نحو أربع دقائق، لأنها سألت سؤالاً لا "
         "يسأله أحد.",
         [{"at": "four", "icon": "clock_fast", "label": "four minutes"}]),
        ("Not what did you count, but what did you count against.",
         "لا ماذا عددتَ، بل مقابل ماذا عددتَ.",
         [{"at": "against", "icon": "question", "label": "“against what?”"}]),
    ]),
    ("Two people, one source", "شخصان، ومصدر واحد", "plant", [
        ("Fadi had counted the containers — forty-eight — and multiplied by "
         "the twelve coils which the packing list said each one held.",
         "كان فادي قد عدّ الحاويات — ثمانيةً وأربعين — وضرب في اثنتي عشرة "
         "لفّة قالت قائمة التعبئة إنّ كل واحدة تحملها.",
         [{"at": "multiplied", "icon": "crate", "label": "48 × 12 = 576"}]),
        ("Hani, who came on at two, had not counted anything twice. He had "
         "added up the column of twelves on the same packing list and signed "
         "the total.",
         "وهاني، الذي بدأ في الثانية، لم يعدّ شيئاً مرّتين. بل جمع عمود "
         "الاثنتي عشرة على قائمة التعبئة نفسها ووقّع الإجمالي.",
         [{"at": "column", "icon": "duplicate", "label": "the same list, again"}]),
        ("Two people, two signatures, four minutes of work, and one source.",
         "شخصان، وتوقيعان، وأربع دقائق من العمل، ومصدر واحد.",
         [{"at": "source", "icon": "no_name", "label": "one source"}]),
    ]),
    ("Worse than one count", "أسوأ من عدّ واحد", "plant", [
        ("A second count is only a check if it is independent.",
         "العدّ الثاني ليس تحقّقاً إلا إن كان مستقلاً.",
         [{"at": "independent", "icon": "scale_fair", "label": "independent, or nothing"}]),
        ("A second reading of the first count's paperwork is not a check at "
         "all; it is the same number written twice.",
         "وقراءة ثانية لورق العدّ الأول ليست تحقّقاً قطّ؛ إنها الرقم نفسه "
         "مكتوباً مرّتين.",
         [{"at": "twice", "icon": "duplicate", "label": "one number, written twice"}]),
        ("And it is worse than one count, because it arrives wearing two "
         "signatures and nobody looks at it again.",
         "وهي أسوأ من عدّ واحد، لأنها تأتي وهي تلبس توقيعين فلا ينظر إليها "
         "أحد مرة أخرى.",
         [{"at": "worse", "icon": "no_edit", "label": "two signatures, no review"}]),
    ]),
    ("Found by a forklift", "وجدتها رافعة شوكية", "plant", [
        ("The container which held eleven coils was found four days later, "
         "by a forklift driver who ran out of steel before he ran out of "
         "pallet spaces.",
         "وُجدت الحاوية التي حملت إحدى عشرة لفّة بعد أربعة أيام، على يد "
         "سائق رافعة شوكية نفد منه الحديد قبل أن تنفد منه أماكن المنصّات.",
         [{"at": "forklift", "icon": "lorry", "label": "found four days later"}]),
    ]),
    ("One sentence, then two", "جملة واحدة، ثم اثنتان", "plant", [
        ("The new line on the note is one sentence: the second count is made "
         "from the goods, not from the papers, by somebody who has not seen "
         "the first count.",
         "السطر الجديد على الإشعار جملة واحدة: العدّ الثاني يُجرى من "
         "البضاعة، لا من الورق، على يد شخص لم يرَ العدّ الأول.",
         [{"at": "goods", "icon": "block_rule",
           "label": "from the goods, not the papers"}]),
        ("Ms. Dana added a second sentence after a week, because Fadi asked "
         "her a fair question. If the two counts disagree, the goods are "
         "counted a third time, in front of both of them.",
         "وأضافت السيدة دانا جملة ثانية بعد أسبوع، لأنّ فادي سألها سؤالاً "
         "عادلاً. إن اختلف العدّان، تُعدّ البضاعة مرة ثالثة، أمامهما كليهما.",
         [{"at": "third", "icon": "three_docs", "label": "a third count, in front of both"}]),
        ("Nothing about this was anybody's fault in the way a shortage is a "
         "supplier's fault.",
         "لم يكن شيء في هذا خطأ أحد كما يكون النقص خطأ مورّد.",
         [{"at": "fault", "icon": "scale_fair", "label": "nobody's fault"}]),
        ("It was a procedure which asked for two counts and did not say two "
         "counts of what — and for eleven years that had been quite enough, "
         "because for eleven years the packing lists had happened to be "
         "right.",
         "كان إجراءً طلب عدّين ولم يقل عدّين لماذا — وأحد عشر عاماً كان ذلك "
         "كافياً تماماً، لأنّ قوائم التعبئة كانت أحد عشر عاماً صحيحة "
         "بالمصادفة.",
         [{"at": "enough", "icon": "history_good",
           "label": "eleven lucky years"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[6], number="Case Text 3",
    title="The second count that was not a second count",
    titleAr="العدّ الثاني الذي لم يكن عدّاً ثانياً",
    setting="Case pack · a goods-received note signed by two people who had "
            "both read the same packing list",
    settingAr="حزمة الحالات · إشعار استلام وقّعه شخصان كلاهما قرأ قائمة "
              "التعبئة نفسها",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Two signatures on a wrong number",
             "ar": "توقيعان على رقم خاطئ", "icon": "log_list"},
            {"en": "The question Ms. Dana asked instead",
             "ar": "السؤال الذي سألته السيدة دانا بدلاً من ذلك",
             "icon": "question"},
            {"en": "Why two signatures are worse than one",
             "ar": "لماذا توقيعان أسوأ من توقيع", "icon": "duplicate"},
            {"en": "The fair objection Fadi raised",
             "ar": "الاعتراض العادل الذي أثاره فادي", "icon": "scale_fair"},
        ],
        "teaser": {
            "en": "The procedure said two counts. Two people counted. Both "
                  "signed. The number was wrong, and the reason is in three "
                  "words that nobody had thought to add to the procedure.",
            "ar": "قال الإجراء عدّين. فعدّ شخصان. ووقّع كلاهما. وكان الرقم "
                  "خاطئاً، والسبب في ثلاث كلمات لم يفكّر أحد في إضافتها "
                  "إلى الإجراء."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a goods-received note",
             "def": "the paper that records what actually arrived",
             "ar": "إشعار استلام البضاعة",
             "arDef": "الورقة التي تسجّل ما وصل فعلاً", "icon": "log_list"},
            {"term": "independent",
             "def": "not taken from the same place as the first one",
             "ar": "مستقلّ", "arDef": "غير مأخوذ من المكان نفسه كالأول",
             "icon": "scale_fair"},
            {"term": "a source",
             "def": "where a figure originally came from",
             "ar": "مصدر", "arDef": "من حيث جاء الرقم أصلاً", "icon": "ref_line"},
            {"term": "to verify",
             "def": "to check something against the thing itself",
             "ar": "يتحقّق", "arDef": "يتحقّق من شيء مقابل الشيء نفسه",
             "icon": "inspect"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A second check is only a check if it has a different source. "
              "Write the source into the procedure, not just the number of "
              "checks — and decide in advance what happens when the two "
              "checks disagree.",
        "ar": "التحقّق الثاني ليس تحقّقاً إلا إن كان له مصدر مختلف. فاكتب "
              "المصدر في الإجراء، لا عدد التحقّقات فقط — وقرّر مقدّماً ما "
              "يحدث حين يختلف التحقّقان.",
        "icon": "scale_fair"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did the note say, and what was the true figure?",
             "ar": "ما قاله الإشعار، وما الرقم الحقيقي؟"},
            {"en": "What question did Ms. Dana ask?",
             "ar": "أيّ سؤال سألته السيدة دانا؟"},
            {"en": "What had Fadi done, and what had Hani done?",
             "ar": "ماذا فعل فادي، وماذا فعل هاني؟"},
            {"en": "Why is a second reading of the paperwork worse than a "
                   "single count?",
             "ar": "لماذا قراءة ثانية للورق أسوأ من عدّ واحد؟"},
            {"en": "How was the missing coil finally found?",
             "ar": "كيف وُجدت اللفّة المفقودة في النهاية؟"},
            {"en": "What two sentences were added to the procedure, and why "
                   "the second one?",
             "ar": "أيّ جملتين أُضيفتا إلى الإجراء، ولماذا الثانية؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن الأمر",
        "en": "The procedure was followed exactly and produced a wrong "
              "number. Is that a failure of the people or of the sentence "
              "they were given? Who in your company writes sentences like "
              "that?",
        "ar": "اتُّبع الإجراء بالضبط فأنتج رقماً خاطئاً. فهل ذلك فشل الناس "
              "أم فشل الجملة التي أُعطوها؟ ومن في شركتك يكتب جملاً كهذه؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6ctext3")
