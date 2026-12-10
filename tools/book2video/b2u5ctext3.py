# -*- coding: utf-8 -*-
"""Unit 5 case pack, Text 3 — the date nobody should promise."""
import common

P = common.paras([
    ("Arrived, and not released", "وصلت، ولم يُفرج عنها", "port", [
        ("The vessel had arrived. The consignment had not been released.",
         "كانت السفينة قد وصلت. ولم يكن قد أُفرج عن الشحنة.",
         [{"at": "arrived", "icon": "cargo_ship", "label": "arrived · not released"}]),
        ("Release usually takes one day — usually.",
         "والإفراج يستغرق يوماً عادةً — عادةً.",
         [{"at": "usually", "icon": "two_clocks", "label": "“usually”"}]),
        ("Ms. Maya had a customer on the telephone who wanted a date, and a "
         "colleague beside her who wanted to say Thursday.",
         "كان لدى السيدة مايا زبون على الهاتف يريد تاريخاً، وزميل بجانبها "
         "يريد أن يقول الخميس.",
         [{"at": "Thursday", "icon": "calendar_fri", "label": "“say Thursday”"}]),
    ]),
    ("Four conditions", "أربعة شروط", "damascus", [
        ("If the declaration was accepted on Tuesday, if no containers were "
         "selected for inspection,",
         "إن قُبل البيان الثلاثاء، وإن لم تُختَر حاويات للفحص،",
         [{"at": "accepted", "icon": "log_list", "label": "1 · declaration accepted"}]),
        ("if the duty was paid the same afternoon, and if the release order "
         "was issued on Wednesday morning,",
         "وإن دُفعت الرسوم بعد الظهر نفسه، وإن صُدر أمر الإفراج صباح "
         "الأربعاء،",
         [{"at": "duty", "icon": "statement", "label": "2 and 3 · duty, release"}]),
        ("then Thursday was comfortable. Four conditions, each of them "
         "normal, each of them outside Al-Hasan's control.",
         "فالخميس مريح. أربعة شروط، كلٌّ منها عادي، وكلٌّ منها خارج سيطرة "
         "الحسن.",
         [{"at": "control", "icon": "scale_fair", "label": "all four, outside our control"}]),
        ("Multiply four nineties and you have not got ninety. You have got "
         "sixty-five.",
         "اضرب أربعة تسعينات فلا تحصل على تسعين. بل تحصل على خمسة وستين.",
         [{"at": "sixty", "icon": "profit_loss", "label": "0.9⁴ ≈ 65%"}]),
    ]),
    ("Eleven seconds", "إحدى عشرة ثانية", "damascus", [
        ("What Ms. Maya said instead took eleven seconds. The ship had "
         "arrived; the goods were in the port; clearance was in progress.",
         "وما قالته السيدة مايا بدلاً من ذلك استغرق إحدى عشرة ثانية. "
         "السفينة وصلت؛ والبضاعة في الميناء؛ والتخليص جارٍ.",
         [{"at": "progress", "icon": "inspect", "label": "clearance is in progress"}]),
        ("She would telephone the customer herself within one hour of the "
         "release order being issued.",
         "وستتّصل بالزبون بنفسها خلال ساعة من إصدار أمر الإفراج.",
         [{"at": "telephone", "icon": "phone_call", "label": "a call within one hour"}]),
        ("And the steel would be on his site within two days of that call.",
         "وسيكون الحديد في موقعه خلال يومين من تلك المكالمة.",
         [{"at": "site", "icon": "lorry", "label": "on site, two days after"}]),
    ]),
    ("More than a date", "أكثر من تاريخ", "damascus", [
        ("She gave him no date and she gave him more than a date.",
         "لم تعطه تاريخاً وأعطته أكثر من تاريخ.",
         [{"at": "more", "icon": "handshake", "label": "more than a date"}]),
        ("She gave him the next event, the person responsible for telling "
         "him, and a period he could plan against.",
         "أعطته الحادثة التالية، والشخص المسؤول عن إخباره، ومدة يستطيع "
         "التخطيط عليها.",
         [{"at": "next", "icon": "agenda", "label": "the next event · a person · a period"}]),
        ("The release order was issued on Thursday morning, because two "
         "containers were opened.",
         "صُدر أمر الإفراج صباح الخميس، لأنّ حاويتين فُتحتا.",
         [{"at": "Thursday", "icon": "stamp_ok", "label": "issued Thursday, not Wednesday"}]),
        ("She rang him at nine twenty. The steel was on his site on the "
         "Saturday.",
         "اتّصلت به في التاسعة وعشرين دقيقة. وكان الحديد في موقعه السبت.",
         [{"at": "nine", "icon": "phone_call", "label": "she rang at 9:20"}]),
    ]),
    ("Promise the call, not the date", "عِد بالمكالمة، لا بالتاريخ",
     "damascus", [
        ("Her colleague's Thursday would have been a lie by one day.",
         "كان خميس زميلها سيكون كذبة بيوم واحد.",
         [{"at": "lie", "icon": "alert_mail", "label": "wrong by one day"}]),
        ("And the customer would have remembered it for a year.",
         "ولتذكّرها الزبون سنة.",
         [{"at": "year", "icon": "history_good", "label": "remembered for a year"}]),
        ("Instead the customer remembers a sales manager who telephoned him "
         "at twenty past nine on the morning something happened.",
         "وبدلاً من ذلك يتذكّر الزبون مديرة بيع اتّصلت به في التاسعة وعشرين "
         "دقيقة من صباح حدث فيه شيء.",
         [{"at": "remembers", "icon": "loyalty", "label": "what he remembers instead"}]),
        ("The rule Mr. Tarek wrote down afterwards is shorter than the "
         "story. Promise the call, not the date.",
         "والقاعدة التي كتبها السيد طارق بعدها أقصر من الحكاية. عِد "
         "بالمكالمة، لا بالتاريخ.",
         [{"at": "Promise", "icon": "handwritten", "label": "“promise the call”"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[5], number="Case Text 3",
    title="The date nobody should promise",
    titleAr="التاريخ الذي لا ينبغي أن يعده أحد",
    setting="Case pack · a customer who wants Thursday, four conditions "
            "nobody controls, and eleven seconds of better English",
    settingAr="حزمة الحالات · زبون يريد الخميس، وأربعة شروط لا يسيطر عليها "
              "أحد، وإحدى عشرة ثانية من إنجليزية أفضل",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What had happened, and what had not",
             "ar": "ما حدث، وما لم يحدث", "icon": "cargo_ship"},
            {"en": "The four conditions behind “Thursday”",
             "ar": "الشروط الأربعة خلف «الخميس»", "icon": "scale_fair"},
            {"en": "What Ms. Maya promised instead",
             "ar": "بماذا وعدت السيدة مايا بدلاً من ذلك", "icon": "phone_call"},
            {"en": "What the customer remembers now",
             "ar": "ما يتذكّره الزبون الآن", "icon": "loyalty"},
        ],
        "teaser": {
            "en": "Four things that are each ninety per cent likely are "
                  "together only sixty-five. That is the arithmetic behind "
                  "every date a salesman should not give.",
            "ar": "أربعة أمور احتمال كلٍّ منها تسعون بالمئة هي معاً خمسة "
                  "وستون فقط. ذلك حساب كل تاريخ لا ينبغي أن يعطيه بائع."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "to be released",
             "def": "to be allowed by customs to leave the port",
             "ar": "يُفرج عنه",
             "arDef": "تسمح الجمارك له بمغادرة الميناء", "icon": "stamp_ok"},
            {"term": "in progress", "def": "started and not yet finished",
             "ar": "جارٍ", "arDef": "بدأ ولم ينتهِ بعد", "icon": "inspect"},
            {"term": "a condition",
             "def": "something that must be true first",
             "ar": "شرط", "arDef": "شيء يجب أن يصحّ أولاً", "icon": "block_rule"},
            {"term": "to plan against",
             "def": "to make your own arrangements using it",
             "ar": "يخطّط عليه", "arDef": "يرتّب أموره باستخدامه",
             "icon": "agenda"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Never promise a date that depends on four things you do not "
              "control. Promise the next event, name the person who will "
              "make the call, and give a period from that call. It is more "
              "useful than a date and it is always true.",
        "ar": "لا تعِد قطّ بتاريخ يعتمد على أربعة أمور لا تسيطر عليها. عِد "
              "بالحادثة التالية، وسمِّ من سيجري المكالمة، وأعطِ مدة من تلك "
              "المكالمة. فذلك أنفع من تاريخ وهو صحيح دائماً.",
        "icon": "phone_call"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What had happened, and what had not?",
             "ar": "ما حدث، وما لم يحدث؟"},
            {"en": "What four conditions sat behind the colleague's "
                   "Thursday?",
             "ar": "أيّ أربعة شروط كانت خلف خميس الزميل؟"},
            {"en": "What does multiplying four nineties give you?",
             "ar": "ما يعطيك ضرب أربعة تسعينات؟"},
            {"en": "What exactly did Ms. Maya promise?",
             "ar": "بماذا وعدت السيدة مايا بالضبط؟"},
            {"en": "When was the release order actually issued, and why?",
             "ar": "متى صُدر أمر الإفراج فعلاً، ولماذا؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Is “promise the call, not the date” always possible? Name one "
              "customer or situation where it would not be enough, and say "
              "what you would do instead.",
        "ar": "هل «عِد بالمكالمة لا بالتاريخ» ممكنة دائماً؟ اذكر زبوناً أو "
              "حالة لا تكفي فيها، وقل ماذا تفعل بدلاً منها."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5ctext3")
