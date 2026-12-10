# -*- coding: utf-8 -*-
"""Unit 2 case pack, Conversation 6 — don't have to take the cheapest, have to explain.

Rami and Mr. Tarek are face to face at head office: mode 'inPerson',
one backdrop, one place.
"""
import common

SPK = {
    "tarek": {
        "name": "Mr. Tarek", "role": "General Manager",
        "roleAr": "المدير العام",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "boardroom", "side": "left", "look": "tarek", "color": "#c98b5e",
        "voice": "en-GB-RyanNeural", "rate": "-6%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "boardroom", "side": "right", "look": "rami", "color": "#6c8cff",
        "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("tarek", "Three replies. Which one are you taking?",
     "ثلاثة ردود. أيّها تأخذ؟",
     "neutral", [{"at": "Three", "icon": "three_docs", "label": "three replies"}]),
    ("rami", "The second. It is not the cheapest.",
     "الثاني. وهو ليس الأرخص.",
     "firm", [{"at": "cheapest", "icon": "price_tag", "label": "not the cheapest"}]),
    ("tarek", "You don’t have to take the cheapest. You do have to explain it. "
     "Go on.",
     "لا يلزمك أن تأخذ الأرخص. لكن يلزمك أن تفسّر ذلك. تابع.",
     "firm", [{"at": "explain", "icon": "scale_fair", "label": "don’t have to · do have to"}]),
    ("rami", "The cheapest is eleven per cent lower and it has no certificate. "
     "If customs stops the machine at the port, the eleven per cent is gone in "
     "a week of a stopped factory.",
     "الأرخص أدنى بأحد عشر بالمئة وليست لديه شهادة. فإن أوقفت الجمارك الآلة في "
     "الميناء، ذهب الأحد عشر بالمئة في أسبوع من توقف المصنع.",
     "neutral", [{"at": "certificate", "icon": "no_stamp", "label": "11% · no certificate"}]),
    ("tarek", "That is one reason. Is it enough on its own?",
     "هذا سبب واحد. هل يكفي وحده؟",
     "neutral", [{"at": "enough", "icon": "question", "label": "enough on its own?"}]),
    ("rami", "I think so, but there is a second. The cheapest also quotes a "
     "hundred and twenty days. The factory breaks every month. We would be "
     "buying a cheaper machine and four more breakdowns.",
     "أظن ذلك، لكن هناك سبب ثانٍ. الأرخص يعرض أيضاً مئة وعشرين يوماً. والمصنع "
     "يتعطل كل شهر. فسنشتري آلة أرخص وأربعة أعطال إضافية.",
     "firm", [{"at": "twenty", "icon": "clock_late", "label": "120 days · 4 more breakdowns"}]),
    ("tarek", "Now put the two reasons in one sentence, the way the board will "
     "read it.",
     "الآن ضع السببين في جملة واحدة، كما سيقرأها المجلس.",
     "firm", [{"at": "sentence", "icon": "handwritten", "label": "one sentence, for the board"}]),
    ("rami", "We did not take the lowest offer because it has no certificate "
     "and a hundred-and-twenty-day lead time, either of which could stop the "
     "factory for longer than the saving is worth.",
     "لم نأخذ العرض الأدنى لأنه بلا شهادة ومدة تسليمه مئة وعشرون يوماً، وكلّ "
     "منهما قادر على إيقاف المصنع مدة تزيد على قيمة الوفر.",
     "neutral", [{"at": "worth", "icon": "ledger", "label": "the whole file, in one line"}]),
    ("tarek", "Good. That sentence is the whole file. Now — do you have to tell "
     "the cheapest supplier why they lost?",
     "جيد. تلك الجملة هي الملف كله. والآن — هل يلزمك أن تخبر المورّد الأرخص "
     "لماذا خسر؟",
     "warm", [{"at": "have", "icon": "question", "label": "do you have to tell them?"}]),
    ("rami", "I don’t have to. I am going to.",
     "لا يلزمني. لكنني سأفعل.",
     "firm", [{"at": "going", "icon": "approve", "label": "don’t have to · going to"}]),
    ("tarek", "Why?",
     "لماذا؟",
     "neutral", [{"at": "Why", "icon": "question", "label": "why?"}]),
    ("rami", "If they get a certificate, they are the best offer we have seen. "
     "I would rather have them next year than be right about them this year.",
     "إن حصلوا على شهادة، فهم أفضل عرض رأيناه. وأفضّل أن يكونوا لنا العام "
     "القادم على أن أكون محقاً بشأنهم هذا العام.",
     "warm", [{"at": "rather", "icon": "growth_arrow", "label": "have them next year"}]),
    ("tarek", "Write that down too. Not for the board — for whoever does your "
     "job after you.",
     "اكتب ذلك أيضاً. ليس للمجلس — بل لمن يتولّى عملك بعدك.",
     "warm", [{"at": "after", "icon": "living_doc", "label": "for whoever comes after"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[2], number="Case Conversation 6",
    mode="inPerson",
    title="You don’t have to, but you have to explain",
    titleAr="لا يلزمك، لكن عليك أن تفسّر",
    setting="the boardroom, three replies on the table · the exact difference "
            "between don’t have to and have to",
    settingAr="قاعة الاجتماعات وثلاثة ردود على الطاولة · الفرق الدقيق بين "
              "«لا يلزمك» و«عليك»",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "Which offer Rami takes, and what it is not",
             "ar": "أي عرض يأخذه رامي، وما ليس هو", "icon": "price_tag"},
            {"en": "Rami’s two reasons for rejecting the cheapest",
             "ar": "سببا رامي لرفض الأرخص", "icon": "no_stamp"},
            {"en": "The one sentence the board will read",
             "ar": "الجملة الواحدة التي سيقرأها المجلس", "icon": "ledger"},
            {"en": "What Rami does although he doesn’t have to",
             "ar": "ما يفعله رامي وإن لم يلزمه", "icon": "approve"},
        ],
        "teaser": {
            "en": "Mr. Tarek pushes until two reasons fit in one sentence. "
                  "That sentence is the whole file.",
            "ar": "يضغط السيد طارق حتى يستوعب سطر واحد سببين. وتلك الجملة هي "
                  "الملف كله."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "to quote a lead time", "def": "to state how long delivery takes",
             "ar": "يعرض مدة تسليم", "arDef": "يذكر المدة التي يستغرقها التسليم",
             "icon": "two_clocks"},
            {"term": "a breakdown", "def": "when a machine stops working",
             "ar": "عطل", "arDef": "حين تتوقف آلة عن العمل", "icon": "valve"},
            {"term": "a saving", "def": "the money you do not spend",
             "ar": "وفر", "arDef": "المال الذي لا تصرفه", "icon": "money_ready"},
            {"term": "the lowest offer", "def": "the cheapest quotation",
             "ar": "العرض الأدنى", "arDef": "أرخص عرض سعر", "icon": "price_gap"},
            {"term": "to justify", "def": "to give good reasons for a decision",
             "ar": "يبرّر", "arDef": "يعطي أسباباً وجيهة لقرار", "icon": "scale_fair"},
            {"term": "a certificate",
             "def": "a paper that proves goods meet a standard",
             "ar": "شهادة", "arDef": "ورقة تثبت أن البضائع تطابق معياراً",
             "icon": "stamp_ok"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "Don’t have to and have to sit in the same sentence here, and "
              "they mean opposite things. You are free to choose; you are not "
              "free to leave the reason unsaid.",
        "ar": "«لا يلزمك» و«عليك» في الجملة نفسها هنا، ومعناهما متعاكس. أنت حرّ "
              "في الاختيار؛ ولست حراً في ترك السبب بلا قول.",
        "icon": "scale_fair"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Which offer is Rami taking, and what is it not?",
             "ar": "أي عرض يأخذه رامي، وما ليس هو؟"},
            {"en": "What does Mr. Tarek say about the cheapest offer and the "
                   "duty to explain?",
             "ar": "ما يقوله السيد طارق عن أرخص عرض وواجب التفسير؟"},
            {"en": "What are Rami’s two reasons?",
             "ar": "ما سببا رامي؟"},
            {"en": "Write out the one sentence Rami produces for the board.",
             "ar": "اكتب الجملة الواحدة التي يصوغها رامي للمجلس."},
            {"en": "Does Rami have to tell the cheapest supplier why they lost? "
                   "What does he decide?",
             "ar": "هل يلزم رامي أن يخبر المورّد الأرخص لماذا خسر؟ وما يقرره؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Rami says he would rather have that supplier next year than be "
              "right about them this year. Is that generous, or simply good "
              "business?",
        "ar": "يقول رامي إنه يفضّل أن يكون ذلك المورّد له العام القادم على أن "
              "يكون محقاً بشأنه هذا العام. هل هذا كرم أم مجرد عمل جيد؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2cconv6")
