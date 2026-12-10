# -*- coding: utf-8 -*-
"""Unit 7, Conversation 1 — Part 3 D1: quoting a project customer."""
import common

SPK = {
    "bilal": {
        "name": "Eng. Bilal", "role": "site engineer, Maham",
        "roleAr": "مهندس موقع، مهام",
        "place": "the site office, Homs", "placeAr": "مكتب الموقع، حمص",
        "backdrop": "plant", "side": "left", "look": "bilal",
        "color": "#4fd1a5", "voice": "en-US-BrianNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "lina": {
        "name": "Lina", "role": "Financial Manager",
        "roleAr": "المديرة المالية",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "lina",
        "color": "#f28fb1", "voice": "en-GB-SoniaNeural", "rate": "-5%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
}

T = common.turns([
    ("bilal", "Lina, I need two hundred tonnes of five-millimetre coil for "
              "the Homs warehouse. Can you quote me?",
     "لينا، أحتاج مئتي طن من لفائف خمسة مليمترات لمستودع حمص. هل تستطيعين "
     "تسعيري؟",
     "neutral",
     [{"at": "hundred", "icon": "steel", "label": "200 t · 5 mm coil"}]),
    ("lina", "I can. Give me your dates and I will send it this afternoon.",
     "أستطيع. أعطني تواريخك وسأرسله بعد الظهر.",
     "warm",
     [{"at": "afternoon", "icon": "email_doc", "label": "sent this afternoon"}]),
    ("bilal", "I need it on site by the end of the month. Three questions. "
              "Is the price delivered, or do I collect from the depot?",
     "أحتاجه في الموقع بنهاية الشهر. ثلاثة أسئلة. هل السعر مُسلَّم، أم أستلم "
     "من المستودع؟",
     "neutral",
     [{"at": "Three", "icon": "lorry", "label": "delivered or collected?"}]),
    ("lina", "Delivered to Homs. Collection is cheaper, but you would need "
             "your own trucks.",
     "مُسلَّم إلى حمص. والاستلام أرخص، لكنك ستحتاج شاحناتك.",
     "neutral",
     [{"at": "cheaper", "icon": "price_gap",
       "label": "collection is cheaper · your trucks"}]),
    ("bilal", "Delivered. Second: can I pay in sixty days instead of thirty?",
     "مُسلَّم. والثاني: هل أستطيع الدفع في ستين يوماً بدل ثلاثين؟",
     "neutral",
     [{"at": "sixty", "icon": "credit_line", "label": "60 days, not 30"}]),
    ("lina", "On a first order, yes. After that we will look at it again "
             "together.",
     "على طلب أول، نعم. وبعدها سننظر فيه معاً مرة أخرى.",
     "firm",
     [{"at": "first", "icon": "approve", "label": "yes, on the first order"}]),
    ("bilal", "And third — I will probably need another fifty tonnes in "
              "March. Can you hold this price?",
     "والثالث — سأحتاج على الأرجح خمسين طناً أخرى في آذار. هل تستطيعين "
     "تثبيت هذا السعر؟",
     "neutral",
     [{"at": "March", "icon": "calendar2", "label": "+50 t in March?"}]),
    ("lina", "No. I am not going to promise a March price in November, "
             "because I do not know the exchange rate.",
     "لا. لن أوعد بسعر آذار في تشرين الثاني، لأنني لا أعرف سعر الصرف.",
     "firm",
     [{"at": "exchange", "icon": "exchange", "label": "the rate is unknown"}]),
    ("lina", "What I can promise is that you will get our best price on the "
             "day, and that we will keep fifty tonnes for you.",
     "وما أستطيع أن أوعد به أنك ستحصل على أفضل سعر لدينا في ذلك اليوم، "
     "وأننا سنحفظ لك خمسين طناً.",
     "warm",
     [{"at": "keep", "icon": "hold_back",
       "label": "best price on the day · 50 t reserved"}]),
    ("bilal", "That is honest. Put the fifty tonnes in writing and we have "
              "an agreement.",
     "هذا صادق. ضعي الخمسين طناً كتابةً ولدينا اتفاق.",
     "decisive",
     [{"at": "honest", "icon": "handshake", "label": "“that is honest”"}]),
    ("lina", "It will be in the quotation. Valid fourteen days.",
     "ستكون في عرض السعر. صالح أربعة عشر يوماً.",
     "firm",
     [{"at": "Valid", "icon": "due_date", "label": "valid 14 days"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[7], number="Conversation 1",
    title="Quoting a project customer",
    titleAr="تسعير عميل مشروع",
    mode="phone",
    setting="Part 3 · the site call · three questions, two yeses and one "
            "honest no",
    settingAr="الجزء الثالث · مكالمة الموقع · ثلاثة أسئلة، وموافقتان، ورفض "
              "صادق واحد",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Delivered or collected — and what each costs",
             "ar": "مُسلَّم أم مُستلَم — وكم يكلّف كلٌّ منهما", "icon": "lorry"},
            {"en": "Sixty days, and the limit on it",
             "ar": "ستون يوماً، والحدّ عليها", "icon": "credit_line"},
            {"en": "Why she will not promise a March price",
             "ar": "لماذا لن توعد بسعر آذار", "icon": "exchange"},
            {"en": "What she promises instead",
             "ar": "ما توعد به بدلاً من ذلك", "icon": "hold_back"},
        ],
        "teaser": {
            "en": "A customer asks three questions. Two get a yes. The "
                  "third gets a no, with a reason — and the customer says "
                  "it is the best answer of the call.",
            "ar": "عميل يسأل ثلاثة أسئلة. اثنان ينالان موافقة. والثالث ينال "
                  "رفضاً، بسبب — ويقول العميل إنه أفضل جواب في المكالمة."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Can you quote me?",
             "def": "ask for a written price",
             "ar": "هل تستطيع تسعيري؟", "arDef": "اطلب سعراً مكتوباً",
             "icon": "price_tag"},
            {"term": "Is the price delivered, or do I collect?",
             "def": "the question that changes the figure",
             "ar": "هل السعر مُسلَّم، أم أستلم؟",
             "arDef": "السؤال الذي يغيّر الرقم", "icon": "lorry"},
            {"term": "On a first order, yes.",
             "def": "say yes, and name the limit",
             "ar": "على طلب أول، نعم",
             "arDef": "قل نعم، وسمِّ الحدّ", "icon": "approve"},
            {"term": "I am not going to promise a March price in November.",
             "def": "refuse clearly, and give the reason",
             "ar": "لن أوعد بسعر آذار في تشرين الثاني",
             "arDef": "ارفض بوضوح، وأعطِ السبب", "icon": "no_edit"},
            {"term": "What I can promise is…",
             "def": "follow every no with something you can do",
             "ar": "وما أستطيع أن أوعد به…",
             "arDef": "اتبع كل رفض بشيء تستطيعه", "icon": "hold_back"},
            {"term": "Valid fourteen days.",
             "def": "every quotation needs an end date",
             "ar": "صالح أربعة عشر يوماً",
             "arDef": "كل عرض سعر يحتاج تاريخ انتهاء", "icon": "due_date"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Answer a project customer's questions in the order he asked "
              "them, say yes with its limit attached, and when you must "
              "refuse, give the reason and then say what you can do "
              "instead. Then put the whole thing in writing with a date on "
              "it.",
        "ar": "أجب أسئلة عميل المشروع بالترتيب الذي سألها، وقل نعم وحدّها "
              "معها، وحين يلزمك الرفض، أعطِ السبب ثم قل ما تستطيعه بدلاً "
              "منه. ثم ضع الأمر كله كتابةً وعليه تاريخ.",
        "icon": "handshake"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What does Eng. Bilal need, and for which site?",
             "ar": "ماذا يحتاج المهندس بلال، ولأيّ موقع؟"},
            {"en": "What are his three questions?",
             "ar": "ما أسئلته الثلاثة؟"},
            {"en": "What is the difference between delivered and collection?",
             "ar": "ما الفرق بين المُسلَّم والاستلام؟"},
            {"en": "What does Lina agree about payment, and with what limit?",
             "ar": "على ماذا توافق لينا في الدفع، وبأيّ حدّ؟"},
            {"en": "Why does she refuse to hold the March price?",
             "ar": "لماذا ترفض تثبيت سعر آذار؟"},
            {"en": "What two things does she promise instead?",
             "ar": "أيّ أمرين توعد بهما بدلاً من ذلك؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A is a customer with three questions about price, delivery "
              "and credit. B quotes, says yes to two with a limit, and "
              "refuses one honestly with a reason and an alternative. Then "
              "report the call to a colleague using “said”, “told” and "
              "“asked if”.",
        "ar": "أ عميل لديه ثلاثة أسئلة عن السعر والتسليم والأجل. وب يسعّر، "
              "ويوافق على اثنين بحدّ، ويرفض واحداً بصدق بسبب وبديل. ثم "
              "أبلغ المكالمة لزميل مستخدماً «said» و«told» و«asked if»."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u7conv1")
