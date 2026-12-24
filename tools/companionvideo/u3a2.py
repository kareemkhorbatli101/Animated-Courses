# -*- coding: utf-8 -*-
"""Companion Unit 3, Listening 2 — Audio 2: Reading a price list."""
import common
from common import cue

SPK = {
    "maya": common.person("maya", "the Alten IL office", "counter", "left",
                          placeAr="مكتب ألتن إي إل"),
    "buyer": common.guest(
        "The new buyer", "Purchasing, first week", "المشتريات، الأسبوع الأول",
        "fadi", "en-US-SteffanNeural", "the Alten IL office", "counter",
        "right", color="#6fbf73", placeAr="مكتب ألتن إي إل"),
}

D = [
    ("maya", "This is our price list. Start at the top row, not the bottom.",
     "هذه قائمة أسعارنا. ابدأ من الصف الأعلى لا الأسفل.", "neutral",
     [cue("top", "log_list", "start at the top", tone="key")]),
    ("buyer", "The top row is the most expensive.",
     "الصف الأعلى هو الأغلى.", "surprised",
     [cue("expensive", "price_tag", "top row = dearest")]),
    ("maya", "It is. One to nineteen tonnes. Almost nobody buys there.",
     "نعم. من طن إلى تسعة عشر. ولا يكاد أحد يشتري منه.", "neutral",
     [cue("nineteen", "variance", "1–19 t · almost nobody")]),
    ("buyer", "And twenty to thirty-nine?",
     "ومن عشرين إلى تسعة وثلاثين؟", "neutral",
     [cue("twenty", "question", "the middle band")]),
    ("maya", "That is where most of our customers live. Eight dollars less "
     "a tonne.",
     "هنا يعيش معظم زبائننا. أقل بثمانية دولارات للطن.", "neutral",
     [cue("Eight", "price_gap", "−$8 a tonne", tone="good")]),
    ("buyer", "Then forty and above is the cheapest.",
     "إذاً أربعون فما فوق هي الأرخص.", "neutral",
     [cue("cheapest", "money_ready", "40 t+ = cheapest")]),
    ("maya", "Yes, and there is a reason. Forty tonnes fills a container.",
     "نعم، ولذلك سبب: أربعون طناً تملأ حاوية.", "neutral",
     [cue("container", "crate", "40 t fills a container", tone="key",
          term=True)]),
    ("buyer", "So the discount is really the freight.",
     "إذاً الحسم في حقيقته هو أجور الشحن.", "surprised",
     [cue("freight", "cargo_ship", "the discount is freight", tone="key")]),
    ("maya", "Now you are reading it properly. Look at the bottom right "
     "corner.",
     "الآن أصبحت تقرؤها كما ينبغي. انظر إلى الزاوية السفلى اليمنى.", "warm",
     [cue("corner", "inspect", "bottom right corner")]),
    ("buyer", "Valid until the thirty-first of March.",
     "سارية حتى الحادي والثلاثين من آذار.", "neutral",
     [cue("Valid", "due_date", "valid until 31 March", term=True)]),
    ("maya", "That date is the most important thing on the page. After it, "
     "every number above it is only a story.",
     "ذلك التاريخ أهم ما في الصفحة. وبعده تصبح كل الأرقام فوقه مجرد حكاية.",
     "neutral",
     [cue("story", "freeze", "after the date: only a story", tone="warn")]),
    ("buyer", "What happens if a customer quotes an old list?",
     "ماذا يحدث إن استشهد زبون بقائمة قديمة؟", "neutral",
     [cue("old", "question", "and an old list?")]),
    ("maya", "It happens every month. We are polite, and we send the new "
     "one. We do not sell at the old price.",
     "يحدث ذلك كل شهر. نكون مهذبين ونرسل الجديدة. ولا نبيع بالسعر القديم.",
     "neutral",
     [cue("polite", "handshake", "polite, and firm", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[3], number="Listening 2 · Audio 2",
    mode="inPerson",
    title="Reading a price list",
    titleAr="قراءة قائمة أسعار",
    setting="the Alten IL office · a buyer in her first week is taught to "
            "read the page backwards",
    settingAr="مكتب ألتن إي إل · مشترٍ في أسبوعه الأول يتعلم قراءة الصفحة "
              "بالعكس",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("The three quantity bands, and who buys in each",
          "نطاقات الكمية الثلاثة، ومن يشتري من كل منها", "log_list"),
         ("Why forty tonnes is the cheapest band",
          "لماذا أربعون طناً أرخص نطاق", "crate"),
         ("What the discount really pays for",
          "ماذا يغطي الحسم في حقيقته", "cargo_ship"),
         ("The most important thing on the whole page",
          "أهم ما في الصفحة كلها", "due_date")],
        "A price list is not a list of prices. It is a list of quantities, "
        "and one date in the corner that decides whether any of it is true.",
        "قائمة الأسعار ليست قائمة أسعار، بل قائمة كميات، وتاريخ واحد في "
        "الزاوية يقرر هل شيء منها صحيح."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a price list", "the prices a company publishes", "قائمة أسعار",
          "الأسعار التي تنشرها الشركة", "log_list"),
         ("a band", "one range of quantities with one price", "نطاق",
          "مدى من الكميات بسعر واحد", "price_tag"),
         ("a discount", "money taken off the price, for a reason", "حسم",
          "مبلغ يُخصم من السعر لسبب", "deduct"),
         ("freight", "what it costs to move the goods", "أجور الشحن",
          "كلفة نقل البضاعة", "cargo_ship"),
         ("valid", "still true, until a date", "سارية",
          "ما زالت صحيحة حتى تاريخ", "due_date")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "The cheapest band is not generosity. Forty tonnes fills a "
        "container, so the discount is the freight you are no longer "
        "wasting — and the date in the corner is what makes the page real.",
        "النطاق الأرخص ليس كرماً: أربعون طناً تملأ حاوية، فالحسم هو أجور "
        "الشحن التي لم تعد تُهدر — والتاريخ في الزاوية هو ما يجعل الصفحة "
        "حقيقية.",
        "cargo_ship"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What are the three bands on the list?",
          "ما النطاقات الثلاثة في القائمة؟"),
         ("Which band do most customers buy in, and how much less is it?",
          "من أي نطاق يشتري معظم الزبائن، وكم أقل سعره؟"),
         ("Why is forty tonnes the cheapest?",
          "لماذا أربعون طناً هي الأرخص؟"),
         ("What is in the bottom right corner, and why does it matter?",
          "ما الذي في الزاوية السفلى اليمنى، ولماذا يهم؟"),
         ("What does Alten IL do when a customer quotes an old list?",
          "ماذا تفعل ألتن إي إل حين يستشهد زبون بقائمة قديمة؟")]),
    discussion=common.talk(
        "Ms. Maya will not sell at an expired price, however polite she is. "
        "Is there any customer for whom you would break that rule?",
        "لا تبيع السيدة مايا بسعر منتهٍ مهما كانت مهذبة. هل من زبون تخرق "
        "لأجله هذه القاعدة؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u3a2")
