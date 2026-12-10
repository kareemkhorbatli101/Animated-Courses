# -*- coding: utf-8 -*-
"""Unit 3, Part 3 Dialogue 2 — setting the shelf price (in person, Damascus)."""
import common

SPK = {
    "lina": {
        "name": "Lina", "role": "Financial Manager, Al-Hasan",
        "roleAr": "المديرة المالية، الحسن",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "left", "look": "lina", "color": "#6c8cff",
        "voice": "en-GB-SoniaNeural", "rate": "-5%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
    "maya": {
        "name": "Ms. Maya", "role": "Sales Manager, Alten IL",
        "roleAr": "مديرة المبيعات، ألتن إي إل",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "maya", "color": "#f5b942",
        "voice": "en-US-AriaNeural", "rate": "-5%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
}

T = common.turns([
    ("lina", "Maya, the landed cost will be about 712 dollars a tonne. What "
             "can the market take?",
     "مايا، الكلفة الواصلة ستكون نحو سبعمئة واثني عشر دولاراً للطن. فما يحتمله "
     "السوق؟",
     "neutral",
     [{"at": "712", "icon": "crate", "label": "landed cost $712/t"}]),
    ("maya", "Builders are careful this year. If we go above the Homs yard, "
             "they will walk.",
     "البنّاؤون حذرون هذا العام. وإن تجاوزنا ساحة حمص، فسيرحلون.",
     "concerned",
     [{"at": "walk", "icon": "door_open", "label": "above Homs → they walk"}]),
    ("lina", "What is the Homs yard charging?",
     "وكم تتقاضى ساحة حمص؟",
     "neutral",
     [{"at": "charging", "icon": "price_tag", "label": "what is Homs charging?"}]),
    ("maya", "A little under ours, but their steel is thinner. Mine is five "
             "millimetre.",
     "أقل قليلاً من سعرنا، لكن حديدهم أرقّ. وحديدي خمسة ميليمترات.",
     "firm",
     [{"at": "thinner", "icon": "inspect", "label": "theirs is thinner · ours 5 mm"}]),
    ("lina", "So we can hold a higher price if we explain the difference.",
     "إذاً نستطيع تثبيت سعر أعلى إن فسّرنا الفرق.",
     "warm",
     [{"at": "explain", "icon": "scale_fair", "label": "hold the price — if we explain"}]),
    ("maya", "Only if the salesman explains it. If he just says a number, we "
             "lose.",
     "فقط إن فسّره البائع. وإن قال رقماً فقط، خسرنا.",
     "firm",
     [{"at": "number", "icon": "no_name", "label": "a number alone loses"}]),
    ("lina", "Then I will put the specification on the price card. Will that "
             "help?",
     "إذاً سأضع المواصفة على بطاقة السعر. فهل يساعد ذلك؟",
     "neutral",
     [{"at": "specification", "icon": "role_card", "label": "spec on the price card"}]),
    ("maya", "It will. And Lina — don't change the price again until the "
             "winter.",
     "سيساعد. ويا لينا — لا تغيّري السعر مرة أخرى حتى الشتاء.",
     "firm",
     [{"at": "winter", "icon": "freeze", "label": "no change until the winter"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[3], number="Conversation 2",
    title="Setting the shelf price",
    titleAr="تحديد سعر الرفّ",
    mode="inPerson",
    setting="Part 3, Dialogue 2 · the Syrian market · a landed cost of $712, a "
            "competitor who is cheaper and thinner, and a price that only "
            "holds if somebody explains it",
    settingAr="الجزء الثالث، الحوار الثاني · السوق السورية · كلفة واصلة "
              "سبعمئة واثنا عشر دولاراً، ومنافس أرخص وأرقّ، وسعر لا يثبت إلا "
              "إن فسّره أحد",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "The landed cost Lina starts from",
             "ar": "الكلفة الواصلة التي تبدأ منها لينا", "icon": "crate"},
            {"en": "What builders will do if the price goes too high",
             "ar": "ما سيفعله البنّاؤون إن ارتفع السعر كثيراً", "icon": "door_open"},
            {"en": "Why Al-Hasan can charge more than the Homs yard",
             "ar": "لماذا تستطيع الحسن أن تتقاضى أكثر من ساحة حمص", "icon": "inspect"},
            {"en": "The one thing Maya asks Lina not to do",
             "ar": "الشيء الوحيد الذي تطلب مايا من لينا ألا تفعله", "icon": "freeze"},
        ],
        "teaser": {
            "en": "A higher price is defensible — but only if the salesman "
                  "says why. A number on its own always loses.",
            "ar": "السعر الأعلى قابل للدفاع — لكن فقط إن قال البائع لماذا. "
                  "فالرقم وحده يخسر دائماً."},
    },
    vocab={
        "headline": "Five phrases to borrow",
        "headlineAr": "خمس عبارات لتستعيرها",
        "items": [
            {"term": "What can the market take?",
             "def": "how high can we price before buyers leave",
             "ar": "ما يحتمله السوق؟",
             "arDef": "إلى أي حد نرفع السعر قبل أن يرحل المشترون",
             "icon": "scale_fair"},
            {"term": "they will walk",
             "def": "they will go to a competitor",
             "ar": "سيرحلون", "arDef": "سيذهبون إلى منافس", "icon": "door_open"},
            {"term": "a little under ours",
             "def": "slightly cheaper than our price",
             "ar": "أقل قليلاً من سعرنا", "arDef": "أرخص قليلاً من سعرنا",
             "icon": "price_gap"},
            {"term": "to hold a price",
             "def": "to keep it and not reduce it",
             "ar": "يثبّت سعراً", "arDef": "يحفظه ولا يخفّضه", "icon": "freeze"},
            {"term": "the specification",
             "def": "the exact measurements and quality of the goods",
             "ar": "المواصفة", "arDef": "القياسات والجودة الدقيقة للبضاعة",
             "icon": "role_card"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "You can be dearer than a competitor if you can say why in one "
              "sentence. Put the reason where the customer sees it — on the "
              "card, not in the salesman's memory.",
        "ar": "يمكنك أن تكون أغلى من منافس إن استطعت قول السبب في جملة واحدة. "
              "ضع السبب حيث يراه الزبون — على البطاقة، لا في ذاكرة البائع.",
        "icon": "role_card"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What is the landed cost, and what does Lina want to know?",
             "ar": "ما الكلفة الواصلة، وما تريد لينا معرفته؟"},
            {"en": "What will builders do if the price goes above the Homs "
                   "yard?",
             "ar": "ما سيفعله البنّاؤون إن تجاوز السعر ساحة حمص؟"},
            {"en": "Why can Al-Hasan hold a higher price than the Homs yard?",
             "ar": "لماذا تستطيع الحسن تثبيت سعر أعلى من ساحة حمص؟"},
            {"en": "What does Ms. Maya ask Lina not to do?",
             "ar": "ما تطلب السيدة مايا من لينا ألا تفعله؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Name one thing your company sells that is dearer than a "
              "competitor's. Can you say why in one sentence a customer would "
              "accept?",
        "ar": "اذكر شيئاً تبيعه شركتك أغلى من منافس. هل تستطيع قول السبب في "
              "جملة واحدة يقبلها الزبون؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3conv2")
