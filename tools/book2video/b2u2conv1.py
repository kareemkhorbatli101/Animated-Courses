# -*- coding: utf-8 -*-
"""Unit 2, Conversation 1 — Part 3 Dialogue 1: a first call to a new supplier.

Rami is in Damascus and Mr. Delgado is abroad, so this is a phone call
and the two backdrops differ on purpose.
"""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "the import desk, Damascus", "placeAr": "مكتب الاستيراد، دمشق",
        "backdrop": "damascus", "side": "left", "look": "rami", "color": "#6c8cff",
        "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "delgado": {
        "name": "Mr. Delgado", "role": "Westgate Metals",
        "roleAr": "ويستغيت ميتالز",
        "place": "Westgate Metals, abroad", "placeAr": "ويستغيت ميتالز، الخارج",
        "backdrop": "port", "side": "right", "look": "delgado", "color": "#f5b942",
        "voice": "en-GB-ThomasNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("rami", "Good afternoon. My name is Rami, from Bashak, part of Al-Hasan "
     "Holding Group in Damascus. May I speak to Mr. Delgado?",
     "مساء الخير. اسمي رامي، من باشاك، وهي جزء من مجموعة الحسن القابضة في دمشق. "
     "هل أستطيع التحدث إلى السيد دلغادو؟",
     "neutral", [{"at": "May", "icon": "phone_call", "label": "May I speak to…?"}]),
    ("delgado", "Speaking. You sent us the enquiry about the packing machines.",
     "أنا هو. أنتم أرسلتم إلينا الاستفسار عن آلات التعبئة.",
     "neutral", [{"at": "enquiry", "icon": "email_doc", "label": "the enquiry"}]),
    ("rami", "That’s right. Thank you for your reply. I have one difficulty: "
     "your lead time.",
     "صحيح. وشكراً على ردكم. لديّ صعوبة واحدة: مدة التسليم.",
     "neutral", [{"at": "difficulty", "icon": "two_clocks", "label": "one difficulty"}]),
    ("delgado", "Ninety days. That is standard for us.",
     "تسعون يوماً. وهي المدة المعتادة لدينا.",
     "neutral", [{"at": "Ninety", "icon": "clock_late", "label": "90 days, standard"}]),
    ("rami", "I understand. But our factory has to have them before the winter. "
     "Ninety days is too long. Can you do better?",
     "أتفهّم. لكن مصنعنا عليه أن يحصل عليها قبل الشتاء. وتسعون يوماً طويلة "
     "جداً. هل تستطيع أن تقدّم أفضل؟",
     "firm", [{"at": "better", "icon": "question", "label": "Can you do better?"}]),
    ("delgado", "Hm. If you order two machines, not one, I can try for sixty "
     "days.",
     "همم. إن طلبتم آلتين لا واحدة، أستطيع أن أحاول ستين يوماً.",
     "warm", [{"at": "sixty", "icon": "clock_fast", "label": "two → try for 60"}]),
    ("rami", "Two is exactly what we need. Now — before we go further, I have "
     "to ask you for four papers.",
     "اثنتان هو بالضبط ما نحتاج. والآن — قبل أن نتقدم، عليّ أن أطلب منك أربع "
     "أوراق.",
     "neutral", [{"at": "four", "icon": "three_docs", "label": "four papers"}]),
    ("delgado", "Four?",
     "أربع؟",
     "surprised", [{"at": "Four", "icon": "question", "label": "four?"}]),
    ("rami", "Your trade licence, your bank details, the machine certificate, "
     "and two references. It is our rule for every new supplier. We can’t place "
     "an order without them.",
     "رخصتك التجارية، وتفاصيل مصرفك، وشهادة الآلة، ومرجعين. إنها قاعدتنا لكل "
     "مورّد جديد. ولا نستطيع تقديم طلب بدونها.",
     "firm", [{"at": "rule", "icon": "contract", "label": "licence · bank · certificate · refs"}]),
    ("delgado", "That is fair. You’ll have them tomorrow. And the order?",
     "هذا منصف. ستحصل عليها غداً. وماذا عن الطلب؟",
     "warm", [{"at": "tomorrow", "icon": "approve", "label": "you’ll have them tomorrow"}]),
    ("rami", "A trial order first — the two machines. If they work well, we talk "
     "again.",
     "طلب تجريبي أولاً — الآلتان. فإن عملتا جيداً، نتحدث مرة أخرى.",
     "warm", [{"at": "trial", "icon": "po", "label": "a trial order first"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[2], number="Conversation 1",
    mode="phone",
    title="A first call to a new supplier",
    titleAr="أول مكالمة مع مورّد جديد",
    setting="Part 3, Dialogue 1 · the import desk calls a company it has never "
            "used, and asks for four papers",
    settingAr="الجزء الثالث، الحوار الأول · مكتب الاستيراد يتصل بشركة لم "
              "يتعامل معها قطّ، ويطلب أربع أوراق",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "Rami’s one difficulty with the reply",
             "ar": "صعوبة رامي الوحيدة مع الردّ", "icon": "two_clocks"},
            {"en": "What Mr. Delgado offers, and on what condition",
             "ar": "ما يعرضه السيد دلغادو، وبأي شرط", "icon": "clock_fast"},
            {"en": "The four papers every new supplier must send",
             "ar": "الأوراق الأربع التي على كل مورّد جديد إرسالها",
             "icon": "three_docs"},
            {"en": "What kind of order Rami will place first",
             "ar": "أي نوع من الطلبات سيقدّم رامي أولاً", "icon": "po"},
        ],
        "teaser": {
            "en": "A polite call with three hard asks in it: a shorter lead "
                  "time, four papers, and a small first order.",
            "ar": "مكالمة مؤدبة فيها ثلاثة مطالب صعبة: مدة تسليم أقصر، وأربع "
                  "أوراق، وطلب أول صغير."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "a trade licence",
             "def": "the paper that proves a company is registered",
             "ar": "رخصة تجارية", "arDef": "الورقة التي تثبت أن الشركة مسجّلة",
             "icon": "contract"},
            {"term": "bank details",
             "def": "where to send the money",
             "ar": "التفاصيل المصرفية", "arDef": "إلى أين يُرسل المال",
             "icon": "bank_send"},
            {"term": "a certificate",
             "def": "a paper that proves goods meet a standard",
             "ar": "شهادة", "arDef": "ورقة تثبت أن البضائع تطابق معياراً",
             "icon": "stamp_ok"},
            {"term": "a trade reference",
             "def": "a company that says whether a supplier is good",
             "ar": "مرجع تجاري", "arDef": "شركة تشهد إن كان المورّد جيداً",
             "icon": "handshake"},
            {"term": "a trial order", "def": "a small first order, to test a supplier",
             "ar": "طلب تجريبي", "arDef": "طلب أول صغير لاختبار مورّد", "icon": "po"},
            {"term": "standard", "def": "usual, normal for a company",
             "ar": "معتاد", "arDef": "العادي والطبيعي لشركة", "icon": "ref_line"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "“Can you do better?” asks for more without naming a number. "
              "“It is our rule for every new supplier” refuses to negotiate "
              "without refusing the person.",
        "ar": "«هل تستطيع أن تقدّم أفضل؟» تطلب المزيد دون ذكر رقم. و«إنها "
              "قاعدتنا لكل مورّد جديد» ترفض التفاوض دون أن ترفض الشخص.",
        "icon": "handshake"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Who is Rami, and which company does he work for?",
             "ar": "من رامي، ولأي شركة يعمل؟"},
            {"en": "What is Rami’s difficulty with the reply?",
             "ar": "ما صعوبة رامي مع الردّ؟"},
            {"en": "What does Mr. Delgado offer, and on what condition?",
             "ar": "ما يعرضه السيد دلغادو، وبأي شرط؟"},
            {"en": "Which four papers does Rami ask for?",
             "ar": "أي أربع أوراق يطلبها رامي؟"},
            {"en": "What happens if Bashak does not get the papers?",
             "ar": "ما يحدث إن لم تحصل باشاك على الأوراق؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Rami asks a stranger for four documents on a first call. Is "
              "that rude, or is it what protects both sides?",
        "ar": "يطلب رامي من غريب أربع وثائق في أول مكالمة. هل هذا وقاحة، أم هو "
              "ما يحمي الطرفين؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2conv1")
