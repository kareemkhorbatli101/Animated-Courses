# -*- coding: utf-8 -*-
"""Unit 5 case pack, Conversation 4 — it was not opened by customs."""
import common
import _u5spk as S

SPK = S.pair(("karim", S.KARIM_HO), ("dana", S.DANA_HO))

T = common.turns([
    ("karim", "Dana, the insurer says a photograph taken at a depot proves "
              "damage at a depot. That is us.",
     "دانا، يقول المؤمّن إنّ صورة مأخوذة في مستودع تثبت ضرراً في مستودع. "
     "وذلك نحن.",
     "concerned",
     [{"at": "insurer", "icon": "alert_mail", "label": "the insurer's letter"}]),
    ("dana", "Then look at the photograph properly. What is on the left of "
             "the frame?",
     "فانظر إلى الصورة كما ينبغي. ما على يسار الإطار؟",
     "firm",
     [{"at": "properly", "icon": "inspect", "label": "“look properly”"}]),
    ("karim", "The seal.",
     "الختم.",
     "neutral",
     [{"at": "seal", "icon": "padlock", "label": "the seal"}]),
    ("dana", "Whose seal?",
     "ختم مَن؟",
     "firm",
     [{"at": "Whose", "icon": "question", "label": "“whose seal?”"}]),
    ("karim", "I would not know one from another.",
     "لا أعرف واحداً من آخر.",
     "candid",
     [{"at": "know", "icon": "no_name", "label": "he cannot tell"}]),
    ("dana", "It is the mill seal. Original, intact, number matching the "
             "packing list. It was not opened by customs — a customs "
             "container has no mill seal at all.",
     "هو ختم المصنع. أصلي، سليم، ورقمه مطابق لقائمة التعبئة. ولم تُفتح من "
     "الجمارك — فحاوية الجمارك ليس لها ختم مصنع أصلاً.",
     "clear",
     [{"at": "intact", "icon": "padlock", "label": "the mill seal, intact"}]),
    ("karim", "And a depot cannot bend a door without breaking a seal.",
     "والمستودع لا يستطيع ثني باب دون كسر ختم.",
     "thoughtful",
     [{"at": "breaking", "icon": "padlock_open", "label": "forced ≠ intact"}]),
    ("dana", "Not that door. So the bend happened with the box shut and the "
             "seal untouched, which means it was handled, not opened.",
     "ليس ذلك الباب. فحدث الانثناء والصندوق مغلق والختم غير ممسوس، ومعناه "
     "أنها نُقلت، ولم تُفتح.",
     "firm",
     [{"at": "handled", "icon": "crane", "label": "handled, not opened"}]),
    ("karim", "At sea, or by a crane.",
     "في البحر، أو من رافعة.",
     "neutral",
     [{"at": "crane", "icon": "cargo_ship", "label": "at sea, or a crane"}]),
    ("dana", "At sea, or by a crane. Either way it is theirs, and it is in "
             "one picture because Samir told me to put three things in one "
             "frame.",
     "في البحر، أو من رافعة. وفي الحالين هي عليهم، وهي في صورة واحدة لأنّ "
     "سمير أخبرني أن أضع ثلاثة أشياء في إطار واحد.",
     "firm",
     [{"at": "theirs", "icon": "scale_fair", "label": "either way, it is theirs"}]),
    ("karim", "I am going to send the insurer this photograph and four "
              "lines. Nothing else.",
     "سأرسل إلى المؤمّن هذه الصورة وأربعة أسطر. ولا شيء غير ذلك.",
     "decisive",
     [{"at": "four", "icon": "email_doc", "label": "a photograph and four lines"}]),
    ("dana", "Four lines is right. The picture is the argument.",
     "أربعة أسطر صحيحة. فالصورة هي الحجّة.",
     "approving",
     [{"at": "picture", "icon": "match_docs", "label": "the picture is the argument"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[5], number="Case Conversation 4",
    title="It was not opened by customs",
    titleAr="لم تُفتح من الجمارك",
    setting="Case pack · an insurer's letter that blames your own depot, and "
            "one photograph that answers it",
    settingAr="حزمة الحالات · كتاب مؤمّن يلوم مستودعك، وصورة واحدة تجيبه",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What the insurer says",
             "ar": "ما يقوله المؤمّن", "icon": "alert_mail"},
            {"en": "The three things in the frame",
             "ar": "الأشياء الثلاثة في الإطار", "icon": "match_docs"},
            {"en": "Why an intact mill seal matters",
             "ar": "لماذا يهمّ ختم مصنع سليم", "icon": "padlock"},
            {"en": "What will be sent, and what will not",
             "ar": "ما سيُرسل، وما لن يُرسل", "icon": "email_doc"},
        ],
        "teaser": {
            "en": "She does not argue with the insurer's rule. She takes him "
                  "through one photograph, left to right, until the rule has "
                  "nothing left to apply to.",
            "ar": "هي لا تجادل قاعدة المؤمّن. بل تأخذه في صورة واحدة، من "
                  "اليسار إلى اليمين، حتى لا يبقى للقاعدة ما تنطبق عليه."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Look at the photograph properly.",
             "def": "slow somebody down before you argue",
             "ar": "انظر إلى الصورة كما ينبغي",
             "arDef": "أبطئ شخصاً قبل أن تجادل", "icon": "inspect"},
            {"term": "Original, intact, number matching the packing list.",
             "def": "three facts about one object",
             "ar": "أصلي، سليم، ورقمه مطابق لقائمة التعبئة",
             "arDef": "ثلاث حقائق عن شيء واحد", "icon": "padlock"},
            {"term": "A customs container has no mill seal at all.",
             "def": "rule out one cause completely",
             "ar": "حاوية الجمارك ليس لها ختم مصنع أصلاً",
             "arDef": "استبعد سبباً تماماً", "icon": "no_stamp"},
            {"term": "It was handled, not opened.",
             "def": "name the kind of event, not the person",
             "ar": "نُقلت، ولم تُفتح",
             "arDef": "سمِّ نوع الحادثة لا الشخص", "icon": "crane"},
            {"term": "Either way it is theirs.",
             "def": "close both branches at once",
             "ar": "وفي الحالين هي عليهم",
             "arDef": "أغلق الفرعين معاً", "icon": "scale_fair"},
            {"term": "The picture is the argument.",
             "def": "send evidence, not prose",
             "ar": "الصورة هي الحجّة",
             "arDef": "أرسل دليلاً لا إنشاءً", "icon": "match_docs"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Evidence beats argument. One photograph with the seal, the "
              "door and the number in it answers a letter that four pages of "
              "explanation would not.",
        "ar": "الدليل يسبق الجدال. فصورة واحدة فيها الختم والباب والرقم "
              "تجيب كتاباً لن تجيبه أربع صفحات من التفسير.",
        "icon": "shield"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What is the insurer's position?",
             "ar": "ما موقف المؤمّن؟"},
            {"en": "What three things are in the photograph?",
             "ar": "ما الأشياء الثلاثة في الصورة؟"},
            {"en": "Why does the intact mill seal matter?",
             "ar": "لماذا يهمّ ختم المصنع السليم؟"},
            {"en": "Why could the damage not have happened at the depot?",
             "ar": "لماذا لم يكن الضرر ليحدث في المستودع؟"},
            {"en": "What is Karim going to send the insurer?",
             "ar": "ماذا سيرسل كريم إلى المؤمّن؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A has received a letter that blames their own side. B has one "
              "photograph that disproves it and must explain, step by step, "
              "what is in it. End by agreeing exactly what will be sent, and "
              "what will not.",
        "ar": "أ استلم كتاباً يلوم جهته. وب لديه صورة واحدة تنقضه وعليه أن "
              "يشرح، خطوة خطوة، ما فيها. اختموا بالاتفاق على ما سيُرسل "
              "بالضبط، وما لن يُرسل."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5cconv4")
