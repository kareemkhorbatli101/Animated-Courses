# -*- coding: utf-8 -*-
"""Case pack, Conversation 4 — explaining twelve companies to an outsider.

Fadi is in Damascus and Ms. Chen is in Shanghai, on a video call, so
mode is 'phone' and the two backdrops differ on purpose.
"""
import common

SPK = {
    "fadi": {
        "name": "Fadi", "role": "Admin, head office",
        "roleAr": "الإدارة، المكتب الرئيسي",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "left", "look": "fadi", "color": "#2bb3a3",
        "voice": "en-US-EricNeural", "rate": "-4%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "chen": {
        "name": "Ms. Chen", "role": "NorthBridge, Shanghai",
        "roleAr": "نورثبريدج، شانغهاي",
        "place": "Shanghai", "placeAr": "شانغهاي",
        "backdrop": "shanghai", "side": "right", "look": "chen", "color": "#f5b942",
        "voice": "en-US-MichelleNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("chen", "Fadi, while we wait for Rami — can you tell me something? I have "
     "twelve Al-Hasan company names on my contract list and I do not know which "
     "one I am actually dealing with.",
     "فادي، بينما ننتظر رامي — هل تخبرني بشيء؟ لديّ اثنا عشر اسماً لشركات الحسن "
     "في قائمة عقودي ولا أعرف مع أي واحدة أتعامل فعلاً.",
     "concerned", [{"at": "twelve", "icon": "log_list", "label": "12 names on a list"}]),
    ("fadi", "I had exactly that list in September. May I explain it the way "
     "somebody explained it to me?",
     "كانت لديّ القائمة نفسها في أيلول. أتسمحين لي أن أشرحها كما شرحها لي أحدهم؟",
     "warm", [{"at": "explain", "icon": "training", "label": "the way I was taught"}]),
    ("chen", "Please.",
     "تفضّل.",
     "neutral", [{"at": "Please", "icon": "door_open", "label": "go ahead"}]),
    ("fadi", "Do not ask what each company is. Ask what each one does to one "
     "crate of your machines, from the day you ship it.",
     "لا تسألي ما هي كل شركة. اسألي ما تفعله كل واحدة بصندوق واحد من آلاتك، "
     "من يوم شحنه.",
     "firm", [{"at": "crate", "icon": "crate", "label": "follow one crate"}]),
    ("chen", "All right. Who buys it?",
     "حسناً. من يشتريه؟",
     "neutral", [{"at": "buys", "icon": "buyer", "label": "who buys?"}]),
    ("fadi", "Bashak. That is Rami. Your contract is with Bashak, and every order "
     "you receive comes from him.",
     "باشاك. وهي رامي. عقدك مع باشاك، وكل طلب تستلمينه يأتي منه.",
     "neutral", [{"at": "Bashak", "icon": "po", "label": "1 · Bashak buys"}]),
    ("chen", "And when the crate reaches Lattakia?",
     "وحين يصل الصندوق إلى اللاذقية؟",
     "neutral", [{"at": "Lattakia", "icon": "cargo_ship", "label": "arrival at Lattakia"}]),
    ("fadi", "Komosh. They book the ship, clear it at customs, and drive it "
     "themselves — the trucks are ours. If you want to know where a crate is, "
     "Komosh can tell you to the hour.",
     "كوموش. تحجز السفينة، وتخلّص في الجمارك، وتنقله بنفسها — الشاحنات لنا. وإن "
     "أردت معرفة مكان صندوق، فكوموش تخبرك بالساعة.",
     "warm", [{"at": "hour", "icon": "lorry", "label": "2 · Komosh moves it"}]),
    ("chen", "That is unusual. Most of my customers have to telephone a freight "
     "company and wait.",
     "هذا غير معتاد. معظم زبائني عليهم أن يتصلوا بشركة شحن وينتظروا.",
     "surprised", [{"at": "wait", "icon": "clock_late", "label": "others telephone and wait"}]),
    ("fadi", "It is the reason Mr. Adnan gives for owning them. After that the "
     "depot keeps it, Chemco sells it to factories, Alten IL sells in the shops. "
     "Four jobs — buy, move, sell, make — twelve companies.",
     "هذا هو السبب الذي يعطيه السيد عدنان لامتلاكها. بعد ذلك يحفظه المستودع، "
     "وتبيعه شيمكو للمصانع، وتبيعه ألتن إي إل في المتاجر. أربع وظائف — شراء، "
     "ونقل، وبيع، وصناعة — واثنتا عشرة شركة.",
     "firm", [{"at": "Four", "icon": "users_group", "label": "4 jobs · 12 companies"}]),
    ("chen", "Thank you. That is the first time anybody has drawn me the line "
     "instead of reading me the list.",
     "شكراً لك. هذه أول مرة يرسم لي أحد الخطّ بدل أن يقرأ لي القائمة.",
     "warm", [{"at": "line", "icon": "ref_line", "label": "a line, not a list"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[1], number="Case Conversation 4",
    mode="phone",
    title="Explain the Group to somebody outside it",
    titleAr="اشرح المجموعة لمن هو خارجها",
    setting="a video call, Damascus to Shanghai · twelve names, four jobs and "
            "one crate",
    settingAr="مكالمة مرئية من دمشق إلى شانغهاي · اثنا عشر اسماً، وأربع وظائف، "
              "وصندوق واحد",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "Ms. Chen’s problem with her contract list",
             "ar": "مشكلة السيدة تشن مع قائمة عقودها", "icon": "log_list"},
            {"en": "The method Fadi uses instead of definitions",
             "ar": "الطريقة التي يستخدمها فادي بدل التعريفات", "icon": "crate"},
            {"en": "Which company holds her contract, and who runs it",
             "ar": "أي شركة تحمل عقدها، ومن يديرها", "icon": "po"},
            {"en": "Why Komosh can say where a crate is to the hour",
             "ar": "لماذا تستطيع كوموش تحديد مكان الصندوق بالساعة", "icon": "lorry"},
        ],
        "teaser": {
            "en": "Fadi had the same list three months ago and nobody could "
                  "explain it. So he changed the question.",
            "ar": "كانت لدى فادي القائمة نفسها قبل ثلاثة أشهر ولم يستطع أحد "
                  "شرحها. فغيّر السؤال."},
    },
    vocab={
        "headline": "Five words before you listen",
        "headlineAr": "خمس كلمات قبل الاستماع",
        "items": [
            {"term": "a crate", "def": "a large wooden or steel box of goods",
             "ar": "صندوق", "arDef": "صندوق خشبي أو فولاذي كبير للبضائع",
             "icon": "crate"},
            {"term": "to clear goods",
             "def": "to take goods through the customs office",
             "ar": "يخلّص البضائع", "arDef": "يمرّر البضائع عبر دائرة الجمارك",
             "icon": "bill_lading"},
            {"term": "a freight company", "def": "a company that moves goods",
             "ar": "شركة شحن", "arDef": "شركة تنقل البضائع", "icon": "lorry"},
            {"term": "to the hour", "def": "exactly, not approximately",
             "ar": "بالساعة", "arDef": "بدقة لا بالتقريب", "icon": "two_clocks"},
            {"term": "a contract list",
             "def": "the list of companies you have agreements with",
             "ar": "قائمة العقود", "arDef": "قائمة الشركات التي لك اتفاقات معها",
             "icon": "log_list"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "A list of names teaches nobody anything. Follow one crate through "
              "the business and the structure explains itself.",
        "ar": "قائمة أسماء لا تُعلّم أحداً شيئاً. تابع صندوقاً واحداً عبر العمل، "
              "فيشرح الهيكل نفسه.",
        "icon": "ref_line"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What is Ms. Chen’s problem with her contract list?",
             "ar": "ما مشكلة السيدة تشن مع قائمة عقودها؟"},
            {"en": "What method does Fadi use to explain the Group?",
             "ar": "أي طريقة يستخدم فادي لشرح المجموعة؟"},
            {"en": "Which company holds Ms. Chen’s contract, and who runs it?",
             "ar": "أي شركة تحمل عقد السيدة تشن، ومن يديرها؟"},
            {"en": "Why can Komosh say where a crate is to the hour?",
             "ar": "لماذا تستطيع كوموش أن تحدد مكان الصندوق بالساعة؟"},
            {"en": "What are the four jobs Fadi names?",
             "ar": "ما الوظائف الأربع التي يسمّيها فادي؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Fadi learned more by asking what each company does to one crate "
              "than by asking what each company is. Try that on your own "
              "organisation — what is the one thing that travels through it?",
        "ar": "تعلّم فادي أكثر بسؤاله ما تفعله كل شركة بصندوق واحد، لا بسؤاله "
              "ما هي كل شركة. جرّب ذلك على مؤسستك: ما الشيء الواحد الذي يسافر "
              "عبرها؟"},
)

if __name__ == "__main__":
    common.write(common.at90(LESSON), "b2u1cconv4")
