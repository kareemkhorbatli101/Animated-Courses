# -*- coding: utf-8 -*-
"""Unit 2 case pack, Conversation 5 — a correct check that was out of date.

Lina and Fadi are face to face in Lina's office: mode 'inPerson',
one backdrop, one place.
"""
import common

SPK = {
    "lina": {
        "name": "Lina", "role": "Finance Manager",
        "roleAr": "مديرة المالية",
        "place": "Lina’s office, Damascus", "placeAr": "مكتب لينا، دمشق",
        "backdrop": "damascus", "side": "left", "look": "lina", "color": "#6c8cff",
        "voice": "en-GB-LibbyNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "fadi": {
        "name": "Fadi", "role": "Admin, head office",
        "roleAr": "الإدارة، المكتب الرئيسي",
        "place": "Lina’s office, Damascus", "placeAr": "مكتب لينا، دمشق",
        "backdrop": "damascus", "side": "right", "look": "fadi", "color": "#2bb3a3",
        "voice": "en-US-EricNeural", "rate": "-4%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("lina", "Fadi, the valve supplier. We ordered in January and nothing came. "
     "They are on the approved list, so somebody checked them. Who, and when?",
     "فادي، مورّد الصمامات. طلبنا في كانون الثاني ولم يأتِ شيء. وهم على قائمة "
     "المعتمدين، إذاً تحقّق منهم أحد. من، ومتى؟",
     "firm", [{"at": "when", "icon": "question", "label": "who, and when?"}]),
    ("fadi", "Karim. The fourteenth of February last year.",
     "كريم. في الرابع عشر من شباط العام الماضي.",
     "neutral", [{"at": "fourteenth", "icon": "calendar2", "label": "14 February, last year"}]),
    ("lina", "Eleven months before we ordered. Was the check wrong?",
     "أحد عشر شهراً قبل أن نطلب. هل كان التحقق خاطئاً؟",
     "concerned", [{"at": "Eleven", "icon": "clock_late", "label": "11 months before"}]),
    ("fadi", "No. I have looked at it twice. Licence, bank details, "
     "certificate, two references — all four, all real, all correct in "
     "February.",
     "لا. نظرت فيه مرتين. رخصة، وتفاصيل مصرفية، وشهادة، ومرجعان — الأربعة "
     "كلها، كلها حقيقية، كلها صحيحة في شباط.",
     "firm", [{"at": "correct", "icon": "stamp_ok", "label": "all four, all correct"}]),
    ("lina", "So we did everything right and lost three weeks anyway.",
     "إذاً فعلنا كل شيء صحيحاً وخسرنا ثلاثة أسابيع على أي حال.",
     "concerned", [{"at": "anyway", "icon": "variance", "label": "right, and still lost"}]),
    ("fadi", "The company was sold in August. New owner, same name, same "
     "website, same bank account. The certificate lapsed in October.",
     "بيعت الشركة في آب. مالك جديد، والاسم نفسه، والموقع نفسه، والحساب المصرفي "
     "نفسه. وانتهت الشهادة في تشرين الأول.",
     "neutral", [{"at": "sold", "icon": "exchange", "label": "sold in August"}]),
    ("lina", "Then the list is not telling us what we think it is telling us.",
     "إذاً القائمة لا تخبرنا بما نظن أنها تخبرنا به.",
     "firm", [{"at": "telling", "icon": "log_list", "label": "it says less than we think"}]),
    ("fadi", "It tells us what was true on the day of the check. It doesn’t "
     "know what day it is now.",
     "إنها تخبرنا بما كان صحيحاً في يوم التحقق. ولا تعرف ما هو اليوم الآن.",
     "neutral", [{"at": "doesn", "icon": "history_good", "label": "it does not know today"}]),
    ("lina", "That is exactly it. What would you change?",
     "هذا هو بالضبط. ما الذي ستغيّره؟",
     "warm", [{"at": "change", "icon": "question", "label": "what would you change?"}]),
    ("fadi", "One column. An expiry date on every line — twelve months for the "
     "licence and the references, and for the certificate whatever date the "
     "certificate says itself.",
     "عمود واحد. تاريخ انتهاء على كل سطر — اثنا عشر شهراً للرخصة والمراجع، "
     "وللشهادة أي تاريخ تقوله الشهادة نفسها.",
     "firm", [{"at": "column", "icon": "due_date", "label": "one column: expiry"}]),
    ("lina", "And when a line expires, do we remove the supplier?",
     "وعند انتهاء سطر، هل نحذف المورّد؟",
     "neutral", [{"at": "remove", "icon": "block_rule", "label": "do we remove them?"}]),
    ("fadi", "No. We move them back to three enquiries. They aren’t bad. They "
     "are just unchecked, and unchecked is where everybody starts.",
     "لا. نعيدهم إلى ثلاثة استفسارات. فهم ليسوا سيئين. هم فقط غير مُتحقَّق "
     "منهم، وغير المتحقَّق منه هو حيث يبدأ الجميع.",
     "warm", [{"at": "unchecked", "icon": "restart", "label": "not bad — just unchecked"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[2], number="Case Conversation 5",
    mode="inPerson",
    title="Who checked this, and when?",
    titleAr="من تحقّق من هذا، ومتى؟",
    setting="Lina’s office, after the valves failed to arrive · a correct "
            "check that had quietly stopped being true",
    settingAr="مكتب لينا بعد أن لم تصل الصمامات · تحقّق صحيح توقف بهدوء عن أن "
              "يكون صحيحاً",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "Who checked the supplier, and when",
             "ar": "من تحقّق من المورّد، ومتى", "icon": "calendar2"},
            {"en": "Whether the original check was wrong",
             "ar": "هل كان التحقق الأصلي خاطئاً", "icon": "stamp_ok"},
            {"en": "What had happened to the company",
             "ar": "ما حدث للشركة", "icon": "exchange"},
            {"en": "The one column Fadi would add",
             "ar": "العمود الواحد الذي سيضيفه فادي", "icon": "due_date"},
        ],
        "teaser": {
            "en": "Nobody did anything wrong, and the Group still lost three "
                  "weeks. The fix is one column wide.",
            "ar": "لم يخطئ أحد، وخسرت المجموعة ثلاثة أسابيع مع ذلك. والإصلاح "
                  "بعرض عمود واحد."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "to lapse", "def": "to stop being valid",
             "ar": "ينتهي", "arDef": "يتوقف عن الصلاحية", "icon": "frozen_proj"},
            {"term": "an expiry date",
             "def": "the date after which something is no longer valid",
             "ar": "تاريخ الانتهاء",
             "arDef": "التاريخ الذي لا يصلح الشيء بعده", "icon": "due_date"},
            {"term": "unchecked", "def": "not yet verified",
             "ar": "غير متحقَّق منه", "arDef": "لم يُتحقق منه بعد", "icon": "restart"},
            {"term": "a valve", "def": "a part that controls the flow in a pipe",
             "ar": "صمام", "arDef": "جزء يتحكم بالجريان في أنبوب", "icon": "valve"},
            {"term": "an owner", "def": "the person or company that owns a business",
             "ar": "مالك", "arDef": "الشخص أو الشركة التي تملك العمل",
             "icon": "role_card"},
            {"term": "to verify", "def": "to prove that something is true",
             "ar": "يتحقّق", "arDef": "يثبت أن شيئاً صحيح", "icon": "inspect"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "“Who, and when?” are two questions, and the second one is the "
              "one that finds this kind of failure. A check with no expiry is "
              "a check that expires silently.",
        "ar": "«من، ومتى؟» سؤالان، والثاني هو الذي يكشف هذا النوع من الإخفاق. "
              "والتحقق بلا تاريخ انتهاء تحقّق ينتهي بصمت.",
        "icon": "due_date"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What happened with the valve order?",
             "ar": "ما حدث مع طلب الصمامات؟"},
            {"en": "Who checked the supplier, and when?",
             "ar": "من تحقّق من المورّد، ومتى؟"},
            {"en": "Was the original check wrong? What does Fadi say?",
             "ar": "هل كان التحقق الأصلي خاطئاً؟ ماذا يقول فادي؟"},
            {"en": "What had happened to the company, and what had lapsed?",
             "ar": "ما حدث للشركة، وما الذي انتهى؟"},
            {"en": "What one change does Fadi propose, and what happens when a "
                   "line expires?",
             "ar": "أي تغيير واحد يقترحه فادي، وما يحدث عند انتهاء سطر؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Lina never asks who is to blame — she asks who and when. Does "
              "that get better answers? Try it on a failure you know.",
        "ar": "لا تسأل لينا من المسؤول — بل تسأل من ومتى. هل يعطي ذلك أجوبة "
              "أفضل؟ جرّبه على إخفاق تعرفه."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2cconv5")
