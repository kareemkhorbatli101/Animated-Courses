# -*- coding: utf-8 -*-
"""Case pack, Text 6 — every figure true, and the picture still wrong."""
import common

P = common.paras([
    ("Line by line", "سطراً سطراً", "boardroom", [
        ("Check the review again, line by line, and every number holds.",
         "راجع التقرير مرة أخرى سطراً سطراً، فكل رقم يصحّ.",
         [{"at": "holds", "icon": "audit_trail", "label": "every number holds"}]),
        ("Eleven orders placed. Nine shipped, two still open. Two new supplier "
         "accounts since March.",
         "أحد عشر طلباً مقدَّماً. شُحن تسعة، واثنان لا يزالان مفتوحين. وحسابا "
         "مورّدين جديدان منذ آذار.",
         [{"at": "Eleven", "icon": "po", "label": "11 · 9 · 2"}]),
        ("Nine thousand tonnes of steel sold against seven thousand. A third "
         "shop opened in May.",
         "تسعة آلاف طن من الفولاذ مبيعة مقابل سبعة آلاف. ومتجر ثالث افتُتح في "
         "أيار.",
         [{"at": "thousand", "icon": "growth_arrow", "label": "9,000 t · third shop"}]),
        ("Forty containers cleared and none lost. Altintash short of its target, "
         "and close.",
         "أربعون حاوية مخلّصة ولم تُفقد أي منها. وألتنطاش دون هدفها، وقريبة منه.",
         [{"at": "Forty", "icon": "stamp_ok", "label": "40 cleared · 0 lost"}]),
    ]),
    ("Nothing to correct", "لا شيء يُصحَّح", "boardroom", [
        ("Each of those sentences was prepared by the person who knew it best, "
         "and each of them is exactly true.",
         "كل جملة من تلك الجمل أعدّها من يعرفها أكثر من غيره، وكل واحدة منها "
         "صحيحة تماماً.",
         [{"at": "true", "icon": "approve", "label": "exactly true"}]),
        ("If you had audited the review that evening you would have found nothing "
         "to correct.",
         "لو دقّقت في المراجعة تلك الليلة لما وجدت شيئاً تصحّحه.",
         [{"at": "audited", "icon": "auditor", "label": "nothing to correct"}]),
        ("And yet the Group had had a worse year than the room believed, and "
         "three people in it already knew.",
         "ومع ذلك كان عام المجموعة أسوأ مما اعتقدت الغرفة، وثلاثة فيها كانوا "
         "يعرفون ذلك.",
         [{"at": "three", "icon": "users_group", "label": "three already knew"}]),
    ]),
    ("The three who knew", "الثلاثة الذين عرفوا", "damascus", [
        ("Ms. Maya knew, because she had written to the depot three times and had "
         "no answer.",
         "عرفت السيدة مايا، لأنها كتبت إلى المستودع ثلاث مرات ولم تتلقَّ جواباً.",
         [{"at": "three", "icon": "email_doc", "label": "three unanswered letters"}]),
        ("She only said so when Karim asked her directly.",
         "ولم تقل ذلك إلا حين سألها كريم مباشرة.",
         [{"at": "directly", "icon": "question", "label": "only when asked"}]),
        ("Lina knew, because she had watched the margin fall from February.",
         "وعرفت لينا، لأنها راقبت الهامش ينخفض من شباط.",
         [{"at": "margin", "icon": "price_gap", "label": "the margin, since February"}]),
        ("Rami knew that two of his eleven orders were open because the supplier "
         "was unreliable, not because the ship was slow.",
         "وعرف رامي أن اثنين من طلباته الأحد عشر مفتوحان لأن المورّد غير موثوق، "
         "لا لأن السفينة متأخرة.",
         [{"at": "unreliable", "icon": "flag_alert", "label": "the supplier, not the ship"}]),
    ]),
    ("Nobody hid anything", "لم يخفِ أحد شيئاً", "boardroom", [
        ("None of them hid anything.",
         "لم يخفِ أحد منهم شيئاً.",
         [{"at": "hid", "icon": "approve", "label": "nobody hid anything"}]),
        ("Each of them answered the question they were asked, accurately, and no "
         "more.",
         "أجاب كل واحد منهم عن السؤال الذي سُئل، بدقة، ولا أكثر.",
         [{"at": "more", "icon": "question", "label": "accurately, and no more"}]),
        ("A review that asks twelve managers “what have you done this year?” will "
         "get twelve true answers and no picture.",
         "المراجعة التي تسأل اثني عشر مديراً «ماذا فعلت هذا العام؟» ستحصل على "
         "اثني عشر جواباً صحيحاً وبلا صورة.",
         [{"at": "picture", "icon": "variance", "label": "12 true answers, no picture"}]),
        ("Because nobody is asked the only question that matters: what has gone "
         "wrong that I have not told you about?",
         "لأن أحداً لا يُسأل السؤال الوحيد المهم: ما الذي أخفق ولم أخبركم به؟",
         [{"at": "wrong", "icon": "alert_mail", "label": "the only question that matters"}]),
    ]),
    ("Two things for next year", "أمران للعام القادم", "boardroom", [
        ("Mr. Adnan added that question to the agenda for next year.",
         "أضاف السيد عدنان ذلك السؤال إلى جدول أعمال العام القادم.",
         [{"at": "agenda", "icon": "agenda", "label": "added to the agenda"}]),
        ("Mr. Tarek suggested something harder: that each manager should report "
         "one number from another manager’s company.",
         "واقترح السيد طارق شيئاً أصعب: أن يبلّغ كل مدير عن رقم واحد من شركة "
         "مدير آخر.",
         [{"at": "another", "icon": "swap", "label": "report somebody else’s number"}]),
        ("If the shops report the depot’s stock, somebody will notice when four "
         "thousand tonnes sit still.",
         "فإن أبلغت المتاجر عن مخزون المستودع، سيلاحظ أحد حين تبقى أربعة آلاف طن "
         "بلا حركة.",
         [{"at": "notice", "icon": "globe_scan", "label": "somebody will notice"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[1], number="Case Text 6",
    title="Every number was true",
    titleAr="كل رقم كان صحيحاً",
    setting="the end of the annual review · nothing to correct, and still the "
            "wrong story",
    settingAr="نهاية المراجعة السنوية · لا شيء يُصحَّح، ومع ذلك القصة خاطئة",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "The figures that were all exactly true",
             "ar": "الأرقام التي كانت كلها صحيحة تماماً", "icon": "audit_trail"},
            {"en": "The three people who already knew",
             "ar": "الأشخاص الثلاثة الذين كانوا يعرفون", "icon": "users_group"},
            {"en": "The only question nobody was asked",
             "ar": "السؤال الوحيد الذي لم يُسأله أحد", "icon": "alert_mail"},
            {"en": "What Mr. Tarek suggests for next year",
             "ar": "ما يقترحه السيد طارق للعام القادم", "icon": "swap"},
        ],
        "teaser": {
            "en": "An auditor would have passed this review without a single "
                  "correction. Three people in the room could have failed it "
                  "in one sentence each.",
            "ar": "كان مدقّق الحسابات سيُجيز هذه المراجعة بلا تصحيح واحد. "
                  "وكان ثلاثة في الغرفة قادرين على إسقاطها بجملة واحدة لكل "
                  "منهم."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "to audit",
             "def": "to check accounts or records officially",
             "ar": "يدقّق", "arDef": "يفحص الحسابات أو السجلات رسمياً",
             "icon": "auditor"},
            {"term": "an agenda", "def": "a list of things to discuss at a meeting",
             "ar": "جدول أعمال", "arDef": "قائمة بما سيُناقش في اجتماع",
             "icon": "agenda"},
            {"term": "unreliable", "def": "not able to be depended on",
             "ar": "غير موثوق", "arDef": "لا يمكن الاعتماد عليه", "icon": "flag_alert"},
            {"term": "a target", "def": "a figure you are trying to reach",
             "ar": "هدف", "arDef": "رقم تحاول الوصول إليه", "icon": "growth_arrow"},
            {"term": "to sit still", "def": "to stay in one place, unused",
             "ar": "يبقى بلا حركة", "arDef": "يبقى في مكانه دون استخدام",
             "icon": "frozen_proj"},
            {"term": "accurately", "def": "exactly and correctly",
             "ar": "بدقة", "arDef": "بشكل صحيح تماماً", "icon": "match_docs"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A review is only as good as its questions. Ask twelve people "
              "what they have achieved and you will hear twelve achievements. "
              "Ask what has gone wrong and you will hear the year.",
        "ar": "قيمة المراجعة بقيمة أسئلتها. اسأل اثني عشر شخصاً عمّا أنجزوه "
              "فتسمع اثني عشر إنجازاً. واسأل عمّا أخفق فتسمع العام كله.",
        "icon": "alert_mail"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "List three figures from the review that were exactly true.",
             "ar": "اذكر ثلاثة أرقام من المراجعة كانت صحيحة تماماً."},
            {"en": "What did Ms. Maya know, and why did she not say it earlier?",
             "ar": "ما الذي عرفته السيدة مايا، ولماذا لم تقله أبكر؟"},
            {"en": "What had Lina watched happen since February?",
             "ar": "ما الذي راقبته لينا يحدث منذ شباط؟"},
            {"en": "Why were Rami’s two open orders worse news than they sounded?",
             "ar": "لماذا كان طلبا رامي المفتوحان خبراً أسوأ مما بدا؟"},
            {"en": "What did Mr. Tarek suggest, and why would it work?",
             "ar": "ماذا اقترح السيد طارق، ولماذا سينجح؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Mr. Tarek wants each manager to report a number from somebody "
              "else’s company. What would that cost, and what would it catch?",
        "ar": "يريد السيد طارق أن يبلّغ كل مدير عن رقم من شركة غيره. ما كلفة "
              "ذلك، وما الذي سيكشفه؟"},
)

if __name__ == "__main__":
    common.write(common.at90(LESSON), "b2u1ctext6")
