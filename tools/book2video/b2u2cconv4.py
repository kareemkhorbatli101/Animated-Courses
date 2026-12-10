# -*- coding: utf-8 -*-
"""Unit 2 case pack, Conversation 4 — telling a trusted partner she lost.

Rami is in Damascus and Ms. Chen is in Shanghai, so this is a phone call
and the two backdrops differ on purpose.
"""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "left", "look": "rami", "color": "#6c8cff",
        "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "chen": {
        "name": "Ms. Chen", "role": "NorthBridge, Shanghai",
        "roleAr": "نورثبريدج، شانغهاي",
        "place": "Shanghai", "placeAr": "شانغهاي",
        "backdrop": "shanghai", "side": "right", "look": "chen", "color": "#f5b942",
        "voice": "en-US-MichelleNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("rami", "Ms. Chen, I am telephoning before I send the letter, because you "
     "should hear this from me. The machine order has gone to Westgate.",
     "سيدة تشن، أتصل قبل أن أرسل الرسالة، لأنه ينبغي أن تسمعي هذا مني. طلب "
     "الآلات ذهب إلى ويستغيت.",
     "concerned", [{"at": "before", "icon": "phone_early", "label": "before the letter"}]),
    ("chen", "I see. Was it the price?",
     "فهمت. هل كان السعر؟",
     "concerned", [{"at": "price", "icon": "price_tag", "label": "was it the price?"}]),
    ("rami", "No. Your price was good. It was the references. You could not "
     "give me one machine reference, because your machines division is new.",
     "لا. كان سعرك جيداً. كانت المراجع. لم تستطيعي إعطائي مرجعاً واحداً "
     "للآلات، لأن قسم الآلات لديك جديد.",
     "firm", [{"at": "references", "icon": "handshake", "label": "not price — references"}]),
    ("chen", "I could have given you ten cement references.",
     "كان يمكنني أن أعطيك عشرة مراجع للإسمنت.",
     "firm", [{"at": "ten", "icon": "cement", "label": "ten cement references"}]),
    ("rami", "You could, and they are all excellent, and I have used them "
     "myself for a year. But they are for cement. The rule asks whether you "
     "have delivered this product, and for machines you have not — yet.",
     "كان يمكنك، وكلها ممتازة، وقد استخدمتها بنفسي عاماً. لكنها للإسمنت. "
     "والقاعدة تسأل إن كنتِ قد سلّمتِ هذا المنتج، وفي الآلات لم تسلّمي — بعد.",
     "neutral", [{"at": "product", "icon": "ref_line", "label": "this product, not any product"}]),
    ("chen", "You trust me, Rami.",
     "أنت تثق بي يا رامي.",
     "concerned", [{"at": "trust", "icon": "loyalty", "label": "you trust me"}]),
    ("rami", "I do trust you. Mr. Tarek asked me whether that counts, and I "
     "said it counts, but not for machines.",
     "أنا أثق بك. سألني السيد طارق إن كان ذلك يُحسب، فقلت إنه يُحسب، لكن ليس "
     "في الآلات.",
     "warm", [{"at": "counts", "icon": "scale_fair", "label": "it counts — not for machines"}]),
    ("chen", "That is a fair answer, and I don’t like it.",
     "هذا جواب منصف، وأنا لا أحبّه.",
     "firm", [{"at": "fair", "icon": "net_balance", "label": "fair, and unwelcome"}]),
    ("rami", "You don’t have to like it. I have one request, and it is in your "
     "interest, not mine. Send me a machine reference the moment you have one — "
     "your very first machine customer, whoever they are.",
     "لا يلزم أن تحبّيه. ولديّ طلب واحد، وهو في مصلحتك لا مصلحتي. أرسلي لي "
     "مرجع آلات في اللحظة التي تحصلين فيها على واحد — أول زبون آلات لديك، أياً "
     "كان.",
     "firm", [{"at": "moment", "icon": "reminder", "label": "the moment you have one"}]),
    ("chen", "And then?",
     "وبعد ذلك؟",
     "neutral", [{"at": "then", "icon": "question", "label": "and then?"}]),
    ("rami", "Then you go on our approved list for machines, and the next time "
     "Chemac needs one I don’t have to write three enquiries at all. I can "
     "telephone you.",
     "ثم تصبحين على قائمتنا المعتمدة للآلات، وفي المرة القادمة التي تحتاج فيها "
     "شيماك آلة لا يلزمني أن أكتب ثلاثة استفسارات إطلاقاً. أستطيع أن أتصل بك.",
     "warm", [{"at": "telephone", "icon": "phone_call", "label": "then I just call you"}]),
    ("chen", "Then I will send it in March. And Rami — thank you for "
     "telephoning first.",
     "إذاً سأرسله في آذار. ويا رامي — شكراً لأنك اتصلت أولاً.",
     "warm", [{"at": "thank", "icon": "thanks", "label": "thank you for calling first"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[2], number="Case Conversation 4",
    mode="phone",
    title="I have to tell you why you did not get it",
    titleAr="عليّ أن أخبرك لماذا لم تحصلي عليه",
    setting="Damascus to Shanghai, the afternoon of the decision · a year of "
            "trust, and a rule that does not bend for it",
    settingAr="من دمشق إلى شانغهاي، عصر يوم القرار · عام من الثقة، وقاعدة لا "
              "تنحني لها",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "Why Rami telephones before sending the letter",
             "ar": "لماذا يتصل رامي قبل إرسال الرسالة", "icon": "phone_early"},
            {"en": "What it was, and what it was not",
             "ar": "ما كان السبب، وما لم يكن", "icon": "handshake"},
            {"en": "The comparison Rami uses about trust",
             "ar": "المقارنة التي يستخدمها رامي عن الثقة", "icon": "scale_fair"},
            {"en": "The one thing he asks her to send",
             "ar": "الشيء الواحد الذي يطلب منها إرساله", "icon": "reminder"},
        ],
        "teaser": {
            "en": "The hardest call in the unit. Rami has to keep a rule, keep "
                  "a partner, and say the real reason out loud.",
            "ar": "أصعب مكالمة في الوحدة. على رامي أن يحفظ قاعدة، ويحفظ شريكة، "
                  "ويقول السبب الحقيقي بصوت عالٍ."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "a division", "def": "one part of a larger company",
             "ar": "قسم", "arDef": "جزء من شركة أكبر", "icon": "factory"},
            {"term": "to count", "def": "to be worth something in a decision",
             "ar": "يُحسب", "arDef": "أن يكون له وزن في قرار", "icon": "scale_fair"},
            {"term": "in your interest", "def": "good for you, not for me",
             "ar": "في مصلحتك", "arDef": "لصالحك لا لصالحي", "icon": "loyalty"},
            {"term": "an approved list",
             "def": "suppliers checked and accepted in advance",
             "ar": "قائمة المعتمدين",
             "arDef": "مورّدون تم التحقق منهم وقبولهم مسبقاً", "icon": "log_list"},
            {"term": "fair", "def": "right and reasonable, even if unwelcome",
             "ar": "منصف", "arDef": "صحيح ومعقول، وإن كان غير مُحبَّب",
             "icon": "net_balance"},
            {"term": "a product", "def": "a thing a company makes or sells",
             "ar": "منتج", "arDef": "شيء تصنعه الشركة أو تبيعه", "icon": "valve"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "Telephone before the letter. Give the real reason, not the "
              "comfortable one. Then leave the other side something they can "
              "do about it.",
        "ar": "اتصل قبل الرسالة. وأعطِ السبب الحقيقي لا المريح. ثم اترك للطرف "
              "الآخر شيئاً يستطيع فعله.",
        "icon": "phone_early"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why does Rami telephone before sending the letter?",
             "ar": "لماذا يتصل رامي قبل إرسال الرسالة؟"},
            {"en": "Was it the price? What was it?",
             "ar": "هل كان السعر؟ فما كان؟"},
            {"en": "What could Ms. Chen have given instead, and why was it not "
                   "enough?",
             "ar": "ماذا كان يمكن للسيدة تشن أن تعطي بدلاً من ذلك، ولماذا لم "
                   "يكفِ؟"},
            {"en": "What does Rami say about trust?",
             "ar": "ما يقوله رامي عن الثقة؟"},
            {"en": "What does he ask her to send, and what will it get her?",
             "ar": "ما يطلب منها إرساله، وما الذي ستحصل عليه به؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Ms. Chen says the answer is fair and she does not like it. Is "
              "that the best outcome available here? What else could Rami have "
              "done?",
        "ar": "تقول السيدة تشن إن الجواب منصف وإنها لا تحبّه. هل هذه أفضل نتيجة "
              "ممكنة هنا؟ وما غير ذلك كان يستطيع رامي أن يفعل؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2cconv4")
