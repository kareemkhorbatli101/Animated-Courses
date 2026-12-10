# -*- coding: utf-8 -*-
"""Unit 6, Reading 2 — Part 5: the shelf that tells the truth."""
import common

P = common.paras([
    ("A bank account turned into steel",
     "حساب بنكي حُوِّل إلى حديد", "plant", [
        ("A warehouse full of goods looks like success. It is not.",
         "المستودع المملوء بالبضاعة يبدو نجاحاً. وهو ليس كذلك.",
         [{"at": "success", "icon": "crate", "label": "full ≠ successful"}]),
        ("Every tonne on a shelf is money the company has already spent and "
         "has not yet earned back.",
         "كل طنّ على رفّ هو مال أنفقته الشركة بالفعل ولم تستردّه بعد.",
         [{"at": "spent", "icon": "cash_tight", "label": "spent, not yet earned"}]),
        ("A full depot is a bank account turned into steel, and steel cannot "
         "pay a salary.",
         "المستودع المملوء حسابٌ بنكي حُوِّل إلى حديد، والحديد لا يدفع "
         "راتباً.",
         [{"at": "bank", "icon": "empty_account",
           "label": "steel cannot pay a salary"}]),
    ]),
    ("Not tonnes — time", "لا أطناناً — بل وقتاً", "plant", [
        ("This is why experienced companies do not measure stock in tonnes. "
         "They measure it in time.",
         "لهذا لا تقيس الشركات المحترفة المخزون بالأطنان. بل تقيسه بالوقت.",
         [{"at": "time", "icon": "schedule", "label": "measure stock in time"}]),
        ("Six thousand four hundred tonnes means nothing by itself. Six "
         "thousand four hundred tonnes at last quarter's rate of sale means "
         "four months, and four months is a sentence anybody can argue with.",
         "ستة آلاف وأربعمئة طن لا تعني شيئاً بنفسها. وستة آلاف وأربعمئة طن "
         "بمعدّل البيع للربع الماضي تعني أربعة أشهر، وأربعة أشهر جملةٌ "
         "يستطيع أي أحد أن يجادلها.",
         [{"at": "four", "icon": "calendar2", "label": "6,400 t = four months"}]),
        ("Eleven tonnes of cement is also meaningless, until you say nine "
         "days — and then everyone in the room sits up.",
         "وأحد عشر طناً من الإسمنت بلا معنى أيضاً، حتى تقول تسعة أيام — "
         "وحينئذ ينتبه كل من في الغرفة.",
         [{"at": "nine", "icon": "cement", "label": "11 t = nine days"}]),
    ]),
    ("Which goods are quietly killing you",
     "أيّ البضائع تقتلك بهدوء", "plant", [
        ("Measuring in time also shows you which goods are quietly killing "
         "you.",
         "القياس بالوقت يُظهر لك أيضاً أيّ البضائع تقتلك بهدوء.",
         [{"at": "quietly", "icon": "variance", "label": "the quiet losses"}]),
        ("Fast-moving stock is not a problem even when there is a lot of it, "
         "because it will be money again soon.",
         "المخزون سريع الحركة ليس مشكلة ولو كان كثيراً، لأنه سيعود مالاً "
         "قريباً.",
         [{"at": "Fast", "icon": "growth_arrow", "label": "fast-moving · money soon"}]),
        ("Slow-moving stock is dangerous even in small amounts, because it "
         "sits, and while it sits it costs storage, insurance, and the "
         "interest on the money that bought it.",
         "والمخزون بطيء الحركة خطر ولو كان قليلاً، لأنه يجلس، وبينما يجلس "
         "يكلّف تخزيناً وتأميناً وفائدة المال الذي اشتراه.",
         [{"at": "Slow", "icon": "frozen_proj",
           "label": "storage + insurance + interest"}]),
        ("The worst stock of all is the stock nobody has looked at, because "
         "it is usually the stock that cannot be sold.",
         "وأسوأ المخزون كلّه هو المخزون الذي لم ينظر إليه أحد، لأنه عادةً "
         "المخزون الذي لا يُباع.",
         [{"at": "worst", "icon": "write_off", "label": "unlooked-at = unsellable"}]),
    ]),
    ("The reorder level is beautifully simple",
     "حدّ إعادة الطلب بسيط ببراعة", "plant", [
        ("The second idea is the reorder level, and it is beautifully "
         "simple.",
         "الفكرة الثانية هي حدّ إعادة الطلب، وهو بسيط ببراعة.",
         [{"at": "second", "icon": "block_rule", "label": "the reorder level"}]),
        ("Instead of ordering when somebody complains, you decide in advance "
         "how low you will let the stock fall, and you order then.",
         "بدلاً من الطلب حين يشتكي أحدهم، تقرّر مقدّماً إلى أيّ حدّ ستسمح "
         "للمخزون بالهبوط، وتطلب عندها.",
         [{"at": "advance", "icon": "schedule", "label": "decided in advance"}]),
        ("The level is not a guess. It is the rate of sale multiplied by the "
         "lead time, plus a little for safety.",
         "الحدّ ليس تخميناً. هو معدّل البيع مضروباً بزمن التوريد، زائداً "
         "قليلاً للأمان.",
         [{"at": "multiplied", "icon": "scale_fair",
           "label": "rate × lead time + safety"}]),
        ("If a shop sells two tonnes of cement a week, and a new order takes "
         "six weeks to arrive, then the reorder level is twelve tonnes plus "
         "some safety — and the day the shelf shows thirteen, somebody "
         "orders.",
         "إن باع محلٌّ طنّين من الإسمنت أسبوعياً، واستغرق الطلب الجديد ستة "
         "أسابيع ليصل، فحدّ إعادة الطلب اثنا عشر طناً زائداً شيئاً من "
         "الأمان — ويوم يُظهر الرفّ ثلاثة عشر، يطلب أحدهم.",
         [{"at": "twelve", "icon": "cement", "label": "2 × 6 = 12, plus safety"}]),
    ]),
    ("It was not unlucky. It was unowned.",
     "لم يكن سوء حظ. كان بلا مالك.", "plant", [
        ("What makes this hard is not the arithmetic. It is ownership.",
         "ما يجعل هذا صعباً ليس الحساب. إنه الملكية.",
         [{"at": "ownership", "icon": "role_card", "label": "not arithmetic — ownership"}]),
        ("In most companies the reorder level belongs to nobody. Sales "
         "assume the depot is watching. The depot assumes purchasing is "
         "watching. Purchasing waits for a request.",
         "في معظم الشركات لا يملك حدّ إعادة الطلب أحد. فالبيع يفترض أنّ "
         "المستودع يراقب. والمستودع يفترض أنّ الشراء يراقب. والشراء ينتظر "
         "طلباً.",
         [{"at": "nobody", "icon": "no_name", "label": "everyone assumes someone else"}]),
        ("And so the shelf empties, the shop telephones, an urgent order "
         "goes out at a bad price, and everybody agrees it was unlucky.",
         "وهكذا يفرغ الرفّ، ويهاتف المحلّ، ويخرج طلب عاجل بسعر سيئ، ويتّفق "
         "الجميع أنه كان سوء حظ.",
         [{"at": "urgent", "icon": "rush", "label": "urgent order · bad price"}]),
        ("It was not unlucky. It was unowned.",
         "لم يكن سوء حظ. كان بلا مالك.",
         [{"at": "unowned", "icon": "delegate", "label": "unlucky → unowned"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[6], number="Reading 2",
    title="The shelf that tells the truth",
    titleAr="الرفّ الذي يقول الحقيقة",
    setting="Part 5 · why a full warehouse is not success, why stock is "
            "measured in days, and the one word that explains every empty "
            "shelf",
    settingAr="الجزء الخامس · لماذا المستودع المملوء ليس نجاحاً، ولماذا "
              "يُقاس المخزون بالأيام، والكلمة الواحدة التي تفسّر كل رفّ "
              "فارغ",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Why every tonne on a shelf is money already spent",
             "ar": "لماذا كل طنّ على رفّ مال أُنفق بالفعل",
             "icon": "cash_tight"},
            {"en": "Tonnes mean nothing; days mean everything",
             "ar": "الأطنان لا تعني شيئاً؛ والأيام تعني كل شيء",
             "icon": "schedule"},
            {"en": "The three costs of stock that just sits",
             "ar": "التكاليف الثلاث للمخزون الجالس", "icon": "frozen_proj"},
            {"en": "Rate of sale × lead time, plus a little",
             "ar": "معدّل البيع × زمن التوريد، زائداً قليلاً",
             "icon": "scale_fair"},
        ],
        "teaser": {
            "en": "Every company that ran out of cement last month called it "
                  "bad luck. This reading gives the real name for it, and "
                  "the name has nothing to do with luck.",
            "ar": "كل شركة نفد منها الإسمنت الشهر الماضي سمّت ذلك سوء حظ. "
                  "وهذه القراءة تعطي الاسم الحقيقي له، والاسم لا علاقة له "
                  "بالحظّ."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "weeks of cover",
             "def": "how long the stock on the shelf will last",
             "ar": "أسابيع التغطية",
             "arDef": "كم سيكفي المخزون على الرفّ", "icon": "schedule"},
            {"term": "fast-moving",
             "def": "goods that sell quickly and become money again",
             "ar": "سريع الحركة",
             "arDef": "بضاعة تُباع سريعاً فتعود مالاً", "icon": "growth_arrow"},
            {"term": "the lead time",
             "def": "how long a new order takes to arrive",
             "ar": "زمن التوريد",
             "arDef": "كم يستغرق الطلب الجديد ليصل", "icon": "two_clocks"},
            {"term": "the reorder level",
             "def": "the stock level at which somebody must order",
             "ar": "حدّ إعادة الطلب",
             "arDef": "مستوى المخزون الذي يجب عنده أن يطلب أحد",
             "icon": "block_rule"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Stock is money stopped halfway round a circle. Measure it in "
              "days, watch the slow lines hardest, set each level from the "
              "rate and the lead time — and write a name under every one of "
              "them.",
        "ar": "المخزون مال توقّف في منتصف دائرة. قِسه بالأيام، وراقب "
              "الخطوط البطيئة أشدّ المراقبة، وضع كل حدّ من المعدّل وزمن "
              "التوريد — واكتب اسماً تحت كل واحد منها.",
        "icon": "role_card"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why is a full warehouse not success?",
             "ar": "لماذا المستودع المملوء ليس نجاحاً؟"},
            {"en": "How do experienced companies measure stock, and why?",
             "ar": "كيف تقيس الشركات المحترفة المخزون، ولماذا؟"},
            {"en": "Why is slow-moving stock dangerous even in small "
                   "amounts?",
             "ar": "لماذا المخزون بطيء الحركة خطر ولو كان قليلاً؟"},
            {"en": "What is the worst stock of all, and why?",
             "ar": "ما أسوأ المخزون كلّه، ولماذا؟"},
            {"en": "How do you calculate a reorder level?",
             "ar": "كيف تحسب حدّ إعادة الطلب؟"},
            {"en": "What does the writer say is the real difficulty — and "
                   "why was it not “unlucky”?",
             "ar": "ما يقوله الكاتب إنه الصعوبة الحقيقية — ولماذا لم يكن "
                   "«سوء حظ»؟"},
        ],
    },
    discussion={
        "headline": "Over to you",
        "headlineAr": "والآن أنت",
        "en": "How many weeks of cover does your company hold? Is that too "
              "much or too little? And who owns the reorder level where you "
              "work?",
        "ar": "كم أسبوعاً من التغطية تحتفظ شركتك به؟ وهل هذا كثير أم قليل؟ "
              "ومن يملك حدّ إعادة الطلب في عملك؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6read2")
