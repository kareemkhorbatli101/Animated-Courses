# -*- coding: utf-8 -*-
"""Case pack, Conversation 3 — the question that was not asked at the review.

Mr. Adnan and Rami, face to face in Mr. Adnan's office: mode 'inPerson',
one backdrop, one place.
"""
import common

SPK = {
    "adnan": {
        "name": "Mr. Adnan", "role": "Founder",
        "roleAr": "المؤسّس",
        "place": "the Founder’s office, Damascus",
        "placeAr": "مكتب المؤسّس، دمشق",
        "backdrop": "damascus", "side": "left", "look": "mansour", "color": "#c98b5e",
        "voice": "en-GB-RyanNeural", "rate": "-8%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "the Founder’s office, Damascus",
        "placeAr": "مكتب المؤسّس، دمشق",
        "backdrop": "damascus", "side": "right", "look": "rami", "color": "#6c8cff",
        "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("adnan", "Rami, at the review you told me eleven orders, nine shipped, two "
     "open. All true?",
     "رامي، في المراجعة أخبرتني بأحد عشر طلباً، شُحن تسعة، وبقي اثنان مفتوحين. "
     "كل ذلك صحيح؟",
     "neutral", [{"at": "eleven", "icon": "po", "label": "11 placed · 9 shipped · 2 open"}]),
    ("rami", "All true.",
     "كل ذلك صحيح.",
     "neutral", [{"at": "true", "icon": "approve", "label": "all true"}]),
    ("adnan", "Then I want to ask you the question I did not ask. What has gone "
     "wrong this year that you have not told me about?",
     "إذاً أريد أن أسألك السؤال الذي لم أسأله: ما الذي أخفق هذا العام ولم تخبرني "
     "به؟",
     "firm", [{"at": "wrong", "icon": "question", "label": "what have you not told me?"}]),
    ("rami", "That is a harder question.",
     "هذا سؤال أصعب.",
     "concerned", [{"at": "harder", "icon": "hold_back", "label": "a harder question"}]),
    ("adnan", "It is meant to be. Take your time.",
     "ومقصود أن يكون كذلك. خذ وقتك.",
     "warm", [{"at": "time", "icon": "two_clocks", "label": "take your time"}]),
    ("rami", "The two open orders. I said they were open. I did not say they are "
     "open because the supplier is unreliable, not because the ship is slow. I "
     "have chased both four times.",
     "الطلبان المفتوحان. قلت إنهما مفتوحان، ولم أقل إنهما مفتوحان لأن المورّد "
     "غير موثوق، لا لأن السفينة متأخرة. وقد تابعتهما أربع مرات.",
     "firm", [{"at": "unreliable", "icon": "flag_alert", "label": "the supplier, not the ship"}]),
    ("adnan", "Which supplier?",
     "أي مورّد؟",
     "neutral", [{"at": "supplier", "icon": "role_card", "label": "which one?"}]),
    ("rami", "One of the two new ones I opened in March, when Westgate was full. "
     "I took them because I had to, and I have regretted it since the second "
     "order.",
     "أحد الجديدين الذين فتحت معهما حساباً في آذار، حين كان ويستغيت ممتلئاً. "
     "أخذتهما لأنني اضطررت، وأنا نادم منذ الطلب الثاني.",
     "concerned", [{"at": "regretted", "icon": "history_good", "label": "regretted since order 2"}]),
    ("adnan", "Why did you not say so in March?",
     "لماذا لم تقل ذلك في آذار؟",
     "firm", [{"at": "March", "icon": "calendar2", "label": "why not in March?"}]),
    ("rami", "Because in March it was a guess, and by June it was a pattern, and "
     "by then I had already told you we had opened two new accounts. It felt like "
     "going back on good news.",
     "لأنه في آذار كان تخميناً، وفي حزيران صار نمطاً، وكنت حينها قد أخبرتك أننا "
     "فتحنا حسابين جديدين. فشعرت أنني أتراجع عن خبر جيد.",
     "concerned", [{"at": "pattern", "icon": "variance", "label": "a guess → a pattern"}]),
    ("adnan", "I would rather have bad news in March than a good story in "
     "December. Close that account, and tell me the next one in the week you "
     "first doubt it.",
     "أفضّل خبراً سيئاً في آذار على قصة جميلة في كانون الأول. أغلق ذلك الحساب، "
     "وأخبرني بالتالي في الأسبوع الذي تشكّ فيه أول مرة.",
     "firm", [{"at": "rather", "icon": "clock_fast", "label": "bad news early"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[1], number="Case Conversation 3",
    mode="inPerson",
    title="What has gone wrong that you have not told me?",
    titleAr="ما الذي أخفق ولم تخبرني به؟",
    setting="the Founder’s office, a week after the review · eleven true "
            "figures, and the one thing behind them",
    settingAr="مكتب المؤسّس بعد أسبوع من المراجعة · أحد عشر رقماً صحيحاً، "
              "وأمر واحد خلفها",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "The figures Rami reported, and whether they were true",
             "ar": "الأرقام التي أبلغ عنها رامي، وهل كانت صحيحة", "icon": "po"},
            {"en": "The question Mr. Adnan did not ask at the review",
             "ar": "السؤال الذي لم يسأله السيد عدنان في المراجعة", "icon": "question"},
            {"en": "The real reason the two orders are still open",
             "ar": "السبب الحقيقي لبقاء الطلبين مفتوحين", "icon": "flag_alert"},
            {"en": "Why Rami waited from March until December",
             "ar": "لماذا انتظر رامي من آذار إلى كانون الأول", "icon": "calendar2"},
        ],
        "teaser": {
            "en": "Rami reported nothing false. He simply answered the question "
                  "he was asked — and the question did not reach the problem.",
            "ar": "لم يبلّغ رامي بشيء غير صحيح. إنما أجاب عن السؤال الذي سُئل، "
                  "والسؤال لم يصل إلى المشكلة."},
    },
    vocab={
        "headline": "Five words before you listen",
        "headlineAr": "خمس كلمات قبل الاستماع",
        "items": [
            {"term": "unreliable", "def": "not able to be depended on",
             "ar": "غير موثوق", "arDef": "لا يمكن الاعتماد عليه", "icon": "flag_alert"},
            {"term": "to chase an order", "def": "to keep asking where it is",
             "ar": "يتابع طلباً", "arDef": "يسأل مراراً عن مكانه", "icon": "reminder"},
            {"term": "a pattern", "def": "the same thing happening again and again",
             "ar": "نمط", "arDef": "تكرار الشيء نفسه مرة بعد مرة", "icon": "variance"},
            {"term": "to regret", "def": "to wish you had not done something",
             "ar": "يندم", "arDef": "يتمنى لو لم يفعل شيئاً", "icon": "history_good"},
            {"term": "to go back on",
             "def": "to say the opposite of what you said before",
             "ar": "يتراجع عن", "arDef": "يقول عكس ما قاله سابقاً", "icon": "restart"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "“What has gone wrong that you have not told me?” is the only "
              "question that finds what a review misses. Ask it of yourself "
              "before somebody asks it of you.",
        "ar": "«ما الذي أخفق ولم تخبرني به؟» هو السؤال الوحيد الذي يجد ما "
              "تفوته المراجعة. اسأله لنفسك قبل أن يسألك أحد.",
        "icon": "question"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What figures did Rami report at the review?",
             "ar": "أي أرقام أبلغ رامي عنها في المراجعة؟"},
            {"en": "What question does Mr. Adnan ask that he did not ask at the "
                   "review?",
             "ar": "أي سؤال يسأله السيد عدنان ولم يسأله في المراجعة؟"},
            {"en": "Why are the two orders really still open?",
             "ar": "لماذا لا يزال الطلبان مفتوحين حقاً؟"},
            {"en": "Why did Rami not report his doubt in March?",
             "ar": "لماذا لم يبلّغ رامي عن شكّه في آذار؟"},
            {"en": "What does Mr. Adnan ask him to do differently next time?",
             "ar": "ماذا يطلب منه السيد عدنان أن يفعله مختلفاً في المرة القادمة؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Rami says it felt like going back on good news. Has that stopped "
              "you from reporting something? What would have made it easier?",
        "ar": "يقول رامي إنه شعر أنه يتراجع عن خبر جيد. هل منعك ذلك يوماً من "
              "الإبلاغ عن شيء؟ وما الذي كان سيجعله أسهل؟"},
)

if __name__ == "__main__":
    common.write(common.at90(LESSON), "b2u1cconv3")
