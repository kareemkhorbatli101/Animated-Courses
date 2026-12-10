# -*- coding: utf-8 -*-
"""Unit 6 case pack, Text 4 — six weeks, and ten days of it a holiday."""
import common

P = common.paras([
    ("The first stock card", "بطاقة المخزون الأولى", "plant", [
        ("Ms. Dana's first stock card was for cement, and she built it the "
         "way Mr. Tarek had told her to.",
         "كانت بطاقة المخزون الأولى للسيدة دانا للإسمنت، وبنتها كما قال لها "
         "السيد طارق.",
         [{"at": "card", "icon": "role_card", "label": "the first stock card"}]),
        ("Rate of sale, two tonnes a week across Ms. Maya's shops. Lead "
         "time, six weeks, which was the figure the supplier had given for "
         "years.",
         "معدّل البيع، طنّان أسبوعياً في محال السيدة مايا. وزمن التوريد، ستة "
         "أسابيع، وهو الرقم الذي أعطاه المورّد سنوات.",
         [{"at": "Rate", "icon": "cement", "label": "2 t/week · 6 weeks"}]),
        ("Twelve tonnes, plus two weeks of safety, made a reorder level of "
         "sixteen.",
         "اثنا عشر طناً، زائد أسبوعين من الأمان، صنعت حدّ إعادة طلب قدره "
         "ستة عشر.",
         [{"at": "sixteen", "icon": "block_rule", "label": "level: 16 tonnes"}]),
    ]),
    ("Ordered on the Monday, arrived in nine weeks",
     "طُلب الاثنين، ووصل في تسعة أسابيع", "plant", [
        ("The shelf showed eleven on the Monday, so she ordered on the "
         "Monday, which is precisely what the card is for.",
         "أظهر الرفّ أحد عشر في الاثنين، فطلبت في الاثنين، وهو بالضبط ما "
         "البطاقة له.",
         [{"at": "ordered", "icon": "po", "label": "she did exactly right"}]),
        ("The cement arrived in nine weeks.",
         "وصل الإسمنت في تسعة أسابيع.",
         [{"at": "nine", "icon": "clock_late", "label": "nine weeks, not six"}]),
    ]),
    ("A sentence everybody had read", "جملة قرأها الجميع", "damascus", [
        ("Karim found the reason in the supplier's own confirmation, in a "
         "sentence everybody had read and nobody had used.",
         "وجد كريم السبب في تأكيد المورّد نفسه، في جملة قرأها الجميع ولم "
         "يستخدمها أحد.",
         [{"at": "confirmation", "icon": "email_confirm",
           "label": "in the confirmation"}]),
        ("The works close for ten days at the holiday, and orders in the "
         "period are despatched on resumption.",
         "تُغلق المصانع عشرة أيام في العيد، والطلبات في الفترة تُرسل عند "
         "استئناف العمل.",
         [{"at": "close", "icon": "calendar_fri", "label": "closed ten days"}]),
    ]),
    ("Six working weeks", "ستة أسابيع عمل", "damascus", [
        ("Six weeks had never meant six weeks. It meant six working weeks.",
         "لم تعنِ ستة أسابيع ستة أسابيع قطّ. كانت تعني ستة أسابيع عمل.",
         [{"at": "working", "icon": "two_clocks", "label": "working, not calendar"}]),
        ("And the year contains three closures — the holiday in the spring, "
         "ten days; the plant's own maintenance shutdown in August, five "
         "days.",
         "والسنة تحتوي ثلاثة إغلاقات — عيد الربيع، عشرة أيام؛ وتوقّف صيانة "
         "المصنع في آب، خمسة أيام.",
         [{"at": "three", "icon": "schedule", "label": "10 days · 5 days"}]),
        ("And the two days at the end of December when the loading bay is "
         "shut and nobody answers a telephone.",
         "واليومان في آخر كانون الأول حين يُغلق رصيف التحميل ولا يجيب أحد "
         "هاتفاً.",
         [{"at": "December", "icon": "phone_off", "label": "two more days"}]),
    ]),
    ("Four hundred bags at nineteen per cent over",
     "أربعمئة كيس بتسعة عشر بالمئة فوق", "damascus", [
        ("The shops were empty for eleven days.",
         "كانت المحال فارغة أحد عشر يوماً.",
         [{"at": "empty", "icon": "shop", "label": "empty for eleven days"}]),
        ("Ms. Maya bought four hundred bags from a wholesaler in Rural "
         "Damascus at a price that was nineteen per cent above the Group's "
         "own cost.",
         "اشترت السيدة مايا أربعمئة كيس من تاجر جملة في ريف دمشق بسعر أعلى "
         "من كلفة المجموعة نفسها بتسعة عشر بالمئة.",
         [{"at": "nineteen", "icon": "price_gap", "label": "+19% over cost"}]),
        ("Which is what an empty shelf always costs, and she sold them at "
         "her normal price so that her customers did not learn where they "
         "came from.",
         "وهو ما يكلّفه الرفّ الفارغ دائماً، وباعتها بسعرها العادي حتى لا "
         "يعرف عملاؤها من حيث جاءت.",
         [{"at": "normal", "icon": "loyalty", "label": "normal price, lost margin"}]),
    ]),
    ("Three numbers instead of one", "ثلاثة أرقام بدل واحد", "plant", [
        ("The card was rewritten with three numbers instead of one. Lead "
         "time, forty-two days, calendar.",
         "أُعيدت كتابة البطاقة بثلاثة أرقام بدل واحد. زمن التوريد، اثنان "
         "وأربعون يوماً، تقويمياً.",
         [{"at": "forty", "icon": "calendar2", "label": "42 days, calendar"}]),
        ("Known closures in the next quarter, ten days. Effective lead time, "
         "fifty-two days, which is seven and a half weeks.",
         "الإغلاقات المعروفة في الربع القادم، عشرة أيام. زمن التوريد الفعّال، "
         "اثنان وخمسون يوماً، وهي سبعة أسابيع ونصف.",
         [{"at": "Effective", "icon": "two_clocks", "label": "52 days effective"}]),
        ("And a reorder level of nineteen tonnes, not sixteen.",
         "وحدّ إعادة طلب قدره تسعة عشر طناً، لا ستة عشر.",
         [{"at": "nineteen", "icon": "block_rule", "label": "level: 19, not 16"}]),
        ("Ms. Dana wrote the sentence she wanted the next supervisor to read "
         "at the top of the card. A lead time is a promise about working "
         "days, and a shelf empties on calendar days.",
         "كتبت السيدة دانا الجملة التي أرادت أن يقرأها المشرف القادم في "
         "أعلى البطاقة. زمن التوريد وعدٌ عن أيام العمل، والرفّ يفرغ في أيام "
         "التقويم.",
         [{"at": "promise", "icon": "handwritten",
           "label": "working days vs calendar days"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[6], number="Case Text 4",
    title="Six weeks, and ten days of it a holiday",
    titleAr="ستة أسابيع، وعشرة أيام منها عيد",
    setting="Case pack · a reorder level built on a lead time that had a "
            "ten-day closure inside it",
    settingAr="حزمة الحالات · حدّ إعادة طلب بُني على زمن توريد فيه إغلاق "
              "عشرة أيام",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "How the first card was built",
             "ar": "كيف بُنيت البطاقة الأولى", "icon": "role_card"},
            {"en": "She did exactly right, and the shops still emptied",
             "ar": "فعلت الصواب بالضبط، ومع ذلك فرغت المحال", "icon": "shop"},
            {"en": "The sentence everybody had read and nobody had used",
             "ar": "الجملة التي قرأها الجميع ولم يستخدمها أحد",
             "icon": "email_confirm"},
            {"en": "What an empty shelf costs",
             "ar": "ما يكلّفه الرفّ الفارغ", "icon": "price_gap"},
        ],
        "teaser": {
            "en": "The supplier never promised calendar weeks and never "
                  "said he meant working weeks. Eleven days of empty shops "
                  "later, the card carries three numbers instead of one.",
            "ar": "لم يوعد المورّد بأسابيع تقويمية قطّ ولم يقل إنه يعني "
                  "أسابيع عمل. وبعد أحد عشر يوماً من محال فارغة، حملت "
                  "البطاقة ثلاثة أرقام بدل واحد."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a working week",
             "def": "a week in which the factory is actually open",
             "ar": "أسبوع عمل", "arDef": "أسبوع يكون المصنع فيه مفتوحاً فعلاً",
             "icon": "factory"},
            {"term": "a closure",
             "def": "days on which a works does not operate",
             "ar": "إغلاق", "arDef": "أيام لا يعمل فيها المصنع",
             "icon": "calendar_fri"},
            {"term": "on resumption",
             "def": "when work starts again after a closure",
             "ar": "عند الاستئناف", "arDef": "حين يبدأ العمل مرة أخرى بعد إغلاق",
             "icon": "restart"},
            {"term": "an effective lead time",
             "def": "the lead time with known closures added in",
             "ar": "زمن التوريد الفعّال",
             "arDef": "زمن التوريد مضافاً إليه الإغلاقات المعروفة",
             "icon": "two_clocks"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A lead time is a promise about working days, and a shelf "
              "empties on calendar days. Put the known closures on the card "
              "as a number of their own, and review them every quarter, "
              "because they move.",
        "ar": "زمن التوريد وعدٌ عن أيام العمل، والرفّ يفرغ في أيام التقويم. "
              "فضع الإغلاقات المعروفة على البطاقة كرقم خاص بها، وراجعها كل "
              "ربع، فهي تتحرّك.",
        "icon": "two_clocks"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "How did Ms. Dana calculate her first reorder level of "
                   "sixteen tonnes?",
             "ar": "كيف حسبت السيدة دانا حدّ إعادة طلبها الأول، ستة عشر "
                   "طناً؟"},
            {"en": "What actually happened when she ordered?",
             "ar": "ماذا حدث فعلاً حين طلبت؟"},
            {"en": "What sentence had everybody read and nobody used?",
             "ar": "أيّ جملة قرأها الجميع ولم يستخدمها أحد؟"},
            {"en": "What three closures does the supplier's year contain?",
             "ar": "أيّ ثلاثة إغلاقات تحتويها سنة المورّد؟"},
            {"en": "What did Ms. Maya do, and what did it cost?",
             "ar": "ماذا فعلت السيدة مايا، وكم كلّف ذلك؟"},
            {"en": "What are the three numbers on the rewritten card?",
             "ar": "ما الأرقام الثلاثة على البطاقة المعاد كتابتها؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن الأمر",
        "en": "The supplier never promised calendar weeks and never said he "
              "meant working weeks. If you had to put one question into "
              "every order your company places, to stop this happening, "
              "what would the question be?",
        "ar": "لم يوعد المورّد بأسابيع تقويمية قطّ ولم يقل إنه يعني أسابيع "
              "عمل. فإن كان عليك أن تضع سؤالاً واحداً في كل طلب تضعه "
              "شركتك، لمنع حدوث هذا، فما سيكون السؤال؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6ctext4")
