# -*- coding: utf-8 -*-
"""Unit 6 case pack, Conversation 2 — who decides what is obvious."""
import common
import _u6spk as S

SPK = S.pair(("dana", S.DANA_DEPOT), ("hani", S.HANI_DEPOT))

T = common.turns([
    ("dana", "Hani, container twenty-two. The paper says MLS-4471 and you "
             "have written MLS-4417 beside it, and then three words.",
     "هاني، الحاوية الثانية والعشرون. الورقة تقول MLS-4471 وأنت كتبت "
     "MLS-4417 جوارها، ثم ثلاث كلمات.",
     "neutral",
     [{"at": "three", "icon": "handwritten", "label": "and then three words"}]),
    ("hani", "Obviously a typing error. Two digits turned round. Ms. Dana, I "
             "have seen it forty times.",
     "خطأ طباعة بديهي. رقمان مقلوبان. سيدة دانا، رأيته أربعين مرة.",
     "neutral",
     [{"at": "Obviously", "icon": "duplicate", "label": "“obviously”"}]),
    ("dana", "I think you are right. I am almost certain you are right. That "
             "is not what I came out here about.",
     "أظنّك محقاً. أنا شبه متأكدة أنك محقّ. ليس ذلك ما جئت إلى هنا بسببه.",
     "warm",
     [{"at": "right", "icon": "approve", "label": "“you are right”"}]),
    ("hani", "Then what?",
     "فماذا إذاً؟",
     "neutral",
     [{"at": "what", "icon": "question", "label": "“then what?”"}]),
    ("dana", "The word obviously. Who in this company is allowed to write it "
             "on a seal?",
     "كلمة «بديهي». من في هذه الشركة يُسمح له بكتابتها على رصاص؟",
     "firm",
     [{"at": "allowed", "icon": "role_card", "label": "who is allowed?"}]),
    ("hani", "Somebody has to decide. The lorry was waiting and the driver "
             "had two more drops.",
     "لا بدّ أن يقرّر أحد. فالشاحنة كانت تنتظر وللسائق محطّتان أخريان.",
     "concerned",
     [{"at": "lorry", "icon": "lorry", "label": "the lorry was waiting"}]),
    ("dana", "Somebody does have to decide, and it is not the person the "
             "driver is standing in front of. That is the whole reason it is "
             "not you.",
     "لا بدّ أن يقرّر أحد فعلاً، وليس الشخص الذي يقف السائق أمامه. وذلك هو "
     "كل السبب في أنه ليس أنت.",
     "firm",
     [{"at": "front", "icon": "scale_fair",
       "label": "not the person being leaned on"}]),
    ("hani", "So I stop a container for a reversed digit, and we lose an "
             "hour.",
     "فأوقف حاوية لرقم مقلوب، ونخسر ساعة.",
     "concerned",
     [{"at": "hour", "icon": "clock_late", "label": "“we lose an hour”"}]),
    ("dana", "You photograph it before it is opened, and you telephone me, "
             "and you lose four minutes. The seal is the only thing which "
             "proves nobody opened that container. If a clerk can decide "
             "which mismatches are real, it proves nothing.",
     "تصوّره قبل أن يُفتح، وتهاتفني، فتخسر أربع دقائق. فالرصاص الشيء الوحيد "
     "الذي يثبت أنّ أحداً لم يفتح تلك الحاوية. وإن استطاع كاتب أن يقرّر أيّ "
     "عدم تطابق حقيقي، فهو لا يثبت شيئاً.",
     "firm",
     [{"at": "four", "icon": "audit_trail", "label": "four minutes, not an hour"}]),
    ("hani", "And if you are not here?",
     "وإن لم تكوني هنا؟",
     "neutral",
     [{"at": "here", "icon": "question", "label": "“and if you are away?”"}]),
    ("dana", "Then it is whoever is named on the gate board that shift, and "
             "the name is up there before the shift starts, not after the "
             "problem.",
     "فيكون من هو مسمّى على لوح البوّابة تلك الوردية، والاسم موجود هناك قبل "
     "بدء الوردية، لا بعد المشكلة.",
     "decisive",
     [{"at": "board", "icon": "delegate",
       "label": "named before the shift"}]),
    ("hani", "I will take that. Honestly, it is easier. Now I do not have to "
             "be certain. I only have to be accurate.",
     "سأقبل ذلك. بصراحة، إنه أسهل. الآن لا يلزمني أن أكون متأكداً. يلزمني "
     "فقط أن أكون دقيقاً.",
     "warm",
     [{"at": "accurate", "icon": "inspect", "label": "certain → accurate"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[6], number="Case Conversation 2",
    title="Who decides what is obvious",
    titleAr="من يقرّر ما هو بديهي",
    mode="inPerson",
    setting="Case pack · at the depot gate, eleven days after the delivery, "
            "with the claim file open",
    settingAr="حزمة الحالات · على بوّابة المستودع، بعد أحد عشر يوماً من "
              "التسليم، وملف المطالبة مفتوح",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What Hani wrote beside the seal number",
             "ar": "ما كتبه هاني جوار رقم الرصاص", "icon": "handwritten"},
            {"en": "Ms. Dana agrees with him — and still objects",
             "ar": "توافقه السيدة دانا — ومع ذلك تعترض", "icon": "approve"},
            {"en": "Four minutes against an hour",
             "ar": "أربع دقائق مقابل ساعة", "icon": "clock_late"},
            {"en": "What happens when the supervisor is away",
             "ar": "ما يحدث حين يغيب المشرف", "icon": "delegate"},
        ],
        "teaser": {
            "en": "A supervisor takes a decision away from a good employee "
                  "without once suggesting he was careless. Listen to how, "
                  "and to the sentence he says at the end — which is the "
                  "reason it worked.",
            "ar": "مشرفة تنزع قراراً من موظّف جيد دون أن تُشير قطّ إلى أنه "
                  "كان مهملاً. فاستمع كيف، وإلى الجملة التي يقولها في "
                  "النهاية — وهي سبب نجاح الأمر."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "I think you are right. That is not what I came out "
                     "here about.",
             "def": "separate the judgement from the issue",
             "ar": "أظنّك محقاً. ليس ذلك ما جئت بسببه",
             "arDef": "افصل الحكم عن المسألة", "icon": "approve"},
            {"term": "Who is allowed to write that on a seal?",
             "def": "ask about authority, not about ability",
             "ar": "من يُسمح له بكتابة ذلك على رصاص؟",
             "arDef": "اسأل عن السلطة، لا عن القدرة", "icon": "role_card"},
            {"term": "It is not the person the driver is standing in front "
                     "of.",
             "def": "name the pressure, not the person",
             "ar": "ليس الشخص الذي يقف السائق أمامه",
             "arDef": "سمِّ الضغط، لا الشخص", "icon": "scale_fair"},
            {"term": "You lose four minutes, not an hour.",
             "def": "answer the real objection with a number",
             "ar": "تخسر أربع دقائق، لا ساعة",
             "arDef": "أجب الاعتراض الحقيقي برقم", "icon": "clock_fast"},
            {"term": "The name is up there before the shift starts.",
             "def": "decide who decides, in advance",
             "ar": "الاسم موجود هناك قبل بدء الوردية",
             "arDef": "قرّر من يقرّر، مقدّماً", "icon": "delegate"},
            {"term": "I only have to be accurate.",
             "def": "recording is not the same as deciding",
             "ar": "يلزمني فقط أن أكون دقيقاً",
             "arDef": "التسجيل ليس كالتقرير", "icon": "inspect"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Tell a good employee he was right, and then move the "
              "decision anyway — because the person a driver is standing in "
              "front of should never be the person who decides. Then answer "
              "his real objection with a number: four minutes, not an hour.",
        "ar": "قل لموظّف جيد إنه كان محقاً، ثم انقل القرار مع ذلك — فالشخص "
              "الذي يقف السائق أمامه لا ينبغي أبداً أن يكون من يقرّر. ثم "
              "أجب اعتراضه الحقيقي برقم: أربع دقائق، لا ساعة.",
        "icon": "role_card"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What has Hani written beside the paper seal number?",
             "ar": "ما كتبه هاني جوار رقم الرصاص الورقي؟"},
            {"en": "Does Ms. Dana think he was wrong? What is she objecting "
                   "to?",
             "ar": "هل تظنّ السيدة دانا أنه كان مخطئاً؟ وعلى ماذا تعترض؟"},
            {"en": "What is Hani's practical defence?",
             "ar": "ما دفاع هاني العملي؟"},
            {"en": "Why must the decision not be the gate clerk's?",
             "ar": "لماذا لا يجب أن يكون القرار لكاتب البوّابة؟"},
            {"en": "What is the four-minute procedure she describes?",
             "ar": "ما الإجراء ذو الأربع دقائق الذي تصفه؟"},
            {"en": "What happens when Ms. Dana is not at the depot?",
             "ar": "ماذا يحدث حين لا تكون السيدة دانا في المستودع؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A is a supervisor who must take a decision away from a good "
              "employee without suggesting the employee was careless. B did "
              "the sensible thing under time pressure and feels slightly "
              "accused. A must separate judgement from authority, and both "
              "must agree what happens when A is not on site.",
        "ar": "أ مشرف يجب أن ينزع قراراً من موظّف جيد دون أن يُشير إلى أنّ "
              "الموظّف كان مهملاً. وب فعل الصواب تحت ضغط الوقت ويشعر أنه "
              "متّهم قليلاً. على أ أن يفصل الحكم عن السلطة، وعلى كليهما أن "
              "يتّفقا ما يحدث حين لا يكون أ في الموقع."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6cconv2")
