# -*- coding: utf-8 -*-
"""Unit 4, Part 3 Dialogue 2 — waiting for a signature (in person, Damascus)."""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "left", "look": "rami", "color": "#6c8cff",
        "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "fadi": {
        "name": "Fadi", "role": "Admin, Al-Hasan",
        "roleAr": "الإدارة، الحسن",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "fadi", "color": "#2bb3a3",
        "voice": "en-US-GuyNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("rami", "Fadi, where is the file? The price is only firm until 30 "
             "November.",
     "فادي، أين الملف؟ فالسعر ثابت حتى الثلاثين من تشرين الثاني فقط.",
     "concerned",
     [{"at": "firm", "icon": "clock_late", "label": "firm only to 30 November"}]),
    ("fadi", "It is on Ms. Rania's desk. She is seeing the auditors at three, "
             "and she wants to ask them about the currency first.",
     "على مكتب السيدة رانيا. ستلتقي المراجعين في الثالثة، وتريد أن تسألهم عن "
     "العملة أولاً.",
     "neutral",
     [{"at": "seeing", "icon": "auditor", "label": "seeing the auditors at three"}]),
    ("rami", "Today is the 21st. If she signs tomorrow we are still fine, but "
             "only just.",
     "اليوم الحادي والعشرون. فإن وقّعت غداً فنحن بخير، لكن بالكاد.",
     "concerned",
     [{"at": "tomorrow", "icon": "calendar2", "label": "the 21st · only just"}]),
    ("fadi", "She is going to sign it — she told Karim this morning. She is "
             "not going to sign it before she has asked her question.",
     "ستوقّعه — أخبرت كريم هذا الصباح. ولن توقّعه قبل أن تطرح سؤالها.",
     "firm",
     [{"at": "going", "icon": "approve", "label": "she is going to sign — after the question"}]),
    ("rami", "All right. Will you call me the moment it is signed?",
     "حسناً. هل تتصل بي لحظة توقيعه؟",
     "neutral",
     [{"at": "call", "icon": "phone_call", "label": "call me the moment it's signed"}]),
    ("fadi", "I will. And Rami — the bank needs the file too, not only the "
             "signature. I am sending them a copy this afternoon.",
     "سأفعل. ويا رامي — البنك يحتاج الملف أيضاً، لا التوقيع فقط. وسأرسل لهم "
     "نسخة بعد الظهر.",
     "warm",
     [{"at": "sending", "icon": "email_doc", "label": "a copy to the bank this afternoon"}]),
    ("rami", "Thank you. That saves me a day.",
     "شكراً. هذا يوفّر عليّ يوماً.",
     "warm",
     [{"at": "saves", "icon": "clock_fast", "label": "that saves a day"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[4], number="Conversation 2",
    title="Waiting for a signature",
    titleAr="في انتظار توقيع",
    mode="inPerson",
    setting="Part 3, Dialogue 2 · inside the Group · nine days of margin on a "
            "firm price, and a colleague who sends the file ahead",
    settingAr="الجزء الثالث، الحوار الثاني · داخل المجموعة · تسعة أيام من "
              "الفسحة على سعر ثابت، وزميل يرسل الملف مسبقاً",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "Where the file is, and why it is not signed",
             "ar": "أين الملف، ولماذا لم يُوقّع", "icon": "auditor"},
            {"en": "What Ms. Rania is doing at three o'clock",
             "ar": "ما تفعله السيدة رانيا في الثالثة", "icon": "meeting_table"},
            {"en": "How Fadi knows she is going to sign",
             "ar": "كيف يعرف فادي أنها ستوقّع", "icon": "approve"},
            {"en": "What Fadi is doing this afternoon, and why it helps",
             "ar": "ما يفعله فادي بعد الظهر، ولماذا يساعد", "icon": "email_doc"},
        ],
        "teaser": {
            "en": "Nine days of margin on a firm price, and a signature that "
                  "is waiting on one question to an auditor.",
            "ar": "تسعة أيام من الفسحة على سعر ثابت، وتوقيع ينتظر سؤالاً "
                  "واحداً لمراجع."},
    },
    vocab={
        "headline": "Five phrases to borrow",
        "headlineAr": "خمس عبارات لتستعيرها",
        "items": [
            {"term": "She is seeing the auditors at three.",
             "def": "present continuous — a fixed arrangement",
             "ar": "ستلتقي المراجعين في الثالثة",
             "arDef": "مضارع مستمر — ترتيب ثابت", "icon": "meeting_table"},
            {"term": "She is going to sign it.",
             "def": "going to — a decision already taken",
             "ar": "ستوقّعه",
             "arDef": "going to — قرار اتُّخذ سلفاً", "icon": "approve"},
            {"term": "Will you call me the moment it is signed?",
             "def": "will — a request, and a promise in reply",
             "ar": "هل تتصل بي لحظة توقيعه؟",
             "arDef": "will — طلب، ووعد في الردّ", "icon": "phone_call"},
            {"term": "but only just",
             "def": "we will manage, with nothing to spare",
             "ar": "لكن بالكاد", "arDef": "سننجح، بلا فسحة", "icon": "clock_late"},
            {"term": "That saves me a day.",
             "def": "thank somebody for work they did unasked",
             "ar": "هذا يوفّر عليّ يوماً",
             "arDef": "اشكر أحداً على عمل فعله دون أن يُطلب", "icon": "clock_fast"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Three futures in one short conversation: an arrangement already "
              "in the diary, an intention already decided, and a promise made "
              "on the spot. English keeps them apart, and so should you.",
        "ar": "ثلاثة مستقبلات في محادثة قصيرة: ترتيب في المفكّرة سلفاً، ونيّة "
              "قُرّرت سلفاً، ووعد يُقطع في اللحظة. الإنجليزية تفصلها، وكذلك "
              "يجب أن تفعل.",
        "icon": "calendar2"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Where is the file, and why has it not been signed?",
             "ar": "أين الملف، ولماذا لم يُوقّع؟"},
            {"en": "What is Ms. Rania doing at three o'clock?",
             "ar": "ما تفعله السيدة رانيا في الثالثة؟"},
            {"en": "How does Fadi know she is going to sign?",
             "ar": "كيف يعرف فادي أنها ستوقّع؟"},
            {"en": "What is Fadi doing this afternoon, and why does it help "
                   "Rami?",
             "ar": "ما يفعله فادي بعد الظهر، ولماذا يساعد رامي؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Name one fixed arrangement you have at work this week, one "
              "thing you are going to do, and one thing you will do if "
              "somebody asks.",
        "ar": "اذكر ترتيباً ثابتاً لديك في العمل هذا الأسبوع، وشيئاً ستفعله، "
              "وشيئاً ستفعله إن طلب أحد."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4conv2")
