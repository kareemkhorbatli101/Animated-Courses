# -*- coding: utf-8 -*-
"""Unit 7, Conversation 2 — Part 3 D2: the counter, reported to head office.

The Student Book's Dialogue 2 happens in two places: at the counter, and
then on the telephone afterwards. A lesson has one mode, so this video is
the telephone half, with Ms. Maya reporting the counter exchange word for
word — which is exactly the unit's grammar at work.
"""
import common

SPK = {
    "maya": {
        "name": "Ms. Maya", "role": "Alten IL, Rural Damascus",
        "roleAr": "ألتن آي إل، ريف دمشق",
        "place": "the shop, Rural Damascus", "placeAr": "المحلّ، ريف دمشق",
        "backdrop": "damascus", "side": "left", "look": "maya",
        "color": "#f5b942", "voice": "en-US-AriaNeural", "rate": "-4%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
    "lina": {
        "name": "Lina", "role": "Financial Manager",
        "roleAr": "المديرة المالية",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "lina",
        "color": "#f28fb1", "voice": "en-GB-SoniaNeural", "rate": "-5%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
}

T = common.turns([
    ("maya", "Lina, two minutes. A man came in this afternoon and asked, "
             "“Have you got cement?”",
     "لينا، دقيقتان. دخل رجل بعد الظهر وسأل: «هل لديكم إسمنت؟»",
     "neutral",
     [{"at": "cement", "icon": "cement", "label": "“have you got cement?”"}]),
    ("lina", "And you had.",
     "وكان لديكم.",
     "neutral",
     [{"at": "had", "icon": "approve", "label": "“and you had”"}]),
    ("maya", "I told him we had, fifty-kilo bags, and I asked him how many "
             "he needed. He said twenty. Then he asked whether we had "
             "five-millimetre bar.",
     "أخبرته أنّ لدينا، أكياساً بخمسين كيلوغراماً، وسألته كم يحتاج. فقال "
     "عشرين. ثم سأل إن كان لدينا قضيب بخمسة مليمترات.",
     "serious",
     [{"at": "twenty", "icon": "shop", "label": "20 bags · then the bar"}]),
    ("lina", "And you told him we don't stock bar.",
     "وأخبرتِه أننا لا نخزّن القضيب.",
     "neutral",
     [{"at": "stock", "icon": "no_stamp", "label": "we don't stock bar"}]),
    ("maya", "Only coil, and only at the depot. He said he would get the bar "
             "in Homs and take the cement there too.",
     "اللفائف فقط، وفي المستودع فقط. فقال إنه سيجلب القضيب من حمص ويأخذ "
     "الإسمنت إلى هناك أيضاً.",
     "concerned",
     [{"at": "Homs", "icon": "clock_late",
       "label": "the bar AND the cement go to Homs"}]),
    ("lina", "So we lost the cement as well.",
     "فخسرنا الإسمنت أيضاً.",
     "concerned",
     [{"at": "lost", "icon": "price_gap", "label": "both sales, gone"}]),
    ("maya", "We did. And he is the eleventh. Eleven people have asked me "
             "for five-millimetre bar this week. I told every one of them "
             "that we didn't stock it.",
     "خسرناه. وهو الحادي عشر. أحد عشر شخصاً سألوني عن قضيب خمسة مليمترات "
     "هذا الأسبوع. وأخبرت كل واحد منهم أننا لا نخزّنه.",
     "firm",
     [{"at": "Eleven", "icon": "question", "label": "eleven, in one week"}]),
    ("lina", "Eleven in one week? Did they ask for coil?",
     "أحد عشر في أسبوع؟ هل سألوا عن اللفائف؟",
     "concerned",
     [{"at": "coil", "icon": "steel", "label": "“did they ask for coil?”"}]),
    ("maya", "Nobody asks a shop for coil, Lina. They ask for bar.",
     "لا أحد يسأل محلاً عن لفائف، لينا. إنهم يسألون عن قضيب.",
     "firm",
     [{"at": "bar", "icon": "scale_fair",
       "label": "a shop is asked for bar"}]),
    ("lina", "How many of the eleven said where they would go instead?",
     "كم من الأحد عشر قالوا إلى أين سيذهبون بدلاً من ذلك؟",
     "neutral",
     [{"at": "many", "icon": "globe_scan", "label": "where did they go?"}]),
    ("maya", "Three said Homs. The others said nothing, which worries me "
             "more, because I do not know whether they came back at all.",
     "ثلاثة قالوا حمص. والآخرون لم يقولوا شيئاً، وهو ما يقلقني أكثر، لأنني "
     "لا أعرف إن عادوا أصلاً.",
     "concerned",
     [{"at": "nothing", "icon": "no_name", "label": "the silent ones"}]),
    ("lina", "Write the number down from tomorrow, Maya. Every request, "
             "whether we had it or not. I will bring it to the Monday "
             "meeting, and I would rather bring a sheet than a memory.",
     "اكتبي الرقم من الغد، مايا. كل طلب، سواء كان لدينا أم لا. سأحمله إلى "
     "اجتماع الاثنين، وأفضّل أن أحمل ورقة على أن أحمل ذاكرة.",
     "decisive",
     [{"at": "sheet", "icon": "log_list",
       "label": "a sheet, not a memory"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[7], number="Conversation 2",
    title="Eleven people asked for bar",
    titleAr="أحد عشر شخصاً سألوا عن القضيب",
    mode="phone",
    setting="Part 3 · the evening call · a two-minute sale reported in "
            "detail, and the number nobody had counted",
    settingAr="الجزء الثالث · مكالمة المساء · بيعة من دقيقتين تُروى "
              "بالتفصيل، والرقم الذي لم يعدّه أحد",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What the customer bought, and what he did not",
             "ar": "ما اشتراه العميل، وما لم يشتره", "icon": "cement"},
            {"en": "Why the shop lost the cement sale too",
             "ar": "لماذا خسر المحلّ بيعة الإسمنت أيضاً", "icon": "price_gap"},
            {"en": "“Nobody asks a shop for coil”",
             "ar": "«لا أحد يسأل محلاً عن لفائف»", "icon": "scale_fair"},
            {"en": "The ones who said nothing",
             "ar": "الذين لم يقولوا شيئاً", "icon": "no_name"},
        ],
        "teaser": {
            "en": "The whole sale took two minutes. The report on it takes "
                  "four, and it is the four minutes that will change what "
                  "the Group imports next year. Listen to every “said”, "
                  "“told” and “asked”.",
            "ar": "استغرقت البيعة كلها دقيقتين. ويستغرق التقرير عنها أربعاً، "
                  "وهي الأربع التي ستغيّر ما تستورده المجموعة العام القادم. "
                  "فاستمع لكل «said» و«told» و«asked»."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "A man came in and asked, “Have you got cement?”",
             "def": "quote the words, then report them",
             "ar": "دخل رجل وسأل: «هل لديكم إسمنت؟»",
             "arDef": "اقتبس الكلمات، ثم أبلغها", "icon": "cement"},
            {"term": "I told him we had.",
             "def": "tell + somebody — never “said him”",
             "ar": "أخبرته أنّ لدينا",
             "arDef": "tell + شخص — ولا «said him» أبداً", "icon": "approve"},
            {"term": "He asked whether we had five-millimetre bar.",
             "def": "a yes/no question becomes “if” or “whether”",
             "ar": "سأل إن كان لدينا قضيب خمسة مليمترات",
             "arDef": "سؤال نعم/لا يصير «if» أو «whether»",
             "icon": "question"},
            {"term": "He said he would get the bar in Homs.",
             "def": "“I will” becomes “he would”",
             "ar": "قال إنه سيجلب القضيب من حمص",
             "arDef": "«I will» تصير «he would»", "icon": "clock_late"},
            {"term": "Nobody asks a shop for coil.",
             "def": "the sentence that explains the whole number",
             "ar": "لا أحد يسأل محلاً عن لفائف",
             "arDef": "الجملة التي تفسّر الرقم كله", "icon": "scale_fair"},
            {"term": "I would rather bring a sheet than a memory.",
             "def": "ask for the number in writing",
             "ar": "أفضّل أن أحمل ورقة على أن أحمل ذاكرة",
             "arDef": "اطلب الرقم كتابةً", "icon": "log_list"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Report a customer conversation the way it happened: what "
              "they asked, what you told them, and what they said they "
              "would do instead. Then count it — because a memory is one "
              "person's and a sheet of paper belongs to the company.",
        "ar": "أبلغ محادثة عميل كما حدثت: ما سألوه، وما أخبرتهم به، وما "
              "قالوا إنهم سيفعلونه بدلاً من ذلك. ثم عُدّها — فالذاكرة "
              "لشخص واحد، والورقة للشركة.",
        "icon": "log_list"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What does the customer buy, and what does he not get?",
             "ar": "ماذا يشتري العميل، وما لا يحصل عليه؟"},
            {"en": "What will the customer do instead, and what does the "
                   "shop lose?",
             "ar": "ماذا سيفعل العميل بدلاً من ذلك، وما يخسره المحلّ؟"},
            {"en": "How many people asked for bar, and over what period?",
             "ar": "كم شخصاً سألوا عن القضيب، وعلى أيّ مدة؟"},
            {"en": "What does Ms. Maya mean by “nobody asks a shop for "
                   "coil”?",
             "ar": "ما تعنيه السيدة مايا بـ«لا أحد يسأل محلاً عن لفائف»؟"},
            {"en": "Why do the ones who said nothing worry her more?",
             "ar": "لماذا يقلقها الذين لم يقولوا شيئاً أكثر؟"},
            {"en": "What does Lina ask Maya to do from tomorrow, and why?",
             "ar": "ماذا تطلب لينا من مايا أن تفعله من الغد، ولماذا؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A is at a counter and reports the last three customers to B "
              "at head office. Every sentence must use said, told or asked, "
              "and A must give one number. B must decide what to write down "
              "and what to bring to a meeting.",
        "ar": "أ على مكتب خدمة ويبلّغ آخر ثلاثة عملاء لـب في المكتب "
              "الرئيسي. على كل جملة أن تستخدم said أو told أو asked، وعلى "
              "أ أن يعطي رقماً واحداً. وعلى ب أن يقرّر ما يكتبه وما يحمله "
              "إلى اجتماع."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u7conv2")
