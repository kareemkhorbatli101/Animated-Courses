# -*- coding: utf-8 -*-
"""Companion Unit 1, Vocabulary practice — the words of a group of companies.

The words are the ones taught in Lesson 1 of the printed unit. This video
does not teach them again from nothing; it practises them, one question at a
time, the way exercises A to H do on paper.
"""
import common
from common import teach

Q = common.blocks([
    (teach("IMPORT brings goods IN. EXPORT sends goods OUT. The direction is "
           "the whole difference.",
           "import تُدخل البضاعة، و export تُخرجها. الاتجاه هو كل الفرق.",
           icon="cargo_ship",
           note="Bashak imports steel and fuel.",
           noteAr="باشاك تستورد الحديد والوقود."),
     "Bashak brings steel into Syria. Bashak ____ steel.",
     "باشاك تُدخل الحديد إلى سورية. باشاك ____ الحديد.",
     ["exports", "imports"], 1, 4,
     "The goods come IN, so it is import.",
     "البضاعة تدخل، إذاً هي استيراد.",
     "cargo_ship", True),

    (teach("A SUPPLIER sells to us. A CUSTOMER buys from us. Stand in your "
           "own company and look outwards.",
           "المورّد يبيع لنا، والزبون يشتري منا. قف في شركتك وانظر إلى الخارج.",
           icon="handshake",
           note="supplier → us → customer",
           noteAr="المورّد ← نحن ← الزبون"),
     "A company that sells goods to us is…",
     "الشركة التي تبيع لنا البضاعة هي…",
     ["a customer", "a supplier"], 1, 4,
     "It sells TO us, so it is our supplier.",
     "هي تبيع لنا، إذاً هي مورّدنا.",
     "handshake", True),

    (None,
     "A shop that buys cement from Al-Hasan is…",
     "متجر يشتري الإسمنت من الحسن هو…",
     ["a customer", "a supplier"], 0, 4,
     "It buys FROM us, so it is our customer.",
     "هو يشتري منا، إذاً هو زبوننا.",
     "shop", True),

    (teach("WHOLESALE is selling in large amounts to other businesses. "
           "RETAIL is selling in small amounts in a shop.",
           "wholesale بيع بكميات كبيرة للشركات، و retail بيع بكميات صغيرة في "
           "متجر.",
           icon="shop",
           note="Altintash: wholesale · Alten IL: retail",
           noteAr="ألتنتاش: جملة · ألتن إي إل: مفرّق"),
     "Alten IL sells to ordinary people in three shops. That is…",
     "ألتن إي إل تبيع للأفراد في ثلاثة متاجر. هذا…",
     ["wholesale", "retail"], 1, 4,
     "Small amounts, to ordinary people, in a shop — retail.",
     "كميات صغيرة، لأفراد، في متجر — بيع مفرّق.",
     "shop", True),

    (None,
     "Altintash sells in large amounts to other businesses. That is…",
     "ألتنتاش تبيع بكميات كبيرة للشركات. هذا…",
     ["wholesale", "retail"], 0, 4,
     "Large amounts, business to business — wholesale.",
     "كميات كبيرة، من شركة إلى شركة — بيع جملة.",
     "partnership", True),

    (teach("A DEPOT is a building where goods are kept. A SUBSIDIARY is a "
           "company inside a bigger company.",
           "المستودع مبنى تُحفظ فيه البضاعة، والشركة التابعة شركة داخل شركة "
           "أكبر.",
           icon="crate",
           note="twelve subsidiaries, one group",
           noteAr="اثنتا عشرة شركة تابعة، ومجموعة واحدة"),
     "Chemac is a company inside Al-Hasan Holding Group. Chemac is…",
     "شيماك شركة داخل مجموعة الحسن القابضة. شيماك هي…",
     ["a depot", "a subsidiary"], 1, 4,
     "A company inside a bigger company is a subsidiary.",
     "شركة داخل شركة أكبر تُسمى شركة تابعة.",
     "partnership", True),

    (None,
     "The building at the edge of the city where stock is kept is…",
     "المبنى في طرف المدينة حيث يُحفظ المخزون هو…",
     ["the depot", "the subsidiary"], 0, 4,
     "The depot. Goods, not companies.",
     "المستودع. بضاعة لا شركات.",
     "crate", True),

    (teach("The four jobs of the Group: BUY, MOVE, SELL, MAKE. Every one of "
           "the twelve companies does one of them.",
           "وظائف المجموعة الأربع: الشراء، النقل، البيع، الصناعة. كل شركة من "
           "الاثنتي عشرة تؤدي واحدة.",
           icon="split",
           note="Bashak buys · Komosh moves · Altintash sells · Chemac makes",
           noteAr="باشاك تشتري · كوموش تنقل · ألتنتاش تبيع · شيماك تصنع"),
     "Komosh clears customs and books the trucks. Which job?",
     "كوموش تخلّص الجمارك وتحجز الشاحنات. أي وظيفة؟",
     ["buy", "move", "sell", "make"], 1, 5,
     "Customs and trucks: Komosh moves.",
     "الجمارك والشاحنات: كوموش تنقل.",
     "lorry", True),

    (None,
     "Chemac makes cement in Aleppo. Which job?",
     "شيماك تصنع الإسمنت في حلب. أي وظيفة؟",
     ["buy", "move", "sell", "make"], 3, 5,
     "Making. It is also the job that earns the most.",
     "الصناعة. وهي أيضاً الوظيفة الأكثر ربحاً.",
     "factory", True),

    (teach("Three words from the language of reports: a STRUCTURE is how the "
           "parts fit together, a TARGET is the number you want to reach, "
           "ANNUAL means once a year.",
           "ثلاث كلمات من لغة التقارير: structure كيف تتركّب الأجزاء، و target "
           "الرقم المنشود، و annual سنوي.",
           icon="agenda",
           note="the annual review · this year's target",
           noteAr="المراجعة السنوية · هدف هذا العام"),
     "“Happening once a year” is…",
     "«يحدث مرة في السنة» هو…",
     ["a target", "annual", "a structure"], 1, 4,
     "Annual. From the Latin for year.",
     "annual، من الأصل اللاتيني لكلمة «سنة».",
     "calendar_q", True),

    (None,
     "“The number we want to reach” is…",
     "«الرقم الذي نريد بلوغه» هو…",
     ["a target", "a structure", "a depot"], 0, 4,
     "A target. A structure is the shape, not the number.",
     "هدف. أما structure فهي الشكل لا الرقم.",
     "growth_arrow", True),

    (teach("Now put the whole chain in order. This is the sentence the unit "
           "is built on.",
           "والآن رتّب السلسلة كاملة. هذه هي الجملة التي بُنيت عليها الوحدة.",
           icon="exchange",
           note="supplier → import → depot → wholesale or retail → customer",
           noteAr="مورّد ← استيراد ← مستودع ← جملة أو مفرّق ← زبون"),
     "Which order is right?",
     "أي ترتيب صحيح؟",
     ["customer → depot → supplier", "supplier → depot → customer"],
     1, 5,
     "Goods start at a supplier, rest in a depot and end at a customer.",
     "تبدأ البضاعة عند مورّد، وتستقر في مستودع، وتنتهي عند زبون.",
     "exchange", True),
])

LESSON = common.quiz(
    unit=common.UNIT[1], number="Vocabulary practice",
    title="The words of a group of companies",
    titleAr="مفردات مجموعة شركات",
    setting="Lesson 1 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الأول من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Import and export, by direction not by guess",
          "الاستيراد والتصدير بالاتجاه لا بالتخمين", "cargo_ship"),
         ("Supplier and customer, from where you stand",
          "المورّد والزبون من موقعك أنت", "handshake"),
         ("Wholesale and retail, by amount and by buyer",
          "الجملة والمفرّق بالكمية وبالمشتري", "shop"),
         ("The four jobs every company in the Group does",
          "الوظائف الأربع التي تؤديها شركات المجموعة", "split")],
        "Twelve company names are hard to remember. Four jobs are not, and "
        "every name fits one of them.",
        "من الصعب حفظ اثني عشر اسم شركة. أما أربع وظائف فسهلة، وكل اسم "
        "ينتمي إلى واحدة منها."),
    vocab=common.words(
        "Eight words you will practise", "ثماني كلمات ستتدرّب عليها",
        [("to import", "to bring goods into a country", "يستورد",
          "يُدخل بضاعة إلى بلد", "cargo_ship"),
         ("to export", "to send goods out of a country", "يصدّر",
          "يُرسل بضاعة خارج البلد", "globe_scan"),
         ("a supplier", "a company that sells to us", "مورّد",
          "شركة تبيع لنا", "handshake"),
         ("a customer", "a person or company that buys from us", "زبون",
          "شخص أو شركة تشتري منا", "buyer"),
         ("wholesale", "selling in large amounts, to other businesses",
          "بيع بالجملة", "البيع بكميات كبيرة للشركات", "partnership"),
         ("retail", "selling in small amounts, in a shop", "بيع بالمفرّق",
          "البيع بكميات صغيرة في متجر", "shop"),
         ("a depot", "a building where we keep goods", "مستودع",
          "مبنى نحفظ فيه البضاعة", "crate"),
         ("a subsidiary", "a company inside a bigger company", "شركة تابعة",
          "شركة داخل شركة أكبر", "factory")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Supplier or customer is not a property of a company. It depends on "
        "which way the goods are moving, and on where you are standing when "
        "you ask.",
        "كون الشركة مورّداً أو زبوناً ليس صفة ثابتة فيها. يعتمد ذلك على اتجاه "
        "حركة البضاعة، وعلى موقعك أنت حين تسأل.",
        "exchange"),
    discussion=common.talk(
        "Name one supplier and one customer of your own company. Then say "
        "which of the four jobs — buy, move, sell, make — your own work is.",
        "اذكر مورّداً واحداً وزبوناً واحداً لشركتك. ثم قل أيّ الوظائف الأربع — "
        "الشراء أو النقل أو البيع أو الصناعة — يقع فيها عملك أنت.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u1vocab")
