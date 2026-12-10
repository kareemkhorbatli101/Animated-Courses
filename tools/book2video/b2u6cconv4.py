# -*- coding: utf-8 -*-
"""Unit 6 case pack, Conversation 4 — putting a holiday into the level."""
import common
import _u6spk as S

SPK = S.pair(("karim", S.KARIM_DEPOT), ("dana", S.DANA_DEPOT))

T = common.turns([
    ("karim", "Dana, the card worked. You ordered on the day the shelf "
              "showed eleven. That is exactly what we asked for, and the "
              "shops were still empty for eleven days.",
     "دانا، البطاقة عملت. طلبتِ في اليوم الذي أظهر الرفّ فيه أحد عشر. وذلك "
     "بالضبط ما طلبناه، ومع ذلك كانت المحال فارغة أحد عشر يوماً.",
     "concerned",
     [{"at": "worked", "icon": "role_card", "label": "the card worked"}]),
    ("dana", "Then the card is wrong, not the ordering.",
     "فالبطاقة خاطئة، لا الطلب.",
     "firm",
     [{"at": "wrong", "icon": "variance", "label": "the card, not the action"}]),
    ("karim", "The card is wrong. Read the line in their order confirmation. "
              "The works close for ten days at the holiday, and orders in "
              "the period are despatched on resumption.",
     "البطاقة خاطئة. اقرئي السطر في تأكيد طلبهم. تُغلق المصانع عشرة أيام في "
     "العيد، والطلبات في الفترة تُرسل عند استئناف العمل.",
     "serious",
     [{"at": "confirmation", "icon": "email_confirm", "label": "it was in writing"}]),
    ("dana", "Ten days. So six weeks was never six weeks.",
     "عشرة أيام. فستة أسابيع لم تكن ستة أسابيع قطّ.",
     "serious",
     [{"at": "Ten", "icon": "calendar_fri", "label": "ten days inside it"}]),
    ("karim", "It was six working weeks. We put a working number into a "
              "calendar sentence.",
     "كانت ستة أسابيع عمل. وضعنا رقم عمل في جملة تقويمية.",
     "neutral",
     [{"at": "calendar", "icon": "two_clocks",
       "label": "a working number, a calendar sentence"}]),
    ("dana", "How many closures are there in their year?",
     "كم إغلاقاً في سنتهم؟",
     "neutral",
     [{"at": "closures", "icon": "question", "label": "“how many?”"}]),
    ("karim", "Three that I can find. Ten days in the spring. Five days of "
              "maintenance in August. Two days at the end of December, when "
              "the loading bay is shut.",
     "ثلاثة أستطيع إيجادها. عشرة أيام في الربيع. وخمسة أيام صيانة في آب. "
     "ويومان في آخر كانون الأول، حين يُغلق رصيف التحميل.",
     "neutral",
     [{"at": "Three", "icon": "schedule", "label": "10 + 5 + 2 days"}]),
    ("dana", "Then the card needs three numbers, not one. Forty-two days "
             "calendar, ten days of known closure, fifty-two days effective. "
             "That is seven and a half weeks.",
     "فالبطاقة تحتاج ثلاثة أرقام، لا واحداً. اثنان وأربعون يوماً تقويمياً، "
     "وعشرة أيام إغلاق معروف، واثنان وخمسون يوماً فعّالاً. وهي سبعة أسابيع "
     "ونصف.",
     "decisive",
     [{"at": "three", "icon": "calendar2", "label": "42 + 10 = 52 days"}]),
    ("karim", "Which takes the level from sixteen tonnes to nineteen. You "
              "will be holding more cement than you want to.",
     "وهو ما يرفع الحدّ من ستة عشر طناً إلى تسعة عشر. وستحتفظين بإسمنت أكثر "
     "مما تريدين.",
     "neutral",
     [{"at": "nineteen", "icon": "cement", "label": "16 → 19 tonnes"}]),
    ("dana", "I will be holding three tonnes more cement than I want to. "
             "Maya paid nineteen per cent over our own cost for four hundred "
             "bags. Three tonnes is cheaper than that every time.",
     "سأحتفظ بثلاثة أطنان إسمنت أكثر مما أريد. ومايا دفعت تسعة عشر بالمئة "
     "فوق كلفتنا لأربعمئة كيس. وثلاثة أطنان أرخص من ذلك في كل مرة.",
     "firm",
     [{"at": "cheaper", "icon": "price_gap", "label": "3 t < 19% on 400 bags"}]),
    ("karim", "I will put the closure dates on the card and review them each "
              "quarter. They move.",
     "سأضع تواريخ الإغلاق على البطاقة وأراجعها كل ربع. فهي تتحرّك.",
     "decisive",
     [{"at": "quarter", "icon": "calendar_q", "label": "reviewed quarterly"}]),
    ("dana", "Put them where the next supervisor will see them. And write "
             "the sentence at the top: a lead time is a promise about "
             "working days, and a shelf empties on calendar days.",
     "ضعها حيث يراها المشرف القادم. واكتب الجملة في الأعلى: زمن التوريد وعدٌ "
     "عن أيام العمل، والرفّ يفرغ في أيام التقويم.",
     "warm",
     [{"at": "sentence", "icon": "handwritten", "label": "at the top of the card"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[6], number="Case Conversation 4",
    title="Putting a holiday into the level",
    titleAr="إدخال العيد في الحدّ",
    mode="inPerson",
    setting="Case pack · the depot office, the week the cement arrived three "
            "weeks late",
    settingAr="حزمة الحالات · مكتب المستودع، الأسبوع الذي وصل فيه الإسمنت "
              "متأخّراً ثلاثة أسابيع",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "She followed the card exactly — and it failed",
             "ar": "اتّبعت البطاقة بالضبط — وفشلت", "icon": "role_card"},
            {"en": "A working number in a calendar sentence",
             "ar": "رقم عمل في جملة تقويمية", "icon": "two_clocks"},
            {"en": "Three closures in the supplier's year",
             "ar": "ثلاثة إغلاقات في سنة المورّد", "icon": "schedule"},
            {"en": "Why three extra tonnes is the cheap answer",
             "ar": "لماذا ثلاثة أطنان إضافية هي الجواب الرخيص",
             "icon": "price_gap"},
        ],
        "teaser": {
            "en": "Nobody is blamed in this conversation, which is why it "
                  "gets anywhere. Listen to two people find a hidden "
                  "assumption, put a number on it, and decide who reviews "
                  "that number.",
            "ar": "لا يُلام أحد في هذه المحادثة، ولهذا تصل إلى شيء. فاستمع "
                  "لشخصين يجدان افتراضاً مخفيّاً، ويضعان عليه رقماً، "
                  "ويقرّران من يراجع ذلك الرقم."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Then the card is wrong, not the ordering.",
             "def": "put the fault in the figure, not the person",
             "ar": "فالبطاقة خاطئة، لا الطلب",
             "arDef": "ضع الخطأ في الرقم، لا في الشخص", "icon": "variance"},
            {"term": "It was six working weeks.",
             "def": "name the unit the other side meant",
             "ar": "كانت ستة أسابيع عمل",
             "arDef": "سمِّ الوحدة التي قصدها الطرف الآخر", "icon": "factory"},
            {"term": "We put a working number into a calendar sentence.",
             "def": "describe the mistake, not the culprit",
             "ar": "وضعنا رقم عمل في جملة تقويمية",
             "arDef": "صِف الخطأ، لا المخطئ", "icon": "two_clocks"},
            {"term": "The card needs three numbers, not one.",
             "def": "split a figure that was hiding something",
             "ar": "البطاقة تحتاج ثلاثة أرقام، لا واحداً",
             "arDef": "اقسم رقماً كان يخفي شيئاً", "icon": "calendar2"},
            {"term": "Three tonnes is cheaper than that every time.",
             "def": "compare the two costs out loud",
             "ar": "ثلاثة أطنان أرخص من ذلك في كل مرة",
             "arDef": "قارن الكلفتين بصوت عالٍ", "icon": "price_gap"},
            {"term": "Put them where the next supervisor will see them.",
             "def": "write for the person who comes after you",
             "ar": "ضعها حيث يراها المشرف القادم",
             "arDef": "اكتب لمن يأتي بعدك", "icon": "handwritten"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "When a rule is followed exactly and still fails, the figure "
              "inside it is wrong. Find the unit the other side was using, "
              "put the difference on the card as a number of its own, and "
              "say who reviews it and how often.",
        "ar": "حين تُتّبع قاعدة بالضبط وتفشل مع ذلك، فالرقم داخلها خاطئ. "
              "فاعثر على الوحدة التي كان يستخدمها الطرف الآخر، وضع الفرق "
              "على البطاقة كرقم خاص به، وقل من يراجعه وكم مرة.",
        "icon": "two_clocks"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why does Ms. Dana say the card is wrong rather than the "
                   "ordering?",
             "ar": "لماذا تقول السيدة دانا إنّ البطاقة خاطئة لا الطلب؟"},
            {"en": "What sentence in the order confirmation explains the "
                   "delay?",
             "ar": "أيّ جملة في تأكيد الطلب تفسّر التأخير؟"},
            {"en": "What does Karim mean by “a working number in a calendar "
                   "sentence”?",
             "ar": "ما يعنيه كريم بـ«رقم عمل في جملة تقويمية»؟"},
            {"en": "What three numbers does the card now carry?",
             "ar": "أيّ ثلاثة أرقام تحملها البطاقة الآن؟"},
            {"en": "Why is Ms. Dana content to hold three tonnes more than "
                   "she wants?",
             "ar": "لماذا ترضى السيدة دانا بالاحتفاظ بثلاثة أطنان أكثر مما "
                   "تريد؟"},
            {"en": "What does she want written at the top of the card?",
             "ar": "ماذا تريد أن يُكتب في أعلى البطاقة؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A followed a rule exactly and the rule failed. B wrote the "
              "rule. Neither may blame the other. Together they must find "
              "the hidden assumption, put a number on it, and agree who "
              "reviews that number and how often.",
        "ar": "أ اتّبع قاعدة بالضبط وفشلت القاعدة. وب كتب القاعدة. ولا يجوز "
              "لأيّ منهما لوم الآخر. وعليهما معاً أن يجدا الافتراض المخفيّ، "
              "ويضعا عليه رقماً، ويتّفقا من يراجع ذلك الرقم وكم مرة."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6cconv4")
