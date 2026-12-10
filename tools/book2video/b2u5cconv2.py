# -*- coding: utf-8 -*-
"""Unit 5 case pack, Conversation 2 — unblock the yard."""
import common
import _u5spk as S

SPK = S.pair(("dana", S.DANA_DEPOT), ("samir", S.SAMIR_PORT))

T = common.turns([
    ("dana", "Samir, my gate has four trucks and four seal numbers that are "
             "not on my list. The supervisor wants to turn them away.",
     "سمير، عند بوّابتي أربع شاحنات وأربعة أرقام أختام ليست على قائمتي. "
     "والمشرف يريد ردّها.",
     "urgent",
     [{"at": "four", "icon": "crate", "label": "4 trucks, 4 wrong numbers"}]),
    ("samir", "He is right to ask. Those four were opened by customs and "
              "resealed. The new numbers are on the release order.",
     "محقّ في السؤال. فتلك الأربع فُتحت من الجمارك وأُعيد ختمها. والأرقام "
     "الجديدة على أمر الإفراج.",
     "calm",
     [{"at": "opened", "icon": "inspect", "label": "opened and resealed"}]),
    ("dana", "Which I do not have.",
     "والذي ليس عندي.",
     "firm",
     [{"at": "not", "icon": "no_stamp", "label": "she does not have it"}]),
    ("samir", "Which you do not have, and that is my fault. I am "
              "photographing it now.",
     "والذي ليس عندك، وذلك خطئي. أصوّره الآن.",
     "candid",
     [{"at": "fault", "icon": "shield", "label": "“that is my fault”"}]),
    ("dana", "Send it to the gate directly, not to me. I am not standing "
             "there.",
     "أرسله إلى البوّابة مباشرة، لا إليّ. فأنا لست واقفة هناك.",
     "decisive",
     [{"at": "directly", "icon": "email_doc", "label": "to the gate, directly"}]),
    ("samir", "Sent. Read him the four numbers as well, so that he hears "
              "them from a person.",
     "أُرسل. واقرئي له الأرقام الأربعة أيضاً، ليسمعها من شخص.",
     "helpful",
     [{"at": "person", "icon": "phone_call", "label": "from a person"}]),
    ("dana", "He will want a line he can write in the book. What do I tell "
             "him?",
     "سيريد سطراً يكتبه في الدفتر. فبماذا أخبره؟",
     "neutral",
     [{"at": "book", "icon": "ledger", "label": "a line for the book"}]),
    ("samir", "Four containers were opened and resealed at the port; these "
              "are the new numbers; the release order is attached.",
     "فُتحت أربع حاويات وأُعيد ختمها في الميناء؛ وهذه هي الأرقام الجديدة؛ "
     "وأمر الإفراج مرفق.",
     "clear",
     [{"at": "attached", "icon": "stamp_ok", "label": "one sentence, three facts"}]),
    ("dana", "Good. That is a sentence, not an argument.",
     "جيد. ذلك جملة، لا جدال.",
     "approving",
     [{"at": "sentence", "icon": "approve", "label": "a sentence, not an argument"}]),
    ("samir", "And from now on the release order is sent to your gate before "
              "the first truck leaves me. Not to you, not to Rami. To the "
              "gate.",
     "ومن الآن يُرسل أمر الإفراج إلى بوّابتك قبل أن تغادرني أول شاحنة. لا "
     "إليك، ولا إلى رامي. إلى البوّابة.",
     "firm",
     [{"at": "gate", "icon": "reminder", "label": "to the gate, first"}]),
    ("dana", "Write that down somewhere I can point at.",
     "اكتب ذلك في مكان أستطيع الإشارة إليه.",
     "firm",
     [{"at": "point", "icon": "role_card", "label": "somewhere she can point at"}]),
    ("samir", "It is going on the instruction sheet this week. Two lines "
              "where there was one.",
     "سيوضع على ورقة التعليمات هذا الأسبوع. سطران حيث كان سطر.",
     "decisive",
     [{"at": "Two", "icon": "two_docs", "label": "two lines, not one"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[5], number="Case Conversation 2",
    title="Unblock the yard",
    titleAr="افتح الساحة",
    mode="phone",
    setting="Case pack · twenty past seven in the morning, four trucks "
            "waiting, and one document on a telephone",
    settingAr="حزمة الحالات · السابعة وعشرون دقيقة صباحاً، وأربع شاحنات "
              "تنتظر، ووثيقة واحدة على هاتف",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What is blocking the yard",
             "ar": "ما يسدّ الساحة", "icon": "crate"},
            {"en": "Why the numbers are different",
             "ar": "لماذا الأرقام مختلفة", "icon": "inspect"},
            {"en": "Who the photograph should go to",
             "ar": "إلى من ينبغي أن تذهب الصورة", "icon": "email_doc"},
            {"en": "The standing change they agree",
             "ar": "التغيير الدائم الذي يتّفقان عليه", "icon": "reminder"},
        ],
        "teaser": {
            "en": "Ninety seconds, one photograph, and one sentence a gate "
                  "supervisor can write in a book. Listen for how little it "
                  "takes when both people know which document decides.",
            "ar": "تسعون ثانية، وصورة واحدة، وجملة يستطيع مشرف بوّابة "
                  "كتابتها في دفتر. استمع كم يكفي القليل حين يعرف الطرفان "
                  "أيّ وثيقة تحسم."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "He is right to ask.",
             "def": "defend the person who stopped you",
             "ar": "محقّ في السؤال",
             "arDef": "دافع عن الشخص الذي أوقفك", "icon": "shield"},
            {"term": "That is my fault.",
             "def": "take it, and move on in the same breath",
             "ar": "ذلك خطئي",
             "arDef": "اقبله، وامضِ في النفس نفسه", "icon": "approve"},
            {"term": "Send it to the gate directly, not to me.",
             "def": "route information to where the decision is",
             "ar": "أرسله إلى البوّابة مباشرة، لا إليّ",
             "arDef": "وجّه المعلومة حيث القرار", "icon": "email_doc"},
            {"term": "So that he hears them from a person.",
             "def": "a voice as well as a document",
             "ar": "ليسمعها من شخص",
             "arDef": "صوت إلى جانب وثيقة", "icon": "phone_call"},
            {"term": "That is a sentence, not an argument.",
             "def": "praise a form of words that ends a problem",
             "ar": "ذلك جملة، لا جدال",
             "arDef": "امدح صياغة تُنهي مشكلة", "icon": "log_list"},
            {"term": "Write that down somewhere I can point at.",
             "def": "ask for the rule, not the favour",
             "ar": "اكتب ذلك في مكان أستطيع الإشارة إليه",
             "arDef": "اطلب القاعدة لا المعروف", "icon": "role_card"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "A blocked gate needs a document and a sentence, in that "
              "order, sent to the person standing at the gate. Then change "
              "the instruction sheet, so the next morning needs no telephone "
              "call at all.",
        "ar": "البوّابة المسدودة تحتاج وثيقة وجملة، بهذا الترتيب، مرسلتين "
              "إلى الواقف عند البوّابة. ثم غيّر ورقة التعليمات، فلا يحتاج "
              "صباح الغد مكالمة أصلاً.",
        "icon": "reminder"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What is blocking the yard?",
             "ar": "ما الذي يسدّ الساحة؟"},
            {"en": "Why were four seal numbers different?",
             "ar": "لماذا كانت أربعة أرقام أختام مختلفة؟"},
            {"en": "Why does Ms. Dana want the photograph sent to the gate "
                   "and not to her?",
             "ar": "لماذا تريد السيدة دانا إرسال الصورة إلى البوّابة لا "
                   "إليها؟"},
            {"en": "What exact sentence does Mr. Samir give her for the "
                   "book?",
             "ar": "أيّ جملة بالضبط يعطيها السيد سمير للدفتر؟"},
            {"en": "What will change from now on?",
             "ar": "ما الذي سيتغيّر من الآن؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A has a blocked yard and two minutes. B can unblock it with "
              "one document and one sentence. A must get the sentence, not "
              "the explanation, and both must agree the standing change "
              "before they hang up.",
        "ar": "أ لديه ساحة مسدودة ودقيقتان. وب يستطيع فتحها بوثيقة واحدة "
              "وجملة واحدة. على أ أن يحصل على الجملة لا على التفسير، وعلى "
              "كليهما أن يتّفق على التغيير الدائم قبل إغلاق الخط."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5cconv2")
