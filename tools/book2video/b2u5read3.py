# -*- coding: utf-8 -*-
"""Unit 5, Reading 3 — Part 8: one name, eleven days."""
import common

P = common.paras([
    ("Forty-eight in, forty-eight checked", "ثمانٍ وأربعون دخلت، وثمانٍ "
     "وأربعون فُحصت", "damascus", [
        ("On Thursday evening the last truck turns into the depot yard.",
         "مساء الخميس تنعطف آخر شاحنة إلى ساحة المستودع.",
         [{"at": "truck", "icon": "lorry", "label": "the last truck, Thursday"}]),
        ("Forty-eight containers in, forty-eight checked, one with a bent "
         "door and a photograph to go with it.",
         "ثمانٍ وأربعون حاوية دخلت، وثمانٍ وأربعون فُحصت، واحدة بباب منثنٍ "
         "وصورة ترافقها.",
         [{"at": "bent", "icon": "crate", "label": "48 in · one bent door"}]),
        ("Nothing was lost, and no storage was paid.",
         "لم يُفقد شيء، ولم تُدفع أجور تخزين.",
         [{"at": "storage", "icon": "approve", "label": "no storage paid"}]),
    ]),
    ("What did the near miss cost?", "كم كلّفت النجاة بالكاد؟", "boardroom", [
        ("At the review, Mr. Tarek asks what the near miss cost. Rami has "
         "the figures.",
         "في المراجعة، يسأل السيد طارق كم كلّفت النجاة بالكاد. وعند رامي "
         "الأرقام.",
         [{"at": "figures", "icon": "ledger", "label": "he has the figures"}]),
        ("The courier was ninety dollars. Mr. Samir's afternoon was free, "
         "because he works for the Group.",
         "البريد السريع تسعون دولاراً. وبعد ظهر السيد سمير كان مجّاناً، "
         "لأنه يعمل للمجموعة.",
         [{"at": "ninety", "icon": "price_tag", "label": "$90 for the courier"}]),
        ("And if the certificate had been sent two days later, the "
         "consignment would have been held: five free days, then storage and "
         "demurrage on forty-eight containers.",
         "ولو أُرسلت الشهادة بعد يومين، لاحتُجزت الشحنة: خمسة أيام مجّانية، "
         "ثم تخزين وأرضيات على ثمانٍ وأربعين حاوية.",
         [{"at": "held", "icon": "two_clocks", "label": "two days later → held"}]),
        ("At a rate Rami does not want to say out loud.",
         "بنسبة لا يريد رامي أن يقولها بصوت عالٍ.",
         [{"at": "loud", "icon": "cash_tight", "label": "a rate he will not say"}]),
    ]),
    ("Reading bought us the shipment", "القراءة اشترت لنا الشحنة",
     "boardroom", [
        ("“So ninety dollars bought us the whole shipment,” says Mr. Tarek.",
         "يقول السيد طارق: «فتسعون دولاراً اشترت لنا الشحنة كلها».",
         [{"at": "bought", "icon": "handshake", "label": "“$90 bought the shipment”"}]),
        ("“No,” says Mr. Samir. “Reading bought us the shipment. The courier "
         "was just delivery.”",
         "يقول السيد سمير: «لا. القراءة اشترت لنا الشحنة. والبريد السريع "
         "كان التوصيل فقط».",
         [{"at": "Reading", "icon": "training", "label": "reading, not the courier"}]),
        ("Everyone laughs, but he is not joking, and he says the thing he "
         "has been waiting to say all month.",
         "يضحك الجميع، لكنه لا يمزح، ويقول الشيء الذي كان ينتظر قوله الشهر "
         "كله.",
         [{"at": "waiting", "icon": "role_card", "label": "what he waited to say"}]),
    ]),
    ("Checked when they are issued", "تُدقَّق حين تُصدَر", "boardroom", [
        ("“The documents are not checked when the ship arrives. They are "
         "checked when they are issued.”",
         "«لا تُدقَّق الوثائق حين تصل السفينة. بل تُدقَّق حين تُصدَر».",
         [{"at": "issued", "icon": "stamp_ok", "label": "checked when issued"}]),
        ("“By then the ship is still being loaded, and a mistake costs an "
         "email.”",
         "«وتكون السفينة آنذاك ما زالت تُحمّل، فيكلّف الخطأ بريداً "
         "إلكترونياً».",
         [{"at": "email", "icon": "email_doc", "label": "a mistake costs an email"}]),
        ("Mr. Tarek writes it down.",
         "يكتبها السيد طارق.",
         [{"at": "writes", "icon": "handwritten", "label": "he writes it down"}]),
    ]),
    ("A rule that fits on one line", "قاعدة تتّسع في سطر واحد", "damascus", [
        ("From now on, the full document set is read within forty-eight "
         "hours of issue, by Komosh, every time.",
         "من الآن، تُقرأ مجموعة الوثائق كاملةً خلال ثمانٍ وأربعين ساعة من "
         "الإصدار، من كوموش، في كل مرة.",
         [{"at": "forty", "icon": "calendar2", "label": "within 48 hours of issue"}]),
        ("Not when the vessel is announced, and not when it docks.",
         "لا حين تُعلن السفينة، ولا حين ترسو.",
         [{"at": "docks", "icon": "no_edit", "label": "not on arrival"}]),
        ("The rule fits on one line, and it was bought with ninety dollars "
         "and one bad afternoon.",
         "تتّسع القاعدة في سطر واحد، وقد اشتُريت بتسعين دولاراً وبعد ظهر "
         "سيّئ واحد.",
         [{"at": "line", "icon": "log_list", "label": "one line, $90, one afternoon"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[5], number="Reading 3",
    title="One name, eleven days",
    titleAr="اسم واحد، أحد عشر يوماً",
    setting="Part 8 · the review after the shipment landed, and the rule "
            "that ninety dollars bought",
    settingAr="الجزء الثامن · المراجعة بعد وصول الشحنة، والقاعدة التي "
              "اشترتها تسعون دولاراً",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What arrived, and in what condition",
             "ar": "ما وصل، وبأيّ حال", "icon": "crate"},
            {"en": "What the near miss actually cost",
             "ar": "ما كلّفته النجاة بالكاد فعلاً", "icon": "price_tag"},
            {"en": "What Mr. Samir says really saved it",
             "ar": "ما يقول السيد سمير إنه أنقذها حقاً", "icon": "training"},
            {"en": "The new rule, in one line",
             "ar": "القاعدة الجديدة، في سطر واحد", "icon": "log_list"},
        ],
        "teaser": {
            "en": "Ninety dollars and one careful afternoon stood between a "
                  "shipment that arrived on time and forty-eight containers "
                  "paying for their own storage.",
            "ar": "تسعون دولاراً وبعد ظهر واحد متأنٍّ وقفا بين شحنة وصلت في "
                  "موعدها وثمانٍ وأربعين حاوية تدفع ثمن تخزينها."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a near miss",
             "def": "an accident that almost happened",
             "ar": "نجاة بالكاد", "arDef": "حادث كاد أن يحدث", "icon": "alert_mail"},
            {"term": "to be issued", "def": "to be officially given out",
             "ar": "يُصدَر", "arDef": "يُمنح رسمياً", "icon": "stamp_ok"},
            {"term": "the yard", "def": "the open space at a depot",
             "ar": "الساحة", "arDef": "المساحة المفتوحة في المستودع",
             "icon": "crate"},
            {"term": "out loud",
             "def": "said at a volume everyone can hear",
             "ar": "بصوت عالٍ", "arDef": "مقول بصوت يسمعه الجميع",
             "icon": "broadcast"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Check documents when they are issued, not when the ship "
              "arrives. At issue a mistake costs an email; at the quay it "
              "costs storage on every container you own.",
        "ar": "دقّق الوثائق حين تُصدَر، لا حين تصل السفينة. فعند الإصدار "
              "يكلّف الخطأ بريداً إلكترونياً؛ وعلى الرصيف يكلّف تخزيناً على "
              "كل حاوية تملكها.",
        "icon": "calendar2"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "How many containers arrived, and in what condition?",
             "ar": "كم حاوية وصلت، وبأيّ حال؟"},
            {"en": "What did the courier cost?",
             "ar": "كم كلّف البريد السريع؟"},
            {"en": "What would have happened if the certificate had been two "
                   "days later?",
             "ar": "ماذا كان سيحدث لو تأخّرت الشهادة يومين؟"},
            {"en": "What does Mr. Samir say really saved the shipment?",
             "ar": "ما يقول السيد سمير إنه أنقذ الشحنة حقاً؟"},
            {"en": "What is the new rule?",
             "ar": "ما القاعدة الجديدة؟"},
        ],
    },
    discussion={
        "headline": "Discuss",
        "headlineAr": "ناقش",
        "en": "Why is a rule that costs nothing often the hardest one to "
              "start? What in your work should be checked earlier than it "
              "is?",
        "ar": "لماذا تكون القاعدة التي لا تكلّف شيئاً أصعب ما يُبدأ به "
              "غالباً؟ وما الذي في عملك ينبغي أن يُدقَّق أبكر مما يُدقَّق؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5read3")
