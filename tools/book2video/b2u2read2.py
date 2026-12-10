# -*- coding: utf-8 -*-
"""Unit 2, Reading 2 — Part 5 Extended Reading: why we ask three companies."""
import common

P = common.paras([
    ("One company, no choice", "شركة واحدة، ولا خيار", "damascus", [
        ("A buyer who asks one company has no choice.",
         "المشتري الذي يسأل شركة واحدة لا خيار له.",
         [{"at": "choice", "icon": "no_name", "label": "one company, no choice"}]),
        ("The supplier names a price, and the buyer can only say yes or no.",
         "يسمّي المورّد سعراً، ولا يستطيع المشتري إلا أن يقول نعم أو لا.",
         [{"at": "yes", "icon": "price_tag", "label": "only yes or no"}]),
        ("A buyer who asks three companies has information, and information is "
         "power.",
         "والمشتري الذي يسأل ثلاث شركات لديه معلومات، والمعلومات قوة.",
         [{"at": "power", "icon": "globe_scan", "label": "information is power"}]),
        ("This is why almost every serious company in the world has the same "
         "rule: for anything new, ask at least three.",
         "ولهذا فإن كل شركة جدّية في العالم تقريباً لديها القاعدة نفسها: لأي شيء "
         "جديد، اسأل ثلاثة على الأقل.",
         [{"at": "three", "icon": "three_docs", "label": "ask at least three"}]),
    ]),
    ("Only if they are the same", "فقط إن كانت متماثلة", "boardroom", [
        ("But the rule only works if the three enquiries are the same.",
         "لكن القاعدة لا تعمل إلا إذا كانت الاستفسارات الثلاثة متماثلة.",
         [{"at": "same", "icon": "match_docs", "label": "the same enquiry"}]),
        ("If you ask one supplier for 500 tonnes and another for 600, you "
         "cannot compare the prices.",
         "إن سألت مورّداً عن خمسمئة طن وآخر عن ستمئة، فلا تستطيع مقارنة "
         "الأسعار.",
         [{"at": "compare", "icon": "variance", "label": "different quantities"}]),
        ("If you tell one supplier your date and forget to tell another, their "
         "lead times mean nothing.",
         "وإن أخبرت مورّداً بتاريخك ونسيت أن تخبر آخر، فمدد تسليمهم لا تعني "
         "شيئاً.",
         [{"at": "nothing", "icon": "two_clocks", "label": "lead times mean nothing"}]),
        ("So a good buyer writes the enquiry once, and sends the same words to "
         "everybody.",
         "فالمشتري الجيد يكتب الاستفسار مرة واحدة، ويرسل الكلمات نفسها للجميع.",
         [{"at": "once", "icon": "duplicate", "label": "write once · send to all"}]),
    ]),
    ("The cheapest is not the best", "الأرخص ليس الأفضل", "port", [
        ("When the replies come back, the cheapest is not always the best.",
         "حين تعود الردود، فالأرخص ليس الأفضل دائماً.",
         [{"at": "cheapest", "icon": "price_gap", "label": "cheapest ≠ best"}]),
        ("A low price with a ninety-day lead time can cost more than a high "
         "price with a thirty-day one, because the factory has to stop while it "
         "waits.",
         "سعر منخفض بمدة تسليم تسعين يوماً قد يكلّف أكثر من سعر مرتفع بمدة "
         "ثلاثين، لأن المصنع عليه أن يتوقف وهو ينتظر.",
         [{"at": "stop", "icon": "frozen_proj", "label": "the factory stops while it waits"}]),
        ("A low price from a company with no certificate can cost everything, "
         "because the goods may be stopped at customs.",
         "وسعر منخفض من شركة بلا شهادة قد يكلّف كل شيء، لأن البضائع قد تُوقف في "
         "الجمارك.",
         [{"at": "everything", "icon": "no_stamp", "label": "stopped at customs"}]),
        ("The buyer has to look at four things together: the price, the lead "
         "time, the quality, and the company itself.",
         "على المشتري أن ينظر إلى أربعة أمور معاً: السعر، ومدة التسليم، "
         "والجودة، والشركة نفسها.",
         [{"at": "four", "icon": "scale_fair", "label": "price · time · quality · company"}]),
    ]),
    ("And it protects you", "وهي تحميك", "boardroom", [
        ("There is one more reason, and it is not about money.",
         "وهناك سبب إضافي، وهو ليس عن المال.",
         [{"at": "money", "icon": "shield", "label": "not about money"}]),
        ("Three enquiries protect the buyer.",
         "الاستفسارات الثلاثة تحمي المشتري.",
         [{"at": "protect", "icon": "shield", "label": "they protect the buyer"}]),
        ("When Rami explains to the board why he chose Westgate, he does not "
         "have to say “I liked them”. He can show three replies and one clear "
         "reason.",
         "حين يفسّر رامي للمجلس لماذا اختار ويستغيت، لا يلزمه أن يقول «أعجبوني». "
         "بل يستطيع أن يُظهر ثلاثة ردود وسبباً واحداً واضحاً.",
         [{"at": "clear", "icon": "ledger", "label": "three replies, one reason"}]),
        ("Nobody can say he made a private arrangement.",
         "ولا يستطيع أحد أن يقول إنه عقد ترتيباً خاصاً.",
         [{"at": "private", "icon": "audit_trail", "label": "no private arrangement"}]),
        ("In a group where one person spends other people's money, that "
         "protection matters.",
         "وفي مجموعة يصرف فيها شخص مال الآخرين، تلك الحماية مهمة.",
         [{"at": "matters", "icon": "users_group", "label": "spending others’ money"}]),
    ]),
    ("The cost, and the cure", "الكلفة، والعلاج", "datacenter", [
        ("The rule has a cost: it is slow.",
         "للقاعدة كلفة: إنها بطيئة.",
         [{"at": "slow", "icon": "clock_late", "label": "the rule is slow"}]),
        ("Two weeks for three replies is a long time when a factory is stopping "
         "every month.",
         "أسبوعان لثلاثة ردود وقت طويل حين يتوقف مصنع كل شهر.",
         [{"at": "long", "icon": "frozen_proj", "label": "two weeks is long"}]),
        ("Good companies therefore keep a list of approved suppliers, checked "
         "in advance.",
         "لذلك تحتفظ الشركات الجيدة بقائمة مورّدين معتمدين، تم التحقق منهم "
         "مسبقاً.",
         [{"at": "approved", "icon": "log_list", "label": "an approved list"}]),
        ("So that the next time the same thing is needed, the work is already "
         "done.",
         "حتى يكون العمل منجزاً سلفاً في المرة القادمة التي يُحتاج فيها الشيء "
         "نفسه.",
         [{"at": "already", "icon": "clock_fast", "label": "the work is already done"}]),
        ("The three enquiries are for the first time. After that, you have a "
         "supplier.",
         "الاستفسارات الثلاثة للمرة الأولى. وبعدها يكون لديك مورّد.",
         [{"at": "first", "icon": "handshake", "label": "after that, you have a supplier"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[2], number="Reading 2",
    title="Why we ask three companies, not one",
    titleAr="لماذا نسأل ثلاث شركات لا واحدة",
    setting="Extended Reading · four things to weigh together, one protection "
            "that is not about money, and the cost of being careful",
    settingAr="قراءة موسّعة · أربعة أمور تُوزن معاً، وحماية ليست عن المال، "
              "وكلفة الحذر",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What choice a buyer who asks one company has",
             "ar": "أي خيار للمشتري الذي يسأل شركة واحدة", "icon": "price_tag"},
            {"en": "Why the three enquiries must use the same words",
             "ar": "لماذا على الاستفسارات الثلاثة أن تستخدم الكلمات نفسها",
             "icon": "match_docs"},
            {"en": "The four things a buyer weighs together",
             "ar": "الأمور الأربعة التي يوزنها المشتري معاً", "icon": "scale_fair"},
            {"en": "The cost of the rule, and how companies reduce it",
             "ar": "كلفة القاعدة، وكيف تقلّلها الشركات", "icon": "log_list"},
        ],
        "teaser": {
            "en": "A cheap offer with a ninety-day lead time can cost more "
                  "than a dear one with thirty. And the best reason for the "
                  "rule has nothing to do with price.",
            "ar": "عرض رخيص بمدة تسعين يوماً قد يكلّف أكثر من غالٍ بثلاثين. "
                  "وأفضل سبب للقاعدة لا علاقة له بالسعر."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "to protect somebody", "def": "to keep them safe",
             "ar": "يحمي أحداً", "arDef": "يحفظه آمناً", "icon": "shield"},
            {"term": "a private arrangement",
             "def": "a secret deal between two people",
             "ar": "ترتيب خاص", "arDef": "اتفاق سرّي بين شخصين",
             "icon": "audit_trail"},
            {"term": "approved in advance",
             "def": "checked before you need it",
             "ar": "معتمد مسبقاً", "arDef": "تم التحقق منه قبل أن تحتاجه",
             "icon": "stamp_ok"},
            {"term": "to compare",
             "def": "to look at two things to see which is better",
             "ar": "يقارن", "arDef": "ينظر إلى شيئين ليرى أيّهما أفضل",
             "icon": "match_docs"},
            {"term": "quality", "def": "how good something is",
             "ar": "الجودة", "arDef": "مدى جودة الشيء", "icon": "inspect"},
            {"term": "to reduce", "def": "to make smaller or less",
             "ar": "يقلّل", "arDef": "يجعله أصغر أو أقل", "icon": "clock_fast"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Three enquiries are not about distrust. They are what lets you "
              "show three replies and one clear reason instead of saying “I "
              "liked them” — and the three are only for the first time.",
        "ar": "الاستفسارات الثلاثة ليست عن انعدام الثقة. بل هي ما يتيح لك أن "
              "تُظهر ثلاثة ردود وسبباً واضحاً بدل أن تقول «أعجبوني» — والثلاثة "
              "للمرة الأولى فقط.",
        "icon": "shield"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why must the three enquiries use the same words?",
             "ar": "لماذا على الاستفسارات الثلاثة أن تستخدم الكلمات نفسها؟"},
            {"en": "Why can a cheap offer with a long lead time cost more?",
             "ar": "لماذا قد يكلّف عرض رخيص بمدة طويلة أكثر؟"},
            {"en": "What four things must a buyer look at together?",
             "ar": "أي أربعة أمور على المشتري أن ينظر إليها معاً؟"},
            {"en": "How do three enquiries protect the buyer?",
             "ar": "كيف تحمي الاستفسارات الثلاثة المشتري؟"},
            {"en": "What is the cost of the rule, and how do good companies "
                   "reduce it?",
             "ar": "ما كلفة القاعدة، وكيف تقلّلها الشركات الجيدة؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Does your company compare suppliers? How many do you ask — and "
              "when is it right to break the rule and ask only one?",
        "ar": "هل تقارن شركتك بين المورّدين؟ وكم تسأل — ومتى يصحّ خرق القاعدة "
              "وسؤال واحد فقط؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2read2")
