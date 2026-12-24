# -*- coding: utf-8 -*-
"""Companion Unit 9, Listening 4 — Audio 4: Who was supposed to telephone?

Three speakers. Mr. Haitham joins from the extras strip.
"""
import common
from common import cue

SPK = {
    "tarek": common.person("tarek", "the meeting room", "staff_room",
                           "left", placeAr="قاعة الاجتماعات"),
    "bilal": common.person("bilal", "the meeting room", "staff_room",
                           "right", placeAr="قاعة الاجتماعات"),
    "haitham": common.person("haitham", "the meeting room", "staff_room",
                             "right", placeAr="قاعة الاجتماعات"),
}

EXTRAS = [{"name": "Mr. Haitham · the depot", "look": "kamau",
           "sp": "haitham"}]

D = [
    ("tarek", "Monday afternoon. Who was supposed to telephone the customer?",
     "بعد ظهر الاثنين. من كان من المفترض أن يتصل بالزبون؟", "neutral",
     [cue("supposed", "question", "who WAS SUPPOSED to?", tone="key",
          term=True)]),
    ("haitham", "I thought the depot was doing it.",
     "ظننت أن المستودع يتولى ذلك.", "concerned",
     [cue("thought", "no_name", "“I thought…”", tone="warn")]),
    ("bilal", "The depot thought Rami was doing it.",
     "والمستودع ظن أن رامي يتولى ذلك.", "concerned",
     [cue("thought", "no_name", "“they thought…”", tone="bad")]),
    ("tarek", "How many people knew about the breakdown by midday?",
     "كم شخصاً كان يعرف بالعطل بحلول الظهر؟", "neutral",
     [cue("knew", "users_group", "how many knew?", tone="key")]),
    ("bilal", "Four.",
     "أربعة.", "neutral",
     [cue("Four", "variance", "four people knew", tone="bad")]),
    ("tarek", "Four people knew, and the customer telephoned us twice.",
     "أربعة كانوا يعرفون، والزبون اتصل بنا مرتين.", "concerned",
     [cue("twice", "phone_call", "he called us · twice", tone="bad")]),
    ("haitham", "Nobody was hiding it.",
     "لم يكن أحد يخفيه.", "concerned",
     [cue("hiding", "shield", "nobody was hiding it")]),
    ("tarek", "I know. The question had no owner, so it had no answer.",
     "أعرف. لم يكن للسؤال صاحب، فلم يكن له جواب.", "neutral",
     [cue("owner", "role_card", "no owner → no answer", tone="key",
          term=True)]),
    ("bilal", "Then we give it one.",
     "إذاً نعطيه صاحباً.", "neutral",
     [cue("give", "approve", "give it an owner", tone="good")]),
    ("tarek", "One name, two hours, no exceptions. Put it in the plan.",
     "اسم واحد، وساعتان، ولا استثناءات. ضعها في الخطة.", "neutral",
     [cue("name", "block_rule", "one name · two hours · no exceptions",
          tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[9], number="Listening 4 · Audio 4",
    mode="meeting",
    title="Who was supposed to telephone?",
    titleAr="من كان من المفترض أن يتصل؟",
    setting="a meeting room · three people, and a question with no owner",
    settingAr="قاعة اجتماعات · ثلاثة أشخاص وسؤال بلا صاحب",
    speakers=SPK,
    extras=EXTRAS,
    extrasCap="also in the room",
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("What each man thought somebody else was doing",
          "ماذا ظن كل منهم أن غيره يفعله", "no_name"),
         ("How many people knew by midday",
          "كم شخصاً كان يعرف بحلول الظهر", "users_group"),
         ("How many times the customer telephoned",
          "كم مرة اتصل الزبون", "phone_call"),
         ("The rule that goes into the plan",
          "القاعدة التي تدخل الخطة", "block_rule")],
        "Four people knew and nobody telephoned. Not one of them did "
        "anything wrong, which is exactly the problem.",
        "أربعة كانوا يعرفون ولم يتصل أحد. ولم يخطئ أحد منهم، وهذه هي المشكلة "
        "بالضبط."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("supposed to", "expected to, as the plan says",
          "من المفترض أن", "متوقع منه بحسب الخطة", "agenda"),
         ("an owner", "the one person responsible for a task", "صاحب مهمة",
          "الشخص الواحد المسؤول عن المهمة", "role_card"),
         ("an action plan", "what will be done, by whom, by when",
          "خطة عمل", "ما سيُنجز ومن يُنجزه ومتى", "log_list"),
         ("an exception", "a case where the rule does not apply", "استثناء",
          "حالة لا تنطبق عليها القاعدة", "split"),
         ("a consequence", "what follows from something", "نتيجة",
          "ما يترتب على أمر", "growth_arrow")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "A task shared between four people belongs to none of them. One "
        "name, one deadline, no exceptions — written into the plan, not "
        "agreed in a room.",
        "المهمة الموزعة على أربعة ليست لأحدهم. اسم واحد وموعد واحد ولا "
        "استثناءات — مكتوبة في الخطة لا متفق عليها في غرفة.",
        "role_card"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What did Mr. Haitham think was happening?",
          "ماذا ظن السيد هيثم أنه يحدث؟"),
         ("What did the depot think?", "وماذا ظن المستودع؟"),
         ("How many people knew by midday?",
          "كم شخصاً كان يعرف بحلول الظهر؟"),
         ("What does Mr. Tarek say about the question?",
          "ماذا يقول السيد طارق عن السؤال؟"),
         ("What exactly goes into the plan?",
          "ما الذي يدخل الخطة بالضبط؟")]),
    discussion=common.talk(
        "Mr. Tarek says nobody was hiding anything — the question simply had "
        "no owner. Which questions at your work have no owner today?",
        "يقول السيد طارق إن أحداً لم يخفِ شيئاً، بل إن السؤال لم يكن له صاحب. "
        "فأي أسئلة في عملك بلا صاحب اليوم؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u9a4")
