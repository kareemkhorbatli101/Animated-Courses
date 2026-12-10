# -*- coding: utf-8 -*-
"""Unit 1, Conversation 2 — Part 3 Dialogue 2: the shops.

Karim and Ms. Maya are face to face at head office, so mode is
'inPerson' and both speakers take the same backdrop and the same place.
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
    "maya": {
        "name": "Ms. Maya", "role": "Alten IL, retail",
        "roleAr": "ألتن إي إل، التجزئة",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "maya", "color": "#f5b942",
        "voice": "en-GB-SoniaNeural", "rate": "-4%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("karim", "Maya, I need your numbers for the annual review. How has the "
     "third shop done?",
     "مايا، أحتاج أرقامك للمراجعة السنوية. كيف كان أداء المتجر الثالث؟",
     "neutral", [{"at": "numbers", "icon": "ledger", "label": "numbers for the review"}]),
    ("maya", "Very well. We opened it in May, and it has already paid for itself.",
     "جيد جداً. افتتحناه في أيار، وقد غطّى كلفته بالفعل.",
     "warm", [{"at": "already", "icon": "paid", "label": "opened in May · already paid"}]),
    ("karim", "That is fast. And the cement bags?",
     "هذا سريع. وأكياس الإسمنت؟",
     "surprised", [{"at": "cement", "icon": "cement", "label": "the cement bags"}]),
    ("maya", "We have sold out twice this month. Twice, Karim! People queue outside.",
     "نفدت لدينا مرتين هذا الشهر. مرتين يا كريم! الناس يصطفّون في الخارج.",
     "firm", [{"at": "twice", "icon": "queue", "label": "sold out twice"}]),
    ("karim", "Then the depot must send you more. Have you written to Ms. Dana?",
     "إذاً على المستودع أن يرسل لك المزيد. هل كتبتِ إلى السيدة دانا؟",
     "neutral", [{"at": "written", "icon": "email_doc", "label": "Have you written …?"}]),
    ("maya", "I have written three times. She hasn’t answered yet.",
     "كتبت ثلاث مرات. لم تردّ بعد.",
     "concerned", [{"at": "hasn", "icon": "no_edit", "label": "hasn’t answered yet"}]),
    ("karim", "Leave it with me. I’ll speak to her this afternoon.",
     "دعي الأمر لي. سأكلّمها بعد الظهر.",
     "firm", [{"at": "Leave", "icon": "delegate", "label": "leave it with me"}]),
    ("maya", "Thank you. One more thing — customers keep asking for fodder.",
     "شكراً لك. أمر أخير: الزبائن يسألون باستمرار عن الأعلاف.",
     "warm", [{"at": "fodder", "icon": "pouch", "label": "they keep asking"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[1], number="Conversation 2",
    mode="inPerson",
    title="I have written three times",
    titleAr="كتبت ثلاث مرات",
    setting="head office in Damascus · the shop numbers, and one message that "
            "was never answered",
    settingAr="المكتب الرئيسي في دمشق · أرقام المتاجر، ورسالة لم يُجَب عنها قط",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "When the third shop opened, and how it has done",
             "ar": "متى افتُتح المتجر الثالث، وكيف كان أداؤه", "icon": "shop"},
            {"en": "What has happened twice this month",
             "ar": "ما الذي حدث مرتين هذا الشهر", "icon": "queue"},
            {"en": "Who Maya has written to, and how many times",
             "ar": "إلى من كتبت مايا، وكم مرة", "icon": "email_doc"},
            {"en": "The one more thing she says at the end",
             "ar": "الأمر الأخير الذي تقوله في النهاية", "icon": "pouch"},
        ],
        "teaser": {
            "en": "A shop that sells out is good news. A shop that sells out "
                  "twice, after three unanswered messages, is a different story.",
            "ar": "متجر تنفد بضاعته خبر جيد. أما متجر تنفد بضاعته مرتين بعد ثلاث "
                  "رسائل بلا جواب، فتلك قصة أخرى."},
    },
    vocab={
        "headline": "Five words before you listen",
        "headlineAr": "خمس كلمات قبل الاستماع",
        "items": [
            {"term": "the annual review", "def": "the yearly meeting about results",
             "ar": "المراجعة السنوية", "arDef": "الاجتماع السنوي حول النتائج",
             "icon": "meeting_table"},
            {"term": "to pay for itself", "def": "to earn back what it cost",
             "ar": "يغطّي كلفته", "arDef": "يستردّ ما كلّفه", "icon": "paid"},
            {"term": "to sell out", "def": "to sell everything you have",
             "ar": "تنفد البضاعة", "arDef": "يبيع كل ما لديه", "icon": "empty_account"},
            {"term": "to queue", "def": "to stand in a line and wait",
             "ar": "يصطفّ", "arDef": "يقف في صف وينتظر", "icon": "queue"},
            {"term": "fodder", "def": "food for farm animals",
             "ar": "علف", "arDef": "طعام لحيوانات المزرعة", "icon": "pouch"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "“I have written three times” says the writing is finished. "
              "“She hasn’t answered yet” says the waiting is not. The two "
              "together are how you report a problem without blaming anyone.",
        "ar": "«كتبت ثلاث مرات» تعني أن الكتابة انتهت. و«لم تردّ بعد» تعني أن "
              "الانتظار لم ينتهِ. وبهما معاً تبلّغ عن مشكلة دون أن تلوم أحداً.",
        "icon": "scale_fair"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What does Karim need from Ms. Maya, and why?",
             "ar": "ماذا يحتاج كريم من السيدة مايا، ولماذا؟"},
            {"en": "When did the third shop open, and how has it done?",
             "ar": "متى افتُتح المتجر الثالث، وكيف كان أداؤه؟"},
            {"en": "What has happened twice this month?",
             "ar": "ما الذي حدث مرتين هذا الشهر؟"},
            {"en": "Who has Ms. Maya written to, and what has happened?",
             "ar": "إلى من كتبت السيدة مايا، وماذا حدث؟"},
            {"en": "What is the one more thing, and why does it matter?",
             "ar": "ما الأمر الأخير، ولماذا يهمّ؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Maya wrote three times and got no answer, and only says so when "
              "asked. Whose fault is the empty shelf — the depot that did not "
              "reply, or the shop that did not escalate?",
        "ar": "كتبت مايا ثلاث مرات ولم تتلقّ جواباً، ولم تقل ذلك إلا حين سُئلت. "
              "خطأ من هو الرفّ الفارغ: المستودع الذي لم يردّ، أم المتجر الذي لم "
              "يصعّد الأمر؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u1conv2")
