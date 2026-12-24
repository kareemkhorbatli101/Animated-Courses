# -*- coding: utf-8 -*-
"""Companion Unit 3, Listening 4 — Audio 4: Twenty-five tonnes."""
import common
from common import cue

SPK = {
    "customer": common.guest(
        "The customer", "a trade customer, Homs", "زبون تجاري، حمص",
        "delgado", "en-US-AndrewNeural", "Homs", "boardroom", "left",
        color="#8fa5c9", placeAr="حمص"),
    "rami": common.person("rami", "Bashak, Damascus", "port", "right",
                          placeAr="باشاك، دمشق"),
}

D = [
    ("customer", "I want 25 tonnes, and I want the 40-tonne price.",
     "أريد خمسة وعشرين طناً، وأريد سعر الأربعين.", "neutral",
     [cue("25", "price_gap", "25 t at the 40 t price", tone="warn",
          term=True)]),
    ("rami", "I cannot give you that one. Twenty-five tonnes does not fill "
     "a container.",
     "لا أستطيع أن أعطيك ذلك. خمسة وعشرون طناً لا تملأ حاوية.", "neutral",
     [cue("fill", "crate", "25 t does not fill it")]),
    ("customer", "So what can you give me?",
     "إذاً ماذا تستطيع أن تعطيني؟", "neutral",
     [cue("can", "question", "what CAN you give?")]),
    ("rami", "The middle band, and I will deliver it free.",
     "النطاق الأوسط، وسأسلّمها مجاناً.", "warm",
     [cue("free", "lorry", "middle band + free delivery", tone="good")]),
    ("customer", "Free delivery is worth something. What is the condition?",
     "التسليم المجاني له قيمة. ما الشرط؟", "neutral",
     [cue("condition", "block_rule", "what is the condition?")]),
    ("rami", "Confirm before the list expires on the thirty-first.",
     "أكّد قبل أن تنتهي القائمة في الحادي والثلاثين.", "neutral",
     [cue("before", "due_date", "confirm before the 31st", tone="key")]),
    ("customer", "And if I take thirty instead of twenty-five?",
     "وإن أخذت ثلاثين بدل خمسة وعشرين؟", "neutral",
     [cue("if", "question", "and if thirty?", tone="key")]),
    ("rami", "Then you are well inside the middle band, and the delivery is "
     "still free.",
     "عندئذ تكون في صميم النطاق الأوسط، ويبقى التسليم مجانياً.", "warm",
     [cue("still", "approve", "still free", tone="good")]),
    ("customer", "Make it thirty.",
     "اجعلها ثلاثين.", "warm",
     [cue("thirty", "handshake", "30 t agreed", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[3], number="Listening 4 · Audio 4",
    mode="phone",
    title="Twenty-five tonnes",
    titleAr="خمسة وعشرون طناً",
    setting="a telephone call · a customer asks for a price he has not "
            "earned, and leaves with a bigger order",
    settingAr="مكالمة هاتفية · زبون يطلب سعراً لم يستحقه، ويخرج بطلبية أكبر",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("What the customer asks for, and why he cannot have it",
          "ماذا يطلب الزبون، ولماذا لا يناله", "price_gap"),
         ("What Rami offers instead of the discount",
          "ماذا يعرض رامي بدلاً من الحسم", "lorry"),
         ("The one condition attached to it",
          "الشرط الوحيد المرتبط به", "due_date"),
         ("How the order grows by five tonnes",
          "كيف تكبر الطلبية خمسة أطنان", "growth_arrow")],
        "He asked for a price. He was given something else, and the "
        "something else made the order bigger.",
        "طلب سعراً. فأُعطي شيئاً آخر، وذلك الشيء الآخر كبّر الطلبية."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a band", "one range of quantities with one price", "نطاق",
          "مدى من الكميات بسعر واحد", "price_tag"),
         ("to fill a container", "to have enough goods for one container",
          "يملأ حاوية", "أن تكفي البضاعة لحاوية كاملة", "crate"),
         ("free delivery", "the seller pays to bring it to you",
          "تسليم مجاني", "البائع يدفع أجور إيصالها إليك", "lorry"),
         ("a condition", "something that must be true first", "شرط",
          "أمر يجب أن يتحقق أولاً", "block_rule"),
         ("to expire", "to stop being valid on a date", "ينتهي",
          "يتوقف عن السريان في تاريخ", "due_date")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "He could not say yes to the price, so he said yes to something "
        "else. Free delivery cost less than the discount and bought five "
        "more tonnes.",
        "لم يستطع أن يوافق على السعر، فوافق على شيء آخر. التسليم المجاني كلّف "
        "أقل من الحسم واشترى خمسة أطنان إضافية.",
        "exchange"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What does the customer want, and why can't he have it?",
          "ماذا يريد الزبون، ولماذا لا يناله؟"),
         ("What does Rami offer instead?", "ماذا يعرض رامي بدلاً من ذلك؟"),
         ("What is the condition?", "ما الشرط؟"),
         ("What happens if the customer takes thirty tonnes?",
          "ماذا يحدث إن أخذ الزبون ثلاثين طناً؟"),
         ("How many tonnes does he order in the end?",
          "كم طناً يطلب في النهاية؟")]),
    discussion=common.talk(
        "Rami never moved the price and still closed a bigger order. What "
        "could you offer a customer that costs you less than a discount?",
        "لم يحرّك رامي السعر ومع ذلك أغلق طلبية أكبر. ما الذي يمكن أن تعرضه "
        "على زبون ويكلّفك أقل من الحسم؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u3a4")
