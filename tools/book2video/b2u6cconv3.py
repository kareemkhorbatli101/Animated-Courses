# -*- coding: utf-8 -*-
"""Unit 6 case pack, Conversation 3 — what did you count against?"""
import common
import _u6spk as S

SPK = S.pair(("dana", S.DANA_DEPOT), ("fadi", S.FADI_DEPOT))
SPK["hani"] = dict(S.HANI_DEPOT, side="right")

T = common.turns([
    ("dana", "The note says 576 and it has both your signatures on it. There "
             "are 575 coils in this yard. I am not asking who was careless. "
             "I am asking a different question.",
     "الإشعار يقول خمسمئة وستاً وسبعين وعليه توقيعاكما. وفي هذه الساحة "
     "خمسمئة وخمس وسبعون لفّة. لا أسأل من كان مهملاً. أسأل سؤالاً مختلفاً.",
     "firm",
     [{"at": "careless", "icon": "scale_fair", "label": "not “who was careless”"}]),
    ("fadi", "I counted the containers. Forty-eight, every one of them, "
             "twice.",
     "عددتُ الحاويات. ثمانيةً وأربعين، كلّها، مرّتين.",
     "neutral",
     [{"at": "twice", "icon": "crate", "label": "48 containers, twice"}]),
    ("dana", "I believe you. And then?",
     "أصدّقك. ثم؟",
     "warm",
     [{"at": "believe", "icon": "approve", "label": "“I believe you”"}]),
    ("fadi", "Twelve coils in each, from the packing list. Forty-eight "
             "twelves is five hundred and seventy-six.",
     "اثنتا عشرة لفّة في كل واحدة، من قائمة التعبئة. وثمانية وأربعون في "
     "اثنتي عشرة خمسمئة وست وسبعون.",
     "neutral",
     [{"at": "packing", "icon": "log_list", "label": "12 each, from the list"}]),
    ("dana", "Hani, you signed at two o'clock. What did you count?",
     "هاني، وقّعتَ في الثانية. ماذا عددتَ؟",
     "neutral",
     [{"at": "count", "icon": "question", "label": "“what did you count?”"}]),
    ("hani", "I added the column. Every line on the packing list said "
             "twelve, and the total at the bottom said 576, and it agreed.",
     "جمعتُ العمود. كل سطر على قائمة التعبئة قال اثنتي عشرة، والإجمالي في "
     "الأسفل قال خمسمئة وستاً وسبعين، فتطابق.",
     "neutral",
     [{"at": "column", "icon": "duplicate", "label": "the same list"}]),
    ("dana", "So between you, you counted the containers once and the "
             "packing list twice, and nobody counted a coil.",
     "فبينكما، عددتما الحاويات مرة والقائمة مرّتين، ولم يعدّ أحد لفّة.",
     "serious",
     [{"at": "nobody", "icon": "no_name", "label": "nobody counted a coil"}]),
    ("fadi", "The procedure says two counts. We did two counts.",
     "الإجراء يقول عدّين. وقد أجرينا عدّين.",
     "concerned",
     [{"at": "procedure", "icon": "contract", "label": "“we did two counts”"}]),
    ("dana", "It does say that, and that is my fault, not yours. It does not "
             "say two counts of what. A second count is only a check if it "
             "comes from somewhere else.",
     "يقول ذلك فعلاً، وتلك غلطتي لا غلطتكما. فهو لا يقول عدّين لماذا. "
     "والعدّ الثاني ليس تحقّقاً إلا إن جاء من مكان آخر.",
     "firm",
     [{"at": "fault", "icon": "role_card", "label": "“that is my fault”"}]),
    ("hani", "Then write it so it cannot be read our way.",
     "فاكتبيه بحيث لا يمكن قراءته بطريقتنا.",
     "decisive",
     [{"at": "write", "icon": "handwritten", "label": "“write it so it cannot”"}]),
    ("dana", "I will. The second count is made from the goods, by somebody "
             "who has not seen the first count.",
     "سأفعل. العدّ الثاني يُجرى من البضاعة، على يد شخص لم يرَ العدّ الأول.",
     "decisive",
     [{"at": "goods", "icon": "block_rule", "label": "from the goods"}]),
    ("fadi", "And if the two counts disagree? Because one of us is then "
             "going to be told he is wrong by a piece of paper.",
     "وإن اختلف العدّان؟ لأنّ أحدنا سيُقال له إذاً إنه مخطئ بورقة.",
     "concerned",
     [{"at": "disagree", "icon": "question", "label": "a fair objection"}]),
    ("dana", "Then the goods are counted a third time, in front of both of "
             "you. That is a fair question and it goes on the note as well.",
     "فتُعدّ البضاعة مرة ثالثة، أمامكما كليكما. إنه سؤال عادل ويُكتب على "
     "الإشعار أيضاً.",
     "warm",
     [{"at": "third", "icon": "three_docs", "label": "a third count"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[6], number="Case Conversation 3",
    title="What did you count against?",
    titleAr="مقابل ماذا عددتَ؟",
    mode="inPerson",
    setting="Case pack · the depot office, four days after a forklift "
            "driver ran out of steel",
    settingAr="حزمة الحالات · مكتب المستودع، بعد أربعة أيام من نفاد الحديد "
              "من سائق رافعة شوكية",
    speakers=SPK,
    extras=[{"name": "Hani", "look": "omar", "sp": "hani"}],
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What Ms. Dana says she is not asking",
             "ar": "ما تقول السيدة دانا إنها لا تسأله", "icon": "scale_fair"},
            {"en": "What each of the two men actually counted",
             "ar": "ما عدّه كلٌّ من الرجلين فعلاً", "icon": "duplicate"},
            {"en": "Who takes the blame, and why",
             "ar": "من يحمل اللوم، ولماذا", "icon": "role_card"},
            {"en": "The fair objection, and the second sentence",
             "ar": "الاعتراض العادل، والجملة الثانية", "icon": "three_docs"},
        ],
        "teaser": {
            "en": "Two men followed the procedure exactly and produced a "
                  "wrong number. Listen to a supervisor who finds out why "
                  "in four minutes without blaming either of them.",
            "ar": "رجلان اتّبعا الإجراء بالضبط فأنتجا رقماً خاطئاً. فاستمع "
                  "لمشرفة تعرف السبب في أربع دقائق دون أن تلوم أيّاً منهما."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "I am not asking who was careless.",
             "def": "take blame off the table first",
             "ar": "لا أسأل من كان مهملاً",
             "arDef": "ارفع اللوم عن الطاولة أولاً", "icon": "scale_fair"},
            {"term": "What did you count against?",
             "def": "ask about the source, not the action",
             "ar": "مقابل ماذا عددتَ؟",
             "arDef": "اسأل عن المصدر، لا عن الفعل", "icon": "ref_line"},
            {"term": "Nobody counted a coil.",
             "def": "state the finding in one short sentence",
             "ar": "لم يعدّ أحد لفّة",
             "arDef": "اذكر النتيجة في جملة قصيرة", "icon": "no_name"},
            {"term": "That is my fault, not yours.",
             "def": "own the wording if you wrote it",
             "ar": "تلك غلطتي لا غلطتكما",
             "arDef": "تحمّل الصياغة إن كنت كتبتها", "icon": "role_card"},
            {"term": "A second count is only a check if it comes from "
                     "somewhere else.",
             "def": "the rule in one line",
             "ar": "العدّ الثاني ليس تحقّقاً إلا إن جاء من مكان آخر",
             "arDef": "القاعدة في سطر واحد", "icon": "block_rule"},
            {"term": "Write it so it cannot be read our way.",
             "def": "ask for wording that cannot be followed wrongly",
             "ar": "اكتبيه بحيث لا يمكن قراءته بطريقتنا",
             "arDef": "اطلب صياغة لا يمكن اتّباعها خطأً", "icon": "handwritten"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "When a rule produces a wrong answer, ask what each person "
              "worked from before you ask what they did. Then rewrite the "
              "sentence, take the blame for the old one, and answer the "
              "objection the people who follow it raise.",
        "ar": "حين تُنتج قاعدة جواباً خاطئاً، اسأل عمّا عمل كل شخص منه قبل "
              "أن تسأل ما فعله. ثم أعد كتابة الجملة، وتحمّل لوم القديمة، "
              "وأجب الاعتراض الذي يثيره من يتّبعونها.",
        "icon": "scale_fair"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What is the discrepancy, and what does Ms. Dana say she "
                   "is not asking?",
             "ar": "ما الفرق، وما تقول السيدة دانا إنها لا تسأله؟"},
            {"en": "What exactly did Fadi count, and what did he multiply it "
                   "by?",
             "ar": "ماذا عدّ فادي بالضبط، وبماذا ضربه؟"},
            {"en": "What exactly did Hani count?",
             "ar": "ماذا عدّ هاني بالضبط؟"},
            {"en": "What is Ms. Dana's summary of what the two of them did?",
             "ar": "ما خلاصة السيدة دانا لما فعله الاثنان؟"},
            {"en": "Why does she say the procedure is her fault?",
             "ar": "لماذا تقول إنّ الإجراء غلطتها؟"},
            {"en": "What does Fadi ask for, and what is agreed?",
             "ar": "ماذا يطلب فادي، وعلى ماذا يُتّفق؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A must investigate a wrong figure without accusing either of "
              "two people who both followed the written procedure. B and C "
              "each did exactly what they were told. The three must rewrite "
              "one sentence of the procedure so that it cannot be followed "
              "the wrong way, and B or C must raise one fair objection to "
              "the new wording.",
        "ar": "على أ أن يحقّق في رقم خاطئ دون أن يتّهم أيّاً من شخصين "
              "كلاهما اتّبع الإجراء المكتوب. وب وج فعل كلٌّ منهما بالضبط ما "
              "قيل له. على الثلاثة أن يعيدوا كتابة جملة واحدة من الإجراء "
              "بحيث لا يمكن اتّباعها خطأً، وعلى ب أو ج أن يثير اعتراضاً "
              "عادلاً على الصياغة الجديدة."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6cconv3")
