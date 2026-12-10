# -*- coding: utf-8 -*-
"""Unit 2, Reading 1 — the Read passage: Chemac's machine and the rule."""
import common

P = common.paras([
    ("A machine twenty years old", "آلة عمرها عشرون عاماً", "plant", [
        ("Chemac, the cement factory in Aleppo, has a problem.",
         "لدى شيماك، مصنع الإسمنت في حلب، مشكلة.",
         [{"at": "problem", "icon": "factory", "label": "Chemac, Aleppo"}]),
        ("Its packing machine is twenty years old. It breaks every month.",
         "آلة التعبئة فيها عمرها عشرون عاماً. وتتعطل كل شهر.",
         [{"at": "breaks", "icon": "valve", "label": "20 years old · breaks monthly"}]),
        ("The factory has to stop, and the bags wait.",
         "فيتوقف المصنع، وتنتظر الأكياس.",
         [{"at": "stop", "icon": "frozen_proj", "label": "the factory has to stop"}]),
        ("Chemac needs two new machines, and it needs them before the winter.",
         "تحتاج شيماك آلتين جديدتين، وتحتاجهما قبل الشتاء.",
         [{"at": "winter", "icon": "due_date", "label": "two machines, before winter"}]),
    ]),
    ("Monday morning", "صباح الاثنين", "damascus", [
        ("The request comes to head office on a Monday morning.",
         "يصل الطلب إلى المكتب الرئيسي صباح الاثنين.",
         [{"at": "request", "icon": "email_doc", "label": "the request arrives"}]),
        ("Fadi reads it and takes it to Rami at Bashak.",
         "يقرأه فادي ويحمله إلى رامي في باشاك.",
         [{"at": "Fadi", "icon": "clerk", "label": "Fadi → Rami"}]),
        ("There is one difficulty. Bashak has bought steel for years, and fuel "
         "for years. It has never bought a machine.",
         "وهناك صعوبة واحدة. باشاك تشتري الفولاذ سنين، والمحروقات سنين. لكنها لم "
         "تشترِ آلة قطّ.",
         [{"at": "never", "icon": "no_name", "label": "never bought a machine"}]),
        ("“We have no supplier for this,” Rami says. “I have to find one.”",
         "يقول رامي: «ليس لدينا مورّد لهذا. عليّ أن أجد واحداً».",
         [{"at": "find", "icon": "globe_scan", "label": "I have to find one"}]),
    ]),
    ("Follow the rule", "اتبع القاعدة", "boardroom", [
        ("Mr. Tarek nods. “Then follow the rule. Three enquiries, three "
         "replies, and nothing signed until we have checked the company.”",
         "يوافق السيد طارق بإيماءة: «إذاً اتبع القاعدة. ثلاثة استفسارات، وثلاثة "
         "ردود، ولا شيء يُوقَّع حتى نتحقق من الشركة».",
         [{"at": "Three", "icon": "three_docs", "label": "three enquiries, three replies"}]),
        ("The rule is clear, and everybody at Al-Hasan knows it.",
         "القاعدة واضحة، والجميع في الحسن يعرفها.",
         [{"at": "clear", "icon": "contract", "label": "everybody knows it"}]),
        ("For anything new, you must write to at least three suppliers. You "
         "must put the enquiry in writing, never on the telephone only.",
         "لأي شيء جديد، عليك أن تكتب إلى ثلاثة مورّدين على الأقل. وعليك أن تضع "
         "الاستفسار كتابةً، لا على الهاتف وحده أبداً.",
         [{"at": "writing", "icon": "handwritten", "label": "in writing, always"}]),
        ("You don't have to choose the cheapest, but you have to explain your "
         "choice.",
         "لا يلزمك أن تختار الأرخص، لكن عليك أن تفسّر اختيارك.",
         [{"at": "explain", "icon": "scale_fair", "label": "don’t have to · have to explain"}]),
        ("And you mustn't sign anything over fifty thousand dollars without the "
         "board.",
         "ولا يجوز لك أن توقّع شيئاً يزيد على خمسين ألف دولار دون المجلس.",
         [{"at": "mustn", "icon": "block_rule", "label": "mustn’t sign over $50,000"}]),
    ]),
    ("So Rami writes", "فيكتب رامي", "damascus", [
        ("So Rami writes. He writes to NorthBridge, because Ms. Chen has just "
         "opened a machines division.",
         "فيكتب رامي. يكتب إلى نورثبريدج، لأن السيدة تشن افتتحت للتوّ قسماً "
         "للآلات.",
         [{"at": "NorthBridge", "icon": "factory", "label": "1 · NorthBridge"}]),
        ("He writes to Westgate Metals, a company he has never used.",
         "ويكتب إلى ويستغيت ميتالز، وهي شركة لم يتعامل معها قطّ.",
         [{"at": "Westgate", "icon": "steel", "label": "2 · Westgate Metals"}]),
        ("And he writes to a third company in the same market.",
         "ويكتب إلى شركة ثالثة في السوق نفسها.",
         [{"at": "third", "icon": "role_card", "label": "3 · a third company"}]),
        ("Each enquiry says the same four things: who we are, what we need, how "
         "many, and when.",
         "وكل استفسار يقول الأمور الأربعة نفسها: من نحن، وما نحتاج، وكم، ومتى.",
         [{"at": "four", "icon": "match_docs", "label": "who · what · how many · when"}]),
    ]),
    ("The first reply", "الردّ الأول", "port", [
        ("Two days later the first reply arrives. It is from Mr. Delgado at "
         "Westgate.",
         "بعد يومين يصل الردّ الأول. وهو من السيد دلغادو في ويستغيت.",
         [{"at": "reply", "icon": "email_confirm", "label": "two days later"}]),
        ("“We can supply two machines,” he writes, “but you must order before "
         "the end of the month. Our lead time is ninety days.”",
         "يكتب: «نستطيع توريد آلتين، لكن عليكم أن تطلبوا قبل نهاية الشهر. ومدة "
         "التسليم لدينا تسعون يوماً».",
         [{"at": "ninety", "icon": "two_clocks", "label": "90 days · order this month"}]),
        ("Rami reads it twice. Ninety days takes them past the winter.",
         "يقرأه رامي مرتين. فتسعون يوماً تأخذهم إلى ما بعد الشتاء.",
         [{"at": "past", "icon": "clock_late", "label": "past the winter"}]),
        ("He picks up the phone.",
         "فيرفع الهاتف.",
         [{"at": "phone", "icon": "phone_call", "label": "he picks up the phone"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[2], number="Reading 1",
    title="Three enquiries, and nothing signed",
    titleAr="ثلاثة استفسارات، ولا شيء موقَّع",
    setting="Aleppo and Damascus · a machine that breaks every month, and the "
            "rule for buying something you have never bought",
    settingAr="حلب ودمشق · آلة تتعطل كل شهر، وقاعدة شراء ما لم تشترِه قطّ",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What is wrong with Chemac’s packing machine",
             "ar": "ما خطب آلة التعبئة في شيماك", "icon": "valve"},
            {"en": "Why Bashak has never bought a machine",
             "ar": "لماذا لم تشترِ باشاك آلة قطّ", "icon": "no_name"},
            {"en": "The four rules for buying something new",
             "ar": "القواعد الأربع لشراء شيء جديد", "icon": "contract"},
            {"en": "The problem with Westgate’s reply",
             "ar": "المشكلة في ردّ ويستغيت", "icon": "clock_late"},
        ],
        "teaser": {
            "en": "A factory stopping every month, a buyer who has never "
                  "bought a machine, and a rule that takes two weeks.",
            "ar": "مصنع يتوقف كل شهر، ومشترٍ لم يشترِ آلة قطّ، وقاعدة تستغرق "
                  "أسبوعين."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "an enquiry",
             "def": "a letter asking a supplier for information",
             "ar": "استفسار", "arDef": "رسالة تطلب من مورّد معلومات",
             "icon": "email_doc"},
            {"term": "a lead time",
             "def": "the time between the order and the delivery",
             "ar": "مدة التسليم", "arDef": "الوقت بين الطلب والتسليم",
             "icon": "two_clocks"},
            {"term": "to source something",
             "def": "to find a supplier for it",
             "ar": "يستجلب", "arDef": "يجد له مورّداً", "icon": "globe_scan"},
            {"term": "in writing", "def": "on paper, not spoken",
             "ar": "كتابةً", "arDef": "على الورق، لا شفاهةً", "icon": "handwritten"},
            {"term": "the board",
             "def": "the directors who approve large spending",
             "ar": "مجلس الإدارة",
             "arDef": "المديرون الذين يوافقون على النفقات الكبيرة",
             "icon": "meeting_table"},
            {"term": "to supply", "def": "to provide goods to a buyer",
             "ar": "يورّد", "arDef": "يقدّم بضائع لمشترٍ", "icon": "lorry"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Four sentences make the whole rule: write to three, put it in "
              "writing, you don’t have to take the cheapest but you have to "
              "explain, and nothing over fifty thousand without the board.",
        "ar": "أربع جملٍ تصنع القاعدة كلها: اكتب إلى ثلاثة، وضعها كتابةً، ولا "
              "يلزمك الأرخص لكن عليك أن تفسّر، ولا شيء فوق خمسين ألفاً دون "
              "المجلس.",
        "icon": "contract"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why has Bashak never bought a machine before?",
             "ar": "لماذا لم تشترِ باشاك آلة من قبل؟"},
            {"en": "What are the four rules for buying something new? Name two.",
             "ar": "ما القواعد الأربع لشراء شيء جديد؟ اذكر اثنتين."},
            {"en": "Why does Rami write to NorthBridge?",
             "ar": "لماذا يكتب رامي إلى نورثبريدج؟"},
            {"en": "What four things does every enquiry say?",
             "ar": "ما الأمور الأربعة التي يقولها كل استفسار؟"},
            {"en": "What is the problem with Westgate’s reply?",
             "ar": "ما المشكلة في ردّ ويستغيت؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "What rules does your company have for buying something new? Do "
              "you have to ask permission, and who from?",
        "ar": "ما القواعد التي لدى شركتك لشراء شيء جديد؟ وهل عليك أن تطلب "
              "إذناً، ومن مَن؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2read1")
