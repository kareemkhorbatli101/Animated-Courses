# -*- coding: utf-8 -*-
"""Unit 5, Conversation 1 — Part 3 D1: checking the documents."""
import common

SPK = {
    "samir": {
        "name": "Mr. Samir", "role": "Komosh freight", "roleAr": "شحن كوموش",
        "place": "the freight desk, Lattakia", "placeAr": "مكتب الشحن، اللاذقية",
        "backdrop": "port", "side": "left", "look": "kamau",
        "color": "#4fd1a5", "voice": "en-GB-ThomasNeural", "rate": "-6%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "the import desk, Damascus", "placeAr": "مكتب الاستيراد، دمشق",
        "backdrop": "damascus", "side": "right", "look": "rami",
        "color": "#6c8cff", "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("samir", "Rami, I have read the set. Three documents are fine. The "
              "fourth is not.",
     "رامي، قرأت المجموعة. ثلاث وثائق سليمة. والرابعة ليست كذلك.",
     "serious",
     [{"at": "fourth", "icon": "three_docs", "label": "three fine, one not"}]),
    ("rami", "Which one?",
     "أيّها؟",
     "neutral",
     [{"at": "Which", "icon": "question", "label": "“which one?”"}]),
    ("samir", "The certificate of origin. It is made out to Bashak Co. The "
              "bill of lading is made out to Al-Hasan Holding Group.",
     "شهادة المنشأ. هي مُحرَّرة لشركة باشاك. وسند الشحن مُحرَّر لمجموعة "
     "الحسن القابضة.",
     "firm",
     [{"at": "Bashak", "icon": "no_name", "label": "two different names"}]),
    ("rami", "It is the same group.",
     "إنها المجموعة نفسها.",
     "neutral",
     [{"at": "group", "icon": "partnership", "label": "“the same group”"}]),
    ("samir", "It is the same group to you and me. To a customs officer it "
              "is two companies. If the names do not match, the consignment "
              "is held.",
     "هي المجموعة نفسها لك ولي. ولضابط الجمارك هي شركتان. وإن لم يتطابق "
     "الاسمان، تُحتجز الشحنة.",
     "firm",
     [{"at": "held", "icon": "hold_back", "label": "the consignment is held"}]),
    ("rami", "And if it is held?",
     "وإن احتُجزت؟",
     "concerned",
     [{"at": "held", "icon": "question", "label": "“and if it is held?”"}]),
    ("samir", "Five free days. After that we are charged storage, and the "
              "containers are charged demurrage by the line. Both clocks run "
              "at the same time.",
     "خمسة أيام مجّانية. وبعدها تُفرض علينا أجور تخزين، وتُفرض على الحاويات "
     "أرضيات من الخط. والساعتان تعملان في الوقت نفسه.",
     "serious",
     [{"at": "clocks", "icon": "two_clocks", "label": "storage + demurrage"}]),
    ("rami", "Then I will ask Westgate for a corrected certificate today.",
     "فسأطلب من ويستغيت شهادة مصحّحة اليوم.",
     "decisive",
     [{"at": "corrected", "icon": "email_doc", "label": "ask for a correction"}]),
    ("samir", "Ask for it by courier, not by email. A scan is not accepted. "
              "And tell them exactly how the name must be spelled — copy it "
              "from the bill of lading, letter by letter.",
     "اطلبها ببريد سريع، لا ببريد إلكتروني. فالمسح الضوئي غير مقبول. "
     "وأخبرهم بالضبط كيف يُكتب الاسم — انسخه من سند الشحن، حرفاً حرفاً.",
     "firm",
     [{"at": "courier", "icon": "rush", "label": "by courier, letter by letter"}]),
    ("rami", "The ship arrives on the twenty-fifth. Is six days enough?",
     "تصل السفينة في الخامس والعشرين. فهل ستة أيام تكفي؟",
     "neutral",
     [{"at": "six", "icon": "calendar2", "label": "six days"}]),
    ("samir", "It is enough if it is sent tomorrow. It is not enough if it "
              "is sent on Thursday.",
     "تكفي إن أُرسلت غداً. ولا تكفي إن أُرسلت الخميس.",
     "firm",
     [{"at": "tomorrow", "icon": "due_date", "label": "tomorrow, not Thursday"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[5], number="Conversation 1",
    title="Checking the documents",
    titleAr="تدقيق الوثائق",
    mode="phone",
    setting="Part 3 · six days before arrival · three documents are fine, "
            "and the fourth names the wrong company",
    settingAr="الجزء الثالث · قبل ستة أيام من الوصول · ثلاث وثائق سليمة، "
              "والرابعة تسمّي الشركة الخطأ",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What exactly is wrong with the certificate",
             "ar": "ما الخطأ بالضبط في الشهادة", "icon": "no_name"},
            {"en": "Why “the same group” is not an answer",
             "ar": "لماذا «المجموعة نفسها» ليست جواباً", "icon": "scale_fair"},
            {"en": "The two charges that start after five days",
             "ar": "الأجران اللذان يبدآن بعد خمسة أيام", "icon": "two_clocks"},
            {"en": "Why it must come by courier",
             "ar": "لماذا يجب أن تأتي ببريد سريع", "icon": "rush"},
        ],
        "teaser": {
            "en": "Six days, one correction, and a question with only two "
                  "possible answers: is it enough? Listen to how a freight "
                  "man answers it.",
            "ar": "ستة أيام، وتصحيح واحد، وسؤال له جوابان فقط: هل تكفي؟ "
                  "استمع كيف يجيبه رجل شحن."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "I have read the set.",
             "def": "all the documents, as one thing",
             "ar": "قرأت المجموعة",
             "arDef": "كل الوثائق، كشيء واحد", "icon": "three_docs"},
            {"term": "It is made out to Bashak Co.",
             "def": "the name written on a document",
             "ar": "مُحرَّرة لشركة باشاك",
             "arDef": "الاسم المكتوب على وثيقة", "icon": "no_name"},
            {"term": "To a customs officer it is two companies.",
             "def": "answer with the reader's eyes, not yours",
             "ar": "لضابط الجمارك هي شركتان",
             "arDef": "أجب بعيني القارئ لا بعينيك", "icon": "inspect"},
            {"term": "Both clocks run at the same time.",
             "def": "two charges, not one",
             "ar": "الساعتان تعملان في الوقت نفسه",
             "arDef": "أجران لا أجر واحد", "icon": "two_clocks"},
            {"term": "A scan is not accepted.",
             "def": "say what will not do, before it is sent",
             "ar": "المسح الضوئي غير مقبول",
             "arDef": "قل ما لا يصلح، قبل أن يُرسل", "icon": "no_stamp"},
            {"term": "It is enough if it is sent tomorrow.",
             "def": "put the condition in the answer",
             "ar": "تكفي إن أُرسلت غداً",
             "arDef": "ضع الشرط في الجواب", "icon": "due_date"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Read the whole document set before the ship arrives, and read "
              "it the way a customs officer will. Copy the name letter by "
              "letter, and correct anything that disagrees while the goods "
              "are still at sea.",
        "ar": "اقرأ مجموعة الوثائق كلها قبل وصول السفينة، واقرأها كما "
              "سيقرأها ضابط الجمارك. وانسخ الاسم حرفاً حرفاً، وصحّح كل ما "
              "يخالف بينما البضاعة في البحر.",
        "icon": "match_docs"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "How many documents are fine, and how many are not?",
             "ar": "كم وثيقة سليمة، وكم ليست كذلك؟"},
            {"en": "What exactly is wrong with the certificate of origin?",
             "ar": "ما الخطأ بالضبط في شهادة المنشأ؟"},
            {"en": "What two charges start after the five free days?",
             "ar": "أيّ أجرين يبدآن بعد الأيام الخمسة المجّانية؟"},
            {"en": "Why must the certificate come by courier?",
             "ar": "لماذا يجب أن تأتي الشهادة ببريد سريع؟"},
            {"en": "When must it be sent, and why?",
             "ar": "متى يجب أن تُرسل، ولماذا؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A is the freight manager and finds a problem in the set. B is "
              "the import manager and thinks it does not matter. A must "
              "explain what will happen, using the passive, and B must say "
              "what they will do and ask whether there is time.",
        "ar": "أ مدير الشحن ويجد مشكلة في المجموعة. وب مدير الاستيراد "
              "ويظنّها غير مهمّة. على أ أن يشرح ما سيحدث بصيغة المجهول، "
              "وعلى ب أن يقول ما سيفعله ويسأل إن كان هناك وقت."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5conv1")
