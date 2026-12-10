# -*- coding: utf-8 -*-
"""Unit 3 case pack, Text 5 — the discount that moved the cost."""
import common

P = common.paras([
    ("Seven per cent, exactly as promised", "سبعة بالمئة، تماماً كما وُعد",
     "shanghai", [
        ("In March a Shanghai supplier offered Alten IL seven per cent off "
         "hand tools if the order reached a certain size.",
         "في آذار عرض مورّد من شنغهاي على ألتن إي إل خصماً سبعة بالمئة على "
         "الأدوات اليدوية إن بلغ الطلب حجماً معيّناً.",
         [{"at": "seven", "icon": "price_gap", "label": "−7% above a threshold"}]),
        ("Maya wanted the tools, the discount was real, and Rami raised the "
         "order to reach it.",
         "أرادت مايا الأدوات، وكان الخصم حقيقياً، فرفع رامي الطلب ليبلغه.",
         [{"at": "raised", "icon": "growth_arrow", "label": "he raised the order"}]),
        ("The unit price fell by seven per cent exactly as promised.",
         "وانخفض سعر الوحدة سبعة بالمئة تماماً كما وُعد.",
         [{"at": "fell", "icon": "price_tag", "label": "unit price fell 7%"}]),
    ]),
    ("A second container, two-thirds empty",
     "حاوية ثانية، ثلثاها فارغ", "port", [
        ("The quantity that earned the discount did not fit in one container.",
         "الكمية التي استحقّت الخصم لم تتّسع في حاوية واحدة.",
         [{"at": "fit", "icon": "crate", "label": "it did not fit in one"}]),
        ("It needed a second, and the second was two-thirds empty.",
         "فاحتاجت ثانية، وكانت الثانية فارغة بثلثيها.",
         [{"at": "second", "icon": "crate", "label": "a second, two-thirds empty"}]),
        ("Freight is charged by the container, not by the tool, so the whole "
         "cost of that second container landed on the order,",
         "والشحن يُحسب بالحاوية لا بالأداة، فهبطت كلفة تلك الحاوية الثانية "
         "كاملةً على الطلب،",
         [{"at": "container", "icon": "cargo_ship", "label": "freight per container"}]),
        ("and the clearance fee landed twice as well, because a clearance fee "
         "is charged per container too.",
         "وهبط أجر التخليص مرتين أيضاً، لأن أجر التخليص يُحسب بالحاوية كذلك.",
         [{"at": "twice", "icon": "stamp_ok", "label": "clearance charged twice"}]),
    ]),
    ("Twenty minutes of arithmetic", "عشرون دقيقة من الحساب", "bank", [
        ("Karim ran the landed cost both ways, which took him twenty minutes.",
         "حسب كريم الكلفة الواصلة بالطريقتين، وأخذ منه ذلك عشرين دقيقة.",
         [{"at": "both", "icon": "ledger", "label": "both ways, twenty minutes"}]),
        ("At the smaller quantity, with no discount, the tools landed at a "
         "certain figure.",
         "في الكمية الأصغر، بلا خصم، وصلت الأدوات برقم معيّن.",
         [{"at": "smaller", "icon": "net_balance", "label": "smaller · no discount"}]),
        ("At the larger quantity, with the seven per cent, they landed one "
         "dollar and ten cents higher per tool.",
         "وفي الكمية الأكبر، مع السبعة بالمئة، وصلت أعلى بدولار وعشرة سنتات "
         "للأداة.",
         [{"at": "higher", "icon": "variance", "label": "+$1.10 per tool"}]),
        ("The discount was real and the order was worse.",
         "كان الخصم حقيقياً والطلب أسوأ.",
         [{"at": "worse", "icon": "profit_loss", "label": "real discount, worse order"}]),
    ]),
    ("A question instead of arithmetic", "سؤال بدل الحساب", "damascus", [
        ("There was a third option that nobody had asked for, and Rami found "
         "it by asking a question instead of doing arithmetic:",
         "كان هناك خيار ثالث لم يطلبه أحد، ووجده رامي بسؤال بدل الحساب:",
         [{"at": "question", "icon": "question", "label": "he asked instead of calculating"}]),
        ("he asked the supplier what quantity exactly filled one container.",
         "سأل المورّد أي كمية تملأ حاوية واحدة بالضبط.",
         [{"at": "filled", "icon": "crate", "label": "what fills one container?"}]),
        ("It was below the discount threshold, but only just.",
         "كانت تحت حدّ الخصم، لكن بقليل.",
         [{"at": "threshold", "icon": "scale_fair", "label": "just below the threshold"}]),
        ("Taking that quantity gave no discount and the lowest landed cost of "
         "the three.",
         "وأخذ تلك الكمية أعطى بلا خصم أدنى كلفة واصلة من الثلاثة.",
         [{"at": "lowest", "icon": "approve", "label": "no discount, lowest landed cost"}]),
    ]),
    ("Always look at what else moved", "انظر دائماً إلى ما تحرّك غيره",
     "boardroom", [
        ("Maya's comment went into the file. “So the cheapest order was the "
         "one the supplier never offered.”",
         "دخل تعليق مايا في الملف: «إذاً أرخص طلب هو الذي لم يعرضه المورّد "
         "قطّ».",
         [{"at": "never", "icon": "no_name", "label": "the order nobody offered"}]),
        ("Lina put it differently when she taught it, the following month, to "
         "the two juniors in accounts.",
         "وقالتها لينا بطريقة مختلفة حين درّستها، الشهر التالي، للمبتدئين في "
         "الحسابات.",
         [{"at": "taught", "icon": "training", "label": "taught to the juniors"}]),
        ("“A discount is a change to one line of the sheet. Always look at "
         "what else moved.”",
         "«الخصم تغيير في سطر واحد من الورقة. فانظر دائماً إلى ما تحرّك غيره».",
         [{"at": "moved", "icon": "variance", "label": "look at what else moved"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[3], number="Case Text 5",
    title="The discount that moved the cost",
    titleAr="الخصم الذي حرّك الكلفة",
    setting="Case pack · the unit price fell seven per cent and the landed "
            "cost rose a dollar ten, because freight is charged by the box",
    settingAr="حزمة الحالات · انخفض سعر الوحدة سبعة بالمئة وارتفعت الكلفة "
              "الواصلة دولاراً وعشرة سنتات، لأن الشحن يُحسب بالصندوق",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What the supplier offered, and on what condition",
             "ar": "ما عرضه المورّد، وبأي شرط", "icon": "price_gap"},
            {"en": "Two costs that are charged per container, not per tool",
             "ar": "كلفتان تُحسبان بالحاوية لا بالأداة", "icon": "cargo_ship"},
            {"en": "The result of Karim's two calculations",
             "ar": "نتيجة حسابي كريم", "icon": "variance"},
            {"en": "The question Rami asked that found a third option",
             "ar": "السؤال الذي سأله رامي فوجد خياراً ثالثاً", "icon": "question"},
        ],
        "teaser": {
            "en": "A supplier offers seven per cent off if you take enough. "
                  "The unit price falls. Can the landed cost rise at the same "
                  "time?",
            "ar": "يعرض مورّد خصماً سبعة بالمئة إن أخذت كفاية. وينخفض سعر "
                  "الوحدة. فهل ترتفع الكلفة الواصلة في الوقت نفسه؟"},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a volume discount", "def": "money off for a large order",
             "ar": "خصم الكمية", "arDef": "تخفيض مقابل طلب كبير", "icon": "price_gap"},
            {"term": "a threshold",
             "def": "the amount at which a discount starts",
             "ar": "حدّ", "arDef": "الكمية التي يبدأ عندها الخصم", "icon": "scale_fair"},
            {"term": "freight", "def": "the cost of carrying goods",
             "ar": "الشحن", "arDef": "كلفة نقل البضائع", "icon": "cargo_ship"},
            {"term": "a container",
             "def": "a large metal box that goods travel in",
             "ar": "حاوية", "arDef": "صندوق معدني كبير تسافر فيه البضائع",
             "icon": "crate"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A discount changes one line of the sheet. Before you take it, "
              "look at every other line it moves — and ask the supplier what "
              "quantity fills a container, which is a question no discount "
              "table answers.",
        "ar": "الخصم يغيّر سطراً واحداً من الورقة. وقبل أن تأخذه، انظر إلى كل "
              "سطر آخر يحرّكه — واسأل المورّد أي كمية تملأ حاوية، وهو سؤال لا "
              "يجيبه جدول خصم.",
        "icon": "crate"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did the Shanghai supplier offer, and on what "
                   "condition?",
             "ar": "ما عرضه مورّد شنغهاي، وبأي شرط؟"},
            {"en": "Why did the larger quantity need a second container?",
             "ar": "لماذا احتاجت الكمية الأكبر حاوية ثانية؟"},
            {"en": "Which two costs are charged per container rather than per "
                   "tool?",
             "ar": "أي كلفتين تُحسبان بالحاوية لا بالأداة؟"},
            {"en": "What question did Rami ask the supplier, and what did the "
                   "answer show?",
             "ar": "أي سؤال سأله رامي للمورّد، وما أظهره الجواب؟"},
            {"en": "How did Lina sum it up for the juniors in accounts?",
             "ar": "كيف لخّصتها لينا للمبتدئين في الحسابات؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "The supplier's discount threshold did not match its own "
              "container size. Carelessness, or does a supplier have no reason "
              "to care?",
        "ar": "لم يطابق حدّ خصم المورّد حجم حاويته. إهمال، أم لا سبب للمورّد "
              "أن يهتمّ؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3ctext5")
