# -*- coding: utf-8 -*-
"""Unit 5 case pack, Conversation 1 — which figure is correct?"""
import common
import _u5spk as S

SPK = S.pair(("rami", S.RAMI_DAM), ("delgado", S.DELGADO))

T = common.turns([
    ("rami", "Mr. Delgado, thank you for the email. Before we file, I want "
             "to hear it from you. Which figure is correct?",
     "سيد دلغادو، شكراً على البريد. وقبل أن نقدّم، أريد أن أسمعها منك. "
     "أيّ رقم صحيح؟",
     "firm",
     [{"at": "file", "icon": "log_list", "label": "before we file"}]),
    ("delgado", "The net. Twelve hundred tonnes was loaded. The gross on the "
                "bill of lading is wrong.",
     "الصافي. حُمّل ألف ومئتا طن. والقائم على سند الشحن خطأ.",
     "clear",
     [{"at": "net", "icon": "steel", "label": "the net is right"}]),
    ("rami", "By sixty tonnes.",
     "بستين طناً.",
     "neutral",
     [{"at": "sixty", "icon": "price_gap", "label": "wrong by 60 t"}]),
    ("delgado", "By sixty tonnes. It was copied from a coated sheet "
                "shipment. That product is crated; yours is not.",
     "بستين طناً. نُسخ من شحنة صفائح مطليّة. ذاك المنتج يُعبَّأ في صناديق؛ "
     "ومنتجكم لا.",
     "apologetic",
     [{"at": "copied", "icon": "crate", "label": "copied from a crated product"}]),
    ("rami", "Then the bill of lading has to be corrected, not explained. My "
             "declaration is filed against it.",
     "فإذن يجب تصحيح سند الشحن، لا تفسيره. فبياني يُقدَّم مقابله.",
     "firm",
     [{"at": "corrected", "icon": "patch", "label": "corrected, not explained"}]),
    ("delgado", "Agreed. A corrected bill will be issued today and sent to "
                "the line.",
     "متّفقان. سيُصدَر سند مصحّح اليوم ويُرسل إلى الخطّ.",
     "clear",
     [{"at": "issued", "icon": "stamp_ok", "label": "issued today"}]),
    ("rami", "And the invoice? If the figure was copied once, it may have "
             "been copied twice.",
     "والفاتورة؟ إن نُسخ الرقم مرة، فقد يكون نُسخ مرتين.",
     "serious",
     [{"at": "twice", "icon": "duplicate", "label": "copied once, copied twice?"}]),
    ("delgado", "That is a fair question. The invoice is calculated from "
                "tonnes, not from gross weight, so it is right. I will have "
                "it checked anyway and confirm in writing.",
     "سؤال منصف. الفاتورة تُحسب من الأطنان، لا من الوزن القائم، فهي صحيحة. "
     "وسأجعلها تُراجع على أيّ حال وأؤكّد كتابةً.",
     "clear",
     [{"at": "checked", "icon": "inspect", "label": "checked anyway, in writing"}]),
    ("rami", "Thank you. One more thing, and I am not complaining. Who "
             "checks these before they are issued?",
     "شكراً. وأمر آخر، وأنا لا أشكو. مَن يراجع هذه قبل أن تُصدَر؟",
     "neutral",
     [{"at": "checks", "icon": "question", "label": "who checks them?"}]),
    ("delgado", "One person, and she was on leave. That is the honest "
                "answer.",
     "شخص واحد، وكانت في إجازة. ذلك الجواب الصادق.",
     "candid",
     [{"at": "honest", "icon": "shield", "label": "the honest answer"}]),
    ("rami", "Then may I ask for something? Send our set to Mr. Samir at the "
             "same time as you send it to me. He reads it the way an officer "
             "reads it.",
     "فهل أطلب شيئاً؟ أرسل مجموعتنا إلى السيد سمير في الوقت نفسه الذي "
     "ترسلها إليّ. فهو يقرأها كما يقرأها ضابط.",
     "warm",
     [{"at": "officer", "icon": "delegate", "label": "send it to Samir too"}]),
    ("delgado", "I will do that from now on. It costs me an email address "
                "and it has just cost you three days of worry.",
     "سأفعل ذلك من الآن. يكلّفني عنوان بريد وقد كلّفك للتوّ ثلاثة أيام من "
     "القلق.",
     "warm",
     [{"at": "costs", "icon": "email_doc", "label": "one email address"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[5], number="Case Conversation 1",
    title="Which figure is correct?",
    titleAr="أيّ رقم صحيح؟",
    mode="phone",
    setting="Case pack · seven in the morning, three days before arrival, "
            "and two of the supplier's own documents disagreeing",
    settingAr="حزمة الحالات · السابعة صباحاً، قبل ثلاثة أيام من الوصول، "
              "ووثيقتان للمورّد نفسه تتخالفان",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Which figure was right",
             "ar": "أيّ رقم كان صحيحاً", "icon": "steel"},
            {"en": "Why correcting beats explaining",
             "ar": "لماذا التصحيح أفضل من التفسير", "icon": "patch"},
            {"en": "Why Rami asks about the invoice too",
             "ar": "لماذا يسأل رامي عن الفاتورة أيضاً", "icon": "duplicate"},
            {"en": "The change he asks for at the end",
             "ar": "التغيير الذي يطلبه في النهاية", "icon": "delegate"},
        ],
        "teaser": {
            "en": "Nobody is blamed and nothing is excused. Listen for the "
                  "moment the call stops being about one wrong number and "
                  "starts being about who reads the papers.",
            "ar": "لا يُلام أحد ولا يُعتذر عن شيء. استمع للحظة التي تكفّ "
                  "فيها المكالمة عن رقم خاطئ واحد وتبدأ عن من يقرأ الأوراق."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Before we file, I want to hear it from you.",
             "def": "confirm by voice what you have in writing",
             "ar": "قبل أن نقدّم، أريد أن أسمعها منك",
             "arDef": "أكّد صوتياً ما لديك كتابةً", "icon": "phone_call"},
            {"term": "It has to be corrected, not explained.",
             "def": "ask for a new document, not a reason",
             "ar": "يجب تصحيحه، لا تفسيره",
             "arDef": "اطلب وثيقة جديدة لا سبباً", "icon": "patch"},
            {"term": "My declaration is filed against it.",
             "def": "say why their paper is your problem",
             "ar": "بياني يُقدَّم مقابله",
             "arDef": "قل لماذا ورقتهم مشكلتك", "icon": "log_list"},
            {"term": "If it was copied once, it may have been copied twice.",
             "def": "look for the same error elsewhere",
             "ar": "إن نُسخ مرة، فقد نُسخ مرتين",
             "arDef": "ابحث عن الخطأ نفسه في مكان آخر", "icon": "duplicate"},
            {"term": "I am not complaining.",
             "def": "take the blame out of a hard question",
             "ar": "أنا لا أشكو",
             "arDef": "أخرج اللوم من سؤال صعب", "icon": "scale_fair"},
            {"term": "He reads it the way an officer reads it.",
             "def": "ask for the reader, not just the document",
             "ar": "يقرأها كما يقرأها ضابط",
             "arDef": "اطلب القارئ، لا الوثيقة فقط", "icon": "inspect"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "When a supplier's own two documents disagree, ask which is "
              "correct, insist on a corrected document rather than an "
              "explanation, and then ask who checks them before they are "
              "issued.",
        "ar": "حين تتخالف وثيقتان للمورّد نفسه، اسأل أيّهما صحيحة، وأصِرّ "
              "على وثيقة مصحّحة لا على تفسير، ثم اسأل من يراجعها قبل أن "
              "تُصدَر.",
        "icon": "match_docs"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Which figure was correct, and which was wrong?",
             "ar": "أيّ رقم كان صحيحاً، وأيّهما خطأ؟"},
            {"en": "Where had the wrong figure come from?",
             "ar": "من أين جاء الرقم الخطأ؟"},
            {"en": "Why does Rami want the bill of lading corrected, not "
                   "explained?",
             "ar": "لماذا يريد رامي تصحيح سند الشحن لا تفسيره؟"},
            {"en": "Why does he ask about the invoice as well?",
             "ar": "لماذا يسأل عن الفاتورة أيضاً؟"},
            {"en": "What does Rami ask for at the end, and why?",
             "ar": "ما يطلبه رامي في النهاية، ولماذا؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A has found a five per cent discrepancy between two of the "
              "supplier's own documents. B is the supplier, is not "
              "defensive, and wants to fix it properly. Neither may blame a "
              "person by name; both must end with one change to how the "
              "documents are issued.",
        "ar": "أ وجد فرقاً خمسة بالمئة بين وثيقتين للمورّد نفسه. وب هو "
              "المورّد، غير متحصّن، ويريد إصلاحه كما ينبغي. ولا يجوز لأيٍّ "
              "منهما لوم شخص بالاسم؛ وعلى كليهما أن ينتهي بتغيير واحد في "
              "كيفية إصدار الوثائق."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5cconv1")
