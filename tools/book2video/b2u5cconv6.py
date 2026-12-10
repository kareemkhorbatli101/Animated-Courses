# -*- coding: utf-8 -*-
"""Unit 5 case pack, Conversation 6 — the E in ETA."""
import common
import _u5spk as S

SPK = S.pair(("tarek", S.TAREK_HO), ("rami", S.RAMI_HO))

T = common.turns([
    ("tarek", "Rami, we paid a day of labour to unload a ship that was not "
              "there. Explain it to me in one sentence.",
     "رامي، دفعنا يوم عمالة لتفريغ سفينة لم تكن هناك. اشرحها لي في جملة "
     "واحدة.",
     "firm",
     [{"at": "labour", "icon": "write_off", "label": "a day of labour, wasted"}]),
    ("rami", "The ETA was the twenty-fifth. The vessel arrived on the "
             "twenty-eighth.",
     "كان الوصول المتوقّع في الخامس والعشرين. ووصلت السفينة في الثامن "
     "والعشرين.",
     "clear",
     [{"at": "ETA", "icon": "due_date", "label": "ETA 25th · arrived 28th"}]),
    ("tarek", "And whose fault is three days?",
     "وخطأ مَن ثلاثة أيام؟",
     "neutral",
     [{"at": "fault", "icon": "question", "label": "“whose fault?”"}]),
    ("rami", "Nobody's. Weather, and a berth that was occupied. Three days "
             "is an ordinary voyage, not a bad one.",
     "لا أحد. طقس، ومرسى كان مشغولاً. وثلاثة أيام رحلة عادية، لا سيّئة.",
     "clear",
     [{"at": "Nobody", "icon": "cargo_ship", "label": "nobody's fault"}]),
    ("tarek", "Then why did the depot book men?",
     "فلماذا حجز المستودع رجالاً؟",
     "firm",
     [{"at": "book", "icon": "users_group", "label": "why book men?"}]),
    ("rami", "Because the ETA was circulated as a date, and three "
             "departments planned against it as a fact. Only Samir planned "
             "against a range.",
     "لأنّ الوصول المتوقّع عُمّم كتاريخ، وخطّطت ثلاث دوائر عليه كحقيقة. "
     "وسمير وحده خطّط على مدة.",
     "serious",
     [{"at": "circulated", "icon": "broadcast", "label": "circulated as a date"}]),
    ("tarek", "Because Samir knows what the E stands for.",
     "لأنّ سمير يعرف ما يعنيه الحرف الأول.",
     "wry",
     [{"at": "stands", "icon": "training", "label": "he knows what it means"}]),
    ("rami", "Estimated. It is in the abbreviation and nobody reads it.",
     "«متوقّع». وهو في الاختصار ولا يقرأه أحد.",
     "wry",
     [{"at": "Estimated", "icon": "two_clocks", "label": "estimated"}]),
    ("tarek", "So what are you going to change? Not a system. I do not want "
              "a system.",
     "فما الذي ستغيّره؟ ليس نظاماً. لا أريد نظاماً.",
     "firm",
     [{"at": "system", "icon": "no_edit", "label": "“I do not want a system”"}]),
    ("rami", "One line in every internal message. The ETA, and underneath "
             "it, the date from which the depot should be ready. ETA plus "
             "three.",
     "سطر واحد في كل رسالة داخلية. الوصول المتوقّع، وتحته التاريخ الذي "
     "ينبغي أن يكون المستودع جاهزاً منه. المتوقّع زائد ثلاثة.",
     "decisive",
     [{"at": "underneath", "icon": "two_docs", "label": "two dates, one line"}]),
    ("tarek", "And labour is booked against the second date.",
     "ويُحجز العمال مقابل التاريخ الثاني.",
     "clear",
     [{"at": "second", "icon": "block_rule", "label": "labour: the second date"}]),
    ("rami", "Only against the second date. The first one is information. "
             "The second one is a commitment.",
     "مقابل التاريخ الثاني فقط. فالأول معلومة. والثاني التزام.",
     "firm",
     [{"at": "commitment", "icon": "handwritten", "label": "information · commitment"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[5], number="Case Conversation 6",
    title="The E in ETA",
    titleAr="الحرف الأول في «الوصول المتوقّع»",
    setting="Case pack · three days after a vessel did not arrive, and a "
            "General Manager who does not want a new system",
    settingAr="حزمة الحالات · بعد ثلاثة أيام من عدم وصول سفينة، ومدير عام "
              "لا يريد نظاماً جديداً",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What was paid for and wasted",
             "ar": "ما دُفع وأُهدر", "icon": "write_off"},
            {"en": "Whose fault three days is",
             "ar": "خطأ مَن ثلاثة أيام", "icon": "cargo_ship"},
            {"en": "What the E stands for",
             "ar": "ما يعنيه الحرف الأول", "icon": "two_clocks"},
            {"en": "The one line that fixes it",
             "ar": "السطر الواحد الذي يصلحها", "icon": "handwritten"},
        ],
        "teaser": {
            "en": "Nobody was at fault and money was still wasted. Listen "
                  "for a manager who refuses a system and gets a better "
                  "answer because of it.",
            "ar": "لم يكن أحد مخطئاً وأُهدر المال مع ذلك. استمع لمدير يرفض "
                  "نظاماً فيحصل على جواب أفضل بسبب ذلك."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Explain it to me in one sentence.",
             "def": "ask for the cause, not the story",
             "ar": "اشرحها لي في جملة واحدة",
             "arDef": "اطلب السبب لا الحكاية", "icon": "question"},
            {"term": "Three days is an ordinary voyage, not a bad one.",
             "def": "say what normal looks like",
             "ar": "ثلاثة أيام رحلة عادية، لا سيّئة",
             "arDef": "قل كيف يبدو العادي", "icon": "cargo_ship"},
            {"term": "The ETA was circulated as a date.",
             "def": "name the exact act that caused it",
             "ar": "عُمّم الوصول المتوقّع كتاريخ",
             "arDef": "سمِّ الفعل الذي سبّبها بالضبط", "icon": "broadcast"},
            {"term": "I do not want a system.",
             "def": "refuse a fix bigger than the problem",
             "ar": "لا أريد نظاماً",
             "arDef": "ارفض حلاً أكبر من المشكلة", "icon": "no_edit"},
            {"term": "One line in every internal message.",
             "def": "the smallest change that works",
             "ar": "سطر واحد في كل رسالة داخلية",
             "arDef": "أصغر تغيير ينجح", "icon": "two_docs"},
            {"term": "The first one is information. The second one is a "
                     "commitment.",
             "def": "two dates, two different jobs",
             "ar": "الأول معلومة. والثاني التزام",
             "arDef": "تاريخان، ومهمّتان مختلفتان", "icon": "handwritten"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Circulate an estimate as an estimate and a commitment as a "
              "commitment, and let the person who can actually see the ship "
              "carry the difference between them.",
        "ar": "عمّم التقدير كتقدير والالتزام كالتزام، ودع من يرى السفينة "
              "فعلاً يحمل الفرق بينهما.",
        "icon": "delegate"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did Al-Hasan pay for, and why was it wasted?",
             "ar": "علامَ دفعت الحسن، ولماذا أُهدر؟"},
            {"en": "How late was the vessel, and whose fault was it?",
             "ar": "كم تأخّرت السفينة، وخطأ مَن كان؟"},
            {"en": "Why did the depot book labour?",
             "ar": "لماذا حجز المستودع عمالاً؟"},
            {"en": "What does the E in ETA stand for?",
             "ar": "ما يعنيه الحرف الأول في «الوصول المتوقّع»؟"},
            {"en": "What is the difference between the two dates?",
             "ar": "ما الفرق بين التاريخين؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A must account for money wasted on something that was "
              "nobody's fault. B does not want a new system and will only "
              "accept a change that fits on one line. End with that line, "
              "and with who is bound by it.",
        "ar": "أ يجب أن يبرّر مالاً أُهدر على ما لم يكن خطأ أحد. وب لا يريد "
              "نظاماً جديداً ولا يقبل إلا تغييراً يتّسع في سطر. اختموا بذلك "
              "السطر، وبمن يلزمه."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5cconv6")
