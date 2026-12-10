# -*- coding: utf-8 -*-
"""Unit 1, Grammar — present perfect vs past simple.

Treatment B: teach, ask, pause, reveal. Answers marked fromKey=True are
taken verbatim from the Student Book's own Answer Key (P2 A-J); the rest
are written for this video and should be checked by a human.
"""
import common
from common import teach

Q = common.blocks([
    (teach("We use the PRESENT PERFECT for a past action when we do not say "
           "exactly when it happened.",
           "نستخدم المضارع التام لفعل ماضٍ حين لا نذكر متى حدث بالضبط.",
           icon="two_clocks",
           note="have / has + past participle",
           noteAr="have / has + التصريف الثالث"),
     "Which sentence does NOT say exactly when?",
     "أي جملة لا تذكر الزمن بالضبط؟",
     ["We placed eleven orders in March.", "We have placed eleven orders."],
     1, 3,
     "No time is given, so the action still belongs to now — present perfect.",
     "لا يُذكر زمن، فالفعل ما زال ينتمي إلى الآن — المضارع التام.",
     "two_clocks", False),

    (teach("FOR goes with a length of time. SINCE goes with a point in time.",
           "for مع مدة زمنية، و since مع نقطة زمنية.",
           icon="calendar2",
           note="for one year · since last April",
           noteAr="for عام واحد · since نيسان الماضي"),
     "Rami has worked here ____ March.",
     "رامي يعمل هنا ____ آذار.",
     ["for", "since"], 1, 3,
     "March is a point in time, so we use since.",
     "آذار نقطة زمنية، لذلك نستخدم since.",
     "calendar2", True),

    (None,
     "He has been here ____ three months.",
     "هو هنا ____ ثلاثة أشهر.",
     ["for", "since"], 0, 3,
     "Three months is a length, so we use for.",
     "ثلاثة أشهر مدة، لذلك نستخدم for.",
     "clock_fast", True),

    (teach("ALREADY means earlier than we expected. It goes before the main verb.",
           "already تعني أبكر مما توقّعنا، وتأتي قبل الفعل الرئيسي.",
           icon="rush",
           note="It has already paid for itself.",
           noteAr="لقد غطّى كلفته بالفعل."),
     "Where does ALREADY go?",
     "أين تأتي already؟",
     ["We have already placed eleven orders.",
      "We have placed eleven orders already not."],
     0, 3,
     "Already sits between have and the past participle.",
     "already تقع بين have والتصريف الثالث.",
     "approve", False),

    (teach("YET means not until now. It goes at the END, in negatives and "
           "questions only.",
           "yet تعني «ليس حتى الآن»، وتأتي في النهاية، في النفي والسؤال فقط.",
           icon="clock_late",
           note="They haven’t paid yet. · Have the goods arrived yet?",
           noteAr="لم يدفعوا بعد. · هل وصلت البضائع بعد؟"),
     "Complete: They haven’t sent the catalogue ____.",
     "أكمل: لم يرسلوا الكتالوج ____.",
     ["already", "yet", "since"], 1, 3,
     "It is a negative, so the end word is yet.",
     "الجملة منفية، فالكلمة في النهاية هي yet.",
     "clock_late", True),

    (teach("Use the PAST SIMPLE when the time is finished: last year, in May, "
           "two days ago.",
           "استخدم الماضي البسيط حين ينتهي الزمن: العام الماضي، في أيار، قبل يومين.",
           icon="history_good",
           note="We sold 7,000 tonnes last year.",
           noteAr="بعنا سبعة آلاف طن العام الماضي."),
     "Ms. Chen ____ Damascus in April 2024.",
     "السيدة تشن ____ دمشق في نيسان 2024.",
     ["has visited", "visited"], 1, 3,
     "April 2024 is a finished time, so we use the past simple.",
     "نيسان 2024 زمن منتهٍ، لذلك نستخدم الماضي البسيط.",
     "history_good", True),

    (None,
     "We ____ eleven orders so far this year.",
     "____ أحد عشر طلباً حتى الآن هذا العام.",
     ["placed", "have placed"], 1, 3,
     "So far this year is not finished, so we use the present perfect.",
     "«حتى الآن هذا العام» زمن غير منتهٍ، لذلك نستخدم المضارع التام.",
     "po", True),

    (teach("Watch out! Never use the present perfect with a finished time.",
           "انتبه! لا تستخدم المضارع التام أبداً مع زمن منتهٍ.",
           icon="flag_alert",
           note="Not: We have sold it last year. Say: We sold it last year.",
           noteAr="لا تقل: We have sold it last year. بل: We sold it last year."),
     "Find the mistake: We have opened the shop last May.",
     "جد الخطأ: We have opened the shop last May.",
     ["We opened the shop last May.", "We have opened the shop in last May."],
     0, 5,
     "Last May is finished, so the verb must be the past simple: we opened.",
     "«أيار الماضي» زمن منتهٍ، فالفعل يجب أن يكون ماضياً بسيطاً: we opened.",
     "approve", True),

    (None,
     "Correct this: He has worked here since three years.",
     "صحّح: He has worked here since three years.",
     ["He has worked here for three years.",
      "He has worked here since three years ago."],
     0, 5,
     "Three years is a length of time, so it takes for, not since.",
     "ثلاث سنوات مدة زمنية، فتأخذ for لا since.",
     "clock_fast", True),

    (teach("After a WHEN question the time is always finished, so WHEN takes "
           "the past simple.",
           "بعد سؤال WHEN يكون الزمن منتهياً دائماً، لذا تأخذ WHEN الماضي البسيط.",
           icon="question",
           note="Not: When have the ship arrived? Say: When did the ship arrive?",
           noteAr="لا تقل: When have the ship arrived? بل: When did the ship arrive?"),
     "Which question is right?",
     "أي سؤال صحيح؟",
     ["When have the ship arrived?", "When did the ship arrive?"],
     1, 4,
     "When asks about a finished moment, so it uses did plus the base verb.",
     "when تسأل عن لحظة منتهية، فتستخدم did مع الفعل المجرد.",
     "approve", True),

    (teach("EVER asks about any time in your whole life. NEVER is the answer "
           "that means not once.",
           "ever تسأل عن أي وقت في حياتك كلها، و never هي الجواب الذي يعني ولا مرة.",
           icon="globe_scan",
           note="Have you ever imported machines? — Never.",
           noteAr="هل سبق أن استوردت آلات؟ — أبداً."),
     "Which answer uses NEVER correctly?",
     "أي جواب يستخدم never بشكل صحيح؟",
     ["I have never imported machines.", "I haven’t never imported machines."],
     0, 4,
     "Never is already negative, so the verb stays positive: have never.",
     "never منفية أصلاً، فيبقى الفعل مثبتاً: have never.",
     "no_stamp", False),

    (teach("Both tenses, same facts. The time word decides which one you use.",
           "الزمنان، والحقائق نفسها. كلمة الزمن هي التي تقرّر أيهما تستخدم.",
           icon="split",
           note="We have sold 9,000 tonnes this year. · We sold 7,000 tonnes last year.",
           noteAr="بعنا تسعة آلاف طن هذا العام. · بعنا سبعة آلاف طن العام الماضي."),
     "Alten IL ____ a third shop last month.",
     "ألتن إي إل ____ متجراً ثالثاً الشهر الماضي.",
     ["has opened", "opened"], 1, 4,
     "Last month is finished, so the past simple: opened.",
     "«الشهر الماضي» زمن منتهٍ، فالماضي البسيط: opened.",
     "shop", True),

    (None,
     "Altintash ____ its target yet.",
     "ألتنتاش ____ هدفها بعد.",
     ["hasn’t reached", "didn’t reach"], 0, 4,
     "Yet means the year is still open, so the present perfect.",
     "yet تعني أن العام ما زال مفتوحاً، لذلك المضارع التام.",
     "flag_alert", True),

    (teach("One rule to carry out of this unit.",
           "قاعدة واحدة تخرج بها من هذه الوحدة.",
           icon="approve",
           note="Finished time → past simple. Open time, or no time at all → "
                "present perfect.",
           noteAr="زمن منتهٍ ← الماضي البسيط. زمن مفتوح أو بلا زمن ← المضارع التام."),
     "The depot ____ 9,000 tonnes this year.",
     "باع المستودع ____ تسعة آلاف طن هذا العام.",
     ["sold", "has sold"], 1, 4,
     "This year is not over, so the present perfect: has sold.",
     "هذا العام لم ينتهِ، لذلك المضارع التام: has sold.",
     "steel", True),
])

LESSON = common.quiz(
    unit=common.UNIT[1], number="Grammar",
    title="Present perfect or past simple?",
    titleAr="المضارع التام أم الماضي البسيط؟",
    setting="Part 2 · for and since, already, yet and just, ever and never — "
            "and the one rule that decides",
    settingAr="الجزء الثاني · for و since، و already و yet و just، و ever و never "
              "— والقاعدة الواحدة التي تحسم",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "Teaches one idea at a time, with a picture",
             "ar": "يعلّم فكرة واحدة في كل مرة، مع صورة", "icon": "training"},
            {"en": "Then asks you a question and stops",
             "ar": "ثم يسألك سؤالاً ويتوقف", "icon": "question"},
            {"en": "You answer in the silence — the ring shows the time",
             "ar": "تجيب في الصمت — والحلقة تُظهر الوقت", "icon": "countdown"},
            {"en": "Then the answer, and why it is the answer",
             "ar": "ثم الجواب، ولماذا هو الجواب", "icon": "approve"},
        ],
        "teaser": {
            "en": "Fourteen questions. Answer out loud before the ring closes — "
                  "that is the whole exercise.",
            "ar": "أربعة عشر سؤالاً. أجب بصوت عالٍ قبل أن تُغلق الحلقة — هذا هو "
                  "التمرين كله."},
    },
    vocab={
        "headline": "The words of this grammar",
        "headlineAr": "مصطلحات هذه القواعد",
        "items": [
            {"term": "the past participle", "def": "the third form: bought, sent, sold",
             "ar": "التصريف الثالث", "arDef": "الشكل الثالث: bought، sent، sold",
             "icon": "three_docs"},
            {"term": "a finished time", "def": "last year, in May, two days ago",
             "ar": "زمن منتهٍ", "arDef": "العام الماضي، في أيار، قبل يومين",
             "icon": "history_good"},
            {"term": "an open time", "def": "this year, this month, so far",
             "ar": "زمن مفتوح", "arDef": "هذا العام، هذا الشهر، حتى الآن",
             "icon": "clock_fast"},
            {"term": "a length of time", "def": "three months, one year — takes FOR",
             "ar": "مدة زمنية", "arDef": "ثلاثة أشهر، عام — تأخذ for", "icon": "two_clocks"},
            {"term": "a point in time", "def": "March, last April — takes SINCE",
             "ar": "نقطة زمنية", "arDef": "آذار، نيسان الماضي — تأخذ since",
             "icon": "calendar2"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Do not ask which tense sounds right. Ask one question: is the "
              "time finished? If it is, past simple. If it is not, present perfect.",
        "ar": "لا تسأل أي زمن يبدو صحيحاً. اسأل سؤالاً واحداً: هل انتهى الزمن؟ "
              "إن انتهى فالماضي البسيط، وإن لم ينتهِ فالمضارع التام.",
        "icon": "split"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Report your own year in two sentences: one with “We have … "
              "since …” and one with “Last year we …”.",
        "ar": "اعرض عامك في جملتين: واحدة بـ «We have … since …» وأخرى بـ "
              "«Last year we …»."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u1gram")
