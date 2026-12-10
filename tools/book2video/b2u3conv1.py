# -*- coding: utf-8 -*-
"""Unit 3, Part 3 Dialogue 1 — arguing about the discount (phone, import desk)."""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "the import desk, Damascus", "placeAr": "مكتب الاستيراد، دمشق",
        "backdrop": "damascus", "side": "left", "look": "rami", "color": "#6c8cff",
        "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "delgado": {
        "name": "Mr. Delgado", "role": "Westgate Metals",
        "roleAr": "ويستغيت ميتالز",
        "place": "Westgate Metals, abroad", "placeAr": "ويستغيت ميتالز، الخارج",
        "backdrop": "port", "side": "right", "look": "delgado", "color": "#f5b942",
        "voice": "en-GB-ThomasNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("rami", "Mr. Delgado, thank you for the offer. The price is reasonable. "
             "The quantity is my problem.",
     "سيد دلغادو، شكراً على العرض. السعر معقول. والكمية هي مشكلتي.",
     "warm",
     [{"at": "quantity", "icon": "crate", "label": "not the price — the quantity"}]),
    ("delgado", "Two thousand tonnes is where the discount starts. That is our "
                "policy.",
     "الخصم يبدأ عند ألفي طن. تلك سياستنا.",
     "firm",
     [{"at": "policy", "icon": "block_rule", "label": "2,000 t · our policy"}]),
    ("rami", "I understand. But our depot is half full. If we take 2,000, the "
             "steel will sit there until spring.",
     "أتفهّم. لكن مستودعنا نصف ممتلئ. وإن أخذنا ألفين، فسيبقى الحديد هناك حتى "
     "الربيع.",
     "concerned",
     [{"at": "spring", "icon": "frozen_proj", "label": "it will sit until spring"}]),
    ("delgado", "Then take 500 at the full price.",
     "إذاً خذوا خمسمئة بالسعر الكامل.",
     "firm",
     [{"at": "full", "icon": "price_tag", "label": "500 t at full price"}]),
    ("rami", "Let me put something to you. If we take 1,200 tonnes, will you "
             "give us five per cent?",
     "دعني أطرح عليك شيئاً. إن أخذنا ألفاً ومئتي طن، فهل تعطينا خمسة بالمئة؟",
     "firm",
     [{"at": "1,200", "icon": "scale_fair", "label": "1,200 t → 5%?"}]),
    ("delgado", "Twelve hundred is not two thousand, Rami.",
     "ألف ومئتان ليست ألفين يا رامي.",
     "firm",
     [{"at": "not", "icon": "variance", "label": "1,200 ≠ 2,000"}]),
    ("rami", "No. But 1,200 is more than double the 500 you offered, and we "
             "will confirm this week.",
     "لا. لكن ألفاً ومئتين أكثر من ضعف الخمسمئة التي عرضتها، وسنؤكّد هذا "
     "الأسبوع.",
     "firm",
     [{"at": "double", "icon": "growth_arrow", "label": "more than double · confirm this week"}]),
    ("delgado", "Hm. If you confirm before Friday, I can do five per cent on "
                "1,200. After Friday, the offer goes back to 640.",
     "همم. إن أكّدتم قبل الجمعة، فأستطيع خمسة بالمئة على ألف ومئتين. وبعد "
     "الجمعة يعود العرض إلى ستمئة وأربعين.",
     "neutral",
     [{"at": "Friday", "icon": "calendar_fri", "label": "before Friday → 5%"}]),
    ("rami", "And will the price hold for sixty days?",
     "وهل يثبت السعر ستين يوماً؟",
     "concerned",
     [{"at": "hold", "icon": "two_clocks", "label": "will it hold?"}]),
    ("delgado", "It will hold until the end of November, unless the steel "
                "market moves more than three per cent.",
     "سيثبت حتى نهاية تشرين الثاني، إلا إذا تحرّك سوق الحديد أكثر من ثلاثة "
     "بالمئة.",
     "neutral",
     [{"at": "unless", "icon": "flag_alert", "label": "unless the market moves >3%"}]),
    ("rami", "That is fair. I will send you our confirmation as soon as Mr. "
             "Tarek signs.",
     "هذا منصف. سأرسل تأكيدنا حالما يوقّع السيد طارق.",
     "warm",
     [{"at": "soon", "icon": "email_confirm", "label": "as soon as Mr. Tarek signs"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[3], number="Conversation 1",
    title="Arguing about the discount",
    titleAr="الجدال حول الخصم",
    mode="phone",
    setting="Part 3, Dialogue 1 · the import desk · a counter-offer of 1,200 "
            "tonnes, a Friday deadline, and a price that holds unless the "
            "market moves",
    settingAr="الجزء الثالث، الحوار الأول · مكتب الاستيراد · عرض مقابل بألف "
              "ومئتي طن، وموعد الجمعة، وسعر يثبت إلا إذا تحرّك السوق",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What Rami says is NOT the problem",
             "ar": "ما يقول رامي إنه ليس المشكلة", "icon": "price_tag"},
            {"en": "The counter-offer, and the reason he gives for it",
             "ar": "العرض المقابل، والسبب الذي يعطيه له", "icon": "scale_fair"},
            {"en": "Two conditions attached to the five per cent",
             "ar": "شرطان مرتبطان بالخمسة بالمئة", "icon": "calendar_fri"},
            {"en": "How long the price holds, and what could break it",
             "ar": "كم يثبت السعر، وما قد يكسره", "icon": "flag_alert"},
        ],
        "teaser": {
            "en": "Rami cannot take two thousand tonnes and cannot pay full "
                  "price for five hundred. So he invents a third number.",
            "ar": "لا يستطيع رامي أخذ ألفي طن ولا دفع السعر الكامل لخمسمئة. "
                  "فيخترع رقماً ثالثاً."},
    },
    vocab={
        "headline": "Five phrases to borrow",
        "headlineAr": "خمس عبارات لتستعيرها",
        "items": [
            {"term": "The price is reasonable; the quantity is my problem.",
             "def": "agree with one thing, name the other",
             "ar": "السعر معقول، والكمية مشكلتي",
             "arDef": "وافق على شيء وسمّ الآخر", "icon": "scale_fair"},
            {"term": "Let me put something to you.",
             "def": "a polite way to open a counter-offer",
             "ar": "دعني أطرح عليك شيئاً",
             "arDef": "طريقة مهذبة لبدء عرض مقابل", "icon": "handshake"},
            {"term": "If we take 1,200, will you give us five per cent?",
             "def": "a conditional question asking for a discount",
             "ar": "إن أخذنا ألفاً ومئتين، فهل تعطينا خمسة بالمئة؟",
             "arDef": "سؤال شرطي يطلب خصماً", "icon": "price_gap"},
            {"term": "Will the price hold for sixty days?",
             "def": "ask how long an offer is good",
             "ar": "هل يثبت السعر ستين يوماً؟",
             "arDef": "اسأل كم يبقى العرض سارياً", "icon": "two_clocks"},
            {"term": "as soon as Mr. Tarek signs",
             "def": "a time clause — not “when maybe”",
             "ar": "حالما يوقّع السيد طارق",
             "arDef": "عبارة زمنية — لا «حين ربما»", "icon": "email_confirm"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "When you cannot meet the condition, do not just say no. Offer a "
              "number of your own and give the seller something back — Rami "
              "gives a date.",
        "ar": "حين لا تستطيع تحقيق الشرط، لا تقل لا فقط. بل اعرض رقماً من عندك "
              "وأعطِ البائع شيئاً بالمقابل — رامي يعطي تاريخاً.",
        "icon": "handshake"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why can't Bashak take 2,000 tonnes?",
             "ar": "لماذا لا تستطيع بشاك أخذ ألفي طن؟"},
            {"en": "What does Rami offer instead, and what does he ask for?",
             "ar": "ما يعرضه رامي بدلاً من ذلك، وما يطلبه؟"},
            {"en": "What two conditions does Mr. Delgado attach to the five "
                   "per cent?",
             "ar": "أي شرطين يربطهما السيد دلغادو بالخمسة بالمئة؟"},
            {"en": "Until when will the price hold, and what could change it?",
             "ar": "حتى متى يثبت السعر، وما قد يغيّره؟"},
            {"en": "When will Rami send the confirmation?",
             "ar": "متى سيرسل رامي التأكيد؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Make a conditional offer of your own: “If we ____, will you "
              "____?” Then attach a deadline to it, as Mr. Delgado does.",
        "ar": "اصنع عرضاً شرطياً من عندك: «إن ____ فهل ____؟» ثم اربط به موعداً "
              "نهائياً كما يفعل السيد دلغادو."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3conv1")
