# -*- coding: utf-8 -*-
"""Unit 2 case pack, Conversation 3 — a supplier who will not name a customer.

Rami is in Damascus and Ms. Haddad is abroad, so this is a phone call
and the two backdrops differ on purpose.
"""
import common

SPK = {
    "haddad": {
        "name": "Ms. Haddad", "role": "Supplier, abroad",
        "roleAr": "مورّدة، في الخارج",
        "place": "abroad", "placeAr": "في الخارج",
        "backdrop": "shanghai", "side": "left", "look": "rana", "color": "#f5b942",
        "voice": "en-GB-SoniaNeural", "rate": "-4%",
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
    ("haddad", "Mr. Rami, you have our licence, our bank details and our "
     "certificate. The references I cannot give you. Our customers are "
     "confidential.",
     "سيد رامي، لديك رخصتنا وتفاصيل مصرفنا وشهادتنا. أما المراجع فلا أستطيع "
     "إعطاءك إياها. فزبائننا سرّيون.",
     "firm", [{"at": "confidential", "icon": "padlock", "label": "customers are confidential"}]),
    ("rami", "I understand the position. May I tell you what the references are "
     "for? Then you can tell me whether something else would do the same job.",
     "أتفهّم الموقف. أتسمحين لي أن أخبرك لماذا نطلب المراجع؟ ثم تخبرينني إن كان "
     "شيء آخر يؤدي الغرض نفسه.",
     "warm", [{"at": "for", "icon": "question", "label": "what they are for"}]),
    ("haddad", "Please.",
     "تفضّل.",
     "neutral", [{"at": "Please", "icon": "door_open", "label": "go ahead"}]),
    ("rami", "They answer one question: does this company keep its promises? "
     "The licence tells me you are real. The certificate tells me the goods are "
     "good. Neither tells me you deliver.",
     "إنها تجيب سؤالاً واحداً: هل تحفظ هذه الشركة وعودها؟ الرخصة تخبرني أنكم "
     "حقيقيون. والشهادة تخبرني أن البضائع جيدة. ولا واحدة منهما تخبرني أنكم "
     "تسلّمون.",
     "firm", [{"at": "deliver", "icon": "three_docs", "label": "real · good · but on time?"}]),
    ("haddad", "That is fair. But I mustn’t name a customer without asking "
     "them, and I don’t have time to ask.",
     "هذا منصف. لكن لا يجوز لي أن أسمّي زبوناً دون أن أسأله، ولا وقت لديّ "
     "لأسأل.",
     "concerned", [{"at": "mustn", "icon": "block_rule", "label": "mustn’t name them"}]),
    ("rami", "Then don’t name one. Three other things would satisfy me.",
     "إذاً لا تسمّي أحداً. ثلاثة أمور أخرى ترضيني.",
     "warm", [{"at": "Three", "icon": "split", "label": "three alternatives"}]),
    ("haddad", "Go on.",
     "تابع.",
     "neutral", [{"at": "on", "icon": "door_open", "label": "go on"}]),
    ("rami", "A customer who writes to me without you giving me their name — "
     "they contact me. Or a shipping document with the customer’s name removed. "
     "Or we start small.",
     "زبون يكتب إليّ دون أن تعطيني اسمه — هو يتصل بي. أو مستند شحن محذوف منه "
     "اسم الزبون. أو نبدأ صغاراً.",
     "firm", [{"at": "removed", "icon": "bill_lading", "label": "contact me · redact · start small"}]),
    ("haddad", "How small?",
     "صغاراً كم؟",
     "neutral", [{"at": "small", "icon": "question", "label": "how small?"}]),
    ("rami", "Ten per cent of the order, paid after it arrives. If it arrives "
     "when you say, you are on our approved list and the big order needs no "
     "references at all.",
     "عشرة بالمئة من الطلب، تُدفع بعد وصوله. فإن وصل في الموعد الذي تقولينه، "
     "تصبحين على قائمتنا المعتمدة ولا يحتاج الطلب الكبير مراجع إطلاقاً.",
     "warm", [{"at": "after", "icon": "po", "label": "10%, paid after arrival"}]),
    ("haddad", "You are asking me to earn the reference instead of showing one.",
     "أنت تطلب مني أن أكسب المرجع بدلاً من أن أُظهر واحداً.",
     "surprised", [{"at": "earn", "icon": "growth_arrow", "label": "earn it, don’t show it"}]),
    ("rami", "Yes. And I can’t give you the big order today whatever you send "
     "me, because our rule is a trial order first for everybody. So you lose "
     "nothing by starting.",
     "نعم. ولا أستطيع أن أعطيك الطلب الكبير اليوم بأي شيء ترسلينه، لأن قاعدتنا "
     "هي طلب تجريبي أولاً للجميع. فأنت لا تخسرين شيئاً بالبدء.",
     "firm", [{"at": "nothing", "icon": "scale_fair", "label": "you lose nothing"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[2], number="Case Conversation 3",
    mode="phone",
    title="Our customers are confidential",
    titleAr="زبائننا سرّيون",
    setting="a call to a supplier with the best price and no references · what "
            "a requirement is actually for",
    settingAr="مكالمة مع مورّدة أفضل سعراً وبلا مراجع · ما الغرض الحقيقي من "
              "الشرط",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What Ms. Haddad has sent, and what she refuses",
             "ar": "ما أرسلته السيدة حداد، وما ترفضه", "icon": "padlock"},
            {"en": "What each paper proves — and what none of them proves",
             "ar": "ما تثبته كل ورقة — وما لا تثبته أي منها", "icon": "three_docs"},
            {"en": "The three alternatives Rami offers",
             "ar": "البدائل الثلاثة التي يعرضها رامي", "icon": "split"},
            {"en": "Why she loses nothing by starting small",
             "ar": "لماذا لا تخسر شيئاً بالبدء صغيراً", "icon": "scale_fair"},
        ],
        "teaser": {
            "en": "Her reason for refusing is a good one. Rami does not argue "
                  "with it — he explains what the requirement is for, and then "
                  "offers three other ways to meet it.",
            "ar": "سببها في الرفض وجيه. ولا يجادله رامي — بل يشرح الغرض من "
                  "الشرط، ثم يعرض ثلاث طرق أخرى لتلبيته."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "a trade reference",
             "def": "a company that says whether a supplier is good",
             "ar": "مرجع تجاري", "arDef": "شركة تشهد إن كان المورّد جيداً",
             "icon": "handshake"},
            {"term": "confidential", "def": "private, not to be told to others",
             "ar": "سرّي", "arDef": "خاص، لا يُخبر به الآخرون", "icon": "padlock"},
            {"term": "a trade licence",
             "def": "the paper that proves a company is registered",
             "ar": "رخصة تجارية", "arDef": "الورقة التي تثبت أن الشركة مسجّلة",
             "icon": "contract"},
            {"term": "a shipping document",
             "def": "the paper that travels with the goods",
             "ar": "مستند شحن", "arDef": "الورقة التي ترافق البضائع",
             "icon": "bill_lading"},
            {"term": "to satisfy somebody",
             "def": "to give them enough to be content",
             "ar": "يُرضي أحداً", "arDef": "يعطيه ما يكفي ليقتنع", "icon": "approve"},
            {"term": "a trial order", "def": "a small first order, to test a supplier",
             "ar": "طلب تجريبي", "arDef": "طلب أول صغير لاختبار مورّد", "icon": "po"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "When somebody cannot meet a requirement, say what the "
              "requirement is for. Half the time they can satisfy the purpose "
              "by another route, and the rule was never about the paper.",
        "ar": "حين لا يستطيع أحد تلبية شرط، فقل ما الغرض من الشرط. في نصف "
              "الحالات يستطيع تلبية الغرض بطريق آخر، ولم تكن القاعدة عن الورقة "
              "يوماً.",
        "icon": "question"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What three papers has Ms. Haddad sent, and what is she "
                   "refusing?",
             "ar": "أي ثلاث أوراق أرسلتها السيدة حداد، وما ترفضه؟"},
            {"en": "What does Rami explain before he asks again?",
             "ar": "ما يشرحه رامي قبل أن يسأل مرة أخرى؟"},
            {"en": "What does each paper tell him, and what does none of them "
                   "tell him?",
             "ar": "ما تخبره به كل ورقة، وما لا تخبره به أي منها؟"},
            {"en": "What three alternatives does Rami offer?",
             "ar": "أي ثلاثة بدائل يعرضها رامي؟"},
            {"en": "Why does she lose nothing by accepting the trial order?",
             "ar": "لماذا لا تخسر شيئاً بقبول الطلب التجريبي؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Rami says the big order could not have been hers today in any "
              "case. Was it fair to tell her that, or did it weaken his own "
              "position?",
        "ar": "يقول رامي إن الطلب الكبير لم يكن ليكون لها اليوم على أي حال. هل "
              "كان منصفاً أن يخبرها بذلك، أم أضعف موقفه؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2cconv3")
