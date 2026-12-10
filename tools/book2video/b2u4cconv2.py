# -*- coding: utf-8 -*-
"""Unit 4 case pack, Conversation 2 — we have money and no name."""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "the import desk, Damascus", "placeAr": "مكتب الاستيراد، دمشق",
        "backdrop": "damascus", "side": "left", "look": "rami",
        "color": "#6c8cff", "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "delgado": {
        "name": "Mr. Delgado", "role": "Westgate Metals",
        "roleAr": "ويستغيت ميتالز",
        "place": "Westgate Metals, abroad", "placeAr": "ويستغيت ميتالز، الخارج",
        "backdrop": "port", "side": "right", "look": "delgado",
        "color": "#f5b942", "voice": "en-GB-ThomasNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("rami", "Mr. Delgado, we sent the deposit eleven days ago and we still "
             "have no confirmation. Is there a problem?",
     "سيد دلغادو، أرسلنا العربون قبل أحد عشر يوماً وما زلنا بلا تأكيد. هل "
     "هناك مشكلة؟",
     "concerned",
     [{"at": "eleven", "icon": "calendar10", "label": "eleven days ago"}]),
    ("delgado", "You sent it eleven days ago? Rami, we have four receipts "
                "this month that nobody has claimed. What did the reference "
                "say?",
     "أرسلتموه قبل أحد عشر يوماً؟ يا رامي، لدينا أربع مقبوضات هذا الشهر لم "
     "يطالب بها أحد. ماذا قال المرجع؟",
     "surprised",
     [{"at": "four", "icon": "queue", "label": "four unclaimed receipts"}]),
    ("rami", "The purchase order number. I wrote it on the instruction "
             "myself.",
     "رقم أمر الشراء. كتبته على التعليمة بنفسي.",
     "firm",
     [{"at": "myself", "icon": "handwritten", "label": "he wrote it himself"}]),
    ("delgado", "Then somebody did not type it. One of my four says PAYMENT "
                "and nothing else. Two hundred and nineteen thousand?",
     "فإذن لم يطبعه أحد. واحدة من أربعي تقول «دفعة» ولا شيء غير ذلك. مئتان "
     "وتسعة عشر ألفاً؟",
     "neutral",
     [{"at": "PAYMENT", "icon": "no_name", "label": "reference: “PAYMENT”"}]),
    ("rami", "Two hundred and nineteen thousand. To the cent.",
     "مئتان وتسعة عشر ألفاً. حتى السنت.",
     "firm",
     [{"at": "cent", "icon": "match_docs", "label": "right to the cent"}]),
    ("delgado", "That is yours. It has been sitting in a suspense account "
                "since the Tuesday.",
     "تلك لكم. كانت جالسة في حساب معلّق منذ الثلاثاء.",
     "apologetic",
     [{"at": "suspense", "icon": "frozen_proj", "label": "in a suspense account"}]),
    ("rami", "Then we are fine. Confirm it and we are back on plan.",
     "فإذن نحن بخير. أكّده ونعود إلى الخطة.",
     "hopeful",
     [{"at": "Confirm", "icon": "email_confirm", "label": "“confirm it”"}]),
    ("delgado", "I am going to confirm the order this afternoon. I am not "
                "going to be able to give you the slot.",
     "سأؤكّد الطلب بعد الظهر. ولن أستطيع أن أعطيكم الموعد.",
     "serious",
     [{"at": "slot", "icon": "schedule", "label": "the slot is gone"}]),
    ("rami", "The first week of the month. You promised it against the "
             "deposit.",
     "الأسبوع الأول من الشهر. وعدتم به مقابل العربون.",
     "firm",
     [{"at": "promised", "icon": "contract", "label": "promised against the deposit"}]),
    ("delgado", "Against a cleared deposit. On the Friday it was not "
                "cleared, so my planner moved it. The next slot is three "
                "weeks later and I am sorry.",
     "مقابل عربون مُصفّى. ويوم الجمعة لم يكن مُصفّى، فنقله مبرمجي. والموعد "
     "التالي بعد ثلاثة أسابيع وأنا آسف.",
     "apologetic",
     [{"at": "cleared", "icon": "two_clocks", "label": "cleared ≠ sent"}]),
    ("rami", "Three weeks. On one field on one screen.",
     "ثلاثة أسابيع. على خانة واحدة على شاشة واحدة.",
     "tired",
     [{"at": "field", "icon": "no_name", "label": "one field, one screen"}]),
    ("delgado", "On one field on one screen. Next time, send me the advice "
                "the same day you send the money, and I will match it "
                "before my own office can lose it.",
     "على خانة واحدة على شاشة واحدة. المرة القادمة، أرسل لي الإشعار في "
     "اليوم نفسه الذي ترسل فيه المال، وسأطابقه قبل أن يفقده مكتبي.",
     "warm",
     [{"at": "advice", "icon": "email_doc", "label": "send the advice, same day"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[4], number="Case Conversation 2",
    title="We have money and no name",
    titleAr="لدينا مال ولا اسم",
    mode="phone",
    setting="Case pack · eleven days after a deposit left, and three weeks "
            "of production gone with it",
    settingAr="حزمة الحالات · بعد أحد عشر يوماً من خروج عربون، وثلاثة "
              "أسابيع من الإنتاج ذهبت معه",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "How long the money had been there",
             "ar": "كم بقي المال هناك", "icon": "calendar10"},
            {"en": "How Mr. Delgado identifies it",
             "ar": "كيف يتعرّف السيد دلغادو عليه", "icon": "match_docs"},
            {"en": "The difference between sent and cleared",
             "ar": "الفرق بين «أُرسل» و«صُفّي»", "icon": "two_clocks"},
            {"en": "The one change they agree on",
             "ar": "التغيير الواحد الذي يتّفقان عليه", "icon": "email_doc"},
        ],
        "teaser": {
            "en": "Both men are reasonable, both are telling the truth, and "
                  "neither can give the other what he wants. Listen for the "
                  "moment the argument stops and the fix starts.",
            "ar": "كلا الرجلين معقول، وكلاهما يقول الحق، ولا يستطيع أحدهما "
                  "أن يعطي الآخر ما يريد. استمع للحظة التي يتوقّف فيها "
                  "الجدال ويبدأ الحلّ."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Nobody has claimed it.",
             "def": "the money is there and unowned",
             "ar": "لم يطالب بها أحد",
             "arDef": "المال موجود وبلا صاحب", "icon": "no_name"},
            {"term": "It has been sitting in a suspense account.",
             "def": "received, but not applied to your order",
             "ar": "كانت جالسة في حساب معلّق",
             "arDef": "مستلم، لكن غير مطبّق على طلبك", "icon": "frozen_proj"},
            {"term": "Against a cleared deposit, not against a payment.",
             "def": "name which event the promise hangs on",
             "ar": "مقابل عربون مُصفّى، لا مقابل دفعة",
             "arDef": "سمِّ الحادثة التي يتعلّق بها الوعد", "icon": "two_clocks"},
            {"term": "Send me the advice the same day you send the money.",
             "def": "ask for the fix, not for an apology",
             "ar": "أرسل لي الإشعار في اليوم نفسه الذي ترسل فيه المال",
             "arDef": "اطلب الحلّ لا الاعتذار", "icon": "email_doc"},
            {"term": "I am not going to be able to give you the slot.",
             "def": "say the bad half plainly and early",
             "ar": "لن أستطيع أن أعطيكم الموعد",
             "arDef": "قل النصف السيّئ بوضوح وباكراً", "icon": "schedule"},
            {"term": "On one field on one screen.",
             "def": "name the real cause, without blame",
             "ar": "على خانة واحدة على شاشة واحدة",
             "arDef": "سمِّ السبب الحقيقي، دون لوم", "icon": "inspect"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "“We sent it” is not “you have it”, and “you have it” is not "
              "“it cleared”. Three different facts, three different days — "
              "and a factory only answers to the third.",
        "ar": "«أرسلناه» ليس «لديكم»، و«لديكم» ليس «صُفّي». ثلاث حقائق "
              "مختلفة، وثلاثة أيام مختلفة — والمصنع لا يجيب إلا للثالثة.",
        "icon": "two_clocks"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "How long had the money been with Westgate before this "
                   "call?",
             "ar": "كم بقي المال عند ويستغيت قبل هذه المكالمة؟"},
            {"en": "What had gone wrong with the reference?",
             "ar": "ما الذي أخطأ في المرجع؟"},
            {"en": "How did Mr. Delgado identify the payment?",
             "ar": "كيف تعرّف السيد دلغادو على الدفعة؟"},
            {"en": "Why had the production slot gone?",
             "ar": "لماذا ذهب موعد الإنتاج؟"},
            {"en": "What does Mr. Delgado suggest for next time?",
             "ar": "ما يقترحه السيد دلغادو للمرة القادمة؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A has paid on time and lost three weeks. B has had the money "
              "for eleven days without knowing whose it was, is genuinely "
              "sorry, and cannot give the slot back. Both must leave the "
              "call with one agreed change that stops it happening again.",
        "ar": "أ دفع في الموعد وخسر ثلاثة أسابيع. وب كان لديه المال أحد عشر "
              "يوماً دون أن يعرف لمن هو، وهو آسف حقاً، ولا يستطيع إعادة "
              "الموعد. وعلى كليهما أن يخرج من المكالمة بتغيير واحد متّفق "
              "عليه يمنع تكرارها."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4cconv2")
