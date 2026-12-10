# -*- coding: utf-8 -*-
"""Unit 5, Review — Part 10: the whole unit in one clearance.

Treatment B. Every answer is the Student Book's own (P10 A/B/C/D/G/H/I).
"""
import common
from common import teach

Q = common.blocks([
    (teach("Five words to put back into five sentences.",
           "خمس كلمات لإعادتها إلى خمس جمل.",
           icon="log_list",
           note="consignee · bill of lading · discharge · demurrage · "
                "certificate of origin",
           noteAr="المرسل إليه · سند الشحن · التفريغ · الأرضيات · شهادة "
                  "المنشأ"),
     "The company the goods are sent to is the ____.",
     "الشركة التي تُرسل إليها البضاعة هي ____.",
     ["shipper", "consignee"], 1, 3,
     "The consignee receives; the shipper sends.",
     "المرسل إليه يتلقّى؛ والشاحن يرسل.",
     "buyer", True),

    (None,
     "The paper that proves the goods were put on board is the ____.",
     "الورقة التي تثبت أنّ البضاعة وُضعت على المتن هي ____.",
     ["packing list", "bill of lading"], 1, 3,
     "Only the bill of lading proves loading.",
     "سند الشحن وحده يثبت التحميل.",
     "bill_lading", True),

    (None,
     "To take goods off a ship is to ____ them.",
     "أن تُنزل البضاعة من سفينة هو أن تُ____ها.",
     ["release", "discharge"], 1, 3,
     "Discharge is taking goods off the ship. Release comes later, from "
     "customs.",
     "التفريغ إنزال البضاعة من السفينة. والإفراج يأتي لاحقاً، من الجمارك.",
     "crane", True),

    (None,
     "Money charged when containers stay too long at the port is ____.",
     "المال المفروض حين تبقى الحاويات طويلاً في الميناء هو ____.",
     ["duty", "demurrage"], 1, 3,
     "Demurrage is for the container. Duty is the tax on the goods.",
     "الأرضيات على الحاوية. والرسوم ضريبة على البضاعة.",
     "two_clocks", True),

    (teach("Six verbs, two tenses, one paragraph.",
           "ستة أفعال، زمنان، فقرة واحدة.",
           icon="three_docs",
           note="are inspected · was loaded · were opened · are not released "
                "· were sent · is calculated",
           noteAr="are inspected · was loaded · were opened · are not "
                  "released · were sent · is calculated"),
     "“The containers ____ at the port every time.” (inspect)",
     "«____ الحاويات في الميناء كل مرة». (inspect)",
     ["are inspecting", "are inspected"], 1, 3,
     "Every time = present passive, plural: ARE INSPECTED.",
     "كل مرة = مجهول المضارع، جمع: are inspected.",
     "inspect", True),

    (None,
     "“The vessel ____ on the tenth.” (load)",
     "«____ السفينة في العاشر». (load)",
     ["were loaded", "was loaded"], 1, 3,
     "One vessel, finished action: WAS LOADED.",
     "سفينة واحدة، فعل منتهٍ: was loaded.",
     "cargo_ship", True),

    (None,
     "“The goods ____ until the duty is paid.” (not / release)",
     "«لا ____ البضاعة حتى تُدفع الرسوم». (not / release)",
     ["are not releasing", "are not released"], 1, 4,
     "The goods do not release anything — they ARE NOT RELEASED.",
     "البضاعة لا تُفرج عن شيء — بل لا يُفرج عنها.",
     "block_rule", True),

    (teach("Three questions about one short clearance.",
           "ثلاثة أسئلة عن تخليص قصير واحد.",
           icon="statement",
           note="loaded 10th · sailed 14th · corrected certificate 24th · "
                "discharged 26th · released 27th",
           noteAr="حُمّل في العاشر · أقلع في الرابع عشر · الشهادة المصحّحة "
                  "في الرابع والعشرين · فُرّغ في السادس والعشرين · أُفرج في "
                  "السابع والعشرين"),
     "Why was a corrected certificate needed?",
     "لماذا احتُجت شهادة مصحّحة؟",
     ["because the invoice value was wrong",
      "because it named Bashak Co. and the bill of lading named Al-Hasan "
      "Holding Group"], 1, 4,
     "Two documents named two different owners for the same steel.",
     "وثيقتان سمّتا مالكين مختلفين للحديد نفسه.",
     "no_name", True),

    (None,
     "When were the containers discharged, and how many were inspected?",
     "متى فُرّغت الحاويات، وكم فُحصت؟",
     ["the 24th, and eighteen", "the 26th, and four"], 1, 4,
     "Discharged on the twenty-sixth; four were opened and inspected.",
     "فُرّغت في السادس والعشرين؛ وفُتحت أربع وفُحصت.",
     "crane", True),

    (teach("The clearance update, in the past passive.",
           "تحديث التخليص، بمجهول الماضي.",
           icon="email_doc",
           note="released yesterday afternoon · eighteen received · thirty "
                "still being hauled · one photographed before unloading",
           noteAr="أُفرج عنها بعد ظهر أمس · ثماني عشرة استُلمت · ثلاثون ما "
                  "زالت تُنقل · وواحدة صُوّرت قبل التفريغ"),
     "How many containers are still on the road?",
     "كم حاوية ما زالت على الطريق؟",
     ["eighteen", "thirty"], 1, 3,
     "Eighteen arrived; thirty of the forty-eight are still being hauled.",
     "ثماني عشرة وصلت؛ وثلاثون من الثمانٍ والأربعين ما زالت تُنقل.",
     "lorry", True),

    (None,
     "What was done before the damaged container was unloaded?",
     "ما الذي فُعل قبل تفريغ الحاوية المتضرّرة؟",
     ["it was repaired", "it was photographed"], 1, 3,
     "Photographed first — after unloading nobody can prove anything.",
     "صُوّرت أولاً — فبعد التفريغ لا يستطيع أحد إثبات شيء.",
     "shield", True),

    (teach("Five sentences, one mistake each.",
           "خمس جمل، في كلٍّ خطأ واحد.",
           icon="alert_mail",
           note="✗ was send → were sent · ✗ was arrived → arrived · ✗ is "
                "calculate → is calculated · ✗ cleared from → cleared by",
           noteAr="✗ was send → were sent · ✗ was arrived → arrived · ✗ is "
                  "calculate → is calculated · ✗ cleared from → cleared by"),
     "Correct it: “The duty is calculate from the invoice.”",
     "صحّحها: «The duty is calculate from the invoice».",
     ["The duty is calculating from the invoice.",
      "The duty is calculated from the invoice."], 1, 4,
     "The passive needs the past participle: calculated.",
     "المجهول يحتاج التصريف الثالث: calculated.",
     "statement", True),

    (teach("Five documents, five things they prove.",
           "خمس وثائق، وخمسة أشياء تثبتها.",
           icon="match_docs",
           note="bill of lading → on board · packing list → what each holds "
                "· invoice → what it is worth · certificate → where made · "
                "release order → the goods may go",
           noteAr="سند الشحن → على المتن · قائمة التعبئة → ما تحمله كلٌّ · "
                  "الفاتورة → كم تساوي · الشهادة → حيث صُنعت · أمر الإفراج "
                  "→ البضاعة قد تذهب"),
     "Which document says that customs allows the goods to go?",
     "أيّ وثيقة تقول إنّ الجمارك تسمح للبضاعة بالذهاب؟",
     ["the bill of lading", "the release order"], 1, 3,
     "The release order is customs saying the goods may leave.",
     "أمر الإفراج هو قول الجمارك إنّ البضاعة قد تغادر.",
     "stamp_ok", True),

    (teach("The five clearance steps, in order.",
           "خطوات التخليص الخمس، بالترتيب.",
           icon="batch_pay",
           note="documents checked → declaration submitted → goods inspected "
                "→ duty calculated → release order issued",
           noteAr="تُدقَّق الوثائق → يُقدَّم البيان → تُفحص البضاعة → "
                  "تُحسب الرسوم → يُصدَر أمر الإفراج"),
     "What comes first in the clearance?",
     "ما الذي يأتي أولاً في التخليص؟",
     ["the declaration is submitted", "the documents are checked"], 1, 4,
     "The documents are checked first — and best of all, before the ship "
     "arrives.",
     "تُدقَّق الوثائق أولاً — والأفضل من ذلك، قبل وصول السفينة.",
     "inspect", True),
])

LESSON = common.quiz(
    unit=common.UNIT[5], number="Review",
    title="The whole unit in one clearance",
    titleAr="الوحدة كلها في تخليص واحد",
    setting="Part 10 · the words, the passive, and the five steps from a "
            "document check to a release order",
    settingAr="الجزء العاشر · الكلمات، والمجهول، والخطوات الخمس من تدقيق "
              "وثيقة إلى أمر إفراج",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "A reminder, then a question",
             "ar": "تذكير، ثم سؤال", "icon": "training"},
            {"en": "The video waits while you answer",
             "ar": "ينتظر الفيديو بينما تجيب", "icon": "question"},
            {"en": "Before the ring closes",
             "ar": "قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, and why",
             "ar": "ثم الجواب، ولماذا", "icon": "approve"},
        ],
        "teaser": {
            "en": "Fourteen questions across the documents, the passive and "
                  "both readings. If you can put the five clearance steps in "
                  "order at the end, the unit is yours.",
            "ar": "أربعة عشر سؤالاً في الوثائق والمجهول والنصّين. فإن رتّبت "
                  "خطوات التخليص الخمس في النهاية، فالوحدة لك."},
    },
    vocab={
        "headline": "Everything this review tests",
        "headlineAr": "كل ما يختبره هذا المراجعة",
        "items": [
            {"term": "the four documents",
             "def": "bill of lading · packing list · invoice · certificate "
                    "of origin",
             "ar": "الوثائق الأربع",
             "arDef": "سند الشحن · قائمة التعبئة · الفاتورة · شهادة المنشأ",
             "icon": "three_docs"},
            {"term": "the parties",
             "def": "shipper · consignee · notify party",
             "ar": "الأطراف",
             "arDef": "الشاحن · المرسل إليه · طرف الإخبار", "icon": "users_group"},
            {"term": "the two clocks",
             "def": "storage at the port · demurrage from the line",
             "ar": "الساعتان",
             "arDef": "التخزين في الميناء · والأرضيات من الخط",
             "icon": "two_clocks"},
            {"term": "present passive",
             "def": "am / is / are + past participle",
             "ar": "المجهول في المضارع",
             "arDef": "am / is / are + التصريف الثالث", "icon": "log_list"},
            {"term": "past passive",
             "def": "was / were + past participle",
             "ar": "المجهول في الماضي",
             "arDef": "was / were + التصريف الثالث", "icon": "ledger"},
            {"term": "the five steps",
             "def": "checked, submitted, inspected, calculated, released",
             "ar": "الخطوات الخمس",
             "arDef": "تُدقَّق، يُقدَّم، تُفحص، تُحسب، يُفرج",
             "icon": "batch_pay"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Clearance is five steps and four papers, and the first step "
              "costs nothing. Read the set as the officer will, before the "
              "ship arrives, and the rest is just a calendar.",
        "ar": "التخليص خمس خطوات وأربع أوراق، والخطوة الأولى لا تكلّف شيئاً. "
              "اقرأ المجموعة كما سيقرأها الضابط، قبل وصول السفينة، فلا يبقى "
              "إلا تقويم.",
        "icon": "batch_pay"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Describe how goods are cleared where you work, in five "
              "passive sentences, and say which of the five steps takes the "
              "longest.",
        "ar": "صِف كيف تُخلَّص البضائع حيث تعمل، بخمس جمل مجهولة، وقل أيّ "
              "الخطوات الخمس يستغرق أطول وقت."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5review")
