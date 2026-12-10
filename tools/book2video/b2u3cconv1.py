# -*- coding: utf-8 -*-
"""Unit 3 case pack, Conversation 1 — if I confirm today, will you hold it?"""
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

T = common.turns([
    ("rami", "Mr. Delgado, I can confirm the coated sheet today. But I need "
             "the price to hold for sixty days, not thirty.",
     "سيد دلغادو، أستطيع تأكيد الصفائح المطليّة اليوم. لكني أحتاج أن يثبت "
     "السعر ستين يوماً لا ثلاثين.",
     "firm",
     [{"at": "sixty", "icon": "two_clocks", "label": "sixty days, not thirty"}]),
    ("delgado", "Sixty days is a long time to carry a steel price, Rami.",
     "ستون يوماً وقت طويل لحمل سعر حديد يا رامي.",
     "concerned",
     [{"at": "long", "icon": "variance", "label": "a long time to carry a price"}]),
    ("rami", "It is. And thirty days is not long enough for me to get the "
             "money out of the bank.",
     "هو كذلك. وثلاثون يوماً ليست كافية لأُخرج المال من البنك.",
     "neutral",
     [{"at": "bank", "icon": "bank_send", "label": "thirty is not enough"}]),
    ("delgado", "If you confirm today, I can hold it for forty-five. That is "
                "as far as I can go without asking my own board.",
     "إن أكّدت اليوم، أستطيع تثبيته خمسة وأربعين. وذلك أقصى ما أبلغه دون أن "
     "أسأل مجلسي.",
     "neutral",
     [{"at": "forty-five", "icon": "scale_fair", "label": "45 days without the board"}]),
    ("rami", "Then ask them, and I will give you something for it. If you hold "
             "the price for sixty days, we will pay the deposit within five "
             "working days instead of fifteen.",
     "إذاً اسألهم، وسأعطيك شيئاً مقابله. إن ثبّتت السعر ستين يوماً، فسندفع "
     "العربون خلال خمسة أيام عمل بدل خمسة عشر.",
     "firm",
     [{"at": "five", "icon": "money_part", "label": "deposit in 5 days, not 15"}]),
    ("delgado", "Five days. In writing?",
     "خمسة أيام. كتابةً؟",
     "neutral",
     [{"at": "writing", "icon": "handwritten", "label": "in writing?"}]),
    ("rami", "In writing, in the confirmation. And if the deposit is late, the "
             "sixty days falls away and we are back to forty-five. Put that in "
             "too.",
     "كتابةً، في التأكيد. وإن تأخّر العربون، تسقط الستون يوماً ونعود إلى "
     "الخمسة والأربعين. ضع ذلك أيضاً.",
     "firm",
     [{"at": "late", "icon": "block_rule", "label": "late deposit → back to 45"}]),
    ("delgado", "You are offering me a condition against my own condition.",
     "أنت تعرض عليّ شرطاً مقابل شرطي.",
     "warm",
     [{"at": "condition", "icon": "swap", "label": "a condition against a condition"}]),
    ("rami", "I am offering you the thing you actually want, which is the "
             "money sooner. The price holding is the thing I want. Neither of "
             "us has to guess.",
     "أعرض عليك ما تريده فعلاً، وهو المال أسرع. وثبات السعر ما أريده أنا. ولا "
     "يحتاج أحدنا إلى التخمين.",
     "warm",
     [{"at": "guess", "icon": "handshake", "label": "neither of us has to guess"}]),
    ("delgado", "I will put it to them this afternoon. Unless they refuse, you "
                "will have it tomorrow.",
     "سأطرحه عليهم بعد الظهر. وما لم يرفضوا، فستحصل عليه غداً.",
     "neutral",
     [{"at": "Unless", "icon": "email_confirm", "label": "unless they refuse — tomorrow"}]),
    ("rami", "And Mr. Delgado — the hour and the place, this time. Valid until "
             "five o'clock, Damascus.",
     "ويا سيد دلغادو — الساعة والمكان، هذه المرة. ساري حتى الخامسة، دمشق.",
     "warm",
     [{"at": "Valid", "icon": "due_date", "label": "valid until 17:00, Damascus"}]),
    ("delgado", "You will never let me forget that.",
     "لن تدعني أنسى ذلك أبداً.",
     "warm",
     [{"at": "forget", "icon": "two_clocks", "label": "he will never forget it"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[3], number="Case Conversation 1",
    title="If I confirm today, will you hold it?",
    titleAr="إن أكّدت اليوم، فهل تثبّته؟",
    mode="phone",
    setting="Case pack · two days before an offer expires · a condition "
            "traded against a condition, and a deadline with an hour in it",
    settingAr="حزمة الحالات · قبل يومين من انتهاء العرض · شرط يُقايض بشرط، "
              "وموعد نهائي فيه ساعة",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What Rami can do today, and what he needs for it",
             "ar": "ما يستطيع رامي فعله اليوم، وما يحتاجه مقابله",
             "icon": "email_confirm"},
            {"en": "What Mr. Delgado can give without his board",
             "ar": "ما يستطيع السيد دلغادو منحه دون مجلسه", "icon": "scale_fair"},
            {"en": "What happens if the deposit is late",
             "ar": "ما يحدث إن تأخّر العربون", "icon": "block_rule"},
            {"en": "The four words Rami adds at the end",
             "ar": "الكلمات الأربع التي يضيفها رامي في النهاية",
             "icon": "due_date"},
        ],
        "teaser": {
            "en": "Rami wants the price held. Westgate wants the money "
                  "sooner. Neither of them guesses — each names what they "
                  "actually want and pays for it.",
            "ar": "يريد رامي ثبات السعر. وتريد ويستغيت المال أسرع. ولا يخمّن "
                  "أحدهما — بل يسمّي كل منهما ما يريده فعلاً ويدفع ثمنه."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "I need the price to hold for sixty days.",
             "def": "name the thing you want, exactly",
             "ar": "أحتاج أن يثبت السعر ستين يوماً",
             "arDef": "سمّ ما تريده بالضبط", "icon": "two_clocks"},
            {"term": "That is as far as I can go without asking my board.",
             "def": "say where your authority stops",
             "ar": "ذلك أقصى ما أبلغه دون أن أسأل مجلسي",
             "arDef": "قل حيث تنتهي صلاحيتك", "icon": "scale_fair"},
            {"term": "I will give you something for it.",
             "def": "offer a trade, not a plea",
             "ar": "سأعطيك شيئاً مقابله",
             "arDef": "اعرض مقايضة لا استرحاماً", "icon": "handshake"},
            {"term": "If the deposit is late, the sixty days falls away.",
             "def": "price your own failure into the deal",
             "ar": "إن تأخّر العربون، تسقط الستون يوماً",
             "arDef": "سعّر فشلك أنت داخل الاتفاق", "icon": "block_rule"},
            {"term": "Unless they refuse, you will have it tomorrow.",
             "def": "unless = if not",
             "ar": "ما لم يرفضوا، فستحصل عليه غداً",
             "arDef": "unless = إن لم", "icon": "swap"},
            {"term": "Valid until five o'clock, Damascus.",
             "def": "a deadline needs an hour and a place",
             "ar": "ساري حتى الخامسة، دمشق",
             "arDef": "الموعد النهائي يحتاج ساعة ومكاناً", "icon": "due_date"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Do not ask for a concession — buy one. Name what you want, "
              "name what they want, and attach what happens if either side "
              "fails to keep its half.",
        "ar": "لا تطلب تنازلاً — بل اشترِه. سمّ ما تريد، وسمّ ما يريدون، "
              "وأرفق ما يحدث إن أخلّ أحد الطرفين بنصفه.",
        "icon": "handshake"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What can Rami do today, and what does he need in return?",
             "ar": "ما يستطيع رامي فعله اليوم، وما يحتاجه بالمقابل؟"},
            {"en": "Why is thirty days not long enough for him?",
             "ar": "لماذا ليست ثلاثون يوماً كافية له؟"},
            {"en": "What does Mr. Delgado offer without asking his board?",
             "ar": "ما يعرضه السيد دلغادو دون أن يسأل مجلسه؟"},
            {"en": "What does Rami offer in exchange for sixty days, and what "
                   "happens if he fails to deliver it?",
             "ar": "ما يعرضه رامي مقابل ستين يوماً، وما يحدث إن أخلّ به؟"},
            {"en": "What does Rami ask for at the end, and why?",
             "ar": "ما يطلبه رامي في النهاية، ولماذا؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A needs an offer held open longer than the supplier allows, and "
              "can trade faster payment. B can only agree with authority from "
              "above. Make each condition paid for by another condition.",
        "ar": "أ يحتاج إبقاء عرض مفتوحاً أطول مما يسمح المورّد، ويستطيع مقايضة "
              "دفع أسرع. وب لا يوافق إلا بصلاحية من أعلى. اجعل كل شرط مدفوعاً "
              "بشرط آخر."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3cconv1")
