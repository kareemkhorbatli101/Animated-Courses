# -*- coding: utf-8 -*-
"""Unit 3, Grammar — Part 2: first conditional, unless, time clauses.

Treatment B. Every answer is marked fromKey=True: all fourteen come from the
Student Book's own Answer Key (P2 A, B, C, D, F, G).
"""
import common
from common import teach

Q = common.blocks([
    (teach("The FIRST CONDITIONAL is for something that may really happen in "
           "the future.",
           "الشرطي الأول لشيء قد يحدث فعلاً في المستقبل.",
           icon="block_rule",
           note="if + present simple , will / won't + verb",
           noteAr="if + المضارع البسيط ، will / won't + فعل"),
     "“If the price ____ (fall), we will buy more.”",
     "«إن ____ السعر، فسنشتري أكثر».",
     ["will fall", "falls"], 1, 3,
     "The if-part takes the present simple — never will.",
     "جزء «if» يأخذ المضارع البسيط — لا «will» أبداً.",
     "price_gap", True),

    (None,
     "“If the price falls, we ____ (buy) more.”",
     "«إن انخفض السعر، ____ (نشتري) أكثر».",
     ["buy", "will buy"], 1, 3,
     "The other part takes will. Present in the if-half, will in the other.",
     "الجزء الآخر يأخذ «will». المضارع في نصف «if»، و«will» في الآخر.",
     "growth_arrow", True),

    (None,
     "“They ____ (not / ship) if we don't pay the deposit.”",
     "«____ (لا يشحنون) إن لم ندفع العربون».",
     ["don't ship", "won't ship"], 1, 3,
     "Won't ship — the result half always takes will or won't.",
     "won't ship — نصف النتيجة يأخذ دائماً will أو won't.",
     "money_part", True),

    (teach("UNLESS means IF NOT. One word replaces two.",
           "«unless» تعني «إن لم». كلمة واحدة تحلّ محلّ كلمتين.",
           icon="swap",
           note="Unless the price falls = If the price does not fall",
           noteAr="Unless the price falls = If the price does not fall"),
     "Rewrite with UNLESS: “If we don't pay the deposit, they won't ship.”",
     "أعد الصياغة بـ UNLESS: «إن لم ندفع العربون، فلن يشحنوا».",
     ["Unless we don't pay the deposit, they won't ship.",
      "Unless we pay the deposit, they won't ship."],
     1, 4,
     "Unless already means “if not”, so the verb after it stays positive.",
     "«unless» تعني «إن لم» سلفاً، فيبقى الفعل بعدها مثبتاً.",
     "swap", True),

    (None,
     "Rewrite with UNLESS: “If you don't confirm today, the offer will "
     "expire.”",
     "أعد الصياغة بـ UNLESS: «إن لم تؤكّد اليوم، فسينتهي العرض».",
     ["Unless you confirm today, the offer will expire.",
      "Unless you don't confirm today, the offer will expire."],
     0, 4,
     "“Unless you confirm” — no second negative, ever.",
     "«Unless you confirm» — لا نفي ثانٍ أبداً.",
     "due_date", True),

    (teach("Because UNLESS already means “if not”, we never put another "
           "negative after it.",
           "لأن «unless» تعني «إن لم» سلفاً، فلا نضع نفياً آخر بعدها أبداً.",
           icon="no_edit",
           note="Unless you pay ✓ · Unless you don't pay ✗",
           noteAr="Unless you pay ✓ · Unless you don't pay ✗"),
     "Correct the mistake: “Unless you don't pay, we won't ship.”",
     "صحّح الخطأ: «Unless you don't pay, we won't ship».",
     ["Unless you pay, we won't ship.",
      "Unless you will pay, we won't ship."],
     0, 4,
     "Drop the second negative. Unless you pay, we won't ship.",
     "احذف النفي الثاني. Unless you pay, we won't ship.",
     "patch", True),

    (teach("After WHEN, AS SOON AS, UNTIL, BEFORE and AFTER we use the "
           "present simple for the future — exactly as after IF.",
           "بعد when وas soon as وuntil وbefore وafter نستخدم المضارع البسيط "
           "للمستقبل — تماماً كما بعد if.",
           icon="two_clocks",
           note="We will unload it as soon as it arrives. We won't release "
                "the goods until the balance is paid.",
           noteAr="سنفرّغها حالما تصل. ولن نُفرج عن البضاعة حتى يُدفع الرصيد."),
     "“We will pay the balance ____ the goods reach Lattakia.”",
     "«سندفع الرصيد ____ تصل البضاعة إلى اللاذقية».",
     ["until", "when"], 1, 4,
     "Payment happens at that moment, so: when the goods reach Lattakia.",
     "الدفع يحدث في تلك اللحظة، إذاً: when the goods reach Lattakia.",
     "cargo_ship", True),

    (None,
     "“I will call you ____ I have the figures — within the hour.”",
     "«سأتصل بك ____ تكون الأرقام بيدي — خلال الساعة».",
     ["until", "as soon as"], 1, 4,
     "Immediately after, and no later — as soon as.",
     "فوراً بعد ذلك، ولا أبعد — as soon as.",
     "clock_fast", True),

    (None,
     "“We won't release the steel ____ the invoice is paid.”",
     "«لن نُفرج عن الحديد ____ تُدفع الفاتورة».",
     ["as soon as", "until"], 1, 4,
     "A negative up to a point in time — until.",
     "نفي حتى نقطة زمنية — until.",
     "padlock", True),

    (teach("Never use WILL in the if-part, or after when, as soon as or "
           "until.",
           "لا تستخدم «will» في جزء «if» أبداً، ولا بعد when أو as soon as أو "
           "until.",
           icon="patch",
           note="If you order 2,000 t, we will give you 7% ✓ · If you will "
                "order… ✗",
           noteAr="If you order 2,000 t, we will give you 7% ✓ · If you will "
                  "order… ✗"),
     "Correct the mistake: “We will pay when the goods will arrive.”",
     "صحّح الخطأ: «We will pay when the goods will arrive».",
     ["We will pay when the goods arrive.",
      "We pay when the goods will arrive."],
     0, 4,
     "After “when” the verb is present simple: when the goods arrive.",
     "بعد «when» يكون الفعل مضارعاً بسيطاً: when the goods arrive.",
     "patch", True),

    (None,
     "Correct the mistake: “We won't ship until you will confirm.”",
     "صحّح الخطأ: «We won't ship until you will confirm».",
     ["We won't ship until you confirm.",
      "We don't ship until you will confirm."],
     0, 4,
     "After “until”, present simple: until you confirm.",
     "بعد «until» مضارع بسيط: until you confirm.",
     "email_confirm", True),

    (None,
     "Correct the mistake: “If the price falls, we buying more.”",
     "صحّح الخطأ: «If the price falls, we buying more».",
     ["If the price falls, we will buy more.",
      "If the price will fall, we buy more."],
     0, 4,
     "The result half needs will + the bare verb: we will buy more.",
     "نصف النتيجة يحتاج will + الفعل المجرّد: we will buy more.",
     "growth_arrow", True),

    (teach("A negotiation is two sets of conditions meeting.",
           "المفاوضة هي لقاء مجموعتين من الشروط.",
           icon="handshake",
           note="If we take 2,000 tonnes, we will get seven per cent off.",
           noteAr="إن أخذنا ألفي طن، فسنحصل على خصم سبعة بالمئة."),
     "Match the result: “If the duty goes up, ____”",
     "طابق النتيجة: «إن ارتفع الرسم، ____»",
     ["we will lose the discount.", "our landed cost will rise."],
     1, 4,
     "A higher duty is one of the four costs, so the landed cost rises.",
     "الرسم الأعلى إحدى الكلف الأربع، فترتفع الكلفة الواصلة.",
     "deduct", True),

    (None,
     "Match the result: “Unless we pay the deposit, ____”",
     "طابق النتيجة: «ما لم ندفع العربون، ____»",
     ["Komosh will collect it.", "they won't start production."],
     1, 4,
     "No deposit, no production. The deposit is what starts the work.",
     "لا عربون، لا إنتاج. فالعربون هو ما يبدأ العمل.",
     "factory", True),
])

LESSON = common.quiz(
    unit=common.UNIT[3], number="Grammar",
    title="First conditional, unless, and time clauses",
    titleAr="الشرطي الأول وunless والعبارات الزمنية",
    setting="Part 2 · the grammar of every offer and every counter-offer, and "
            "the three places people wrongly put “will”",
    settingAr="الجزء الثاني · قواعد كل عرض وكل عرض مقابل، والمواضع الثلاثة "
              "التي يضع الناس فيها «will» خطأً",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "A rule, a picture, and the form written out",
             "ar": "قاعدة وصورة والصيغة مكتوبة", "icon": "training"},
            {"en": "Then a question — and the video waits",
             "ar": "ثم سؤال — والفيديو ينتظر", "icon": "question"},
            {"en": "Answer out loud before the ring closes",
             "ar": "أجب بصوت عالٍ قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, with the reason",
             "ar": "ثم الجواب، مع السبب", "icon": "approve"},
        ],
        "teaser": {
            "en": "Three words decide whether you can make an offer in "
                  "English: if, unless, and until. All three refuse to take "
                  "“will” after them.",
            "ar": "ثلاث كلمات تحدّد إن كنت تستطيع تقديم عرض بالإنجليزية: if "
                  "وunless وuntil. وكلها ترفض «will» بعدها."},
    },
    vocab={
        "headline": "The form, in one screen",
        "headlineAr": "الصيغة في شاشة واحدة",
        "items": [
            {"term": "if + present simple, will + verb",
             "def": "something that may really happen",
             "ar": "if + مضارع بسيط، will + فعل",
             "arDef": "شيء قد يحدث فعلاً", "icon": "block_rule"},
            {"term": "unless + present simple", "def": "= if … not",
             "ar": "unless + مضارع بسيط", "arDef": "= إن لم", "icon": "swap"},
            {"term": "when / as soon as / until + present simple",
             "def": "the future, with no will",
             "ar": "when / as soon as / until + مضارع بسيط",
             "arDef": "المستقبل، بلا will", "icon": "two_clocks"},
            {"term": "no will in the if-part",
             "def": "If you order ✓ · If you will order ✗",
             "ar": "لا will في جزء if",
             "arDef": "If you order ✓ · If you will order ✗", "icon": "patch"},
            {"term": "no second negative after unless",
             "def": "Unless you pay ✓ · Unless you don't pay ✗",
             "ar": "لا نفي ثانٍ بعد unless",
             "arDef": "Unless you pay ✓ · Unless you don't pay ✗",
             "icon": "no_edit"},
            {"term": "until = a negative up to a point",
             "def": "We won't ship until you confirm",
             "ar": "until = نفي حتى نقطة",
             "arDef": "لن نشحن حتى تؤكّد", "icon": "padlock"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "One rule covers all of it: after if, unless, when, as soon as "
              "and until, the verb is present simple. “Will” lives only in the "
              "other half of the sentence.",
        "ar": "قاعدة واحدة تغطّي كل ذلك: بعد if وunless وwhen وas soon as "
              "وuntil، يكون الفعل مضارعاً بسيطاً. و«will» تسكن في النصف الآخر "
              "من الجملة فقط.",
        "icon": "block_rule"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Make a conditional offer about your own work: “If we ____, will "
              "you ____?” Then say one thing you won't do until something "
              "happens.",
        "ar": "اصنع عرضاً شرطياً عن عملك: «إن ____ فهل ____؟» ثم قل شيئاً لن "
              "تفعله حتى يحدث شيء."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3gram")
