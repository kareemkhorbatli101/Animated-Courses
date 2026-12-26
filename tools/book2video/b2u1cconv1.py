# -*- coding: utf-8 -*-
"""Case pack, Conversation 1 — three messages to a dead address.

Ms. Maya and Ms. Dana are face to face at head office, so mode is
'inPerson' and both speakers take the same backdrop and place.
"""
import common

SPK = {
    "maya": {
        "name": "Ms. Maya", "role": "Alten IL, retail",
        "roleAr": "ألتن إي إل، التجزئة",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "left", "look": "maya", "color": "#f5b942",
        "voice": "en-GB-SoniaNeural", "rate": "-4%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "dana": {
        "name": "Ms. Dana", "role": "the Chemco depot",
        "roleAr": "مستودع شيمكو",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "rana", "color": "#2bb3a3",
        "voice": "en-US-AvaNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("maya", "Dana, can I ask you something directly? I have written to you "
     "three times since October about cement.",
     "دانا، هل أسألك شيئاً بصراحة؟ كتبت إليك ثلاث مرات منذ تشرين الأول بشأن "
     "الإسمنت.",
     "firm", [{"at": "directly", "icon": "question", "label": "ask directly"}]),
    ("dana", "Three times? I have one message from you. Let me look again.",
     "ثلاث مرات؟ لديّ رسالة واحدة منك. دعيني أبحث مرة أخرى.",
     "surprised", [{"at": "one", "icon": "email_doc", "label": "I have one message"}]),
    ("maya", "The first was the eighth of October. The second was the "
     "twenty-first. The third was last Tuesday.",
     "الأولى في الثامن من تشرين الأول، والثانية في الحادي والعشرين، والثالثة "
     "الثلاثاء الماضي.",
     "neutral", [{"at": "eighth", "icon": "calendar2", "label": "8 Oct · 21 Oct · Tue"}]),
    ("dana", "I have the one from Tuesday. The others are not in my inbox — did "
     "you send them to me, or to the depot address?",
     "لديّ رسالة الثلاثاء. أما الأخريان فليستا في بريدي — هل أرسلتهما إليّ أم "
     "إلى عنوان المستودع؟",
     "concerned", [{"at": "address", "icon": "ref_line", "label": "which address?"}]),
    ("maya", "To the depot address. That is the address on your signature.",
     "إلى عنوان المستودع. فهو العنوان الموجود في تذييل رسائلك.",
     "neutral", [{"at": "signature", "icon": "handwritten", "label": "it is on your signature"}]),
    ("dana", "Ah. That address goes to the warehouse office, and nobody has read "
     "it since Haitham left in September.",
     "آه. ذلك العنوان يصل إلى مكتب المستودع، ولم يقرأه أحد منذ أن ترك هيثم "
     "العمل في أيلول.",
     "concerned", [{"at": "nobody", "icon": "no_name", "label": "nobody has read it"}]),
    ("maya", "So for two months I have been writing to an empty room.",
     "إذاً كنت أكتب لشهرين إلى غرفة فارغة.",
     "firm", [{"at": "empty", "icon": "empty_account", "label": "writing to an empty room"}]),
    ("dana", "You have. I am sorry — that is ours, not yours. Send me anything "
     "urgent directly from now on, and I will have the old address closed this "
     "week.",
     "نعم. أنا آسفة — الخطأ خطؤنا لا خطؤك. أرسلي لي كل عاجل مباشرة من الآن، "
     "وسأُغلق العنوان القديم هذا الأسبوع.",
     "warm", [{"at": "ours", "icon": "handshake", "label": "that is ours, not yours"}]),
    ("maya", "Thank you. And the cement?",
     "شكراً لك. وماذا عن الإسمنت؟",
     "neutral", [{"at": "cement", "icon": "cement", "label": "and the cement?"}]),
    ("dana", "I have four thousand tonnes of steel and not much cement, which is "
     "its own problem. I will tell you today what I can send and when — a real "
     "date, not a maybe.",
     "لديّ أربعة آلاف طن من الفولاذ وإسمنت قليل، وهذه مشكلة أخرى. سأخبرك اليوم "
     "بما أستطيع إرساله ومتى — تاريخاً حقيقياً، لا «ربما».",
     "firm", [{"at": "real", "icon": "due_date", "label": "a real date, not a maybe"}]),
    ("maya", "A real date is all I have ever wanted.",
     "تاريخ حقيقي هو كل ما أردته يوماً.",
     "warm", [{"at": "wanted", "icon": "thanks", "label": "all I ever wanted"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[1], number="Case Conversation 1",
    mode="inPerson",
    title="I have written three times",
    titleAr="كتبت ثلاث مرات",
    setting="head office, the day after the annual review · two months of "
            "messages, and the inbox nobody opens",
    settingAr="المكتب الرئيسي، في اليوم التالي للمراجعة السنوية · شهران من "
              "الرسائل، وبريد لا يفتحه أحد",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "How many times each of them says a message was sent",
             "ar": "كم مرة تقول كل منهما إن رسالة أُرسلت", "icon": "email_doc"},
            {"en": "Where the first two messages actually went",
             "ar": "إلى أين وصلت الرسالتان الأوليان فعلاً", "icon": "ref_line"},
            {"en": "The sentence Ms. Dana uses to take the blame",
             "ar": "الجملة التي تتحمل بها السيدة دانا المسؤولية", "icon": "handshake"},
            {"en": "What Ms. Maya asks for instead of an apology",
             "ar": "ما تطلبه السيدة مايا بدلاً من الاعتذار", "icon": "due_date"},
        ],
        "teaser": {
            "en": "Nobody ignored anybody. One signature pointed at an office "
                  "that had been empty since September.",
            "ar": "لم يتجاهل أحد أحداً. تذييل واحد كان يشير إلى مكتب فارغ منذ "
                  "أيلول."},
    },
    vocab={
        "headline": "Five words before you listen",
        "headlineAr": "خمس كلمات قبل الاستماع",
        "items": [
            {"term": "an inbox", "def": "where your messages arrive",
             "ar": "صندوق البريد", "arDef": "حيث تصل رسائلك", "icon": "email_doc"},
            {"term": "a signature", "def": "the lines at the end of your email",
             "ar": "تذييل الرسالة", "arDef": "الأسطر في نهاية بريدك",
             "icon": "handwritten"},
            {"term": "urgent", "def": "needing attention now",
             "ar": "عاجل", "arDef": "يحتاج انتباهاً فورياً", "icon": "rush"},
            {"term": "to close an address", "def": "to stop an email address working",
             "ar": "يُغلق عنواناً", "arDef": "يوقف عمل عنوان بريدي", "icon": "block_rule"},
            {"term": "a maybe", "def": "an answer that is not yes or no",
             "ar": "«ربما»", "arDef": "جواب ليس نعم ولا لا", "icon": "no_stamp"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "“That is ours, not yours” ends an argument in four words. "
              "Then give a date, because an apology without a date is still "
              "an empty shelf.",
        "ar": "«الخطأ خطؤنا لا خطؤك» تُنهي الجدال بأربع كلمات. ثم أعطِ تاريخاً، "
              "فالاعتذار بلا تاريخ يبقى رفّاً فارغاً.",
        "icon": "due_date"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "How many times has Ms. Maya written, and how many messages "
                   "has Ms. Dana received?",
             "ar": "كم مرة كتبت السيدة مايا، وكم رسالة استلمت السيدة دانا؟"},
            {"en": "Why did the first two messages never arrive?",
             "ar": "لماذا لم تصل الرسالتان الأوليان؟"},
            {"en": "What does Ms. Dana take responsibility for?",
             "ar": "ما الذي تتحمّل السيدة دانا مسؤوليته؟"},
            {"en": "What two things does Ms. Dana promise to do?",
             "ar": "ما الأمران اللذان تتعهّد السيدة دانا بفعلهما؟"},
            {"en": "What does Ms. Maya mean by “a real date, not a maybe”?",
             "ar": "ماذا تقصد السيدة مايا بـ«تاريخ حقيقي، لا ربما»؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Ms. Maya waited two months before asking directly. What stops "
              "people from asking sooner — and what would make it easy?",
        "ar": "انتظرت السيدة مايا شهرين قبل أن تسأل بصراحة. ما الذي يمنع الناس "
              "من السؤال أبكر، وما الذي يجعله سهلاً؟"},
)

if __name__ == "__main__":
    common.write(common.at90(LESSON), "b2u1cconv1")
