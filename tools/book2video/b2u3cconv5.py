# -*- coding: utf-8 -*-
"""Unit 3 case pack, Conversation 5 — as soon as we send it is not when it clears."""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "left", "look": "rami", "color": "#6c8cff",
        "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "fadi": {
        "name": "Fadi", "role": "Admin, Al-Hasan",
        "roleAr": "الإدارة، الحسن",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "fadi", "color": "#2bb3a3",
        "voice": "en-US-GuyNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("rami", "Fadi, Westgate say production has not started. I told Chemac it "
             "would start on the second.",
     "فادي، ويستغيت تقول إن الإنتاج لم يبدأ. وقد أخبرت شيماك أنه سيبدأ في "
     "الثاني.",
     "concerned",
     [{"at": "started", "icon": "frozen_proj", "label": "production has not started"}]),
    ("fadi", "The deposit left us on the first. I have the instruction here.",
     "العربون خرج منا في الأول. ولديّ التعليمات هنا.",
     "neutral",
     [{"at": "left", "icon": "bank_send", "label": "it left us on the 1st"}]),
    ("rami", "Left us, or cleared?",
     "خرج منا، أم صُفّي؟",
     "firm",
     [{"at": "cleared", "icon": "question", "label": "left, or cleared?"}]),
    ("fadi", "Left us. It cleared on the ninth — there were two banks in the "
             "middle.",
     "خرج منا. وصُفّي في التاسع — كان هناك بنكان في الوسط.",
     "concerned",
     [{"at": "ninth", "icon": "two_clocks", "label": "cleared on the 9th"}]),
    ("rami", "And the contract says production starts as soon as the deposit "
             "clears.",
     "والعقد يقول إن الإنتاج يبدأ حالما يُصفّى العربون.",
     "neutral",
     [{"at": "clears", "icon": "contract", "label": "“as soon as the deposit clears”"}]),
    ("fadi", "It does.",
     "نعم يقول ذلك.",
     "neutral",
     [{"at": "does", "icon": "approve", "label": "it does"}]),
    ("rami", "Then I promised Chemac a date from the wrong sentence. Eight "
             "days, and the fault is mine.",
     "إذاً وعدت شيماك بتاريخ من الجملة الخطأ. ثمانية أيام، والخطأ خطئي.",
     "concerned",
     [{"at": "mine", "icon": "role_card", "label": "eight days · the fault is mine"}]),
    ("fadi", "You read “as soon as we send it”. Everybody does.",
     "قرأت «حالما نرسله». والجميع يفعل.",
     "warm",
     [{"at": "Everybody", "icon": "no_name", "label": "everybody reads it that way"}]),
    ("rami", "Everybody does until a factory stops. Fadi, from now on tell me "
             "the date money clears, not the date we instruct. They are two "
             "different facts and only one of them starts anything.",
     "الجميع يفعل حتى يتوقّف مصنع. يا فادي، من الآن أخبرني بتاريخ تصفية المال، "
     "لا بتاريخ إصدار التعليمات. فهما واقعتان مختلفتان وواحدة منهما فقط تبدأ "
     "شيئاً.",
     "firm",
     [{"at": "facts", "icon": "two_clocks", "label": "two facts · one starts things"}]),
    ("fadi", "I will put the clearing date in the file as well as the "
             "instruction date.",
     "سأضع تاريخ التصفية في الملف مع تاريخ التعليمات.",
     "neutral",
     [{"at": "clearing", "icon": "log_list", "label": "both dates in the file"}]),
    ("rami", "Both dates, every time. And when a payment has two banks in the "
             "middle, tell me that too, before I promise anybody anything.",
     "التاريخان، في كل مرة. وحين يكون للدفعة بنكان في الوسط، أخبرني بذلك "
     "أيضاً، قبل أن أعد أحداً بشيء.",
     "firm",
     [{"at": "banks", "icon": "flag_alert", "label": "warn me about two banks"}]),
    ("fadi", "Shall I tell Chemac, or will you?",
     "أخبر شيماك أنا، أم تخبرهم أنت؟",
     "neutral",
     [{"at": "tell", "icon": "phone_call", "label": "who tells Chemac?"}]),
    ("rami", "I will. I made the promise.",
     "أنا. فأنا من وعد.",
     "firm",
     [{"at": "promise", "icon": "handshake", "label": "“I made the promise”"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[3], number="Case Conversation 5",
    title="As soon as we send it is not when it clears",
    titleAr="«حالما نرسله» ليست وقت التصفية",
    mode="inPerson",
    setting="Case pack · eight days between two dates, a factory waiting, and "
            "a time clause read the wrong way round",
    settingAr="حزمة الحالات · ثمانية أيام بين تاريخين، ومصنع ينتظر، وعبارة "
              "زمنية قُرئت بالمقلوب",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "The two dates Fadi has, and the gap between them",
             "ar": "التاريخان اللذان لدى فادي، والفجوة بينهما",
             "icon": "two_clocks"},
            {"en": "What the contract actually says",
             "ar": "ما يقوله العقد فعلاً", "icon": "contract"},
            {"en": "Whose fault Rami says it is",
             "ar": "خطأ من يقول رامي إنه", "icon": "role_card"},
            {"en": "The two things Fadi will record from now on",
             "ar": "الشيئان اللذان سيسجّلهما فادي من الآن", "icon": "log_list"},
        ],
        "teaser": {
            "en": "The money left on the first and cleared on the ninth. The "
                  "contract cares about one of those dates, and Rami promised "
                  "a factory using the other.",
            "ar": "خرج المال في الأول وصُفّي في التاسع. والعقد يهمّه أحد "
                  "التاريخين، ورامي وعد مصنعاً بالآخر."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Left us, or cleared?",
             "def": "four words that find the real date",
             "ar": "خرج منا، أم صُفّي؟",
             "arDef": "أربع كلمات تجد التاريخ الحقيقي", "icon": "question"},
            {"term": "as soon as the deposit clears",
             "def": "the time clause the contract uses",
             "ar": "حالما يُصفّى العربون",
             "arDef": "العبارة الزمنية التي يستخدمها العقد", "icon": "contract"},
            {"term": "I promised a date from the wrong sentence.",
             "def": "name your own mistake precisely",
             "ar": "وعدت بتاريخ من الجملة الخطأ",
             "arDef": "سمّ خطأك بدقة", "icon": "role_card"},
            {"term": "Everybody does until a factory stops.",
             "def": "a common mistake is still a mistake",
             "ar": "الجميع يفعل حتى يتوقّف مصنع",
             "arDef": "الخطأ الشائع خطأ أيضاً", "icon": "frozen_proj"},
            {"term": "Only one of them starts anything.",
             "def": "two facts, one consequence",
             "ar": "واحدة منهما فقط تبدأ شيئاً",
             "arDef": "واقعتان، ونتيجة واحدة", "icon": "two_clocks"},
            {"term": "I will. I made the promise.",
             "def": "make the difficult call yourself",
             "ar": "أنا. فأنا من وعد",
             "arDef": "أجرِ المكالمة الصعبة بنفسك", "icon": "handshake"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "“As soon as we send it” and “as soon as it clears” are eight "
              "days apart. Read the time clause the contract wrote, not the "
              "one in your head — and record both dates so the next person "
              "cannot confuse them.",
        "ar": "«حالما نرسله» و«حالما يُصفّى» يفترقان بثمانية أيام. اقرأ "
              "العبارة الزمنية التي كتبها العقد لا التي في رأسك — وسجّل "
              "التاريخين حتى لا يخلط بينهما من بعدك.",
        "icon": "two_clocks"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What have Westgate told Rami?",
             "ar": "بماذا أخبرت ويستغيت رامي؟"},
            {"en": "What is the difference between the two dates Fadi has?",
             "ar": "ما الفرق بين التاريخين اللذين لدى فادي؟"},
            {"en": "What does the contract actually say about when production "
                   "starts?",
             "ar": "ما يقوله العقد فعلاً عن بداية الإنتاج؟"},
            {"en": "Whose fault does Rami say it is, and why?",
             "ar": "خطأ من يقول رامي إنه، ولماذا؟"},
            {"en": "What two things does Rami ask Fadi to record from now on?",
             "ar": "أي شيئين يطلب رامي من فادي تسجيلهما من الآن؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A has promised an internal customer a date based on when money "
              "was instructed rather than when it cleared, and a factory is "
              "waiting. B holds the paperwork. Establish the facts, agree what "
              "gets recorded, and decide who makes the difficult call.",
        "ar": "أ وعد زبوناً داخلياً بتاريخ مبني على وقت إصدار التعليمات لا وقت "
              "التصفية، ومصنع ينتظر. وب يحمل الأوراق. أثبتا الوقائع، واتفقا "
              "على ما يُسجّل، وحدّدا من يجري المكالمة الصعبة."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3cconv5")
