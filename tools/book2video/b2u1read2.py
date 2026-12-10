# -*- coding: utf-8 -*-
"""Unit 1, Reading 2 — Part 5 Extended Reading: why a group owns its trucks."""
import common

P = common.paras([
    ("The simple road", "الطريق البسيط", "port", [
        ("Many trading companies do one thing: they buy goods and they sell them.",
         "كثير من الشركات التجارية تفعل شيئاً واحداً: تشتري البضائع وتبيعها.",
         [{"at": "buy", "icon": "swap", "label": "buy · sell"}]),
        ("They pay other companies to move the goods, to store them, and to "
         "deliver them.",
         "وتدفع لشركات أخرى لتنقل البضائع وتخزّنها وتوصّلها.",
         [{"at": "pay", "icon": "money_part", "label": "pay someone else"}]),
        ("This is simple, but it is not always safe.",
         "هذا بسيط، لكنه ليس آمناً دائماً.",
         [{"at": "safe", "icon": "shield", "label": "simple ≠ safe"}]),
        ("If the transport company is slow, the trader can do nothing. "
         "If the warehouse is full, the goods wait outside.",
         "إن تباطأت شركة النقل، فلا يملك التاجر شيئاً. وإن امتلأ المستودع، "
         "انتظرت البضائع في الخارج.",
         [{"at": "slow", "icon": "clock_late", "label": "you can do nothing"}]),
    ]),
    ("A different road", "طريق مختلف", "damascus", [
        ("Al-Hasan has chosen a different road. The Group owns every step of "
         "the journey.",
         "اختارت الحسن طريقاً مختلفاً. تملك المجموعة كل خطوة من الرحلة.",
         [{"at": "owns", "icon": "partnership", "label": "owns every step"}]),
        ("Bashak finds the supplier and places the order.",
         "باشاك تجد المورّد وتقدّم الطلب.",
         [{"at": "Bashak", "icon": "po", "label": "1 · find and order"}]),
        ("Komosh books the ship, and Komosh clears the goods at customs.",
         "كوموش تحجز الشحن، وكوموش تخلّص البضائع في الجمارك.",
         [{"at": "books", "icon": "cargo_ship", "label": "2 · ship and customs"}]),
        ("Komosh also owns the trucks that carry the goods to the depot.",
         "وتملك كوموش أيضاً الشاحنات التي تنقل البضائع إلى المستودع.",
         [{"at": "trucks", "icon": "lorry", "label": "3 · its own trucks"}]),
        ("Then Chemco sells the goods to builders, and Alten IL sells them in shops.",
         "ثم تبيع شيمكو البضائع للبنّائين، وتبيعها ألتن إي إل في المتاجر.",
         [{"at": "sells", "icon": "shop", "label": "4 · sell"}]),
    ]),
    ("Three reasons", "ثلاثة أسباب", "port", [
        ("Why does this matter? Three reasons. First, speed.",
         "لماذا يهمّ هذا؟ لثلاثة أسباب. أولاً: السرعة.",
         [{"at": "speed", "icon": "rush", "label": "1 · speed"}]),
        ("When a container lands at Lattakia, nobody has to telephone a stranger. "
         "Komosh is already there, and the driver already has the paper.",
         "حين تصل حاوية إلى اللاذقية، لا يحتاج أحد للاتصال بغريب. كوموش هناك "
         "بالفعل، والسائق يحمل الورقة بالفعل.",
         [{"at": "stranger", "icon": "phone_off", "label": "no stranger to call"}]),
        ("Second, information. Rami can tell a customer exactly where the goods "
         "are, because the trucks belong to his own group.",
         "ثانياً: المعلومات. يستطيع رامي أن يخبر الزبون أين البضاعة بالضبط، "
         "لأن الشاحنات تخصّ مجموعته.",
         [{"at": "information", "icon": "globe_scan", "label": "2 · information"}]),
        ("Third, money. The Group pays itself for the transport, so the money "
         "stays inside the family of companies.",
         "ثالثاً: المال. تدفع المجموعة لنفسها أجرة النقل، فيبقى المال داخل "
         "عائلة الشركات.",
         [{"at": "money", "icon": "cashflow", "label": "3 · money stays in"}]),
    ]),
    ("And the cost", "وهناك كلفة", "plant", [
        ("There is also a cost. Trucks are expensive. A warehouse is expensive.",
         "وهناك كلفة أيضاً. الشاحنات غالية. والمستودع غالٍ.",
         [{"at": "cost", "icon": "price_gap", "label": "owning costs"}]),
        ("A company that owns everything must pay for everything, even in a "
         "quiet month.",
         "الشركة التي تملك كل شيء عليها أن تدفع عن كل شيء، حتى في شهر هادئ.",
         [{"at": "quiet", "icon": "cash_tight", "label": "even in a quiet month"}]),
        ("A trader who rents pays only when it needs to.",
         "أما التاجر الذي يستأجر فلا يدفع إلا عند الحاجة.",
         [{"at": "rents", "icon": "scale_fair", "label": "rent · pay when needed"}]),
        ("So the Group has made a choice: it pays more in the quiet months, "
         "and it wins in the busy ones.",
         "إذاً اتخذت المجموعة خياراً: تدفع أكثر في الشهور الهادئة، وتربح في "
         "الشهور المزدحمة.",
         [{"at": "choice", "icon": "split", "label": "a choice, not a rule"}]),
    ]),
    ("One sentence", "جملة واحدة", "damascus", [
        ("Mr. Adnan explains it in one sentence.",
         "يشرحها السيد عدنان في جملة واحدة.",
         [{"at": "sentence", "icon": "question", "label": "one sentence"}]),
        ("“A ship is late for everybody,” he says. “But if the truck is mine, "
         "the truck is never late.”",
         "يقول: «السفينة تتأخر على الجميع. لكن إن كانت الشاحنة لي، فالشاحنة "
         "لا تتأخر أبداً».",
         [{"at": "truck", "icon": "lorry", "label": "my truck is never late"}]),
        ("This year, that choice has worked. Komosh has cleared more than forty "
         "containers, and the Group has not lost a single one.",
         "هذا العام نجح ذلك الخيار. خلّصت كوموش أكثر من أربعين حاوية، ولم تفقد "
         "المجموعة ولا واحدة.",
         [{"at": "forty", "icon": "stamp_ok", "label": "40+ cleared · 0 lost"}]),
        ("For a business that buys abroad and sells at home, that is the whole game.",
         "بالنسبة لعمل يشتري من الخارج ويبيع في الداخل، تلك هي اللعبة كلها.",
         [{"at": "game", "icon": "approve", "label": "the whole game"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[1], number="Reading 2",
    title="Why a trading group owns its own trucks",
    titleAr="لماذا تملك مجموعة تجارية شاحناتها الخاصة",
    setting="Extended Reading · one choice, three reasons and one real cost",
    settingAr="قراءة موسّعة · خيار واحد، وثلاثة أسباب، وكلفة حقيقية",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What most trading companies pay others to do",
             "ar": "ما تدفع معظم الشركات التجارية لغيرها ليفعله", "icon": "money_part"},
            {"en": "The four steps Al-Hasan owns itself",
             "ar": "الخطوات الأربع التي تملكها الحسن بنفسها", "icon": "cargo_ship"},
            {"en": "Three reasons: speed, information, money",
             "ar": "ثلاثة أسباب: السرعة، والمعلومات، والمال", "icon": "rush"},
            {"en": "The cost the writer does not hide",
             "ar": "الكلفة التي لا يخفيها الكاتب", "icon": "cash_tight"},
        ],
        "teaser": {
            "en": "Owning your own trucks costs money every month and saves you "
                  "only in the months that matter. This text argues it is worth it.",
            "ar": "امتلاك شاحناتك يكلّفك كل شهر ولا ينقذك إلا في الشهور المهمة. "
                  "هذا النص يرى أن الأمر يستحق."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "to store", "def": "to keep goods in a building",
             "ar": "يخزّن", "arDef": "يحفظ البضائع في مبنى", "icon": "steel"},
            {"term": "to clear goods", "def": "to take goods through the customs office",
             "ar": "يخلّص البضائع", "arDef": "يمرّر البضائع عبر دائرة الجمارك",
             "icon": "bill_lading"},
            {"term": "a quiet month", "def": "a month with little business",
             "ar": "شهر هادئ", "arDef": "شهر قليل العمل", "icon": "cash_tight"},
            {"term": "a container", "def": "the large steel box a ship carries",
             "ar": "حاوية", "arDef": "الصندوق الفولاذي الكبير الذي تحمله السفينة",
             "icon": "crate"},
            {"term": "transport", "def": "the moving of goods from place to place",
             "ar": "النقل", "arDef": "نقل البضائع من مكان إلى آخر", "icon": "lorry"},
            {"term": "not a single one", "def": "not even one",
             "ar": "ولا واحدة", "arDef": "ولا حتى واحدة", "icon": "approve"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Owning the whole chain is not cheaper. It is more certain — and "
              "in trade, certainty is what you are actually selling.",
        "ar": "امتلاك السلسلة كاملة ليس أرخص، بل أكثر يقيناً — وفي التجارة، "
              "اليقين هو ما تبيعه فعلاً.",
        "icon": "shield"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Which company in the Group books the ship and clears customs?",
             "ar": "أي شركة في المجموعة تحجز الشحن وتخلّص الجمارك؟"},
            {"en": "What are the three reasons for owning every step? Name two.",
             "ar": "ما الأسباب الثلاثة لامتلاك كل خطوة؟ اذكر اثنين."},
            {"en": "Why can Rami tell a customer exactly where the goods are?",
             "ar": "لماذا يستطيع رامي أن يخبر الزبون أين البضاعة بالضبط؟"},
            {"en": "What is the cost of owning everything?",
             "ar": "ما كلفة امتلاك كل شيء؟"},
            {"en": "What does Mr. Adnan mean by “the truck is never late”?",
             "ar": "ماذا يقصد السيد عدنان بقوله «الشاحنة لا تتأخر أبداً»؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Does your company own its transport, or rent it? In a quiet year, "
              "which choice would you rather have made?",
        "ar": "هل تملك شركتك وسائل نقلها أم تستأجرها؟ في عام هادئ، أي الخيارين "
              "كنت ستفضّل؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u1read2")
