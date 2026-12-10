# -*- coding: utf-8 -*-
"""Unit 3 case pack, Text 2 — valid until Friday, in which country?"""
import common

P = common.paras([
    ("Ten minutes to five", "عشر دقائق قبل الخامسة", "damascus", [
        ("The second Westgate offer was for coated sheet, and it carried the "
         "same line as the first: valid until 31 October.",
         "كان عرض ويستغيت الثاني لصفائح مطليّة، وحمل السطر نفسه كالأول: ساري "
         "حتى الحادي والثلاثين من تشرين الأول.",
         [{"at": "valid", "icon": "due_date", "label": "valid until 31 October"}]),
        ("Rami had the approval he needed by the afternoon of the "
         "thirty-first, and he sent the confirmation at ten minutes to five, "
         "Damascus time.",
         "حصل رامي على الموافقة التي يحتاجها بعد ظهر الحادي والثلاثين، وأرسل "
         "التأكيد عند عشر دقائق قبل الخامسة بتوقيت دمشق.",
         [{"at": "five", "icon": "email_confirm", "label": "16:50, Damascus"}]),
        ("He noted the time in the file, because he had learned to note "
         "times.",
         "وسجّل الوقت في الملف، لأنه تعلّم أن يسجّل الأوقات.",
         [{"at": "noted", "icon": "log_list", "label": "he noted the time"}]),
    ]),
    ("Two records, both true", "سجلّان، وكلاهما صحيح", "port", [
        ("On 3 November Westgate wrote back politely. The offer had expired, "
         "they said, and the new price was twenty-two dollars a tonne higher.",
         "في الثالث من تشرين الثاني ردّت ويستغيت بلطف. قالوا إن العرض انتهى، "
         "وإن السعر الجديد أعلى باثنين وعشرين دولاراً للطن.",
         [{"at": "expired", "icon": "clock_late", "label": "expired · +$22/t"}]),
        ("Rami replied with his own record: sent 31 October, 16:50.",
         "ردّ رامي بسجلّه: أُرسل في الحادي والثلاثين من تشرين الأول، الرابعة "
         "وخمسون دقيقة.",
         [{"at": "record", "icon": "ledger", "label": "sent 31 Oct 16:50"}]),
        ("Westgate replied with theirs: received 1 November, 00:20.",
         "وردّت ويستغيت بسجلّها: وصل في الأول من تشرين الثاني، الثانية عشرة "
         "وعشرون دقيقة.",
         [{"at": "received", "icon": "ledger", "label": "received 1 Nov 00:20"}]),
    ]),
    ("Each read it against its own clock", "كل قرأه بساعته", "datacenter", [
        ("Neither of them was lying.",
         "لم يكن أحدهما يكذب.",
         [{"at": "lying", "icon": "scale_fair", "label": "neither was lying"}]),
        ("Westgate's office sits several hours east of Damascus, and the email "
         "crossed midnight on the way.",
         "فمكتب ويستغيت يقع ساعات عدة شرق دمشق، وعبرت الرسالة منتصف الليل في "
         "الطريق.",
         [{"at": "midnight", "icon": "two_clocks", "label": "it crossed midnight"}]),
        ("The offer said nothing about which clock it meant, so each side had "
         "read it against the only clock on its own wall.",
         "ولم يقل العرض شيئاً عن أي ساعة يعني، فقرأ كل طرف الساعة الوحيدة على "
         "حائطه.",
         [{"at": "clock", "icon": "no_stamp", "label": "no clock named"}]),
    ]),
    ("The sentence that was missing", "الجملة الناقصة", "damascus", [
        ("Rami did something he had not done before: he asked Westgate what "
         "their own rule was.",
         "فعل رامي شيئاً لم يفعله قبلاً: سأل ويستغيت ما قاعدتهم هم.",
         [{"at": "asked", "icon": "question", "label": "he asked their rule"}]),
        ("Mr. Delgado said that their offers expired at the end of the working "
         "day in their office, and that nobody had ever asked.",
         "قال السيد دلغادو إن عروضهم تنتهي بنهاية يوم العمل في مكتبهم، وإن "
         "أحداً لم يسأل قطّ.",
         [{"at": "asked", "icon": "no_name", "label": "nobody had ever asked"}]),
        ("So Rami wrote the sentence that was missing, and asked for it in "
         "every future offer: valid until 17:00 on 31 October, Damascus time.",
         "فكتب رامي الجملة الناقصة، وطلبها في كل عرض قادم: ساري حتى الخامسة "
         "مساءً في الحادي والثلاثين من تشرين الأول، بتوقيت دمشق.",
         [{"at": "17:00", "icon": "handwritten", "label": "17:00 · 31 Oct · Damascus"}]),
    ]),
    ("Two deadlines", "موعدان نهائيان", "boardroom", [
        ("Westgate held the old price, this once, as a commercial decision.",
         "ثبّتت ويستغيت السعر القديم، هذه المرة، كقرار تجاري.",
         [{"at": "commercial", "icon": "handshake", "label": "held, as a commercial decision"}]),
        ("The twenty-two dollars was never argued again, because the clause "
         "stopped being arguable.",
         "ولم يُجادل في الاثنين والعشرين دولاراً مرة أخرى، لأن الشرط توقّف عن "
         "كونه قابلاً للجدال.",
         [{"at": "arguable", "icon": "approve", "label": "no longer arguable"}]),
        ("“A deadline with no place in it,” Rami wrote in the file, “is two "
         "deadlines.”",
         "كتب رامي في الملف: «الموعد النهائي الذي لا مكان فيه هو موعدان».",
         [{"at": "two", "icon": "two_clocks", "label": "a deadline with no place is two"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[3], number="Case Text 2",
    title="Valid until Friday, in which country?",
    titleAr="ساري حتى الجمعة، في أي بلد؟",
    setting="Case pack · one deadline, two clocks, and twenty-two dollars a "
            "tonne that nobody could win",
    settingAr="حزمة الحالات · موعد نهائي واحد، وساعتان، واثنان وعشرون "
              "دولاراً للطن لا يستطيع أحد كسبها",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "When Rami sent it, and when Westgate received it",
             "ar": "متى أرسله رامي، ومتى تلقّته ويستغيت", "icon": "two_clocks"},
            {"en": "Why both records were true",
             "ar": "لماذا كان السجلّان صحيحين", "icon": "scale_fair"},
            {"en": "The question Rami had never asked before",
             "ar": "السؤال الذي لم يسأله رامي قبلاً", "icon": "question"},
            {"en": "The sentence he added to every future offer",
             "ar": "الجملة التي أضافها إلى كل عرض قادم", "icon": "handwritten"},
        ],
        "teaser": {
            "en": "An offer says “valid until 31 October”. The confirmation "
                  "is sent at ten minutes to five on 31 October. Is it in "
                  "time?",
            "ar": "يقول عرض «ساري حتى الحادي والثلاثين من تشرين الأول». "
                  "ويُرسل التأكيد عند عشر دقائق قبل الخامسة في ذلك اليوم. فهل "
                  "وصل في الوقت؟"},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "valid until", "def": "the last day a price is good",
             "ar": "ساري حتى", "arDef": "آخر يوم يكون السعر فيه سارياً",
             "icon": "due_date"},
            {"term": "to expire", "def": "to come to an end",
             "ar": "ينتهي", "arDef": "يصل إلى نهايته", "icon": "clock_late"},
            {"term": "a record",
             "def": "a written note of what happened and when",
             "ar": "سجلّ", "arDef": "ملاحظة مكتوبة بما حدث ومتى", "icon": "ledger"},
            {"term": "the time difference",
             "def": "the difference in hours between two places",
             "ar": "فرق التوقيت", "arDef": "فرق الساعات بين مكانين",
             "icon": "two_clocks"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A date is not a deadline until it carries an hour and a place. "
              "Without them, both sides are right and the argument has no end "
              "in it.",
        "ar": "التاريخ ليس موعداً نهائياً حتى يحمل ساعة ومكاناً. فبدونهما، "
              "الطرفان محقّان والجدال لا نهاية له.",
        "icon": "two_clocks"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "When did Rami send the confirmation, and when did "
                   "Westgate record receiving it?",
             "ar": "متى أرسل رامي التأكيد، ومتى سجّلت ويستغيت تلقّيه؟"},
            {"en": "Was either side lying? Explain what had happened.",
             "ar": "هل كان أحد الطرفين يكذب؟ فسّر ما حدث."},
            {"en": "What did the offer fail to say?",
             "ar": "ما الذي لم يقله العرض؟"},
            {"en": "What did Rami ask for in every future offer?",
             "ar": "ما طلبه رامي في كل عرض قادم؟"},
            {"en": "Why was the twenty-two dollars never argued again?",
             "ar": "لماذا لم يُجادل في الاثنين والعشرين دولاراً مرة أخرى؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Westgate held the price as a commercial decision, not because "
              "they had to. Would you rely on the same goodwill a second "
              "time?",
        "ar": "ثبّتت ويستغيت السعر كقرار تجاري، لا لأنها مُلزمة. فهل تعتمد على "
              "حسن النيّة نفسه مرة ثانية؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3ctext2")
