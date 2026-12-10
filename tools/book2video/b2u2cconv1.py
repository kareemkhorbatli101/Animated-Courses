# -*- coding: utf-8 -*-
"""Unit 2 case pack, Conversation 1 — pushing a lead time down.

Rami is in Damascus and Mr. Delgado is abroad, so this is a phone call
and the two backdrops differ on purpose.
"""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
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

D = [
    ("rami", "Mr. Delgado, thank you for the quotation. I have one problem with "
     "it, and it is not the price.",
     "سيد دلغادو، شكراً على عرض السعر. لديّ مشكلة واحدة معه، وليست السعر.",
     "neutral", [{"at": "problem", "icon": "price_tag", "label": "not the price"}]),
    ("delgado", "Tell me.",
     "قل لي.",
     "neutral", [{"at": "Tell", "icon": "door_open", "label": "go on"}]),
    ("rami", "Ninety days. Our factory has to have the machines before the "
     "winter. Ninety days takes us past it.",
     "تسعون يوماً. مصنعنا عليه أن يحصل على الآلات قبل الشتاء. وتسعون يوماً "
     "تأخذنا إلى ما بعده.",
     "firm", [{"at": "Ninety", "icon": "clock_late", "label": "90 days · past the winter"}]),
    ("delgado", "Ninety is our standard lead time. May I ask how many machines "
     "you are considering?",
     "تسعون هي مدة التسليم المعتادة لدينا. أتسمح لي أن أسأل كم آلة تدرسون؟",
     "neutral", [{"at": "many", "icon": "question", "label": "how many?"}]),
    ("rami", "Two.",
     "اثنتان.",
     "neutral", [{"at": "Two", "icon": "valve", "label": "two machines"}]),
    ("delgado", "For two I can try for sixty. I can’t promise it today — I have "
     "to speak to the factory. But before I ask them, you have to send me the "
     "order in writing.",
     "من أجل اثنتين أستطيع أن أحاول ستين. لا أستطيع أن أوعد اليوم — عليّ أن "
     "أتحدث إلى المصنع. لكن قبل أن أسألهم، عليك أن ترسل لي الطلب كتابةً.",
     "warm", [{"at": "sixty", "icon": "clock_fast", "label": "for two · try for 60"}]),
    ("rami", "I can send you a written intention today. I can’t send an order, "
     "because anything over fifty thousand has to go to our board, and the "
     "board meets on Thursday.",
     "أستطيع أن أرسل لك نيّة مكتوبة اليوم. لا أستطيع إرسال طلب، لأن كل ما يزيد "
     "على خمسين ألفاً عليه أن يمرّ على مجلسنا، والمجلس يجتمع الخميس.",
     "firm", [{"at": "intention", "icon": "handwritten", "label": "an intention, not an order"}]),
    ("delgado", "An intention is enough to ask the factory. And there is a "
     "deposit — twenty per cent before we start.",
     "النيّة تكفي لأسأل المصنع. وهناك عربون — عشرون بالمئة قبل أن نبدأ.",
     "neutral", [{"at": "deposit", "icon": "money_part", "label": "20% deposit"}]),
    ("rami", "That one I have to come back to you on. We mustn’t pay a new "
     "supplier in advance. It is a rule, not a preference.",
     "في هذه عليّ أن أعود إليك. لا يجوز لنا أن ندفع لمورّد جديد مقدّماً. إنها "
     "قاعدة، لا تفضيل.",
     "firm", [{"at": "mustn", "icon": "block_rule", "label": "a rule, not a preference"}]),
    ("delgado", "I understand it. Most of my customers have it. Can your bank "
     "hold it instead?",
     "أفهمها. ومعظم زبائني لديهم مثلها. هل يستطيع مصرفك أن يحتفظ به بدلاً من "
     "ذلك؟",
     "warm", [{"at": "bank", "icon": "bank_chain", "label": "can your bank hold it?"}]),
    ("rami", "That I can do. Sixty days and a bank guarantee, and I think we "
     "have an order.",
     "هذا أستطيعه. ستون يوماً وضمان مصرفي، وأظن أن لدينا طلباً.",
     "warm", [{"at": "guarantee", "icon": "handshake", "label": "60 days + guarantee"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[2], number="Case Conversation 1",
    mode="phone",
    title="Can you do better?",
    titleAr="هل تستطيع أن تقدّم أفضل؟",
    setting="a call to a supplier nobody has used · shortening a lead time "
            "without naming anybody else’s price",
    settingAr="مكالمة إلى مورّد لم يستخدمه أحد · تقصير مدة التسليم دون ذكر "
              "سعر أي أحد آخر",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "Rami’s problem with the quotation — and what it is not",
             "ar": "مشكلة رامي مع عرض السعر — وما ليست هي", "icon": "clock_late"},
            {"en": "What Mr. Delgado needs to know first",
             "ar": "ما يحتاج السيد دلغادو معرفته أولاً", "icon": "question"},
            {"en": "What Rami can send today, and what he can’t",
             "ar": "ما يستطيع رامي إرساله اليوم وما لا يستطيع",
             "icon": "handwritten"},
            {"en": "Who finds the way round the deposit",
             "ar": "من يجد الحل لمسألة العربون", "icon": "bank_chain"},
        ],
        "teaser": {
            "en": "Every line in this call is can, can’t, have to or mustn’t. "
                  "Choose the wrong one and the order does not happen.",
            "ar": "كل سطر في هذه المكالمة هو can أو can’t أو have to أو "
                  "mustn’t. اختر الخطأ منها فلا يحدث الطلب."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "a lead time",
             "def": "the time between the order and the delivery",
             "ar": "مدة التسليم", "arDef": "الوقت بين الطلب والتسليم",
             "icon": "two_clocks"},
            {"term": "a deposit", "def": "money paid before the work starts",
             "ar": "عربون", "arDef": "مال يُدفع قبل بدء العمل", "icon": "money_part"},
            {"term": "in advance", "def": "before the thing happens",
             "ar": "مقدّماً", "arDef": "قبل حدوث الأمر", "icon": "phone_early"},
            {"term": "a bank guarantee",
             "def": "a bank’s promise to pay if one side fails",
             "ar": "ضمان مصرفي", "arDef": "وعد من المصرف بالدفع إن أخفق طرف",
             "icon": "bank_chain"},
            {"term": "the board",
             "def": "the group of directors who approve large spending",
             "ar": "مجلس الإدارة", "arDef": "مجموعة المديرين الذين يوافقون على "
                                            "النفقات الكبيرة",
             "icon": "meeting_table"},
            {"term": "a preference", "def": "what you would like, not a rule",
             "ar": "تفضيل", "arDef": "ما تودّه، لا قاعدة", "icon": "scale_fair"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "“It is a rule, not a preference” closes a negotiation politely "
              "and completely. Say it, then ask the other side to solve it — "
              "they often can.",
        "ar": "«إنها قاعدة لا تفضيل» تُغلق التفاوض بلطف وبشكل تام. قلها، ثم "
              "اطلب من الطرف الآخر أن يحلّها — فهو غالباً يستطيع.",
        "icon": "handshake"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What is Rami’s problem with the quotation, and what is it not?",
             "ar": "ما مشكلة رامي مع عرض السعر، وما ليست هي؟"},
            {"en": "What does Mr. Delgado need to know before he can help?",
             "ar": "ما يحتاج السيد دلغادو معرفته قبل أن يساعد؟"},
            {"en": "What can Rami send today, and what can he not send? Why?",
             "ar": "ما يستطيع رامي إرساله اليوم، وما لا يستطيع؟ ولماذا؟"},
            {"en": "Why can Rami not agree to the deposit?",
             "ar": "لماذا لا يستطيع رامي الموافقة على العربون؟"},
            {"en": "Who suggests the solution, and what is it?",
             "ar": "من يقترح الحل، وما هو؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Rami never mentions another supplier’s price, and still gets "
              "thirty days off. What gave him that leverage?",
        "ar": "لم يذكر رامي سعر أي مورّد آخر، ومع ذلك حصل على ثلاثين يوماً. ما "
              "الذي أعطاه هذه القوة التفاوضية؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2cconv1")
