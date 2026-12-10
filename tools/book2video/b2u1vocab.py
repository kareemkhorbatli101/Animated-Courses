# -*- coding: utf-8 -*-
"""Unit 1, Vocabulary — Part 1: buying, selling, and who does what.

Treatment B. Answers marked fromKey=True come from the Student Book's own
Answer Key (P1 A-H).
"""
import common
from common import teach

Q = common.blocks([
    (teach("IMPORT and EXPORT are the two directions goods travel.",
           "الاستيراد والتصدير هما الاتجاهان اللذان تسافر فيهما البضائع.",
           icon="cargo_ship",
           note="import = bring goods IN · export = send goods OUT",
           noteAr="الاستيراد = إدخال البضائع · التصدير = إخراجها"),
     "To bring goods into a country is to ____.",
     "إدخال البضائع إلى بلد هو أن ____.",
     ["export", "import"], 1, 3,
     "Import brings goods in; export sends them out.",
     "الاستيراد يُدخل البضائع، والتصدير يُخرجها.",
     "cargo_ship", True),

    (teach("A SUPPLIER sells to us. A CUSTOMER buys from us.",
           "المورّد يبيع لنا، والزبون يشتري منا.",
           icon="partnership",
           note="Keep the direction straight: who is paying whom?",
           noteAr="احفظ الاتجاه: من يدفع لمن؟"),
     "A company that sells to us is a ____.",
     "الشركة التي تبيع لنا هي ____.",
     ["customer", "supplier"], 1, 3,
     "It sells to us, so we pay it — that is a supplier.",
     "هي تبيع لنا فندفع لها — إذاً هي مورّد.",
     "buyer", True),

    (None,
     "A person or company that buys from us is a ____.",
     "الشخص أو الشركة التي تشتري منا هي ____.",
     ["supplier", "customer"], 1, 3,
     "They buy from us and pay us — that is a customer.",
     "هم يشترون منا ويدفعون لنا — إذاً زبون.",
     "loyalty", True),

    (teach("WHOLESALE is selling in large amounts to other businesses. "
           "RETAIL is selling in small amounts in a shop.",
           "البيع بالجملة هو البيع بكميات كبيرة للشركات، والتجزئة هي البيع "
           "بكميات صغيرة في متجر.",
           icon="shop",
           note="Chemco is wholesale. Alten IL is retail.",
           noteAr="شيمكو بالجملة، وألتن إي إل بالتجزئة."),
     "Selling in large amounts to other businesses is ____.",
     "البيع بكميات كبيرة للشركات هو ____.",
     ["retail", "wholesale"], 1, 3,
     "Large amounts to businesses is wholesale; shops are retail.",
     "الكميات الكبيرة للشركات بيع بالجملة، والمتاجر تجزئة.",
     "crate", True),

    (None,
     "Alten IL sells in shops to ordinary people. Alten IL is a ____ business.",
     "ألتن إي إل تبيع في المتاجر للناس العاديين. إذاً هي عمل ____.",
     ["wholesale", "retail"], 1, 3,
     "Shops and ordinary people mean retail.",
     "المتاجر والناس العاديون تعني التجزئة.",
     "shop", True),

    (teach("A DEPOT is the building where we keep our stock.",
           "المستودع هو المبنى الذي نحفظ فيه بضاعتنا.",
           icon="steel",
           note="We keep 4,000 tonnes of steel in the depot outside Damascus.",
           noteAr="نحفظ أربعة آلاف طن من الحديد في المستودع خارج دمشق."),
     "The building where we keep our stock is the ____.",
     "المبنى الذي نحفظ فيه بضاعتنا هو ____.",
     ["depot", "division", "margin"], 0, 3,
     "A depot, also called a warehouse, is where stock waits.",
     "المستودع — ويسمى أيضاً المخزن — هو حيث تنتظر البضاعة.",
     "steel", True),

    (teach("A SUBSIDIARY is a company inside a bigger group.",
           "الشركة التابعة هي شركة داخل مجموعة أكبر.",
           icon="users_group",
           note="Al-Hasan is a holding group with twelve subsidiaries.",
           noteAr="الحسن مجموعة قابضة فيها اثنتا عشرة شركة تابعة."),
     "A company inside a bigger group is a ____.",
     "الشركة داخل مجموعة أكبر هي ____.",
     ["branch", "subsidiary"], 1, 3,
     "A branch is an office of one company; a subsidiary is a company of its own.",
     "الفرع مكتب لشركة واحدة، أما الشركة التابعة فشركة قائمة بذاتها.",
     "partnership", True),

    (teach("Money we make above the cost is the MARGIN.",
           "المال الذي نكسبه فوق الكلفة هو الهامش.",
           icon="price_gap",
           note="Market = where you sell. Margin = what is left after the cost.",
           noteAr="السوق = حيث تبيع. الهامش = ما يتبقى بعد الكلفة."),
     "Money we make above the cost is the ____.",
     "المال الذي نكسبه فوق الكلفة هو ____.",
     ["market", "margin"], 1, 4,
     "The margin is what remains after the cost is paid.",
     "الهامش هو ما يتبقى بعد دفع الكلفة.",
     "price_gap", True),

    (teach("Six people, six jobs. Match the person to the work, not to the company.",
           "ستة أشخاص وست مهام. طابق الشخص مع العمل لا مع الشركة.",
           icon="role_card",
           note="Rami buys abroad · Mr. Samir clears customs · "
                "Ms. Dana checks goods in",
           noteAr="رامي يشتري من الخارج · السيد سمير يخلّص الجمارك · "
                  "السيدة دانا تفحص البضائع"),
     "Who clears the goods at customs and books the trucks?",
     "من يخلّص البضائع في الجمارك ويحجز الشاحنات؟",
     ["Rami", "Mr. Samir", "Ms. Maya"], 1, 4,
     "Mr. Samir handles freight and customs at Komosh.",
     "السيد سمير مسؤول الشحن والجمارك في كوموش.",
     "bill_lading", True),

    (None,
     "Who buys from suppliers abroad?",
     "من يشتري من موردين في الخارج؟",
     ["Rami", "Eng. Bilal", "Mr. Haitham"], 0, 3,
     "Rami is the Import Manager at Bashak, the Group’s buying company.",
     "رامي مدير الاستيراد في باشاك، شركة الشراء في المجموعة.",
     "buyer", True),

    (teach("ODD ONE OUT. Four words, three of the same family.",
           "الكلمة الشاذة. أربع كلمات، ثلاث منها من عائلة واحدة.",
           icon="split",
           note="supplier · customer · depot · partner",
           noteAr="مورّد · زبون · مستودع · شريك"),
     "Which word is different?",
     "أي كلمة مختلفة؟",
     ["supplier", "customer", "depot", "partner"], 2, 4,
     "The others are people or companies; a depot is a building.",
     "البقية أشخاص أو شركات، أما المستودع فمبنى.",
     "steel", True),

    (None,
     "Which word is different: import · buy · order · sell?",
     "أي كلمة مختلفة: import · buy · order · sell؟",
     ["import", "buy", "order", "sell"], 3, 4,
     "The first three bring goods in; sell sends them out.",
     "الثلاث الأولى تُدخل البضائع، أما sell فتُخرجها.",
     "swap", True),

    (teach("Word pairs that always travel together.",
           "أزواج من الكلمات تسافر معاً دائماً.",
           icon="match_docs",
           note="a new supplier · the head office · customs clearance · "
                "a holding group · the annual review",
           noteAr="مورّد جديد · المكتب الرئيسي · التخليص الجمركي · مجموعة قابضة "
                  "· المراجعة السنوية"),
     "Complete: customs ____",
     "أكمل: customs ____",
     ["office", "clearance", "group"], 1, 3,
     "Customs clearance is the act of taking goods through customs.",
     "التخليص الجمركي هو تمرير البضائع عبر الجمارك.",
     "stamp_ok", True),

    (teach("One paragraph, six gaps — the whole unit in five lines.",
           "فقرة واحدة وست فجوات — الوحدة كلها في خمسة أسطر.",
           icon="ledger",
           note="Al-Hasan is a holding group with twelve subsidiaries. "
                "Bashak imports steel and fuel from abroad.",
           noteAr="الحسن مجموعة قابضة فيها اثنتا عشرة شركة تابعة. باشاك تستورد "
                  "الحديد والوقود من الخارج."),
     "Al-Hasan is a holding ____ with twelve subsidiaries.",
     "الحسن ____ قابضة فيها اثنتا عشرة شركة تابعة.",
     ["Group", "depot", "margin"], 0, 3,
     "A holding group is the parent that owns the subsidiaries.",
     "المجموعة القابضة هي الأمّ التي تملك الشركات التابعة.",
     "users_group", True),
])

LESSON = common.quiz(
    unit=common.UNIT[1], number="Vocabulary",
    title="Buying, selling and who does what",
    titleAr="الشراء والبيع ومن يفعل ماذا",
    setting="Part 1 · the words a trading group uses every day, "
            "and the direction each one points in",
    settingAr="الجزء الأول · الكلمات التي تستخدمها مجموعة تجارية كل يوم، "
              "والاتجاه الذي تشير إليه كل منها",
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
            "en": "Most of these words come in pairs that point in opposite "
                  "directions. Get the direction right and the word is easy.",
            "ar": "معظم هذه الكلمات تأتي في أزواج تشير إلى اتجاهين متعاكسين. "
                  "اضبط الاتجاه تسهل الكلمة."},
    },
    vocab={
        "headline": "The six that matter most",
        "headlineAr": "الست الأهم",
        "items": [
            {"term": "to import", "def": "to bring goods into a country",
             "ar": "يستورد", "arDef": "يُدخل البضائع إلى بلد", "icon": "cargo_ship"},
            {"term": "a supplier", "def": "a company that sells to us",
             "ar": "مورّد", "arDef": "شركة تبيع لنا", "icon": "buyer"},
            {"term": "a customer", "def": "a person or company that buys from us",
             "ar": "زبون", "arDef": "شخص أو شركة تشتري منا", "icon": "loyalty"},
            {"term": "wholesale", "def": "selling in large amounts to businesses",
             "ar": "بيع بالجملة", "arDef": "البيع بكميات كبيرة للشركات", "icon": "crate"},
            {"term": "retail", "def": "selling in small amounts, in a shop",
             "ar": "بيع بالتجزئة", "arDef": "البيع بكميات صغيرة في متجر", "icon": "shop"},
            {"term": "a subsidiary", "def": "a company inside a bigger group",
             "ar": "شركة تابعة", "arDef": "شركة داخل مجموعة أكبر", "icon": "partnership"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Every trade word points one way. Supplier points at you; "
              "customer points away. Import comes in; export goes out. Learn "
              "the arrow and the word follows.",
        "ar": "كل كلمة تجارية تشير إلى جهة. المورّد يشير إليك، والزبون يشير بعيداً. "
              "الاستيراد يدخل، والتصدير يخرج. تعلّم السهم تتبعه الكلمة.",
        "icon": "swap"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Name one supplier and one customer of your own company. Then say "
              "whether your company is wholesale, retail, or both.",
        "ar": "اذكر مورّداً واحداً وزبوناً واحداً لشركتك. ثم قل إن كانت شركتك "
              "بالجملة أم بالتجزئة أم كليهما."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u1vocab")
