# -*- coding: utf-8 -*-
"""Unit 4 case pack, Conversation 5 — will you go, or are you going?"""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "left", "look": "rami",
        "color": "#6c8cff", "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "fadi": {
        "name": "Fadi", "role": "Admin", "roleAr": "الإدارة",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "fadi",
        "color": "#4fd1a5", "voice": "en-US-BrianNeural", "rate": "-4%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("rami", "Fadi, the mandate has to be at the bank today. Will you take "
             "it?",
     "فادي، لا بدّ أن يكون التفويض في البنك اليوم. هل تأخذه؟",
     "firm",
     [{"at": "today", "icon": "contract", "label": "the mandate, today"}]),
    ("fadi", "I will take it.",
     "سآخذه.",
     "willing",
     [{"at": "will", "icon": "handshake", "label": "“I will take it”"}]),
    ("rami", "When?",
     "متى؟",
     "neutral",
     [{"at": "When", "icon": "question", "label": "“when?”"}]),
    ("fadi", "Today. I will go today.",
     "اليوم. سأذهب اليوم.",
     "willing",
     [{"at": "Today", "icon": "calendar2", "label": "“today”"}]),
    ("rami", "Fadi, that is not an answer. Mr. Haitham registers mandates in "
             "the morning session only. If you walk in at two o'clock it "
             "sits until tomorrow.",
     "فادي، هذا ليس جواباً. السيد هيثم يسجّل التفاويض في الجلسة الصباحية "
     "فقط. وإن دخلت في الثانية بقي حتى الغد.",
     "serious",
     [{"at": "morning", "icon": "clock_fast", "label": "morning session only"}]),
    ("fadi", "Then I am going at eleven. I am seeing him at eleven — I have "
             "the appointment.",
     "فإذن أنا ذاهب في الحادية عشرة. أقابله في الحادية عشرة — لديّ الموعد.",
     "decisive",
     [{"at": "eleven", "icon": "calendar_fri", "label": "11:00 · the appointment"}]),
    ("rami", "Now I know something. Before, you were promising. Now you are "
             "telling me what is in your diary.",
     "الآن أعرف شيئاً. قبل قليل كنت تعد. والآن تخبرني بما في مفكّرتك.",
     "warm",
     [{"at": "diary", "icon": "agenda", "label": "a promise · a diary"}]),
    ("fadi", "Is there a difference?",
     "هل هناك فرق؟",
     "curious",
     [{"at": "difference", "icon": "question", "label": "“is there a difference?”"}]),
    ("rami", "There is all the difference. I will go today means you have "
             "decided. I am going at eleven means the bank is expecting you "
             "and somebody will notice if you are not there.",
     "هناك كل الفرق. «سأذهب اليوم» تعني أنك قرّرت. و«أنا ذاهب في الحادية "
     "عشرة» تعني أنّ البنك يتوقّعك وأنّ أحداً سيلاحظ إن لم تكن هناك.",
     "firm",
     [{"at": "expecting", "icon": "two_clocks", "label": "decided · expected"}]),
    ("fadi", "Then write it in the file that way.",
     "فاكتبه في الملف هكذا.",
     "willing",
     [{"at": "write", "icon": "ledger", "label": "“write it that way”"}]),
    ("rami", "I am going to write it in the file that way, and I am going to "
             "ask for it that way from now on. Not when will you do it. What "
             "time are you doing it.",
     "سأكتبه في الملف هكذا، وسأطلبه هكذا من الآن. ليس «متى ستفعله». بل «في "
     "أيّ ساعة تفعله».",
     "decisive",
     [{"at": "time", "icon": "schedule",
       "label": "“what time are you doing it?”"}]),
    ("fadi", "Eleven. And I will ring you from the bank when it is "
             "registered.",
     "الحادية عشرة. وسأتّصل بك من البنك حين يُسجَّل.",
     "willing",
     [{"at": "ring", "icon": "phone_call", "label": "a call from the bank"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[4], number="Case Conversation 5",
    title="Will you go, or are you going?",
    titleAr="هل ستذهب، أم أنت ذاهب؟",
    setting="Case pack · a Monday morning, a deadline at noon, and the whole "
            "grammar point in eleven lines",
    settingAr="حزمة الحالات · صباح اثنين، وموعد نهائي عند الظهر، والقاعدة "
              "كلها في أحد عشر سطراً",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What has to happen today",
             "ar": "ما الذي يجب أن يحدث اليوم", "icon": "contract"},
            {"en": "Why “I will go today” is not enough",
             "ar": "لماذا «سأذهب اليوم» لا تكفي", "icon": "clock_fast"},
            {"en": "The moment a promise becomes an arrangement",
             "ar": "اللحظة التي يصير فيها الوعد ترتيباً", "icon": "agenda"},
            {"en": "The question Rami will ask from now on",
             "ar": "السؤال الذي سيسأله رامي من الآن", "icon": "schedule"},
        ],
        "teaser": {
            "en": "Fadi means every word he says. He is still not going to "
                  "get there in time — until one sentence changes tense.",
            "ar": "فادي يعني كل كلمة يقولها. ومع ذلك لن يصل في الوقت — حتى "
                  "يتغيّر زمن جملة واحدة."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Will you take it? — I will take it.",
             "def": "a decision, with no time in it",
             "ar": "هل تأخذه؟ — سآخذه",
             "arDef": "قرار، لا وقت فيه", "icon": "handshake"},
            {"term": "That is not an answer.",
             "def": "refuse a promise that has no hour",
             "ar": "هذا ليس جواباً",
             "arDef": "ارفض وعداً لا ساعة فيه", "icon": "question"},
            {"term": "The morning session only.",
             "def": "give the real window, not the day",
             "ar": "الجلسة الصباحية فقط",
             "arDef": "أعطِ النافذة الحقيقية لا اليوم", "icon": "clock_fast"},
            {"term": "I am going at eleven. I have the appointment.",
             "def": "an arrangement — a time, and other people",
             "ar": "أنا ذاهب في الحادية عشرة. لديّ الموعد",
             "arDef": "ترتيب — وقت، وأشخاص آخرون", "icon": "calendar_fri"},
            {"term": "Before, you were promising. Now you are telling me "
                     "what is in your diary.",
             "def": "name the difference out loud",
             "ar": "قبل قليل كنت تعد. والآن تخبرني بما في مفكّرتك",
             "arDef": "سمِّ الفرق بصوت عالٍ", "icon": "agenda"},
            {"term": "Not when will you do it. What time are you doing it.",
             "def": "change the question, not the volume",
             "ar": "ليس «متى ستفعله». بل «في أيّ ساعة تفعله»",
             "arDef": "غيّر السؤال، لا الصوت", "icon": "schedule"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "“I will do it” is a decision. “I am doing it at eleven” is an "
              "arrangement somebody else is already expecting. When a "
              "deadline has an hour in it, ask for an answer that has one "
              "too.",
        "ar": "«سأفعله» قرار. و«أفعله في الحادية عشرة» ترتيب يتوقّعه شخص "
              "آخر أصلاً. فحين يكون للموعد النهائي ساعة، اطلب جواباً فيه "
              "ساعة أيضاً.",
        "icon": "schedule"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What has to happen today?",
             "ar": "ما الذي يجب أن يحدث اليوم؟"},
            {"en": "Why is “I will go today” not enough for Rami?",
             "ar": "لماذا لا تكفي «سأذهب اليوم» رامي؟"},
            {"en": "What time is Fadi's appointment?",
             "ar": "في أيّ ساعة موعد فادي؟"},
            {"en": "What difference does Rami draw between will and the "
                   "present continuous?",
             "ar": "أيّ فرق يرسمه رامي بين will والمضارع المستمر؟"},
            {"en": "What question will Rami ask in future?",
             "ar": "أيّ سؤال سيسأله رامي مستقبلاً؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A needs a task done inside a window and keeps getting "
              "promises. B means every promise sincerely. A must not raise "
              "their voice; they must change the question until the answer "
              "has a time in it.",
        "ar": "أ يحتاج إنجاز مهمة داخل نافذة ويحصل على وعود باستمرار. وب "
              "يعني كل وعد بصدق. على أ ألّا يرفع صوته؛ بل أن يغيّر السؤال "
              "حتى يصير في الجواب وقت."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4cconv5")
