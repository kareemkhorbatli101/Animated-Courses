# -*- coding: utf-8 -*-
"""Unit 6, Conversation 1 — Part 3 D1: below specification."""
import common

SPK = {
    "dana": {
        "name": "Ms. Dana", "role": "Depot Supervisor, Chemco",
        "roleAr": "مشرفة المستودع، كيمكو",
        "place": "the depot, outside Damascus",
        "placeAr": "المستودع، خارج دمشق",
        "backdrop": "plant", "side": "left", "look": "huda",
        "color": "#4fd1a5", "voice": "en-GB-SoniaNeural", "rate": "-6%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "the import desk, Damascus",
        "placeAr": "مكتب الاستيراد، دمشق",
        "backdrop": "damascus", "side": "right", "look": "rami",
        "color": "#6c8cff", "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("dana", "Rami, two things. Container seventeen is one coil short — "
             "eleven, not twelve. And I have a worse one.",
     "رامي، أمران. الحاوية السابعة عشرة ناقصة لفّة واحدة — إحدى عشرة لا "
     "اثنتا عشرة. ولديّ أسوأ منها.",
     "serious",
     [{"at": "seventeen", "icon": "variance", "label": "container 17 · 11, not 12"}]),
    ("rami", "Go on.",
     "تابعي.",
     "neutral",
     [{"at": "Go", "icon": "question", "label": "“go on”"}]),
    ("dana", "The coils which came out of containers 31 to 34 measure 4.8 "
             "millimetre. The order says five.",
     "اللفّات التي خرجت من الحاويات الحادية والثلاثين إلى الرابعة والثلاثين "
     "تقيس أربعة وثمانية من عشرة. والطلب يقول خمسة.",
     "firm",
     [{"at": "4.8", "icon": "price_gap", "label": "4.8 against 5 mm"}]),
    ("rami", "Four containers. That is about forty tonnes.",
     "أربع حاويات. تلك نحو أربعين طناً.",
     "concerned",
     [{"at": "forty", "icon": "steel", "label": "≈ 40 tonnes"}]),
    ("dana", "Forty exactly. The driver who brought them told me it was only "
             "two tenths.",
     "أربعون بالضبط. والسائق الذي أتى بها قال لي إنها عُشران فقط.",
     "serious",
     [{"at": "driver", "icon": "lorry", "label": "“only two tenths”"}]),
    ("rami", "It is two tenths to him. To the builder who is waiting, it is "
             "a different product.",
     "هي عُشران له. وللبنّاء الذي ينتظر، هي منتج مختلف.",
     "firm",
     [{"at": "different", "icon": "scale_fair", "label": "a different product"}]),
    ("dana", "That is what I said. I have photographed the gauge, the coil "
             "and the container number in one picture, and I have written the "
             "batch numbers on the goods-received note.",
     "ذلك ما قلته. صوّرت المقياس واللفّة ورقم الحاوية في صورة واحدة، وكتبت "
     "أرقام الدفعات على إشعار استلام البضاعة.",
     "neutral",
     [{"at": "photographed", "icon": "audit_trail",
       "label": "one picture · three facts"}]),
    ("rami", "Good. Have you put it with the accepted stock?",
     "جيد. هل وضعتِه مع المخزون المقبول؟",
     "neutral",
     [{"at": "accepted", "icon": "question", "label": "“with the good steel?”"}]),
    ("dana", "No. It is in the corner where rejected stock goes. If it "
             "touches the good steel, somebody will sell it by Friday.",
     "لا. هو في الزاوية حيث يُوضع المخزون المرفوض. وإن لامس الحديد الجيد، "
     "سيبيعه أحدهم قبل الجمعة.",
     "firm",
     [{"at": "corner", "icon": "hold_back", "label": "the rejected corner"}]),
    ("rami", "Then I will raise the claim today: a credit note for the coil, "
             "and a replacement for the forty tonnes.",
     "فسأرفع المطالبة اليوم: إشعار دائن عن اللفّة، وبديل عن الأربعين طناً.",
     "decisive",
     [{"at": "claim", "icon": "alert_mail", "label": "the claim, today"}]),
    ("dana", "Ask for the replacement first. Money does not build anything.",
     "اطلب البديل أولاً. فالمال لا يبني شيئاً.",
     "firm",
     [{"at": "replacement", "icon": "steel",
       "label": "“money does not build anything”"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[6], number="Conversation 1",
    title="Below specification",
    titleAr="دون المواصفة",
    mode="phone",
    setting="Part 3 · the depot calls the import desk · one coil missing, "
            "and forty tonnes that are the wrong product by two tenths",
    settingAr="الجزء الثالث · المستودع يهاتف مكتب الاستيراد · لفّة مفقودة، "
              "وأربعون طناً هي المنتج الخطأ بعُشرين",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Which containers, and how many tonnes",
             "ar": "أيّ حاويات، وكم طناً", "icon": "crate"},
            {"en": "What the driver said, and how Rami answers it",
             "ar": "ما قاله السائق، وكيف يجيبه رامي", "icon": "lorry"},
            {"en": "Three facts in one photograph",
             "ar": "ثلاث حقائق في صورة واحدة", "icon": "audit_trail"},
            {"en": "Why the steel must not touch the good steel",
             "ar": "لماذا لا يجب أن يلامس الحديد الحديد الجيد",
             "icon": "hold_back"},
        ],
        "teaser": {
            "en": "Two tenths of a millimetre. A driver calls it nothing, a "
                  "supervisor calls it a different product, and forty tonnes "
                  "of steel wait in a corner while the two of them are both "
                  "right about different things.",
            "ar": "عُشرا مليمتر. سائق يسمّيها لا شيء، ومشرفة تسمّيها منتجاً "
                  "مختلفاً، وأربعون طناً من الحديد تنتظر في زاوية بينما كلٌّ "
                  "منهما محقٌّ في شيء آخر."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Container seventeen is one coil short.",
             "def": "name the container, then the number",
             "ar": "الحاوية السابعة عشرة ناقصة لفّة",
             "arDef": "اسمِ الحاوية، ثم الرقم", "icon": "variance"},
            {"term": "The order says five.",
             "def": "quote the order, not your opinion",
             "ar": "الطلب يقول خمسة",
             "arDef": "اقتبس الطلب، لا رأيك", "icon": "contract"},
            {"term": "It is a different product.",
             "def": "the answer to “it is only a little”",
             "ar": "إنه منتج مختلف",
             "arDef": "الجواب على «إنها قليلة فقط»", "icon": "scale_fair"},
            {"term": "in one picture",
             "def": "evidence a stranger can still read later",
             "ar": "في صورة واحدة",
             "arDef": "دليل يقرأه غريب لاحقاً", "icon": "audit_trail"},
            {"term": "the corner where rejected stock goes",
             "def": "a place, so nobody has to remember",
             "ar": "الزاوية حيث يُوضع المخزون المرفوض",
             "arDef": "مكان، فلا يحتاج أحد أن يتذكّر", "icon": "hold_back"},
            {"term": "Money does not build anything.",
             "def": "ask for the goods before the refund",
             "ar": "المال لا يبني شيئاً",
             "arDef": "اطلب البضاعة قبل المال", "icon": "steel"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Report a delivery problem with three things in your hand: the "
              "number, the measurement and the photograph. Then separate the "
              "bad goods physically, because a rule that depends on memory "
              "is sold by Friday.",
        "ar": "أبلغ عن مشكلة تسليم وبيدك ثلاثة أشياء: الرقم، والقياس، "
              "والصورة. ثم افصل البضاعة الرديئة فعلياً، فالقاعدة التي تعتمد "
              "على الذاكرة تُباع قبل الجمعة.",
        "icon": "inspect"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What are the two problems Ms. Dana reports?",
             "ar": "ما المشكلتان التي تبلّغ عنهما السيدة دانا؟"},
            {"en": "Which containers hold the under-size coils, and how much "
                   "steel is that?",
             "ar": "أيّ حاويات تحمل اللفّات ناقصة القياس، وكم حديداً هذا؟"},
            {"en": "What did the driver say, and how does Rami answer it?",
             "ar": "ما قاله السائق، وكيف يجيبه رامي؟"},
            {"en": "What three things did Ms. Dana photograph, and in how "
                   "many pictures?",
             "ar": "أيّ ثلاثة أشياء صوّرتها السيدة دانا، وفي كم صورة؟"},
            {"en": "Why does she keep the steel in the corner?",
             "ar": "لماذا تحفظ الحديد في الزاوية؟"},
            {"en": "Why does she want the replacement before the money?",
             "ar": "لماذا تريد البديل قبل المال؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A reports a short or wrong delivery. B asks what evidence was "
              "taken, where the goods are now, and what A wants from the "
              "supplier. Use one relative clause with “which” and one with "
              "“who”.",
        "ar": "أ يبلّغ عن تسليم ناقص أو خاطئ. وب يسأل ما الدليل الذي أُخذ، "
              "وأين البضاعة الآن، وما يريده أ من المورّد. استخدم جملة "
              "وصلية بـ«which» وأخرى بـ«who»."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6conv1")
