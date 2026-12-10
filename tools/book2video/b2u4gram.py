# -*- coding: utf-8 -*-
"""Unit 4, Grammar — Part 2: will · going to · present continuous.

Treatment B. Every answer is the Student Book's own (P2 A/B/C/D/G/I/J).
"""
import common
from common import teach

Q = common.blocks([
    (teach("Three ways to speak about what has not happened yet.",
           "ثلاث طرق للحديث عمّا لم يحدث بعد.",
           icon="three_docs",
           note="WILL · GOING TO · PRESENT CONTINUOUS",
           noteAr="will · going to · المضارع المستمر"),
     "How many ways does English use for the future here?",
     "كم طريقة يستخدمها الإنجليزية للمستقبل هنا؟",
     ["one", "three"], 1, 3,
     "Three — and the difference is not the time. It is how decided the "
     "thing is.",
     "ثلاث — والفرق ليس الزمن. بل مدى كون الأمر مقرّراً.",
     "three_docs", True),

    (teach("WILL — a decision made at the moment of speaking, a promise, "
           "or a prediction.",
           "will — قرار يُتخذ لحظة الكلام، أو وعد، أو تنبّؤ.",
           icon="handshake",
           note="“I will ask the bank.” — decided just now, on the phone.",
           noteAr="«سأسأل البنك». — قُرّر الآن، على الهاتف."),
     "He has just heard the problem. “Don't worry — I ____ call the bank.”",
     "سمع المشكلة الآن. «لا تقلق — ____ أتّصل بالبنك».",
     ["am going to", "will"], 1, 3,
     "He decided while speaking, so WILL.",
     "قرّر وهو يتكلّم، فـ will.",
     "phone_call", True),

    (None,
     "“I think the money ____ arrive on Tuesday.”",
     "«أظنّ أنّ المال ____ يصل الثلاثاء».",
     ["is going to", "will"], 1, 3,
     "After I think, I hope, probably and maybe, English uses WILL.",
     "بعد I think و I hope و probably و maybe تستخدم الإنجليزية will.",
     "due_date", True),

    (teach("GOING TO — a plan decided earlier, or something you can see "
           "coming.",
           "going to — خطة قُرّرت سابقاً، أو شيء تراه قادماً.",
           icon="agenda",
           note="“We are going to order 1,200 tonnes.” — the board agreed "
                "last week.",
           noteAr="«سنطلب 1,200 طن». — وافق المجلس الأسبوع الماضي."),
     "The board agreed last week. “We ____ order 1,200 tonnes.”",
     "وافق المجلس الأسبوع الماضي. «____ 1,200 طن».",
     ["will", "are going to"], 1, 3,
     "The decision is older than the sentence, so GOING TO.",
     "القرار أقدم من الجملة، فـ going to.",
     "agenda", True),

    (None,
     "“She ____ sign it tomorrow.” (she agreed to sign it yesterday)",
     "«____ توقّعه غداً». (وافقت على التوقيع أمس)",
     ["will", "is going to"], 1, 3,
     "A plan already made — GOING TO.",
     "خطة مُتّخذة سابقاً — going to.",
     "stamp_ok", True),

    (None,
     "“Look at the sky. It ____ rain.”",
     "«انظر إلى السماء. ____ تمطر».",
     ["will", "is going to"], 1, 3,
     "You can see it coming, so GOING TO.",
     "تراه قادماً، فـ going to.",
     "water", True),

    (teach("PRESENT CONTINUOUS — an arrangement already fixed: a time "
           "agreed, other people involved.",
           "المضارع المستمر — ترتيب مُثبّت فعلاً: وقت مُتّفق عليه وأشخاص "
           "آخرون معنيّون.",
           icon="calendar2",
           note="The tense of a diary. “I am seeing the auditors at three.”",
           noteAr="زمن المفكّرة. «أقابل المدقّقين في الثالثة»."),
     "It is in the diary at three o'clock. “I ____ the auditors at three.”",
     "إنه في المفكّرة في الثالثة. «____ المدقّقين في الثالثة».",
     ["will see", "am seeing"], 1, 3,
     "A fixed arrangement with a time and other people — present continuous.",
     "ترتيب مثبّت بوقت وأشخاص آخرين — المضارع المستمر.",
     "meeting_table", True),

    (None,
     "“Mr. Delgado ____ on Sunday morning.” (the flight is booked)",
     "«السيد دلغادو ____ صباح الأحد». (الرحلة محجوزة)",
     ["will arrive", "is arriving"], 1, 3,
     "Booked, so it is an arrangement — present continuous.",
     "محجوزة، فهو ترتيب — المضارع المستمر.",
     "globe_scan", True),

    (teach("The mistake to watch for: WILL where a diary already has an "
           "entry.",
           "الخطأ الذي ينبغي الحذر منه: will حيث للمفكّرة موعد مسجّل.",
           icon="alert_mail",
           note="✗ What time will you meet the bank?  ✓ What time are you "
                "meeting the bank?",
           noteAr="✗ What time will you meet the bank؟  ✓ What time are you "
                  "meeting the bank؟"),
     "Which is right for an appointment already made?",
     "ما الصحيح لموعد مُتّخذ فعلاً؟",
     ["What time will you meet the bank?",
      "What time are you meeting the bank?"], 1, 4,
     "The meeting is arranged, so present continuous.",
     "الاجتماع مرتَّب، فالمضارع المستمر.",
     "calendar_fri", True),

    (teach("Negatives keep the same rule.",
           "النفي يحفظ القاعدة نفسها.",
           icon="block_rule",
           note="won't = will not · are not going to · are not + -ing",
           noteAr="won't = will not · are not going to · are not + -ing"),
     "“If the file is not complete, the bank ____ send the money.”",
     "«إذا لم يكن الملف كاملاً، ____ البنك المال».",
     ["isn't going to", "won't"], 1, 3,
     "A prediction, so WON'T.",
     "تنبّؤ، فـ won't.",
     "freeze", True),

    (None,
     "“They ____ place the order until the board approves it.” (their plan)",
     "«____ الطلب حتى يعتمده المجلس». (خطّتهم)",
     ["will not", "are not going to"], 1, 4,
     "Their plan, already decided — ARE NOT GOING TO.",
     "خطّتهم، مُقرّرة سابقاً — are not going to.",
     "hold_back", True),

    (teach("One paragraph, three tenses, in order.",
           "فقرة واحدة، ثلاثة أزمنة، بالترتيب.",
           icon="log_list",
           note="“We ARE SENDING the order today. I WILL ASK the bank. The "
                "board IS MEETING on Thursday.”",
           noteAr="«نرسل الطلب اليوم. سأسأل البنك. يجتمع المجلس الخميس»."),
     "“We ____ the purchase order today.” (it is going out this afternoon)",
     "«____ أمر الشراء اليوم». (سيخرج بعد الظهر)",
     ["will send", "are sending"], 1, 3,
     "Fixed for today — present continuous.",
     "مثبّت لليوم — المضارع المستمر.",
     "invoice_send", True),

    (None,
     "“The deposit ____ on Sunday.” (the bank has the instruction already)",
     "«____ العربون الأحد». (التعليمات عند البنك أصلاً)",
     ["will leave", "is leaving"], 1, 3,
     "The instruction is already with the bank — a fixed arrangement.",
     "التعليمات عند البنك أصلاً — ترتيب مثبّت.",
     "bank_send", True),

    (teach("The whole chain of this unit, in one order.",
           "سلسلة هذه الوحدة كلها، بترتيب واحد.",
           icon="batch_pay",
           note="board approves → purchase order → bank instruction → "
                "transfer → supplier confirms → production starts",
           noteAr="يعتمد المجلس → أمر الشراء → تعليمات البنك → الحوالة → "
                  "يؤكّد المورّد → يبدأ الإنتاج"),
     "“Production ____ when the money clears.”",
     "«____ الإنتاج حين يُصفّى المال».",
     ["is starting", "will start"], 1, 3,
     "A prediction about a time clause — WILL START.",
     "تنبّؤ مع عبارة زمن — will start.",
     "factory", True),
])

LESSON = common.quiz(
    unit=common.UNIT[4], number="Grammar",
    title="Will, going to, and the tense of a diary",
    titleAr="will وgoing to وزمن المفكّرة",
    setting="Part 2 · the difference is not the time — it is how decided the "
            "thing already is",
    settingAr="الجزء الثاني · الفرق ليس الزمن — بل مدى كون الأمر مقرّراً "
              "سابقاً",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "One rule at a time, with a picture",
             "ar": "قاعدة واحدة في المرة، مع صورة", "icon": "training"},
            {"en": "Then a sentence to finish",
             "ar": "ثم جملة لإكمالها", "icon": "question"},
            {"en": "Say it out loud before the ring closes",
             "ar": "قلها بصوت عالٍ قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, and why",
             "ar": "ثم الجواب، ولماذا", "icon": "approve"},
        ],
        "teaser": {
            "en": "Ask one question and the tense chooses itself: when was "
                  "this decided — now, earlier, or is it already in a diary?",
            "ar": "اسأل سؤالاً واحداً فيختار الزمن نفسه: متى قُرّر هذا — "
                  "الآن، أم سابقاً، أم أنه في المفكّرة أصلاً؟"},
    },
    vocab={
        "headline": "The three in one line each",
        "headlineAr": "الثلاثة في سطر لكلٍّ",
        "items": [
            {"term": "will",
             "def": "decided now · a promise · a prediction",
             "ar": "will", "arDef": "قرار الآن · وعد · تنبّؤ",
             "icon": "handshake"},
            {"term": "going to",
             "def": "a plan decided earlier · something you can see coming",
             "ar": "going to",
             "arDef": "خطة قُرّرت سابقاً · شيء تراه قادماً", "icon": "agenda"},
            {"term": "present continuous",
             "def": "an arrangement already fixed — the tense of a diary",
             "ar": "المضارع المستمر",
             "arDef": "ترتيب مُثبّت فعلاً — زمن المفكّرة", "icon": "calendar2"},
            {"term": "after I think / I hope",
             "def": "use will, not going to",
             "ar": "بعد I think / I hope", "arDef": "استخدم will لا going to",
             "icon": "question"},
            {"term": "a booked flight, an agreed time",
             "def": "present continuous, every time",
             "ar": "رحلة محجوزة، وقت مُتّفق عليه",
             "arDef": "المضارع المستمر، في كل مرة", "icon": "globe_scan"},
            {"term": "won't",
             "def": "will not — a prediction in the negative",
             "ar": "won't", "arDef": "will not — تنبّؤ منفيّ", "icon": "freeze"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Before you choose, ask when it was decided. Now — will. "
              "Earlier — going to. Already in the diary, with a time and other "
              "people — present continuous.",
        "ar": "قبل أن تختار، اسأل متى قُرّر. الآن — will. سابقاً — going to. "
              "في المفكّرة أصلاً، بوقت وأشخاص آخرين — المضارع المستمر.",
        "icon": "calendar2"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Say three sentences about your own week: one WILL, one GOING "
              "TO, and one arrangement already in your diary.",
        "ar": "قل ثلاث جمل عن أسبوعك: واحدة بـ will، وواحدة بـ going to، "
              "وواحدة لترتيب في مفكّرتك أصلاً."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4gram")
