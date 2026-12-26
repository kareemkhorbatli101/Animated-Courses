# -*- coding: utf-8 -*-
"""Case pack, Conversation 5 — two correct figures for the same thing.

Karim and Rami are face to face at Karim's desk: mode 'inPerson',
one backdrop, one place.
"""
import common

SPK = {
    "karim": {
        "name": "Karim", "role": "Finance & Accounts",
        "roleAr": "المالية والحسابات",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "left", "look": "omar", "color": "#2bb3a3",
        "voice": "en-US-EricNeural", "rate": "-6%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "rami", "color": "#6c8cff",
        "voice": "en-GB-ThomasNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("karim", "Rami, I need one number agreed before I close. How many orders "
     "have we placed with NorthBridge this year?",
     "رامي، أحتاج رقماً واحداً متّفقاً عليه قبل أن أُقفل. كم طلباً قدّمنا "
     "لنورثبريدج هذا العام؟",
     "neutral", [{"at": "close", "icon": "books_close", "label": "before I close the year"}]),
    ("rami", "Eleven.",
     "أحد عشر.",
     "neutral", [{"at": "Eleven", "icon": "po", "label": "eleven"}]),
    ("karim", "Finance has nine. Ms. Chen also had nine when you spoke to her in "
     "January.",
     "المالية لديها تسعة. والسيدة تشن أيضاً كان لديها تسعة حين تحدثت إليها في "
     "كانون الثاني.",
     "concerned", [{"at": "nine", "icon": "variance", "label": "finance has nine"}]),
    ("rami", "Nine have shipped. Eleven have been placed. Two are still open.",
     "شُحن تسعة. وقُدّم أحد عشر. واثنان لا يزالان مفتوحين.",
     "firm", [{"at": "placed", "icon": "two_docs", "label": "placed 11 · shipped 9"}]),
    ("karim", "Then we are both right, and the year has two different totals, "
     "which is worse than one of us being wrong.",
     "إذاً كلانا على حق، وللعام مجموعان مختلفان، وهذا أسوأ من أن يكون أحدنا "
     "مخطئاً.",
     "concerned", [{"at": "worse", "icon": "net_balance", "label": "both right · two totals"}]),
    ("rami", "Why worse?",
     "لماذا أسوأ؟",
     "surprised", [{"at": "worse", "icon": "question", "label": "why worse?"}]),
    ("karim", "Because next year somebody will compare my nine with your eleven "
     "and conclude that orders fell, when they did not. A wrong number gets "
     "corrected. Two true numbers argue forever.",
     "لأن أحداً في العام القادم سيقارن تسعتي بأحد عشرك ويستنتج أن الطلبات "
     "انخفضت، وهي لم تنخفض. الرقم الخاطئ يُصحَّح. أما رقمان صحيحان فيتنازعان "
     "إلى الأبد.",
     "firm", [{"at": "forever", "icon": "duplicate", "label": "two true numbers argue"}]),
    ("rami", "So which do you want?",
     "فأيّهما تريد؟",
     "neutral", [{"at": "which", "icon": "split", "label": "which one?"}]),
    ("karim", "I want both, with names on them. Orders placed: eleven. Orders "
     "received: nine. Never the word “orders” on its own again, in any report, "
     "from either of us.",
     "أريدهما كليهما باسمين. طلبات مقدَّمة: أحد عشر. طلبات مستلَمة: تسعة. ولا "
     "كلمة «طلبات» وحدها مرة أخرى، في أي تقرير، من أي منا.",
     "firm", [{"at": "both", "icon": "suffix_tag", "label": "both, with names"}]),
    ("rami", "Agreed. And at the review?",
     "اتفقنا. وفي المراجعة؟",
     "neutral", [{"at": "review", "icon": "meeting_table", "label": "and at the review?"}]),
    ("karim", "At the review you say both, in that order, every year. It takes "
     "four extra words and it will save somebody an argument in 2027.",
     "في المراجعة تقول كليهما بهذا الترتيب كل عام. يستغرق أربع كلمات إضافية "
     "ويوفّر على أحدهم جدالاً في عام 2027.",
     "warm", [{"at": "four", "icon": "clock_fast", "label": "four extra words"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[1], number="Case Conversation 5",
    mode="inPerson",
    title="Your eleven and my nine",
    titleAr="أحد عشرك وتسعتي",
    setting="Karim’s desk, closing the year · two correct figures for one thing, "
            "and the name each of them needs",
    settingAr="مكتب كريم عند إقفال العام · رقمان صحيحان لشيء واحد، والاسم الذي "
              "يحتاجه كل منهما",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "Why the two figures are different",
             "ar": "لماذا يختلف الرقمان", "icon": "variance"},
            {"en": "Why two true numbers are worse than one wrong one",
             "ar": "لماذا رقمان صحيحان أسوأ من رقم خاطئ", "icon": "duplicate"},
            {"en": "The two names Karim gives the figures",
             "ar": "الاسمان اللذان يعطيهما كريم للرقمين", "icon": "suffix_tag"},
            {"en": "The word Karim wants banned",
             "ar": "الكلمة التي يريد كريم منعها", "icon": "block_rule"},
        ],
        "teaser": {
            "en": "Neither of them is wrong, and that is the problem. A wrong "
                  "number gets corrected once; two true ones argue every year.",
            "ar": "لا أحد منهما مخطئ، وتلك هي المشكلة. الرقم الخاطئ يُصحَّح مرة، "
                  "أما الصحيحان فيتنازعان كل عام."},
    },
    vocab={
        "headline": "Five words before you listen",
        "headlineAr": "خمس كلمات قبل الاستماع",
        "items": [
            {"term": "to close the year",
             "def": "to finish the yearly accounts",
             "ar": "يُقفل العام", "arDef": "ينهي حسابات السنة", "icon": "books_close"},
            {"term": "a total", "def": "the final number when you add up",
             "ar": "مجموع", "arDef": "الرقم النهائي عند الجمع", "icon": "net_balance"},
            {"term": "to conclude", "def": "to decide after looking at facts",
             "ar": "يستنتج", "arDef": "يقرر بعد النظر في الوقائع", "icon": "inspect"},
            {"term": "an order placed", "def": "an order you have sent out",
             "ar": "طلب مقدَّم", "arDef": "طلب أرسلته", "icon": "po"},
            {"term": "an order received", "def": "an order that has arrived",
             "ar": "طلب مستلَم", "arDef": "طلب قد وصل", "icon": "stamp_ok"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "Do not argue about which figure is right. Name both of them, and "
              "the argument cannot happen again.",
        "ar": "لا تتنازع في أي الرقمين صحيح. سمِّ كليهما، فلا يمكن أن يتكرر "
              "النزاع.",
        "icon": "suffix_tag"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why do Karim and Rami have different totals?",
             "ar": "لماذا لدى كريم ورامي مجموعان مختلفان؟"},
            {"en": "Why does Karim say two true numbers are worse than one wrong "
                   "one?",
             "ar": "لماذا يقول كريم إن رقمين صحيحين أسوأ من رقم خاطئ؟"},
            {"en": "What does Karim want reported instead?",
             "ar": "ما الذي يريد كريم الإبلاغ عنه بدلاً من ذلك؟"},
            {"en": "What word does he want to ban, and why?",
             "ar": "أي كلمة يريد منعها، ولماذا؟"},
            {"en": "What does Rami agree to do at future reviews?",
             "ar": "بماذا يتعهّد رامي في المراجعات القادمة؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Name a figure in your own work that two departments count "
              "differently. What would you call each version?",
        "ar": "اذكر رقماً في عملك يعدّه قسمان بطريقتين مختلفتين. بماذا تسمّي كل "
              "نسخة منه؟"},
)

if __name__ == "__main__":
    common.write(common.at90(LESSON), "b2u1cconv5")
