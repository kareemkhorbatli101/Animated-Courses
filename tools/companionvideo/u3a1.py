# -*- coding: utf-8 -*-
"""Companion Unit 3, Listening 1 — Audio 1: If you take forty, I'll hold the price."""
import common
from common import cue

SPK = {
    "lina": common.person("lina", "head office, Damascus", "damascus", "left",
                          placeAr="المكتب الرئيسي، دمشق"),
    "supplier": common.guest(
        "The supplier", "Steel mill, sales desk", "مصنع حديد، قسم المبيعات",
        "mansour", "en-US-AndrewNeural", "the mill", "plant", "right",
        color="#c9a05e", placeAr="المصنع"),
}

D = [
    ("lina", "Good morning. I have your offer here. One hundred and "
     "seventy-eight dollars.",
     "صباح الخير. عرضكم أمامي: مئة وثمانية وسبعون دولاراً.", "neutral",
     [cue("offer", "price_tag", "$178 a tonne", term=True)]),
    ("supplier", "That is for twenty tonnes at sixty days.",
     "هذا لعشرين طناً بسداد ستين يوماً.", "neutral",
     [cue("sixty", "calendar2", "20 t · 60 days")]),
    ("lina", "And if we take forty?",
     "وإن أخذنا أربعين؟", "neutral",
     [cue("if", "question", "If we take forty…", tone="key")]),
    ("supplier", "Forty at sixty days is still one hundred and seventy-six.",
     "أربعون بستين يوماً تبقى بمئة وستة وسبعين.", "neutral",
     [cue("seventy-six", "price_gap", "only $2 off", tone="warn")]),
    ("lina", "That is not much of a move.",
     "هذه ليست حركة تُذكر.", "concerned",
     [cue("move", "variance", "$2 is not a move")]),
    ("supplier", "The sixty days is the expensive part, not the quantity.",
     "الستون يوماً هي الجزء المكلف، لا الكمية.", "neutral",
     [cue("expensive", "credit_line", "the days cost, not the tonnes",
          tone="key", term=True)]),
    ("lina", "So if we pay in thirty, what happens?",
     "إذاً إن دفعنا خلال ثلاثين، ماذا يحدث؟", "neutral",
     [cue("if", "money_ready", "if we pay in 30…")]),
    ("supplier", "If you take forty at thirty days, I will hold one hundred "
     "and seventy-two.",
     "إن أخذتم أربعين بثلاثين يوماً، سأثبّت مئة واثنين وسبعين.", "warm",
     [cue("will", "freeze", "40 t + 30 days → $172", tone="good",
          term=True)]),
    ("lina", "Hold it until when?",
     "تثبّته حتى متى؟", "neutral",
     [cue("until", "due_date", "until when?")]),
    ("supplier", "Until the end of March. After that I cannot promise "
     "anything.",
     "حتى نهاية آذار. وبعدها لا أستطيع أن أعد بشيء.", "neutral",
     [cue("March", "calendar2", "valid to 31 March", tone="warn")]),
    ("lina", "Why the end of March?",
     "لماذا نهاية آذار؟", "neutral",
     [cue("Why", "question", "why that date?")]),
    ("supplier", "Fuel. Unless fuel stays flat, my own cost moves in April.",
     "الوقود. ما لم يبقَ سعر الوقود ثابتاً، تتحرك كلفتي في نيسان.",
     "concerned",
     [cue("Unless", "flag_alert", "unless = if not", tone="key",
          term=True)]),
    ("lina", "Then we will order before March ends.",
     "إذاً سنطلب قبل أن ينتهي آذار.", "neutral",
     [cue("before", "rush", "before March ends")]),
    ("supplier", "Good. And if the deposit reaches me this week, I will "
     "start loading on Sunday.",
     "جيد. وإن وصلتني الدفعة هذا الأسبوع، سأبدأ التحميل يوم الأحد.", "warm",
     [cue("deposit", "money_part", "deposit → loading Sunday")]),
    ("lina", "How much deposit?",
     "كم مقدار الدفعة؟", "neutral",
     [cue("much", "question", "how much?")]),
    ("supplier", "Thirty per cent. As soon as it arrives, the container is "
     "yours.",
     "ثلاثون بالمئة. وحالما تصل، تصبح الحاوية لكم.", "neutral",
     [cue("soon", "clock_fast", "as soon as it arrives", tone="key",
          term=True)]),
    ("lina", "And if it arrives on Thursday instead?",
     "وإن وصلت يوم الخميس بدلاً من ذلك؟", "neutral",
     [cue("Thursday", "calendar_fri", "and if Thursday?")]),
    ("supplier", "Then we load on Monday. Nothing is lost, unless the ship "
     "sails without us.",
     "عندئذ نحمّل يوم الاثنين. ولا شيء يضيع، ما لم تبحر السفينة بدوننا.",
     "neutral",
     [cue("unless", "cargo_ship", "unless the ship sails", tone="warn")]),
    ("lina", "I will send it tomorrow. Please confirm the price in writing "
     "today.",
     "سأرسلها غداً. أرجو تثبيت السعر كتابةً اليوم.", "neutral",
     [cue("writing", "email_confirm", "confirm in writing", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[3], number="Listening 1 · Audio 1",
    mode="phone",
    title="If you take forty, I'll hold the price",
    titleAr="إن أخذتم أربعين، أثبّت السعر",
    setting="a telephone call · head office in Damascus and a steel mill",
    settingAr="مكالمة هاتفية · المكتب الرئيسي في دمشق ومصنع حديد",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Three prices, and what changes between them",
          "ثلاثة أسعار، وما يتغير بينها", "price_gap"),
         ("Which costs more: the quantity or the days",
          "أيهما أغلى: الكمية أم الأيام", "credit_line"),
         ("Why the price is only held until March",
          "لماذا يُثبّت السعر حتى آذار فقط", "calendar2"),
         ("What happens as soon as the deposit arrives",
          "ماذا يحدث حالما تصل الدفعة", "money_part")],
        "The quantity moves the price by two dollars. The payment days move "
        "it by six — and almost nobody asks about the days.",
        "الكمية تحرّك السعر دولارين، وأيام السداد تحرّكه ستة — ولا يكاد أحد "
        "يسأل عن الأيام."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("an offer", "a price somebody has put to you", "عرض",
          "سعر قدّمه لك أحدهم", "price_tag"),
         ("to hold a price", "to keep it the same until a date",
          "يثبّت السعر", "يبقيه كما هو حتى تاريخ معيّن", "freeze"),
         ("a deposit", "part of the money, paid before the goods move",
          "دفعة مقدّمة", "جزء من المبلغ يُدفع قبل تحرك البضاعة", "money_part"),
         ("to load", "to put goods onto a lorry or a ship", "يحمّل",
          "يضع البضاعة في شاحنة أو سفينة", "crane"),
         ("flat", "staying at the same level", "ثابت",
          "يبقى عند المستوى نفسه", "freeze")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Two tonnes of extra quantity are worth two dollars. Thirty days of "
        "earlier payment are worth six. Ask about the days before you ask "
        "about the tonnes.",
        "عشرون طناً إضافية تساوي دولارين، وثلاثون يوماً أبكر في السداد تساوي "
        "ستة. اسأل عن الأيام قبل أن تسأل عن الأطنان.",
        "credit_line"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What are the three prices, and what is different about each?",
          "ما الأسعار الثلاثة، وما الذي يختلف في كل منها؟"),
         ("Which does the supplier say is the expensive part?",
          "أي جزء يقول المورّد إنه المكلف؟"),
         ("Until when will he hold 172 dollars, and why that date?",
          "حتى متى يثبّت ١٧٢ دولاراً، ولماذا هذا التاريخ؟"),
         ("How much is the deposit, and what happens when it arrives?",
          "كم مقدار الدفعة، وماذا يحدث عند وصولها؟"),
         ("What does Lina ask for at the end, and why?",
          "ماذا تطلب لينا في النهاية، ولماذا؟")]),
    discussion=common.talk(
        "The supplier will not promise past March because of fuel. Should a "
        "buyer accept a reason like that, or ask for the price to be held "
        "anyway?",
        "لا يَعِد المورّد بما بعد آذار بسبب الوقود. هل يقبل المشتري بسبب كهذا، "
        "أم يطلب تثبيت السعر على أي حال؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u3a1")
