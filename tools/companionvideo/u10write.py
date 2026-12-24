# -*- coding: utf-8 -*-
"""Companion Unit 10, Writing scaffolding — a one-page proposal."""
import common
from common import teach

Q = common.blocks([
    (teach("A proposal is one page with a title and four headings. Nothing "
           "else.",
           "الاقتراح صفحة واحدة بعنوان وأربعة عناوين فرعية، ولا شيء سواها.",
           icon="contract",
           note="A third depot at Hama",
           noteAr="مستودع ثالث في حماة"),
     "What should the title say?",
     "ماذا ينبغي أن يقول العنوان؟",
     ["Proposal for the consideration of the board",
      "A third depot at Hama"],
     1, 4,
     "Name the thing. The reader knows it is a proposal.",
     "سمِّ الأمر. فالقارئ يعرف أنه اقتراح.",
     "ref_line", True),

    (teach("Heading 1: WHAT IT COSTS. Year one and every year after, "
           "separately.",
           "العنوان الأول: ماذا يكلّف. العام الأول وكل عام بعده، منفصلين.",
           icon="money_ready",
           note="118,000 in year one · 74,000 a year after that",
           noteAr="١١٨٠٠٠ في العام الأول · ٧٤٠٠٠ سنوياً بعده"),
     "Why separate the first year?",
     "لماذا تفصل العام الأول؟",
     ["Because fitting-out happens once and rent happens forever.",
      "Because it looks more thorough."],
     0, 5,
     "One figure hides the difference between a one-off and a commitment.",
     "الرقم الواحد يخفي الفرق بين كلفة لمرة واحدة والتزام دائم.",
     "calendar_q", True),

    (None,
     "List what it includes. Which belongs?",
     "عدّد ما يشمله. أيها يناسب؟",
     ["Rent, staff, two vehicles and fitting-out.",
      "All the usual set-up costs."],
     0, 4,
     "Four named items. The reader can argue with any one of them, which is "
     "the point.",
     "أربعة بنود مسمّاة، ويستطيع القارئ الاعتراض على أي منها، وهذا هو "
     "المقصود.",
     "log_list", True),

    (teach("Heading 2: WHAT IT EARNS — and it must be NET.",
           "العنوان الثاني: ماذا يُدرّ — ويجب أن يكون صافياً.",
           icon="swap",
           note="net of the 40 per cent that would simply move from Homs",
           noteAr="صافياً بعد حسم ٤٠٪ كانت ستنتقل من حمص"),
     "Which earning figure survives a board meeting?",
     "أي رقم عائد ينجو من اجتماع مجلس؟",
     ["9,000 tonnes a year at 8.40 a tonne.",
      "9,000 tonnes a year at 8.40, net of the 40 per cent that moves from "
      "Homs."],
     1, 5,
     "Somebody will find the 40 per cent. Find it first and the whole page "
     "is believed.",
     "سيجد أحدهم الأربعين بالمئة. جدها أولاً فتُصدَّق الصفحة كلها.",
     "shield", True),

    (None,
     "Give the arithmetic. Which sentence does it properly?",
     "أعطِ الحساب. أي جملة تفعل ذلك كما ينبغي؟",
     ["That is 75,000 dollars, and it is net.",
      "That is a substantial sum."],
     0, 4,
     "A figure the reader can check in his head.",
     "رقم يستطيع القارئ التحقق منه في رأسه.",
     "money_part", True),

    (teach("Heading 3: WHAT HAPPENS IF WE DO NOTHING. This is the heading "
           "that wins.",
           "العنوان الثالث: ماذا يحدث إن لم نفعل شيئاً. وهذا هو العنوان الذي "
           "يكسب.",
           icon="write_off",
           note="Two competitors opened in Hama this year.",
           noteAr="افتتح منافسان في حماة هذا العام."),
     "Why is this heading the strongest?",
     "لماذا هذا العنوان الأقوى؟",
     ["Because refusing now looks like a decision too.",
      "Because it is dramatic."],
     0, 5,
     "Without it the board compares spending against zero. With it, they "
     "compare two costs.",
     "بدونه يقارن المجلس الإنفاق بالصفر، ومعه يقارن كلفتين.",
     "scale_fair", True),

    (None,
     "Put a figure on it. Which?",
     "ضع رقماً عليها. أيهما؟",
     ["We lost 1,400 tonnes there in the second half, and the fall is "
      "steady.",
      "We are losing ground in Hama."],
     0, 5,
     "Tonnes, a half-year and a trend. Losing ground is a feeling.",
     "أطنان ونصف عام واتجاه. أما «نخسر أرضاً» فشعور.",
     "variance", True),

    (teach("Heading 4: RECOMMENDATION. One sentence, saying exactly what to "
           "approve.",
           "العنوان الرابع: التوصية. جملة واحدة تقول بالضبط بماذا يُقرَّ.",
           icon="approve",
           note="Approve the depot on a smaller forecast, with a review "
                "after four quarters.",
           noteAr="أقرّوا المستودع بتوقع أصغر، مع مراجعة بعد أربعة أرباع."),
     "Why attach a review to the recommendation?",
     "لماذا تُرفق مراجعة بالتوصية؟",
     ["To soften it.",
      "Because a reversible yes is far easier to give than a permanent "
      "one."],
     1, 5,
     "Four quarters, and then the figures decide instead of the meeting.",
     "أربعة أرباع، ثم تقرر الأرقام بدل الاجتماع.",
     "restart", True),

    (teach("Use the past simple for the year that has finished, and BY or "
           "FROM–TO correctly.",
           "استخدم الماضي البسيط للعام المنتهي، و by أو from–to كما ينبغي.",
           icon="growth_arrow",
           note="volumes rose by 19 per cent · turnover rose from 41 to 47",
           noteAr="ارتفعت الكميات ١٩٪ · وارتفعت العوائد من ٤١ إلى ٤٧"),
     "Find the mistake.",
     "جد الخطأ.",
     ["Turnover rose from 41 million to 47 million.",
      "Turnover rose by 41 million to 47 million."],
     1, 4,
     "BY is the size of the change; FROM and TO are the two ends.",
     "by مقدار التغيّر، و from و to الطرفان.",
     "no_edit", True),

    (None,
     "And: “The price raised in March.”",
     "و: «The price raised in March».",
     ["The price rose in March.", "The price was raised in March."],
     0, 4,
     "RISE takes no object. (The passive version is also correct English, "
     "but it says somebody did it.)",
     "rise لا تأخذ مفعولاً. (والصيغة المبنية للمجهول صحيحة أيضاً، لكنها تقول "
     "إن أحداً رفعه.)",
     "price_tag", True),

    (teach("Keep it to one page. Two pages is a sign you have not decided "
           "what matters.",
           "أبقِها في صفحة واحدة، فالصفحتان علامة أنك لم تقرر ما المهم.",
           icon="scissors",
           note="one page, four headings, three numbers",
           noteAr="صفحة واحدة وأربعة عناوين وثلاثة أرقام"),
     "Your proposal is two pages. What do you cut first?",
     "اقتراحك في صفحتين. ماذا تحذف أولاً؟",
     ["the cost table",
      "the background and the history"],
     1, 5,
     "The board knows the background. It does not know your three numbers.",
     "المجلس يعرف الخلفية، ولا يعرف أرقامك الثلاثة.",
     "agenda", True),

    (teach("Six checks before you send.",
           "ست مراجعات قبل الإرسال.",
           icon="approve",
           note="a plain title · year one and after · a NET earning figure "
                "· the cost of doing nothing · one recommendation · one "
                "page",
           noteAr="عنوان صريح · العام الأول وما بعده · عائد صافٍ · كلفة "
                  "اللافعل · توصية واحدة · صفحة واحدة"),
     "Which check does the printed lesson NOT ask for?",
     "أي مراجعة لا يطلبها الدرس المطبوع؟",
     ["I gave a net earning figure.",
      "I named what doing nothing costs.",
      "I listed everybody who agrees with the proposal."],
     2, 5,
     "A proposal is an argument, not a petition.",
     "الاقتراح حجة لا عريضة.",
     "shield", True),
])

LESSON = common.quiz(
    unit=common.UNIT[10], number="Writing",
    title="Building a one-page proposal",
    titleAr="بناء اقتراح من صفحة واحدة",
    setting="Lesson 6 of the unit · the model proposal assembled one "
            "heading at a time",
    settingAr="الدرس السادس من الوحدة · بناء الاقتراح النموذجي عنواناً عنواناً",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Costs split into year one and every year after",
          "الكلفة مقسومة إلى العام الأول وما بعده", "money_ready"),
         ("An earning figure that is net, not gross",
          "رقم عائد صافٍ لا إجمالي", "swap"),
         ("The heading that wins the argument",
          "العنوان الذي يكسب الجدال", "write_off"),
         ("A recommendation the board can simply say yes to",
          "توصية يستطيع المجلس أن يقول لها نعم ببساطة", "approve")],
        "This is the last thing you will write in the course, and it is the "
        "only one that asks somebody for money.",
        "هذا آخر ما ستكتبه في المنهج، وهو الوحيد الذي يطلب من أحد مالاً."),
    vocab=common.words(
        "Five words for writing", "خمس كلمات للكتابة",
        [("a proposal", "a written argument for doing something new",
          "اقتراح", "حجة مكتوبة لفعل شيء جديد", "contract"),
         ("fitting-out", "the one-off cost of making a place ready",
          "تجهيز", "كلفة تهيئة المكان لمرة واحدة", "factory"),
         ("net of", "after taking something away", "صافياً بعد",
          "بعد حسم شيء", "deduct"),
         ("a review", "a date to look at it again", "مراجعة",
          "موعد لإعادة النظر فيه", "restart"),
         ("to recommend", "to say what you think should be done", "يوصي",
          "يقول ما يرى أنه ينبغي فعله", "approve")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Four headings, three numbers, one page. Cost it honestly, earn it "
        "net, price the refusal — and end with one sentence the board can "
        "approve without rewriting it.",
        "أربعة عناوين وثلاثة أرقام وصفحة واحدة. كلّفها بصدق، واحسب العائد "
        "صافياً، وسعّر الرفض — واختم بجملة يستطيع المجلس إقرارها دون إعادة "
        "صياغة.",
        "contract"),
    discussion=common.talk(
        "Write the one page for something your branch has wanted for a "
        "year. Then read only the third heading aloud: is there a number in "
        "it?",
        "اكتب الصفحة الواحدة لأمر أراده فرعك منذ عام. ثم اقرأ العنوان الثالث "
        "وحده بصوت عالٍ: هل فيه رقم؟",
        headline="Now write it", headlineAr="اكتبه الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u10write")
