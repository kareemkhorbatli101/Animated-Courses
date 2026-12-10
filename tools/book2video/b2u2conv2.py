# -*- coding: utf-8 -*-
"""Unit 2, Conversation 2 — Part 3 Dialogue 2: the internal request.

Eng. Bilal and Fadi are face to face at head office, so mode is
'inPerson' and both speakers take the same backdrop and the same place.
"""
import common

SPK = {
    "bilal": {
        "name": "Eng. Bilal", "role": "Site engineer, Maham",
        "roleAr": "مهندس الموقع، مهام",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "left", "look": "bilal", "color": "#f5b942",
        "voice": "en-US-BrianNeural", "rate": "-4%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "fadi": {
        "name": "Fadi", "role": "Admin, head office",
        "roleAr": "الإدارة، المكتب الرئيسي",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "fadi", "color": "#2bb3a3",
        "voice": "en-US-EricNeural", "rate": "-4%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("bilal", "Fadi, I need forty rolls of waterproof sheet for the Homs site. "
     "Can you just order it?",
     "فادي، أحتاج أربعين لفة شادر مانع للماء لموقع حمص. هل تستطيع أن تطلبه "
     "فقط؟",
     "neutral", [{"at": "forty", "icon": "crate", "label": "40 rolls · Homs site"}]),
    ("fadi", "I can’t just order it, Bilal. Do we have a supplier for "
     "waterproof sheet?",
     "لا أستطيع أن أطلبه فقط يا بلال. هل لدينا مورّد للشادر المانع للماء؟",
     "neutral", [{"at": "can", "icon": "question", "label": "do we have a supplier?"}]),
    ("bilal", "I don’t know. I only know I need it in October.",
     "لا أعرف. أعرف فقط أنني أحتاجه في تشرين الأول.",
     "concerned", [{"at": "October", "icon": "due_date", "label": "needed in October"}]),
    ("fadi", "Then it is new, and new means three enquiries. That takes two "
     "weeks.",
     "إذاً هو جديد، والجديد يعني ثلاثة استفسارات. وذلك يستغرق أسبوعين.",
     "firm", [{"at": "three", "icon": "three_docs", "label": "new = three enquiries"}]),
    ("bilal", "Two weeks! Can’t you make an exception? It’s a small order.",
     "أسبوعان! ألا تستطيع أن تعمل استثناءً؟ إنه طلب صغير.",
     "firm", [{"at": "exception", "icon": "delegate", "label": "can’t you make an exception?"}]),
    ("fadi", "Small orders have the same rule. But you don’t have to wait for "
     "all three — if two replies come back fast, Mr. Tarek can approve on two.",
     "الطلبات الصغيرة لها القاعدة نفسها. لكن لا يلزمك أن تنتظر الثلاثة كلها — "
     "فإن عاد ردّان بسرعة، يستطيع السيد طارق أن يوافق على اثنين.",
     "warm", [{"at": "don", "icon": "scale_fair", "label": "same rule · faster route"}]),
    ("bilal", "All right. What do you need from me?",
     "حسناً. ما تحتاجه مني؟",
     "neutral", [{"at": "need", "icon": "question", "label": "what do you need?"}]),
    ("fadi", "The exact specification, the quantity, and your date. In writing, "
     "today.",
     "المواصفة الدقيقة، والكمية، وتاريخك. كتابةً، اليوم.",
     "firm", [{"at": "writing", "icon": "handwritten", "label": "spec · quantity · date"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[2], number="Conversation 2",
    mode="inPerson",
    title="The internal request",
    titleAr="الطلب الداخلي",
    setting="Part 3, Dialogue 2 · head office · a site engineer in a hurry and "
            "a rule that applies to small orders too",
    settingAr="الجزء الثالث، الحوار الثاني · المكتب الرئيسي · مهندس موقع في "
              "عجلة، وقاعدة تنطبق على الطلبات الصغيرة أيضاً",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What Eng. Bilal needs, how many, and when",
             "ar": "ما يحتاجه المهندس بلال، وكم، ومتى", "icon": "crate"},
            {"en": "Why Fadi can’t “just order it”",
             "ar": "لماذا لا يستطيع فادي أن «يطلبه فقط»", "icon": "three_docs"},
            {"en": "The one way to move faster, and who must agree",
             "ar": "الطريقة الوحيدة للإسراع، ومن عليه أن يوافق",
             "icon": "scale_fair"},
            {"en": "The three things Fadi needs in writing today",
             "ar": "الأمور الثلاثة التي يحتاجها فادي كتابةً اليوم",
             "icon": "handwritten"},
        ],
        "teaser": {
            "en": "Small orders follow the same rule as big ones. But there is "
                  "one legitimate way to go faster, and Fadi offers it.",
            "ar": "الطلبات الصغيرة تتبع القاعدة نفسها كالكبيرة. لكن هناك طريقة "
                  "مشروعة واحدة للإسراع، ويعرضها فادي."},
    },
    vocab={
        "headline": "Five words before you listen",
        "headlineAr": "خمس كلمات قبل الاستماع",
        "items": [
            {"term": "waterproof sheet",
             "def": "material that keeps rain out",
             "ar": "شادر مانع للماء", "arDef": "مادة تمنع دخول المطر",
             "icon": "water"},
            {"term": "an exception", "def": "a permission to break a rule once",
             "ar": "استثناء", "arDef": "إذن بخرق قاعدة مرة واحدة", "icon": "delegate"},
            {"term": "a specification",
             "def": "the exact details of what you need",
             "ar": "مواصفة", "arDef": "التفاصيل الدقيقة لما تحتاجه",
             "icon": "three_docs"},
            {"term": "a quantity", "def": "how many or how much",
             "ar": "كمية", "arDef": "كم عدداً أو كم مقداراً", "icon": "crate"},
            {"term": "to approve", "def": "to say officially that it may happen",
             "ar": "يوافق", "arDef": "يقول رسمياً إنه يمكن أن يحدث",
             "icon": "approve"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "“Small orders have the same rule” and “you don’t have to wait "
              "for all three” are both true. Refuse the exception, then offer "
              "the legitimate shortcut.",
        "ar": "«الطلبات الصغيرة لها القاعدة نفسها» و«لا يلزمك أن تنتظر الثلاثة» "
              "كلتاهما صحيحة. ارفض الاستثناء، ثم اعرض الطريق المشروع الأسرع.",
        "icon": "scale_fair"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What does Eng. Bilal need, how many, and when?",
             "ar": "ما يحتاجه المهندس بلال، وكم، ومتى؟"},
            {"en": "Why can’t Fadi “just order it”?",
             "ar": "لماذا لا يستطيع فادي أن «يطلبه فقط»؟"},
            {"en": "How long does the three-enquiry rule normally take?",
             "ar": "كم تستغرق قاعدة الاستفسارات الثلاثة عادةً؟"},
            {"en": "What is the one way to move faster, and who must agree?",
             "ar": "ما الطريقة الوحيدة للإسراع، ومن عليه أن يوافق؟"},
            {"en": "What three things does Fadi ask Bilal for?",
             "ar": "ما الأمور الثلاثة التي يطلبها فادي من بلال؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Should a small order follow the same rules as a big one? Where "
              "would you draw the line, and in what currency?",
        "ar": "هل ينبغي أن يتبع الطلب الصغير قواعد الكبير نفسها؟ أين تضع الحدّ، "
              "وبأي عملة؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2conv2")
