# -*- coding: utf-8 -*-
"""Unit 2, Grammar — Part 2: must, have to, mustn't, don't have to, can.

Treatment B. Every answer here is marked fromKey=True: all fourteen come from
the Student Book's own Answer Key (P2 A, B, C, D, G, I).
"""
import common
from common import teach

Q = common.blocks([
    (teach("MUST and HAVE TO both say that something is necessary. They are "
           "very close in meaning.",
           "«must» و«have to» كلاهما يقول إن شيئاً ضروري. وهما قريبان جداً في "
           "المعنى.",
           icon="block_rule",
           note="must = a rule we make ourselves · have to = a rule from "
                "outside",
           noteAr="must = قاعدة نضعها نحن · have to = قاعدة تأتي من الخارج"),
     "“Every new supplier ____ send a trade licence.” (our own rule)",
     "«على كل مورّد جديد أن ____ رخصة تجارية». (قاعدتنا نحن)",
     ["mustn't", "must"], 1, 3,
     "It is necessary, and it is our own rule — so must.",
     "هو ضروري، وهو قاعدتنا نحن — إذاً must.",
     "stamp_ok", True),

    (None,
     "“The enquiry ____ be in writing.”",
     "«على الاستفسار أن ____ كتابةً».",
     ["doesn't have to", "must"], 1, 3,
     "In writing is necessary, not optional. Must be in writing.",
     "الكتابة ضرورية لا اختيارية. must be in writing.",
     "email_doc", True),

    (teach("MUSTN'T means it is forbidden. Never do it.",
           "«mustn't» تعني أنه محرَّم. لا تفعله أبداً.",
           icon="padlock",
           note="You mustn't pay before the goods arrive = never do it.",
           noteAr="You mustn't pay before the goods arrive = لا تفعله أبداً."),
     "“You ____ sign a contract over $50,000 without the board.”",
     "«لا ____ أن توقّع عقداً فوق خمسين ألف دولار دون المجلس».",
     ["don't have to", "mustn't"], 1, 3,
     "It is forbidden, not merely unnecessary — so mustn't.",
     "هو محرَّم، لا غير ضروري فقط — إذاً mustn't.",
     "padlock", True),

    (None,
     "“We ____ forget to ask for references.”",
     "«لا ____ أن ننسى طلب المراجع».",
     ["don't have to", "mustn't"], 1, 3,
     "Forgetting is forbidden. We mustn't forget.",
     "النسيان محرَّم. We mustn't forget.",
     "ref_line", True),

    (teach("Here is the most useful difference in this unit.",
           "وهذا أنفع فرق في هذه الوحدة.",
           icon="swap",
           note="MUSTN'T = forbidden · DON'T HAVE TO = not necessary, but you "
                "may",
           noteAr="MUSTN'T = محرَّم · DON'T HAVE TO = غير ضروري، لكن يمكنك"),
     "“You ____ take the cheapest offer. You can choose.”",
     "«لا ____ أن تأخذ أرخص عرض. فلك أن تختار».",
     ["mustn't", "don't have to"], 1, 4,
     "You are free to take it or not — not necessary, so don't have to.",
     "أنت حر في أخذه أو تركه — غير ضروري، إذاً don't have to.",
     "scale_fair", True),

    (None,
     "“You ____ tell a supplier what another supplier charges.”",
     "«لا ____ أن تخبر مورّداً بما يتقاضاه مورّد آخر».",
     ["don't have to", "mustn't"], 1, 4,
     "That is forbidden — it would break the other supplier's trust. "
     "Mustn't.",
     "هذا محرَّم — فهو يخرق ثقة المورّد الآخر. mustn't.",
     "no_edit", True),

    (None,
     "“We ____ answer today. The deadline is Friday.”",
     "«لا ____ أن نجيب اليوم. فالموعد النهائي الجمعة».",
     ["mustn't", "don't have to"], 1, 4,
     "Answering today is not necessary — Friday is fine. Don't have to.",
     "الإجابة اليوم غير ضرورية — الجمعة مقبولة. don't have to.",
     "calendar_fri", True),

    (teach("HAVE TO changes in the third person: he, she, it and a company "
           "name all take HAS TO.",
           "«have to» تتغيّر في الغائب المفرد: he وshe وit واسم الشركة كلها "
           "تأخذ HAS TO.",
           icon="role_card",
           note="I/you/we/they have to · he/she/it/Chemac has to",
           noteAr="I/you/we/they have to · he/she/it/Chemac has to"),
     "“Rami ____ find a supplier for machines.”",
     "«على رامي أن ____ مورّداً للآلات».",
     ["have to", "has to"], 1, 3,
     "Rami is he — one person — so has to.",
     "رامي هو he — شخص واحد — إذاً has to.",
     "role_card", True),

    (None,
     "“Chemac ____ stop the line when the machine breaks.”",
     "«على شيماك أن ____ الخط حين تتعطل الآلة».",
     ["have to", "has to"], 1, 3,
     "A company name is one thing — it, not they. Has to.",
     "اسم الشركة شيء واحد — it لا they. has to.",
     "factory", True),

    (teach("CAN is for what is allowed and for what is possible. CAN'T is for "
           "what is not.",
           "«can» لما هو مسموح ولما هو ممكن. و«can't» لما ليس كذلك.",
           icon="door_open",
           note="Westgate can supply two machines · You can't order over "
                "$50,000 alone",
           noteAr="Westgate can supply two machines · لا يمكنك الطلب فوق "
                  "خمسين ألفاً وحدك"),
     "“You ____ order over $50,000 alone — ask the board.”",
     "«لا ____ أن تطلب فوق خمسين ألف دولار وحدك — اسأل المجلس».",
     ["can", "can't"], 1, 3,
     "You are not permitted to do it alone, so can't.",
     "غير مسموح لك أن تفعلها وحدك، إذاً can't.",
     "padlock", True),

    (None,
     "Ask for the catalogue politely: “____ I see the catalogue, please?”",
     "اطلب الكتالوج بلطف: «____ أن أرى الكتالوج من فضلك؟»",
     ["Must", "Can"], 1, 3,
     "Can I…? asks permission politely. Must I…? asks about necessity.",
     "«?…Can I» تطلب الإذن بلطف. و«?…Must I» تسأل عن الضرورة.",
     "books_close", True),

    (teach("Watch the form. MUST never takes TO, and it never takes -s.",
           "انتبه للصيغة. «must» لا تأخذ «to» أبداً، ولا تأخذ «s-» أبداً.",
           icon="patch",
           note="must write ✓ · must to write ✗ · she musts ✗",
           noteAr="must write ✓ · must to write ✗ · she musts ✗"),
     "Correct the mistake: “We must to write three enquiries.”",
     "صحّح الخطأ: «We must to write three enquiries».",
     ["We musts write three enquiries.", "We must write three enquiries."],
     1, 4,
     "Must takes the bare verb. Drop the to: we must write.",
     "«must» تأخذ الفعل المجرّد. احذف «to»: we must write.",
     "patch", True),

    (None,
     "Correct the mistake: “He have to check the licence.”",
     "صحّح الخطأ: «He have to check the licence».",
     ["He has to check the licence.", "He must to check the licence."],
     0, 4,
     "He is third person, so has to — and must never takes to.",
     "«He» غائب مفرد، إذاً has to — و«must» لا تأخذ «to» أبداً.",
     "role_card", True),

    (None,
     "Correct the mistake: “You don't must pay today.”",
     "صحّح الخطأ: «You don't must pay today».",
     ["You don't have to pay today.", "You mustn't pay today."],
     0, 4,
     "Must has no don't form. The meaning is “not necessary”, so: don't have "
     "to pay.",
     "«must» لا صيغة «don't» لها. والمعنى «غير ضروري»، إذاً: don't have to "
     "pay.",
     "swap", True),
])

LESSON = common.quiz(
    unit=common.UNIT[2], number="Grammar",
    title="Must, have to, mustn't, don't have to",
    titleAr="must وhave to وmustn't وdon't have to",
    setting="Part 2 · two ways to say something is necessary, and the one "
            "difference that costs people money",
    settingAr="الجزء الثاني · طريقتان لقول إن شيئاً ضروري، والفرق الوحيد الذي "
              "يكلّف الناس مالاً",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "A rule, a picture, and the form written out",
             "ar": "قاعدة وصورة والصيغة مكتوبة", "icon": "training"},
            {"en": "Then a question — and the video waits",
             "ar": "ثم سؤال — والفيديو ينتظر", "icon": "question"},
            {"en": "Answer out loud before the ring closes",
             "ar": "أجب بصوت عالٍ قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, with the reason",
             "ar": "ثم الجواب، مع السبب", "icon": "approve"},
        ],
        "teaser": {
            "en": "“You mustn't pay today” and “you don't have to pay today” "
                  "look like the same sentence. One forbids you. The other "
                  "sets you free.",
            "ar": "«You mustn't pay today» و«you don't have to pay today» "
                  "تبدوان الجملة نفسها. إحداهما تمنعك، والأخرى تحرّرك."},
    },
    vocab={
        "headline": "The form, in one screen",
        "headlineAr": "الصيغة في شاشة واحدة",
        "items": [
            {"term": "must + verb", "def": "necessary — our own rule",
             "ar": "must + فعل", "arDef": "ضروري — قاعدتنا نحن",
             "icon": "block_rule"},
            {"term": "have to / has to + verb",
             "def": "necessary — a rule from outside",
             "ar": "have to / has to + فعل", "arDef": "ضروري — قاعدة من الخارج",
             "icon": "role_card"},
            {"term": "mustn't + verb", "def": "forbidden — never do it",
             "ar": "mustn't + فعل", "arDef": "محرَّم — لا تفعله أبداً",
             "icon": "padlock"},
            {"term": "don't have to + verb",
             "def": "not necessary — but you may",
             "ar": "don't have to + فعل", "arDef": "غير ضروري — لكن يمكنك",
             "icon": "door_open"},
            {"term": "can + verb", "def": "allowed, or possible",
             "ar": "can + فعل", "arDef": "مسموح، أو ممكن", "icon": "padlock_open"},
            {"term": "must takes no “to”, no “-s”",
             "def": "must write, not must to write or musts",
             "ar": "must بلا «to» وبلا «s-»",
             "arDef": "must write لا must to write ولا musts", "icon": "patch"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Ask one question and the choice makes itself: is the thing "
              "forbidden, or simply not needed? Forbidden is mustn't. Not "
              "needed is don't have to. And must never takes to.",
        "ar": "اسأل سؤالاً واحداً فيتّضح الاختيار: هل الشيء محرَّم أم غير لازم "
              "فقط؟ المحرَّم mustn't، وغير اللازم don't have to. و«must» لا "
              "تأخذ «to» أبداً.",
        "icon": "swap"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Say one thing you have to do in your job, and one thing you "
              "don't have to do. Then one thing you mustn't do.",
        "ar": "قل شيئاً عليك أن تفعله في عملك، وشيئاً لا يلزمك فعله. ثم شيئاً "
              "لا يجوز لك فعله."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2gram")
