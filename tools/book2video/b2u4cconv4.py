# -*- coding: utf-8 -*-
"""Unit 4 case pack, Conversation 4 — is this one payment or two?"""
import common

SPK = {
    "rania": {
        "name": "Ms. Rania", "role": "external auditor",
        "roleAr": "مدقّقة خارجية",
        "place": "the boardroom, Damascus", "placeAr": "قاعة المجلس، دمشق",
        "backdrop": "boardroom", "side": "left", "look": "rana",
        "color": "#4fd1a5", "voice": "en-GB-SoniaNeural", "rate": "-6%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
    "tarek": {
        "name": "Mr. Tarek", "role": "General Manager",
        "roleAr": "المدير العام",
        "place": "the boardroom, Damascus", "placeAr": "قاعة المجلس، دمشق",
        "backdrop": "boardroom", "side": "right", "look": "tarek",
        "color": "#f5b942", "voice": "en-US-GuyNeural", "rate": "-6%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("rania", "Mr. Tarek, two transfers. Forty-nine thousand each. Same "
              "beneficiary, two days apart, one signature, same order "
              "number. Is this one payment or two?",
     "سيد طارق، حوالتان. تسعة وأربعون ألفاً لكلٍّ. المستفيد نفسه، بفارق "
     "يومين، توقيع واحد، رقم الطلب نفسه. هل هذه دفعة واحدة أم اثنتان؟",
     "firm",
     [{"at": "two", "icon": "duplicate", "label": "2 × $49,000"}]),
    ("tarek", "It is one payment of ninety-eight thousand dollars for "
              "tooling.",
     "هي دفعة واحدة من ثمانية وتسعين ألف دولار للعُدد.",
     "neutral",
     [{"at": "one", "icon": "money_ready", "label": "one payment of $98,000"}]),
    ("rania", "And your approval limit for one signature is fifty thousand.",
     "وحدّ الاعتماد لديكم لتوقيع واحد خمسون ألفاً.",
     "neutral",
     [{"at": "limit", "icon": "block_rule", "label": "limit: $50,000"}]),
    ("tarek", "It is. I was in Shanghai. The dies had to be cut before "
              "Friday or we lost the first run.",
     "هو كذلك. كنت في شنغهاي. وكان لا بدّ من قطع القوالب قبل الجمعة وإلا "
     "خسرنا الدورة الأولى.",
     "serious",
     [{"at": "Shanghai", "icon": "globe_scan", "label": "he was travelling"}]),
    ("rania", "I am not going to write the word fraud. Karim emailed Lina "
              "and said what he was doing, and she answered. It is the most "
              "honest control failure I have seen this year.",
     "لن أكتب كلمة غشّ. كريم أرسل بريداً إلى لينا وقال ما كان يفعله، "
     "وأجابته. وهو أصدق فشل رقابي رأيته هذه السنة.",
     "calm",
     [{"at": "honest", "icon": "shield", "label": "nothing was hidden"}]),
    ("tarek", "Then what is your finding?",
     "فما استنتاجك؟",
     "neutral",
     [{"at": "finding", "icon": "question", "label": "“what is your finding?”"}]),
    ("rania", "That a limit which can be split is not a limit. It is a form. "
              "And that the next person to split one will not send an email.",
     "أنّ الحدّ الذي يمكن تقسيمه ليس حدّاً. بل استمارة. وأنّ الشخص التالي "
     "الذي يقسّم واحداً لن يرسل بريداً.",
     "serious",
     [{"at": "form", "icon": "split", "label": "a split limit is a form"}]),
    ("tarek", "What will you recommend?",
     "بماذا ستوصي؟",
     "neutral",
     [{"at": "recommend", "icon": "agenda", "label": "“what will you recommend?”"}]),
    ("rania", "Two things. Ask your bank to treat payments to one "
              "beneficiary inside five working days as one amount for "
              "approval. They already have that rule. Nobody has asked them "
              "to use it.",
     "أمران. اطلب من بنكك أن يعامل الدفعات لمستفيد واحد داخل خمسة أيام عمل "
     "كمبلغ واحد للاعتماد. القاعدة عندهم أصلاً. ولم يطلب منهم أحد "
     "استخدامها.",
     "firm",
     [{"at": "five", "icon": "batch_pay", "label": "one beneficiary, 5 days"}]),
    ("tarek", "And the second?",
     "والثاني؟",
     "neutral",
     [{"at": "second", "icon": "two_docs", "label": "“and the second?”"}]),
    ("rania", "Register a second signatory, properly, for exactly this case. "
              "You are going to be on a plane again, and a control that "
              "depends on where you are standing is not a control.",
     "سجّل مُوقّعاً ثانياً، كما ينبغي، لهذه الحالة بالضبط. ستكون على طائرة "
     "مرة أخرى، والرقابة التي تعتمد على مكان وقوفك ليست رقابة.",
     "firm",
     [{"at": "signatory", "icon": "delegate", "label": "a second signatory"}]),
    ("tarek", "I am seeing the bank on Thursday. I will do both on "
              "Thursday.",
     "أقابل البنك الخميس. سأفعل الأمرين الخميس.",
     "decisive",
     [{"at": "Thursday", "icon": "calendar2", "label": "both, on Thursday"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[4], number="Case Conversation 4",
    title="Is this one payment or two?",
    titleAr="هل هذه دفعة واحدة أم اثنتان؟",
    setting="Case pack · an auditor, a General Manager, and a limit that "
            "turned out to be a form",
    settingAr="حزمة الحالات · مدقّقة، ومدير عام، وحدّ تبيّن أنه استمارة",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What Ms. Rania found in twenty minutes",
             "ar": "ما وجدته السيدة رانيا في عشرين دقيقة", "icon": "duplicate"},
            {"en": "Why the payment was split",
             "ar": "لماذا قُسّمت الدفعة", "icon": "split"},
            {"en": "Why she will not use the word fraud",
             "ar": "لماذا لن تستخدم كلمة غشّ", "icon": "shield"},
            {"en": "The two things she recommends",
             "ar": "الأمران اللذان توصي بهما", "icon": "agenda"},
        ],
        "teaser": {
            "en": "Everything was visible. Nothing was hidden. And it is "
                  "still, she says, the most dangerous line in the file. "
                  "Listen for why.",
            "ar": "كان كل شيء مرئياً. ولم يُخفَ شيء. ومع ذلك فهو، كما تقول، "
                  "أخطر سطر في الملف. استمع لماذا."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Is this one payment or two?",
             "def": "ask, do not accuse",
             "ar": "هل هذه دفعة واحدة أم اثنتان؟",
             "arDef": "اسأل، ولا تتّهم", "icon": "question"},
            {"term": "A limit which can be split is not a limit.",
             "def": "judge the control, not the person",
             "ar": "الحدّ الذي يمكن تقسيمه ليس حدّاً",
             "arDef": "احكم على الرقابة لا على الشخص", "icon": "split"},
            {"term": "The next person to split one will not send an email.",
             "def": "name the real risk, which is the next time",
             "ar": "الشخص التالي الذي يقسّم واحداً لن يرسل بريداً",
             "arDef": "سمِّ الخطر الحقيقي، وهو المرة القادمة", "icon": "alert_mail"},
            {"term": "They already have that rule.",
             "def": "look for the fix that costs nothing",
             "ar": "القاعدة عندهم أصلاً",
             "arDef": "ابحث عن الحلّ الذي لا يكلّف شيئاً", "icon": "patch"},
            {"term": "A control that depends on where you are standing is "
                     "not a control.",
             "def": "test a rule against a travelling manager",
             "ar": "الرقابة التي تعتمد على مكان وقوفك ليست رقابة",
             "arDef": "اختبر القاعدة بمدير مسافر", "icon": "delegate"},
            {"term": "I am seeing the bank on Thursday.",
             "def": "answer a finding with a date",
             "ar": "أقابل البنك الخميس",
             "arDef": "أجب على استنتاج بتاريخ", "icon": "calendar2"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "A rule that an honest person can step around when it is "
              "inconvenient is not protecting you. Fix the rule, keep the "
              "person, and make the fix something the bank does, not "
              "something a memory does.",
        "ar": "القاعدة التي يستطيع شخص أمين أن يتجاوزها حين تكون مزعجة لا "
              "تحميك. أصلح القاعدة، واحفظ الشخص، واجعل الإصلاح شيئاً يفعله "
              "البنك لا شيئاً تفعله الذاكرة.",
        "icon": "shield"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did Ms. Rania find?",
             "ar": "ما وجدته السيدة رانيا؟"},
            {"en": "Why had the payment been split?",
             "ar": "لماذا قُسّمت الدفعة؟"},
            {"en": "Why does she call it an honest control failure?",
             "ar": "لماذا تسمّيه فشلاً رقابياً صادقاً؟"},
            {"en": "What is her first recommendation?",
             "ar": "ما توصيتها الأولى؟"},
            {"en": "Why does she want a second signatory?",
             "ar": "لماذا تريد مُوقّعاً ثانياً؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A is an auditor who has found something real and does not "
              "want to punish anybody. B must accept the finding without "
              "blaming the person who solved the problem. End with two "
              "concrete actions and a date.",
        "ar": "أ مدقّق وجد شيئاً حقيقياً ولا يريد معاقبة أحد. وعلى ب أن "
              "يقبل الاستنتاج دون لوم من حلّ المشكلة. اختموا بإجراءين "
              "محدّدين وتاريخ."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4cconv4")
