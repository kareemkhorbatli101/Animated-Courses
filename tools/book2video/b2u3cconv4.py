# -*- coding: utf-8 -*-
"""Unit 3 case pack, Conversation 4 — the rate moved while we waited."""
import common

SPK = {
    "karim": {
        "name": "Karim", "role": "Finance & Accounts, Al-Hasan",
        "roleAr": "المالية والحسابات، الحسن",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "bank", "side": "left", "look": "mansour", "color": "#c98b5e",
        "voice": "en-US-GuyNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "lina": {
        "name": "Lina", "role": "Financial Manager, Al-Hasan",
        "roleAr": "المديرة المالية، الحسن",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "bank", "side": "right", "look": "lina", "color": "#f5b942",
        "voice": "en-GB-SoniaNeural", "rate": "-5%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
}

T = common.turns([
    ("karim", "Lina, I have run the Homs sale twice and I get four per cent "
              "both times. The sheet said nine.",
     "لينا، حسبت بيعة حمص مرتين وأحصل على أربعة بالمئة في المرتين. والورقة "
     "قالت تسعة.",
     "concerned",
     [{"at": "four", "icon": "variance", "label": "4% twice · the sheet said 9%"}]),
    ("lina", "Show me the two dates.",
     "أريني التاريخين.",
     "neutral",
     [{"at": "dates", "icon": "calendar2", "label": "show me the two dates"}]),
    ("karim", "Invoice 3 November. Payment arrived 31 December. Day "
              "fifty-eight — he was not even late.",
     "الفاتورة في الثالث من تشرين الثاني. والدفع وصل في الحادي والثلاثين من "
     "كانون الأول. اليوم الثامن والخمسون — ولم يكن متأخراً حتى.",
     "concerned",
     [{"at": "late", "icon": "paid", "label": "day 58, not late"}]),
    ("lina", "Then your four per cent is right and so was the nine. They are "
             "the same sale at two exchange rates.",
     "إذاً أربعتك بالمئة صحيحة والتسعة كانت صحيحة أيضاً. إنهما البيعة نفسها "
     "بسعري صرف.",
     "firm",
     [{"at": "rates", "icon": "exchange", "label": "one sale, two rates"}]),
    ("karim", "So we lost five per cent by being paid on time?",
     "إذاً خسرنا خمسة بالمئة لأننا قُبضنا في الوقت؟",
     "concerned",
     [{"at": "lost", "icon": "profit_loss", "label": "lost 5% by being paid on time?"}]),
    ("lina", "We lost five per cent by selling in pounds, buying in dollars, "
             "and lending him the difference for two months without charging "
             "for it.",
     "خسرنا خمسة بالمئة ببيعنا بالليرة وشرائنا بالدولار، وإقراضه الفرق شهرين "
     "دون أن نتقاضى عليه.",
     "firm",
     [{"at": "lending", "icon": "credit_line", "label": "we lent him the difference"}]),
    ("karim", "Nobody told me to put that on the sheet.",
     "لم يخبرني أحد أن أضع ذلك على الورقة.",
     "neutral",
     [{"at": "Nobody", "icon": "no_name", "label": "nobody told me to"}]),
    ("lina", "Nobody knew to. Put it on from today. One line: cost of credit, "
             "days times rate.",
     "لم يعرف أحد أن يفعل. ضعه من اليوم. سطر واحد: كلفة الأجل، الأيام في "
     "المعدّل.",
     "firm",
     [{"at": "line", "icon": "handwritten", "label": "cost of credit = days × rate"}]),
    ("karim", "And what do I do about the sales already out there at sixty "
              "days?",
     "وما أفعله بالبيعات الموجودة سلفاً بستين يوماً؟",
     "concerned",
     [{"at": "already", "icon": "log_list", "label": "the sales already out"}]),
    ("lina", "Nothing — they are agreed and we will honour them. But from the "
             "new card there are two prices, and if a customer wants sixty "
             "days he will see what sixty days costs.",
     "لا شيء — فهي متّفق عليها وسنحترمها. لكن من البطاقة الجديدة هناك سعران، "
     "وإن أراد زبون ستين يوماً فسيرى كم تكلّف الستون يوماً.",
     "firm",
     [{"at": "honour", "icon": "handshake", "label": "agreed — and honoured"}]),
    ("karim", "Maya will fight that.",
     "مايا ستقاوم ذلك.",
     "neutral",
     [{"at": "fight", "icon": "flag_alert", "label": "Maya will fight it"}]),
    ("lina", "She will. And when she has finished fighting she will use it, "
             "because she would rather argue about a number on a card than "
             "explain a margin that disappeared.",
     "ستقاوم. وحين تنتهي من المقاومة ستستخدمه، لأنها تفضّل الجدال في رقم على "
     "بطاقة على تفسير هامش اختفى.",
     "warm",
     [{"at": "disappeared", "icon": "role_card", "label": "a number beats a vanished margin"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[3], number="Case Conversation 4",
    title="The rate moved while we waited",
    titleAr="تحرّك السعر وهم ينتظرون",
    mode="inPerson",
    setting="Case pack · two correct answers to one sale, and a line that was "
            "never on the sheet",
    settingAr="حزمة الحالات · جوابان صحيحان لبيعة واحدة، وسطر لم يكن على "
              "الورقة قطّ",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Karim's two figures, and which one is right",
             "ar": "رقما كريم، وأيّهما صحيح", "icon": "variance"},
            {"en": "How Lina names the real cause",
             "ar": "كيف تسمّي لينا السبب الحقيقي", "icon": "credit_line"},
            {"en": "The one line she adds to the sheet",
             "ar": "السطر الوحيد الذي تضيفه للورقة", "icon": "handwritten"},
            {"en": "What happens to sales already agreed",
             "ar": "ما يحدث للبيعات المتّفق عليها سلفاً", "icon": "handshake"},
        ],
        "teaser": {
            "en": "Nine per cent and four per cent, same sale, no error. The "
                  "customer paid early and on time — and that was the "
                  "problem.",
            "ar": "تسعة بالمئة وأربعة، البيعة نفسها، ولا خطأ. دفع الزبون في "
                  "الوقت — وتلك كانت المشكلة."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "I have run it twice and I get the same answer.",
             "def": "report a result you have already checked",
             "ar": "حسبتها مرتين وأحصل على الجواب نفسه",
             "arDef": "أبلغ نتيجة تحققت منها سلفاً", "icon": "inspect"},
            {"term": "They are the same sale at two exchange rates.",
             "def": "both numbers true, one condition different",
             "ar": "إنهما البيعة نفسها بسعري صرف",
             "arDef": "الرقمان صحيحان، وشرط واحد مختلف", "icon": "exchange"},
            {"term": "Nobody knew to.",
             "def": "take the blame off the person in front of you",
             "ar": "لم يعرف أحد أن يفعل",
             "arDef": "ارفع اللوم عن من أمامك", "icon": "handshake"},
            {"term": "Cost of credit: days times rate.",
             "def": "a formula short enough to use",
             "ar": "كلفة الأجل: الأيام في المعدّل",
             "arDef": "صيغة قصيرة بما يكفي لاستخدامها", "icon": "credit_line"},
            {"term": "They are agreed and we will honour them.",
             "def": "a new rule does not reach back",
             "ar": "هي متّفق عليها وسنحترمها",
             "arDef": "القاعدة الجديدة لا تمتدّ للماضي", "icon": "contract"},
            {"term": "She would rather argue about a number on a card.",
             "def": "give people something concrete to fight",
             "ar": "تفضّل الجدال في رقم على بطاقة",
             "arDef": "أعطِ الناس شيئاً ملموساً ليقاوموه", "icon": "role_card"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "When two honest calculations disagree, look for the condition "
              "that changed between them. Here it was time — and time in two "
              "currencies has a price nobody had been charging.",
        "ar": "حين يختلف حسابان صادقان، فابحث عن الشرط الذي تغيّر بينهما. وهنا "
              "كان الزمن — والزمن بعملتين له سعر لم يكن أحد يتقاضاه.",
        "icon": "exchange"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What two figures does Karim have, and which is right?",
             "ar": "أي رقمين لدى كريم، وأيّهما صحيح؟"},
            {"en": "What are the two dates, and was the customer late?",
             "ar": "ما التاريخان، وهل كان الزبون متأخراً؟"},
            {"en": "How does Lina describe what actually caused the loss?",
             "ar": "كيف تصف لينا ما سبّب الخسارة فعلاً؟"},
            {"en": "What one line does she tell Karim to add from today?",
             "ar": "أي سطر واحد تطلب من كريم إضافته من اليوم؟"},
            {"en": "Why does Lina think Maya will use the new card in the "
                   "end?",
             "ar": "لماذا تظنّ لينا أن مايا ستستخدم البطاقة الجديدة في "
                   "النهاية؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A has found that a completed sale made far less than the sheet "
              "promised and suspects an error. B must explain that both "
              "numbers are correct, name the cause, and decide what changes "
              "and what is honoured as agreed.",
        "ar": "أ وجد أن بيعة منجزة ربحت أقل بكثير مما وعدت الورقة ويشكّ في "
              "خطأ. وب عليه تفسير أن الرقمين صحيحان، وتسمية السبب، وتحديد ما "
              "يتغيّر وما يُحترم كما اتُّفق."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3cconv4")
