# -*- coding: utf-8 -*-
"""Unit 3 case pack, Conversation 2 — whose three per cent?"""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "Lina's office, Damascus", "placeAr": "مكتب لينا، دمشق",
        "backdrop": "damascus", "side": "left", "look": "rami", "color": "#6c8cff",
        "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "lina": {
        "name": "Lina", "role": "Financial Manager, Al-Hasan",
        "roleAr": "المديرة المالية، الحسن",
        "place": "Lina's office, Damascus", "placeAr": "مكتب لينا، دمشق",
        "backdrop": "damascus", "side": "right", "look": "lina", "color": "#f5b942",
        "voice": "en-GB-SoniaNeural", "rate": "-5%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
}

T = common.turns([
    ("rami", "Lina, I need help writing one sentence. Mr. Tarek's clause does "
             "not work.",
     "لينا، أحتاج مساعدة في كتابة جملة واحدة. شرط السيد طارق لا يعمل.",
     "concerned",
     [{"at": "clause", "icon": "handwritten", "label": "the clause does not work"}]),
    ("lina", "Read it to me.",
     "اقرأه لي.",
     "neutral",
     [{"at": "Read", "icon": "inspect", "label": "read it to me"}]),
    ("rami", "Firm until 30 November, unless the market moves more than three "
             "per cent.",
     "ثابت حتى الثلاثين من تشرين الثاني، إلا إذا تحرّك السوق أكثر من ثلاثة "
     "بالمئة.",
     "neutral",
     [{"at": "unless", "icon": "block_rule", "label": "unless the market moves >3%"}]),
    ("lina", "Which market?",
     "أي سوق؟",
     "firm",
     [{"at": "Which", "icon": "question", "label": "which market?"}]),
    ("rami", "That is the first problem. And which index, and measured from "
             "when, and whose chart.",
     "تلك المشكلة الأولى. وأي مؤشّر، ومقيساً من متى، ومخطّط من.",
     "concerned",
     [{"at": "index", "icon": "no_name", "label": "which index? from when? whose?"}]),
    ("lina", "Then write all four of those into it. Nothing else will do — if "
             "a condition cannot be measured, it is not a condition, it is a "
             "feeling.",
     "إذاً اكتب الأربعة كلها فيه. ولا شيء غير ذلك يكفي — فالشرط الذي لا يمكن "
     "قياسه ليس شرطاً، بل شعور.",
     "firm",
     [{"at": "feeling", "icon": "scale_fair", "label": "unmeasurable = a feeling"}]),
    ("rami", "Westgate's chart says four per cent. Karim found one that says "
             "two.",
     "مخطّط ويستغيت يقول أربعة بالمئة. وكريم وجد مخطّطاً يقول اثنين.",
     "concerned",
     [{"at": "two", "icon": "variance", "label": "4% · or 2%"}]),
    ("lina", "Both are probably honest. That is what happens when you do not "
             "name the index. Do not argue about the charts, Rami — you cannot "
             "win an argument that has no end in it.",
     "كلاهما صادق على الأرجح. وهذا ما يحدث حين لا تسمّي المؤشّر. لا تجادل في "
     "المخطّطات يا رامي — لا تستطيع كسب جدال لا نهاية له.",
     "firm",
     [{"at": "argument", "icon": "no_edit", "label": "an argument with no end"}]),
    ("rami", "So I give up the four per cent?",
     "إذاً أتنازل عن الأربعة بالمئة؟",
     "concerned",
     [{"at": "give", "icon": "question", "label": "do I give it up?"}]),
    ("lina", "You give up arguing about it. You ask for a clause you can both "
             "read next year. And you leave the first tranche out of it "
             "altogether, because that steel is already on the water.",
     "تتنازل عن الجدال فيه. وتطلب بنداً تستطيعان قراءته معاً العام القادم. "
     "وتترك الدفعة الأولى خارجه تماماً، لأن ذلك الحديد على الماء سلفاً.",
     "firm",
     [{"at": "water", "icon": "cargo_ship", "label": "the first tranche is on the water"}]),
    ("rami", "And if they say the old clause was better for them?",
     "وإن قالوا إن الشرط القديم كان أفضل لهم؟",
     "neutral",
     [{"at": "better", "icon": "handshake", "label": "if they say that?"}]),
    ("lina", "They will say it, because it was. Thank them for saying it, and "
             "sign the new one.",
     "سيقولونها، لأنه كان كذلك. اشكرهم على قولها، ووقّع الجديد.",
     "warm",
     [{"at": "Thank", "icon": "approve", "label": "thank them, and sign"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[3], number="Case Conversation 2",
    title="Whose three per cent?",
    titleAr="ثلاثة بالمئة لمن؟",
    mode="inPerson",
    setting="Case pack · rewriting a hand-written clause so that a stranger "
            "could test it",
    settingAr="حزمة الحالات · إعادة كتابة شرط مكتوب بخطّ اليد ليستطيع غريب "
              "اختباره",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "The four things Lina tells him to write in",
             "ar": "الأمور الأربعة التي تطلب لينا كتابتها", "icon": "contract"},
            {"en": "What she says an unmeasurable condition really is",
             "ar": "ما تقوله عن الشرط غير القابل للقياس", "icon": "scale_fair"},
            {"en": "Why she forbids arguing about the charts",
             "ar": "لماذا تمنع الجدال في المخطّطات", "icon": "no_edit"},
            {"en": "What she says to leave out, and why",
             "ar": "ما تقول أن يُترك خارجه، ولماذا", "icon": "cargo_ship"},
        ],
        "teaser": {
            "en": "Two honest charts, four per cent and two per cent. Lina's "
                  "advice is not to pick one. It is to stop having the "
                  "argument at all.",
            "ar": "مخطّطان صادقان، أربعة بالمئة واثنان. ونصيحة لينا ليست "
                  "اختيار أحدهما. بل التوقّف عن ذلك الجدال كلياً."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Mr. Tarek's clause does not work.",
             "def": "name the problem as a problem with the words",
             "ar": "شرط السيد طارق لا يعمل",
             "arDef": "سمّ المشكلة مشكلةً في الكلمات", "icon": "handwritten"},
            {"term": "Which market?",
             "def": "the first question to ask of any condition",
             "ar": "أي سوق؟",
             "arDef": "أول سؤال يُسأل لأي شرط", "icon": "question"},
            {"term": "If a condition cannot be measured, it is a feeling.",
             "def": "the test for every clause you sign",
             "ar": "الشرط الذي لا يمكن قياسه شعور",
             "arDef": "اختبار كل بند توقّعه", "icon": "scale_fair"},
            {"term": "You cannot win an argument that has no end in it.",
             "def": "know when to stop arguing the facts",
             "ar": "لا تستطيع كسب جدال لا نهاية له",
             "arDef": "اعرف متى تتوقّف عن الجدال في الوقائع", "icon": "no_edit"},
            {"term": "Leave the first tranche out of it altogether.",
             "def": "protect what is already settled",
             "ar": "اترك الدفعة الأولى خارجه تماماً",
             "arDef": "احمِ ما استقرّ سلفاً", "icon": "shield"},
            {"term": "Thank them for saying it, and sign the new one.",
             "def": "let the other side be right about the past",
             "ar": "اشكرهم على قولها، ووقّع الجديد",
             "arDef": "دع الطرف الآخر محقاً في الماضي", "icon": "approve"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "When a clause cannot be measured, do not argue the numbers — "
              "replace the clause. Name the index, name the date, name who "
              "publishes it, and protect what is already shipped.",
        "ar": "حين لا يمكن قياس بند، لا تجادل في الأرقام — بل استبدل البند. "
              "سمّ المؤشّر، وسمّ التاريخ، وسمّ من ينشره، واحمِ ما شُحن سلفاً.",
        "icon": "contract"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What does Rami say is wrong with Mr. Tarek's clause?",
             "ar": "ما يقول رامي إنه خطأ في شرط السيد طارق؟"},
            {"en": "What four things does Lina tell him to write into it?",
             "ar": "أي أربعة أمور تطلب لينا كتابتها فيه؟"},
            {"en": "What does Lina say a condition that cannot be measured "
                   "really is?",
             "ar": "ما تقول لينا إن الشرط غير القابل للقياس هو فعلاً؟"},
            {"en": "Why does she tell him not to argue about the charts?",
             "ar": "لماذا تطلب منه ألا يجادل في المخطّطات؟"},
            {"en": "What does she predict Westgate will say, and what should "
                   "Rami do?",
             "ar": "بماذا تتوقّع أن تقول ويستغيت، وما على رامي فعله؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A has a vague clause now being used against them and wants to "
              "argue the facts. B thinks the facts are unarguable and the "
              "clause must be rewritten. Agree the exact wording of a "
              "replacement.",
        "ar": "أ لديه بند غامض يُستخدم ضدّه ويريد الجدال في الوقائع. وب يرى "
              "أن الوقائع غير قابلة للجدال وأن البند يجب أن يُعاد كتابته. "
              "اتفقا على الصياغة الدقيقة للبديل."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3cconv2")
