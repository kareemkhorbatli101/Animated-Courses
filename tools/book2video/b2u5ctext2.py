# -*- coding: utf-8 -*-
"""Unit 5 case pack, Text 2 — four wrong seals."""
import common

P = common.paras([
    ("Twenty past seven", "السابعة والعشرون دقيقة", "damascus", [
        ("The yard telephone rang at twenty past seven. Four containers were "
         "at the gate with seal numbers that were not on the packing list.",
         "رنّ هاتف الساحة في السابعة وعشرين دقيقة. أربع حاويات عند البوّابة "
         "بأرقام أختام ليست على قائمة التعبئة.",
         [{"at": "Four", "icon": "crate", "label": "4 containers, wrong seals"}]),
        ("The drivers were waiting, and the gate supervisor wanted to turn "
         "them away.",
         "كان السائقون ينتظرون، وأراد مشرف البوّابة ردّهم.",
         [{"at": "away", "icon": "block_rule", "label": "he wanted to refuse them"}]),
        ("He was not being obstructive. He was following the rule he had been "
         "given.",
         "ولم يكن متعنّتاً. بل كان يتبع القاعدة التي أُعطيت له.",
         [{"at": "rule", "icon": "role_card", "label": "he followed his rule"}]),
    ]),
    ("What a stolen container looks like", "كيف تبدو حاوية مسروقة",
     "damascus", [
        ("A seal number that does not match is exactly what a stolen or "
         "opened container looks like.",
         "رقم ختم غير مطابق هو تماماً كيف تبدو حاوية مسروقة أو مفتوحة.",
         [{"at": "stolen", "icon": "padlock_open", "label": "what theft looks like"}]),
        ("And the one thing a depot must never do is accept goods it cannot "
         "account for.",
         "والشيء الوحيد الذي يجب ألّا يفعله مستودع أبداً هو قبول بضاعة لا "
         "يستطيع تبريرها.",
         [{"at": "never", "icon": "shield", "label": "never accept what you cannot account for"}]),
        ("The rule was not wrong. The rule was incomplete.",
         "لم تكن القاعدة خاطئة. بل كانت ناقصة.",
         [{"at": "incomplete", "icon": "patch", "label": "correct, and incomplete"}]),
    ]),
    ("Printed at the mill", "مطبوعة في المصنع", "port", [
        ("When a container is opened at customs, the original seal is cut "
         "off and destroyed, and a new seal with a new number is fitted.",
         "حين تُفتح حاوية في الجمارك، يُقطع الختم الأصلي ويُتلف، ويُثبَّت "
         "ختم جديد برقم جديد.",
         [{"at": "destroyed", "icon": "scissors", "label": "cut off and destroyed"}]),
        ("The new numbers are not on the packing list, because the packing "
         "list was printed at the mill.",
         "والأرقام الجديدة ليست على قائمة التعبئة، لأنّ قائمة التعبئة طُبعت "
         "في المصنع.",
         [{"at": "printed", "icon": "factory", "label": "printed at the mill"}]),
        ("Before anybody knew which containers an officer would choose.",
         "قبل أن يعرف أحد أيّ حاويات سيختار ضابط.",
         [{"at": "choose", "icon": "question", "label": "before anybody knew"}]),
        ("The new numbers are on the release order.",
         "والأرقام الجديدة على أمر الإفراج.",
         [{"at": "release", "icon": "stamp_ok", "label": "on the release order"}]),
    ]),
    ("Three minutes", "ثلاث دقائق", "damascus", [
        ("Ms. Dana had the release order on her telephone. She sent a "
         "photograph of it to the gate.",
         "كان أمر الإفراج على هاتف السيدة دانا. فأرسلت صورته إلى البوّابة.",
         [{"at": "photograph", "icon": "email_doc", "label": "a photograph to the gate"}]),
        ("With one line underneath: four containers were opened and resealed "
         "at the port; these are the numbers.",
         "وتحتها سطر واحد: فُتحت أربع حاويات وأُعيد ختمها في الميناء؛ وهذه "
         "هي الأرقام.",
         [{"at": "resealed", "icon": "stamp_ok", "label": "opened and resealed"}]),
        ("Three minutes later the first truck was inside. What it cost was "
         "nothing.",
         "وبعد ثلاث دقائق كانت الشاحنة الأولى في الداخل. وما كلّفه كان لا "
         "شيء.",
         [{"at": "nothing", "icon": "lorry", "label": "three minutes, no cost"}]),
    ]),
    ("Two lines where there was one", "سطران حيث كان سطر", "damascus", [
        ("What it nearly cost was an afternoon: four trucks turned away at "
         "twenty past seven would have returned behind thirty others.",
         "وما كاد يكلّفه بعد ظهر: أربع شاحنات مردودة في السابعة وعشرين دقيقة "
         "كانت ستعود خلف ثلاثين أخرى.",
         [{"at": "thirty", "icon": "queue", "label": "behind thirty others"}]),
        ("And the yard works in one direction only.",
         "والساحة تعمل في اتجاه واحد فقط.",
         [{"at": "direction", "icon": "no_edit", "label": "one direction only"}]),
        ("The instruction sheet now has two lines where it had one: "
         "containers are accepted against the packing list.",
         "وصارت ورقة التعليمات تحمل سطرين حيث حملت سطراً: تُقبل الحاويات "
         "مقابل قائمة التعبئة.",
         [{"at": "two", "icon": "two_docs", "label": "two lines, not one"}]),
        ("Containers opened by customs are accepted against the release "
         "order, and the release order is sent to the gate before the first "
         "truck leaves the port.",
         "والحاويات المفتوحة من الجمارك تُقبل مقابل أمر الإفراج، ويُرسل أمر "
         "الإفراج إلى البوّابة قبل أن تغادر أول شاحنة الميناء.",
         [{"at": "before", "icon": "reminder", "label": "to the gate, first"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[5], number="Case Text 2",
    title="Four wrong seals",
    titleAr="أربعة أختام خاطئة",
    setting="Case pack · a gate, four drivers, and a rule that was correct "
            "and incomplete",
    settingAr="حزمة الحالات · بوّابة، وأربعة سائقين، وقاعدة كانت صحيحة "
              "وناقصة",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What the gate found",
             "ar": "ما وجدته البوّابة", "icon": "crate"},
            {"en": "Why the supervisor was right to worry",
             "ar": "لماذا كان المشرف محقّاً في قلقه", "icon": "padlock_open"},
            {"en": "Why the new numbers are not on the packing list",
             "ar": "لماذا الأرقام الجديدة ليست على قائمة التعبئة",
             "icon": "factory"},
            {"en": "The two lines the depot has now",
             "ar": "السطران اللذان صارا للمستودع", "icon": "two_docs"},
        ],
        "teaser": {
            "en": "Everybody was right. The gate applied its rule, customs "
                  "did its job, and the mill printed what it knew. And four "
                  "trucks nearly lost an afternoon.",
            "ar": "كان الجميع على حق. البوّابة طبّقت قاعدتها، والجمارك فعلت "
                  "عملها، والمصنع طبع ما يعرفه. وكادت أربع شاحنات تخسر بعد "
                  "ظهر."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a seal",
             "def": "a numbered lock showing a container has not been opened",
             "ar": "ختم",
             "arDef": "قفل مرقّم يُظهر أنّ الحاوية لم تُفتح", "icon": "padlock"},
            {"term": "to reseal",
             "def": "to close it again with a new numbered seal",
             "ar": "يعيد الختم", "arDef": "يغلقها بختم مرقّم جديد",
             "icon": "stamp_ok"},
            {"term": "to turn away", "def": "to refuse to let in",
             "ar": "يردّ", "arDef": "يرفض الإدخال", "icon": "block_rule"},
            {"term": "to account for",
             "def": "to say exactly where something is and why",
             "ar": "يبرّر", "arDef": "يقول بالضبط أين شيء ولماذا",
             "icon": "ledger"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Containers opened by customs carry new seal numbers, and "
              "those numbers live on the release order, not the packing "
              "list. Send the release order to the gate before the first "
              "truck leaves the port.",
        "ar": "الحاويات المفتوحة من الجمارك تحمل أرقام أختام جديدة، وتلك "
              "الأرقام على أمر الإفراج لا على قائمة التعبئة. فأرسل أمر "
              "الإفراج إلى البوّابة قبل أن تغادر أول شاحنة الميناء.",
        "icon": "stamp_ok"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did the gate find wrong with four containers?",
             "ar": "ما وجدته البوّابة خطأً في أربع حاويات؟"},
            {"en": "Why was the gate supervisor right to be worried?",
             "ar": "لماذا كان مشرف البوّابة محقّاً في قلقه؟"},
            {"en": "Why are the new seal numbers not on the packing list?",
             "ar": "لماذا أرقام الأختام الجديدة ليست على قائمة التعبئة؟"},
            {"en": "What would turning the trucks away have cost?",
             "ar": "كم كان ردّ الشاحنات سيكلّف؟"},
            {"en": "What are the two lines on the new instruction sheet?",
             "ar": "ما السطران على ورقة التعليمات الجديدة؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "The gate supervisor applied his rule correctly and was wrong. "
              "Whose fault is that? What should be done about rules that are "
              "correct and incomplete?",
        "ar": "طبّق مشرف البوّابة قاعدته بصحّة وكان مخطئاً. فخطأ مَن ذلك؟ "
              "وما ينبغي فعله بالقواعد الصحيحة الناقصة؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5ctext2")
