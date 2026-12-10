# -*- coding: utf-8 -*-
"""Unit 1, Reading 1 — the unit Read passage: the annual review."""
import common

P = common.paras([
    ("One year on", "بعد عام واحد", "damascus", [
        ("It is one year since Ms. Chen first came to Damascus.",
         "مضى عام منذ أول زيارة للسيدة تشن إلى دمشق.",
         [{"at": "year", "icon": "calendar2", "label": "one year"}]),
        ("On that day, NorthBridge Industrial Trading bought cement from Al-Hasan.",
         "في ذلك اليوم اشترت شركة نورثبريدج الصناعية الإسمنت من الحسن.",
         [{"at": "cement", "icon": "cement", "label": "cement"}]),
        ("Today the two companies still work together, but something has changed.",
         "اليوم ما زالت الشركتان تعملان معاً، لكن شيئاً ما قد تغيّر.",
         [{"at": "changed", "icon": "swap", "label": "something has changed"}]),
    ]),
    ("A group that buys more than it makes", "مجموعة تشتري أكثر مما تصنع", "plant", [
        ("Al-Hasan Holding Group has grown.",
         "نمت مجموعة الحسن القابضة.",
         [{"at": "grown", "icon": "growth_arrow", "label": "has grown"}]),
        ("The Group still makes things: Chemac makes cement in Aleppo, "
         "and the two Khalifa factories make iron and concrete.",
         "ما زالت المجموعة تصنع: شيماك تصنع الإسمنت في حلب، ومصنعا خليفة "
         "يصنعان الحديد والباطون.",
         [{"at": "factories", "icon": "factory", "label": "Chemac · Khalifa"}]),
        ("But today the Group buys much more than it makes.",
         "لكن المجموعة اليوم تشتري أكثر بكثير مما تصنع.",
         [{"at": "buys", "icon": "buyer", "label": "buying > making"}]),
        ("It buys from suppliers abroad, and it sells inside Syria. "
         "This is the big change of the year.",
         "تشتري من موردين في الخارج، وتبيع داخل سوريا. هذا هو التغيير الكبير "
         "هذا العام.",
         [{"at": "abroad", "icon": "globe_scan", "label": "buy abroad · sell at home"}]),
    ]),
    ("Twelve companies, three jobs", "اثنتا عشرة شركة، ثلاث مهام", "damascus", [
        ("Twelve companies work inside the Group.",
         "تعمل اثنتا عشرة شركة داخل المجموعة.",
         [{"at": "Twelve", "icon": "users_group", "label": "12 companies"}]),
        ("Bashak buys. It is the import company, and Rami is the Import Manager.",
         "باشاك تشتري. هي شركة الاستيراد، ورامي مدير الاستيراد.",
         [{"at": "import", "icon": "cargo_ship", "label": "Bashak · imports"}]),
        ("Komosh moves the goods: it arranges the ship, and it clears the goods "
         "at customs.",
         "كوموش تنقل البضائع: ترتّب الشحن، وتخلّص البضائع في الجمارك.",
         [{"at": "customs", "icon": "bill_lading", "label": "Komosh · ship + customs"}]),
        ("Chemco sells metals and fuels to builders and factories. "
         "Alten IL sells in shops to ordinary people.",
         "شيمكو تبيع المعادن والوقود للبنّائين والمصانع. ألتن إي إل تبيع في "
         "المتاجر للناس العاديين.",
         [{"at": "shops", "icon": "shop", "label": "wholesale · retail"}]),
        ("Altintash sells fodder to farmers. Maham builds, and it buys from "
         "the Group too.",
         "ألتنتاش تبيع الأعلاف للمزارعين. مهام تبني، وتشتري من المجموعة أيضاً.",
         [{"at": "builds", "icon": "crane", "label": "Maham builds"}]),
    ]),
    ("The annual review", "المراجعة السنوية", "boardroom", [
        ("Today is the annual review.",
         "اليوم هو يوم المراجعة السنوية.",
         [{"at": "review", "icon": "meeting_table", "label": "annual review"}]),
        ("Mr. Adnan, the Founder, wants to know one thing: what has the Group "
         "done this year?",
         "السيد عدنان، المؤسس، يريد أن يعرف أمراً واحداً: ماذا أنجزت المجموعة "
         "هذا العام؟",
         [{"at": "one", "icon": "question", "label": "one question"}]),
        ("Rami speaks first. “We have imported steel, fuel and machines,” he says.",
         "يتحدث رامي أولاً. يقول: «لقد استوردنا الحديد والوقود والآلات».",
         [{"at": "imported", "icon": "steel", "label": "steel · fuel · machines"}]),
        ("“We have opened two new supplier accounts since March, and we have "
         "already placed eleven orders this year.”",
         "«فتحنا حسابَي موردين جديدين منذ آذار، وقدّمنا بالفعل أحد عشر طلباً "
         "هذا العام».",
         [{"at": "since", "icon": "calendar2", "label": "since March · 11 orders"}]),
        ("Mr. Tarek asks, “Have we had any late shipments?” “Two,” says Rami. "
         "“Both arrived in the end.”",
         "يسأل السيد طارق: «هل كانت لدينا شحنات متأخرة؟» يقول رامي: «اثنتان. "
         "وقد وصلتا في النهاية».",
         [{"at": "late", "icon": "clock_late", "label": "two late, both arrived"}]),
    ]),
    ("The Syrian side", "الجانب السوري", "damascus", [
        ("Then Lina speaks about the Syrian side. “We have sold more than "
         "last year,” she says.",
         "ثم تتحدث لينا عن الجانب السوري. تقول: «لقد بعنا أكثر من العام الماضي».",
         [{"at": "sold", "icon": "growth_arrow", "label": "sold more"}]),
        ("“The depot has sold 9,000 tonnes of steel. Alten IL has opened a "
         "third shop.”",
         "«باع المستودع تسعة آلاف طن من الحديد. وافتتحت ألتن إي إل متجراً ثالثاً».",
         [{"at": "depot", "icon": "steel", "label": "9,000 tonnes"}]),
        ("“Altintash has not reached its target yet, but it is close.”",
         "«لم تبلغ ألتنتاش هدفها بعد، لكنها قريبة».",
         [{"at": "target", "icon": "flag_alert", "label": "target · not yet"}]),
    ]),
    ("Customer and supplier", "زبون ومورّد في آن واحد", "damascus", [
        ("At the end, Karim reads an email. It is from Ms. Chen.",
         "في النهاية، يقرأ كريم بريداً إلكترونياً. إنه من السيدة تشن.",
         [{"at": "email", "icon": "email_doc", "label": "an email"}]),
        ("NorthBridge wants to sell machines to Al-Hasan — not only buy cement "
         "from it.",
         "تريد نورثبريدج أن تبيع آلات للحسن، لا أن تشتري منها الإسمنت فقط.",
         [{"at": "sell", "icon": "swap", "label": "both directions"}]),
        ("“So now they are our customer and our supplier,” says Mr. Adnan.",
         "يقول السيد عدنان: «إذاً هم الآن زبوننا ومورّدنا».",
         [{"at": "customer", "icon": "partnership", "label": "customer + supplier"}]),
        ("He smiles. “Good. That is how a group grows.”",
         "يبتسم ويقول: «جيد. هكذا تنمو المجموعة».",
         [{"at": "grows", "icon": "growth_arrow", "label": "that is how a group grows"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[1], number="Reading 1",
    title="What has the Group done this year?",
    titleAr="ماذا أنجزت المجموعة هذا العام؟",
    setting="the annual review at head office in Damascus · twelve companies, "
            "one question",
    settingAr="المراجعة السنوية في المكتب الرئيسي بدمشق · اثنتا عشرة شركة، وسؤال واحد",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What the Group makes, and what it buys instead",
             "ar": "ما تصنعه المجموعة، وما تشتريه بدلاً من ذلك",
             "icon": "factory"},
            {"en": "Which company buys, which moves, which sells",
             "ar": "أي شركة تشتري، وأيها تنقل، وأيها تبيع",
             "icon": "users_group"},
            {"en": "The numbers Rami and Lina report",
             "ar": "الأرقام التي يذكرها رامي ولينا",
             "icon": "ledger"},
            {"en": "Why one company becomes both customer and supplier",
             "ar": "لماذا تصبح شركة واحدة زبوناً ومورّداً في آن واحد",
             "icon": "partnership"},
        ],
        "teaser": {
            "en": "A group of twelve companies, and one founder who asks whether "
                  "what they buy still matches what they sell.",
            "ar": "مجموعة من اثنتي عشرة شركة، ومؤسس يسأل إن كان ما تشتريه ما زال "
                  "يطابق ما تبيعه."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "a holding group", "def": "a parent company that owns other companies",
             "ar": "مجموعة قابضة", "arDef": "شركة أمّ تملك شركات أخرى",
             "icon": "users_group"},
            {"term": "a subsidiary", "def": "a company inside a bigger group",
             "ar": "شركة تابعة", "arDef": "شركة داخل مجموعة أكبر", "icon": "partnership"},
            {"term": "to import", "def": "to bring goods into a country",
             "ar": "يستورد", "arDef": "يُدخل البضائع إلى بلد ما", "icon": "cargo_ship"},
            {"term": "a supplier", "def": "a company that sells to us",
             "ar": "مورّد", "arDef": "شركة تبيع لنا", "icon": "buyer"},
            {"term": "the depot", "def": "the building where we keep our stock",
             "ar": "المستودع", "arDef": "المبنى الذي نحفظ فيه بضاعتنا", "icon": "steel"},
            {"term": "the target", "def": "the number we want to reach",
             "ar": "الهدف", "arDef": "الرقم الذي نريد بلوغه", "icon": "flag_alert"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A group is not one business. It is a chain: somebody buys, "
              "somebody moves, somebody sells — and the year is only good if "
              "all three agree.",
        "ar": "المجموعة ليست عملاً واحداً، بل سلسلة: أحدهم يشتري، وآخر ينقل، "
              "وثالث يبيع — ولا يكون العام جيداً إلا إذا اتفق الثلاثة.",
        "icon": "partnership"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What is the big change of the year?",
             "ar": "ما التغيير الكبير هذا العام؟"},
            {"en": "Which company buys for the Group, and who manages it?",
             "ar": "أي شركة تشتري للمجموعة، ومن يديرها؟"},
            {"en": "What does Komosh do? Give two things.",
             "ar": "ماذا تفعل كوموش؟ اذكر أمرين."},
            {"en": "What has Rami done since March?",
             "ar": "ماذا فعل رامي منذ آذار؟"},
            {"en": "Why does Mr. Adnan smile at the end?",
             "ar": "لماذا يبتسم السيد عدنان في النهاية؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Mr. Adnan is pleased that NorthBridge is now both customer and "
              "supplier. What could go wrong when the company you buy from is "
              "also the company you sell to?",
        "ar": "يسرّ السيد عدنان أن نورثبريدج صارت زبوناً ومورّداً معاً. ما الذي "
              "قد يسوء حين تكون الشركة التي تشتري منها هي نفسها التي تبيع لها؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u1read1")
