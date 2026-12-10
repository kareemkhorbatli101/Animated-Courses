# -*- coding: utf-8 -*-
"""Unit 6, Conversation 2 — Part 3 D2: the stock count."""
import common

PLACE = "the depot office, outside Damascus"
PLACE_AR = "مكتب المستودع، خارج دمشق"

SPK = {
    "karim": {
        "name": "Karim", "role": "Finance, Al-Hasan Holding Group",
        "roleAr": "المالية، مجموعة الحسن القابضة",
        "place": PLACE, "placeAr": PLACE_AR,
        "backdrop": "plant", "side": "left", "look": "mansour",
        "color": "#6c8cff", "voice": "en-US-GuyNeural", "rate": "-6%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "dana": {
        "name": "Ms. Dana", "role": "Depot Supervisor, Chemco",
        "roleAr": "مشرفة المستودع، كيمكو",
        "place": PLACE, "placeAr": PLACE_AR,
        "backdrop": "plant", "side": "right", "look": "huda",
        "color": "#4fd1a5", "voice": "en-GB-SoniaNeural", "rate": "-6%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
}

T = common.turns([
    ("karim", "Dana, I have your count. Six thousand four hundred tonnes of "
              "steel.",
     "دانا، لديّ جردك. ستة آلاف وأربعمئة طن من الحديد.",
     "neutral",
     [{"at": "thousand", "icon": "steel", "label": "6,400 tonnes of steel"}]),
    ("dana", "That is what is on the shelves, yes.",
     "ذلك ما على الرفوف، نعم.",
     "neutral",
     [{"at": "shelves", "icon": "ledger", "label": "what the shelves hold"}]),
    ("karim", "At the rate which we sold last quarter, that is four months.",
     "بالمعدّل الذي بعنا به الربع الماضي، تلك أربعة أشهر.",
     "serious",
     [{"at": "months", "icon": "calendar2", "label": "four months of cover"}]),
    ("dana", "And the cement is eleven tonnes, which is nine days.",
     "والإسمنت أحد عشر طناً، وهي تسعة أيام.",
     "concerned",
     [{"at": "eleven", "icon": "cement", "label": "11 t · nine days"}]),
    ("karim", "Nine days. Maya's shops will be empty again before the new "
              "order lands.",
     "تسعة أيام. محال مايا ستفرغ مرة أخرى قبل أن يحلّ الطلب الجديد.",
     "concerned",
     [{"at": "shops", "icon": "shop", "label": "empty before the order lands"}]),
    ("dana", "Then give me a reorder level for cement and I will watch it. "
             "At the moment nobody owns that number.",
     "فأعطني حدّ إعادة الطلب للإسمنت وسأراقبه. فالآن لا أحد يملك ذلك الرقم.",
     "firm",
     [{"at": "nobody", "icon": "no_name", "label": "nobody owns the number"}]),
    ("karim", "What would you set?",
     "ماذا كنتِ ستضعين؟",
     "neutral",
     [{"at": "What", "icon": "question", "label": "“what would you set?”"}]),
    ("dana", "Six weeks of cover. When we fall to six weeks, somebody orders "
             "— not when the shop telephones.",
     "ستة أسابيع من التغطية. فحين نهبط إلى ستة أسابيع، يطلب أحدهم — لا حين "
     "يهاتف المحلّ.",
     "decisive",
     [{"at": "Six", "icon": "block_rule",
       "label": "six weeks · the level orders, not the phone"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[6], number="Conversation 2",
    title="The stock count",
    titleAr="جرد المخزون",
    mode="inPerson",
    setting="Part 3 · four months of one thing and nine days of another, "
            "and a number that belongs to nobody",
    settingAr="الجزء الثالث · أربعة أشهر من شيء وتسعة أيام من آخر، ورقم لا "
              "يملكه أحد",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Tonnes turned into months",
             "ar": "أطنان تُحوَّل إلى أشهر", "icon": "calendar2"},
            {"en": "Nine days of cement, and what that means for the shops",
             "ar": "تسعة أيام من الإسمنت، وما يعنيه ذلك للمحال",
             "icon": "cement"},
            {"en": "Why a reorder level needs an owner",
             "ar": "لماذا يحتاج حدّ إعادة الطلب مالكاً", "icon": "role_card"},
            {"en": "What should trigger an order — and what should not",
             "ar": "ما يجب أن يُطلق الطلب — وما لا يجب", "icon": "block_rule"},
        ],
        "teaser": {
            "en": "Six thousand four hundred tonnes sounds like a good year. "
                  "Eleven tonnes sounds small. Listen to what happens when "
                  "somebody turns both numbers into days.",
            "ar": "ستة آلاف وأربعمئة طن تبدو سنةً جيدة. وأحد عشر طناً تبدو "
                  "قليلة. فاستمع ما يحدث حين يحوّل أحدهم الرقمين إلى أيام."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "I have your count.",
             "def": "the figure the shelves actually show",
             "ar": "لديّ جردك",
             "arDef": "الرقم الذي تظهره الرفوف فعلاً", "icon": "ledger"},
            {"term": "At the rate which we sold last quarter",
             "def": "turn a quantity into time",
             "ar": "بالمعدّل الذي بعنا به الربع الماضي",
             "arDef": "حوّل الكمية إلى وقت", "icon": "calendar_q"},
            {"term": "eleven tonnes, which is nine days",
             "def": "say the days, and the room sits up",
             "ar": "أحد عشر طناً، وهي تسعة أيام",
             "arDef": "قل الأيام، فتنتبه الغرفة", "icon": "cement"},
            {"term": "Nobody owns that number.",
             "def": "the real reason a level fails",
             "ar": "لا أحد يملك ذلك الرقم",
             "arDef": "السبب الحقيقي لفشل الحدّ", "icon": "no_name"},
            {"term": "six weeks of cover",
             "def": "stock measured in time, not tonnes",
             "ar": "ستة أسابيع من التغطية",
             "arDef": "مخزون يُقاس بالوقت لا بالأطنان", "icon": "schedule"},
            {"term": "not when the shop telephones",
             "def": "a level orders; a complaint is too late",
             "ar": "لا حين يهاتف المحلّ",
             "arDef": "الحدّ يطلب؛ والشكوى متأخّرة", "icon": "phone_call"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "A quantity on a shelf tells you nothing. The same quantity "
              "divided by the rate of sale tells you everything — and the "
              "level you set from it is only real once it has a name "
              "underneath it.",
        "ar": "الكمية على الرفّ لا تقول لك شيئاً. وتلك الكمية نفسها مقسومةً "
              "على معدّل البيع تقول لك كل شيء — والحدّ الذي تضعه منها لا "
              "يصير حقيقياً إلا باسم تحته.",
        "icon": "role_card"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "How much steel is in the depot, and how many months is "
                   "that?",
             "ar": "كم حديداً في المستودع، وكم شهراً هذا؟"},
            {"en": "How much cement is there, and how long will it last?",
             "ar": "كم إسمنتاً هناك، وكم سيكفي؟"},
            {"en": "What does Ms. Dana ask Karim for, and why?",
             "ar": "ماذا تطلب السيدة دانا من كريم، ولماذا؟"},
            {"en": "What reorder level does she suggest, and what should "
                   "trigger an order?",
             "ar": "أيّ حدّ إعادة طلب تقترحه، وما يجب أن يُطلق الطلب؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A brings a stock count in tonnes. B must turn each line into "
              "weeks of cover and say which line is the emergency. Then "
              "agree who owns each reorder level, by name.",
        "ar": "أ يأتي بجرد مخزون بالأطنان. وعلى ب أن يحوّل كل سطر إلى "
              "أسابيع تغطية ويقول أيّ سطر هو الطارئ. ثم اتّفقا من يملك كل "
              "حدّ إعادة طلب، بالاسم."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6conv2")
