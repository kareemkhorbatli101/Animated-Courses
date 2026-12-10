# -*- coding: utf-8 -*-
"""Unit 2 case pack, Conversation 2 — refusing to skip the rule.

Eng. Bilal and Rami are face to face at head office: mode 'inPerson',
one backdrop, one place.
"""
import common

SPK = {
    "bilal": {
        "name": "Eng. Bilal", "role": "Site engineer, Maham",
        "roleAr": "مهندس الموقع، مهام",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "left", "look": "bilal", "color": "#f5b942",
        "voice": "en-US-BrianNeural", "rate": "-4%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "rami", "color": "#6c8cff",
        "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("bilal", "Rami, I need forty rolls of waterproof sheet in ten days. I know "
     "a supplier. Order from him and skip the three enquiries.",
     "رامي، أحتاج أربعين لفة شادر مانع للماء في عشرة أيام. أعرف مورّداً. اطلب "
     "منه وتجاوز الاستفسارات الثلاثة.",
     "firm", [{"at": "skip", "icon": "rush", "label": "skip the three enquiries"}]),
    ("rami", "I can’t do that, Bilal. Not because I don’t trust your man — "
     "because I don’t have the authority.",
     "لا أستطيع ذلك يا بلال. ليس لأنني لا أثق برجلك — بل لأنني لا أملك "
     "الصلاحية.",
     "neutral", [{"at": "authority", "icon": "role_card", "label": "not trust — authority"}]),
    ("bilal", "Nobody would know.",
     "لن يعرف أحد.",
     "concerned", [{"at": "Nobody", "icon": "padlock", "label": "nobody would know"}]),
    ("rami", "That is the part that worries me, not the part that reassures me.",
     "هذا هو الجزء الذي يقلقني، لا الجزء الذي يطمئنني.",
     "firm", [{"at": "worries", "icon": "flag_alert", "label": "that worries me"}]),
    ("bilal", "My roof is open. Ten days.",
     "سقفي مفتوح. عشرة أيام.",
     "concerned", [{"at": "roof", "icon": "crane", "label": "an open roof"}]),
    ("rami", "I hear you. So let me tell you what I can do instead of what I "
     "can’t. Is your man already on our approved list?",
     "أسمعك. فدعني أخبرك بما أستطيع بدلاً من ما لا أستطيع. هل رجلك على قائمة "
     "المورّدين المعتمدين لدينا؟",
     "warm", [{"at": "approved", "icon": "log_list", "label": "on the approved list?"}]),
    ("bilal", "I don’t know. His name is Hourani.",
     "لا أعرف. اسمه حوراني.",
     "neutral", [{"at": "Hourani", "icon": "role_card", "label": "Hourani"}]),
    ("rami", "If Hourani is on the list, I can order this afternoon and you "
     "have it in a week. I don’t have to write to anybody — he has been checked "
     "already.",
     "إن كان حوراني على القائمة، أستطيع الطلب بعد الظهر وتحصل عليه في أسبوع. "
     "ولا يلزمني أن أكتب لأحد — فقد تم التحقق منه سابقاً.",
     "warm", [{"at": "checked", "icon": "stamp_ok", "label": "already checked"}]),
    ("bilal", "And if he isn’t?",
     "وإن لم يكن عليها؟",
     "neutral", [{"at": "isn", "icon": "question", "label": "and if not?"}]),
    ("rami", "Then I send three enquiries today, and I put a small trial order "
     "with Hourani at the same time for ten rolls, which I can sign myself.",
     "إذاً أرسل ثلاثة استفسارات اليوم، وأضع في الوقت نفسه طلباً تجريبياً صغيراً "
     "عند حوراني لعشر لفات، وهو ما أستطيع توقيعه بنفسي.",
     "firm", [{"at": "trial", "icon": "po", "label": "a trial order I can sign"}]),
    ("bilal", "That is better than I expected. Why didn’t you say that first?",
     "هذا أفضل مما توقعت. لماذا لم تقل ذلك أولاً؟",
     "surprised", [{"at": "first", "icon": "question", "label": "why not say it first?"}]),
    ("rami", "Because you asked me to break a rule, and I had to say no to that "
     "before I could say yes to anything.",
     "لأنك طلبت مني خرق قاعدة، وكان عليّ أن أرفض ذلك قبل أن أوافق على أي شيء.",
     "firm", [{"at": "before", "icon": "scale_fair", "label": "no first, then yes"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[2], number="Case Conversation 2",
    mode="inPerson",
    title="Just this once",
    titleAr="هذه المرة فقط",
    setting="head office · a real deadline, a request to skip the rule, and a "
            "refusal that still solves the problem",
    settingAr="المكتب الرئيسي · موعد حقيقي، وطلب لتجاوز القاعدة، ورفض يحلّ "
              "المشكلة مع ذلك",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "The reason Rami gives — and the reason he does not",
             "ar": "السبب الذي يعطيه رامي — والسبب الذي لا يعطيه",
             "icon": "role_card"},
            {"en": "What he says about “nobody would know”",
             "ar": "ما يقوله عن «لن يعرف أحد»", "icon": "flag_alert"},
            {"en": "The two routes he offers, and what decides between them",
             "ar": "الطريقان اللذان يعرضهما، وما يحدد بينهما", "icon": "split"},
            {"en": "Why he did not offer the solution first",
             "ar": "لماذا لم يعرض الحل أولاً", "icon": "scale_fair"},
        ],
        "teaser": {
            "en": "Bilal’s deadline is real and his supplier may well be good. "
                  "Rami still has to refuse — and then do the work anyway.",
            "ar": "موعد بلال حقيقي، ومورّده قد يكون جيداً فعلاً. ومع ذلك على "
                  "رامي أن يرفض — ثم ينجز العمل على أي حال."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "authority", "def": "the right to decide something",
             "ar": "الصلاحية", "arDef": "الحق في اتخاذ قرار", "icon": "role_card"},
            {"term": "to skip", "def": "to leave out a step",
             "ar": "يتجاوز", "arDef": "يترك خطوة", "icon": "rush"},
            {"term": "an approved list",
             "def": "suppliers checked and accepted in advance",
             "ar": "قائمة المعتمدين", "arDef": "مورّدون تم التحقق منهم وقبولهم "
                                                "مسبقاً",
             "icon": "log_list"},
            {"term": "a trial order", "def": "a small first order, to test a supplier",
             "ar": "طلب تجريبي", "arDef": "طلب أول صغير لاختبار مورّد", "icon": "po"},
            {"term": "to reassure", "def": "to make somebody feel safe",
             "ar": "يطمئن", "arDef": "يجعل أحداً يشعر بالأمان", "icon": "shield"},
            {"term": "a deadline", "def": "the latest date something can happen",
             "ar": "موعد نهائي", "arDef": "آخر تاريخ يمكن أن يحدث فيه شيء",
             "icon": "due_date"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "“Let me tell you what I can do instead of what I can’t” turns a "
              "refusal into a service. But say no to the rule-breaking first, "
              "or the yes sounds like a negotiation.",
        "ar": "«دعني أخبرك بما أستطيع بدلاً من ما لا أستطيع» تحوّل الرفض إلى "
              "خدمة. لكن ارفض خرق القاعدة أولاً، وإلا بدت الموافقة تفاوضاً.",
        "icon": "handshake"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What does Eng. Bilal want, and by when?",
             "ar": "ما يريده المهندس بلال، ومتى؟"},
            {"en": "What reason does Rami give for refusing, and what reason "
                   "does he not give?",
             "ar": "أي سبب يعطيه رامي للرفض، وأي سبب لا يعطيه؟"},
            {"en": "What does Rami say about “nobody would know”?",
             "ar": "ما يقوله رامي عن «لن يعرف أحد»؟"},
            {"en": "What two routes does Rami offer?",
             "ar": "أي طريقين يعرضهما رامي؟"},
            {"en": "Why did Rami not offer the solution first?",
             "ar": "لماذا لم يعرض رامي الحل أولاً؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Rami refuses and then solves the problem anyway. When somebody "
              "asks you to skip a step, what can you offer instead?",
        "ar": "يرفض رامي ثم يحلّ المشكلة على أي حال. حين يطلب منك أحد تجاوز "
              "خطوة، ماذا تستطيع أن تعرض بدلاً من ذلك؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2cconv2")
