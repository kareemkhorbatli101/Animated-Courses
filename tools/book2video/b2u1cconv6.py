# -*- coding: utf-8 -*-
"""Case pack, Conversation 6 — the figure that contradicts the good news.

Lina and Mr. Tarek are face to face in the boardroom: mode 'inPerson',
one backdrop, one place.
"""
import common

SPK = {
    "lina": {
        "name": "Lina", "role": "Finance Manager",
        "roleAr": "مديرة المالية",
        "place": "the boardroom, Damascus", "placeAr": "قاعة الاجتماعات، دمشق",
        "backdrop": "boardroom", "side": "left", "look": "lina", "color": "#6c8cff",
        "voice": "en-GB-LibbyNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "tarek": {
        "name": "Mr. Tarek", "role": "General Manager",
        "roleAr": "المدير العام",
        "place": "the boardroom, Damascus", "placeAr": "قاعة الاجتماعات، دمشق",
        "backdrop": "boardroom", "side": "right", "look": "tarek", "color": "#c98b5e",
        "voice": "en-GB-RyanNeural", "rate": "-6%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("tarek", "Lina, the room heard “we have sold more than last year” and went "
     "home happy. You did not.",
     "لينا، سمعت الغرفة «بعنا أكثر من العام الماضي» وذهبت إلى بيوتها مسرورة. "
     "أما أنت فلا.",
     "neutral", [{"at": "happy", "icon": "meeting_table", "label": "the room went home happy"}]),
    ("lina", "Because both halves of my sentence are true and the room only kept "
     "the first. We have sold more. We have not done better.",
     "لأن شقَّي جملتي صحيحان ولم تحفظ الغرفة إلا الأول. بعنا أكثر. ولم نؤدِّ "
     "أفضل.",
     "firm", [{"at": "halves", "icon": "two_docs", "label": "two halves, one kept"}]),
    ("tarek", "Explain it to me as you would to the shops.",
     "اشرحيها لي كما تشرحينها للمتاجر.",
     "neutral", [{"at": "shops", "icon": "shop", "label": "explain it plainly"}]),
    ("lina", "Last year we bought steel at one price and sold it at another, and "
     "the gap paid for the trucks, the depot and all of us.",
     "في العام الماضي اشترينا الفولاذ بسعر وبعناه بسعر آخر، والفرق دفع عن "
     "الشاحنات والمستودع وعنّا جميعاً.",
     "neutral", [{"at": "gap", "icon": "price_gap", "label": "the gap paid for everything"}]),
    ("tarek", "And this year?",
     "وهذا العام؟",
     "neutral", [{"at": "year", "icon": "question", "label": "and this year?"}]),
    ("lina", "This year the buying price rose and the selling price did not move. "
     "Rami had to take dearer suppliers, and the shops cannot raise prices — "
     "customers compare and leave.",
     "هذا العام ارتفع سعر الشراء ولم يتحرك سعر البيع. اضطر رامي إلى مورّدين "
     "أغلى، والمتاجر لا تستطيع رفع الأسعار — فالزبائن يقارنون ويذهبون.",
     "firm", [{"at": "rose", "icon": "variance", "label": "buy ↑ · sell ="}]),
    ("tarek", "So we bought dearer and sold at the same price, nine thousand "
     "times instead of seven thousand.",
     "إذاً اشترينا بأغلى وبعنا بالسعر نفسه، تسعة آلاف مرة بدل سبعة آلاف.",
     "concerned", [{"at": "instead", "icon": "duplicate", "label": "the same deal, more often"}]),
    ("lina", "That is it exactly.",
     "هذا هو بالضبط.",
     "neutral", [{"at": "exactly", "icon": "approve", "label": "exactly"}]),
    ("tarek", "Should we have sold less?",
     "هل كان علينا أن نبيع أقل؟",
     "surprised", [{"at": "less", "icon": "question", "label": "should we have sold less?"}]),
    ("lina", "No. We should have known in February. That is the month the margin "
     "first fell, and it is December.",
     "لا. كان علينا أن نعرف في شباط. فذلك هو الشهر الذي انخفض فيه الهامش أول "
     "مرة، والآن كانون الأول.",
     "firm", [{"at": "February", "icon": "clock_late", "label": "February → December"}]),
    ("tarek", "What stopped you saying so in February?",
     "ما الذي منعك من قول ذلك في شباط؟",
     "neutral", [{"at": "stopped", "icon": "hold_back", "label": "what stopped you?"}]),
    ("lina", "Nothing stopped me. I saw one bad month and waited for a second, "
     "and then I was busy, and then it was a pattern that everybody could see "
     "except the people being congratulated.",
     "لم يمنعني شيء. رأيت شهراً سيئاً فانتظرت ثانياً، ثم انشغلت، ثم صار نمطاً "
     "يراه الجميع إلا من كانوا يُهنَّؤون.",
     "concerned", [{"at": "Nothing", "icon": "history_good", "label": "nothing stopped me"}]),
    ("tarek", "Then put the margin on the monthly sheet, above the sales figure. "
     "If it is under the sales figure, nobody reads it.",
     "إذاً ضعي الهامش في الكشف الشهري فوق رقم المبيعات. فإن كان تحته، لم يقرأه "
     "أحد.",
     "firm", [{"at": "above", "icon": "statement", "label": "above the sales figure"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[1], number="Case Conversation 6",
    mode="inPerson",
    title="We have sold more. We have not done better.",
    titleAr="بعنا أكثر. ولم نؤدِّ أفضل.",
    setting="the boardroom after the others have left · one figure against "
            "everybody’s good news",
    settingAr="قاعة الاجتماعات بعد أن انصرف الآخرون · رقم واحد في مواجهة خبر "
              "الجميع الجيد",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "The two sentences Lina insists on keeping together",
             "ar": "الجملتان اللتان تصرّ لينا على ربطهما", "icon": "two_docs"},
            {"en": "What the gap is, and what it pays for",
             "ar": "ما هو الفرق، وعن أي شيء يدفع", "icon": "price_gap"},
            {"en": "The month she says they should have known",
             "ar": "الشهر الذي تقول إنه كان عليهم أن يعرفوا فيه", "icon": "clock_late"},
            {"en": "The one change Mr. Tarek makes at the end",
             "ar": "التغيير الوحيد الذي يجريه السيد طارق في النهاية",
             "icon": "statement"},
        ],
        "teaser": {
            "en": "Lina has to take good news away from people who earned it, "
                  "and answer honestly why she did not do it ten months ago.",
            "ar": "على لينا أن تسحب خبراً جيداً من أناس استحقّوه، وأن تجيب "
                  "بصدق عن سبب تأخرها عشرة أشهر."},
    },
    vocab={
        "headline": "Five words before you listen",
        "headlineAr": "خمس كلمات قبل الاستماع",
        "items": [
            {"term": "the gap", "def": "the difference between two prices",
             "ar": "الفرق", "arDef": "الفارق بين سعرين", "icon": "price_gap"},
            {"term": "to move", "def": "to change, of a price",
             "ar": "يتحرك", "arDef": "يتغيّر، عن السعر", "icon": "exchange"},
            {"term": "a pattern", "def": "the same thing happening again and again",
             "ar": "نمط", "arDef": "تكرار الشيء نفسه مرة بعد مرة", "icon": "variance"},
            {"term": "to congratulate", "def": "to say well done to somebody",
             "ar": "يهنّئ", "arDef": "يقول لأحد: أحسنت", "icon": "thanks"},
            {"term": "a monthly sheet",
             "def": "the page of figures reported each month",
             "ar": "الكشف الشهري", "arDef": "صفحة الأرقام التي تُرفع كل شهر",
             "icon": "statement"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "Mr. Tarek does not punish the delay; he moves the number up the "
              "page. If a figure matters, put it where people read — not where "
              "it is technically present.",
        "ar": "لا يعاقب السيد طارق على التأخير؛ بل يرفع الرقم في الصفحة. فإن "
              "كان الرقم مهماً، ضعه حيث يقرأ الناس، لا حيث يكون موجوداً شكلاً.",
        "icon": "statement"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What two sentences does Lina insist on keeping together?",
             "ar": "أي جملتين تصرّ لينا على ربطهما؟"},
            {"en": "What is the gap she describes, and what does it pay for?",
             "ar": "ما الفرق الذي تصفه، وعن أي شيء يدفع؟"},
            {"en": "Name the two reasons the margin fell.",
             "ar": "اذكر سببي انخفاض الهامش."},
            {"en": "Does Lina think the Group should have sold less? What does "
                   "she think instead?",
             "ar": "هل ترى لينا أن المجموعة كان عليها أن تبيع أقل؟ وماذا ترى "
                   "بدلاً من ذلك؟"},
            {"en": "Why did Lina not raise it in February, and what does Mr. "
                   "Tarek change?",
             "ar": "لماذا لم تطرحها لينا في شباط، وما الذي يغيّره السيد طارق؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Lina says nothing stopped her — she waited, then was busy. Is "
              "that an excuse or an honest answer? What would you have done in "
              "March?",
        "ar": "تقول لينا إن شيئاً لم يمنعها: انتظرت ثم انشغلت. هل هذا عذر أم "
              "جواب صادق؟ وماذا كنت ستفعل في آذار؟"},
)

if __name__ == "__main__":
    common.write(common.at90(LESSON), "b2u1cconv6")
