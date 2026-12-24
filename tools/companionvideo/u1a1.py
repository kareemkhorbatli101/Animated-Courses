# -*- coding: utf-8 -*-
"""Companion Unit 1, Listening 1 — Audio 1: Who orders the bags?

Two telephone calls on one morning. Rana is on both of them, so she holds a
panel throughout; Rami holds the second. Mr. Haitham speaks on the first call
only and sits in the extras strip, which lights his avatar on his turns.
"""
import common
from common import cue

SPK = {
    "rana": common.person("rana", "head office, Damascus", "damascus", "left",
                          placeAr="المكتب الرئيسي، دمشق"),
    "rami": common.person("rami", "Bashak, the import desk", "port",
                          "right", placeAr="باشاك، مكتب الاستيراد"),
}

EXTRAS = [{"name": "Mr. Haitham · the depot", "look": "mansour",
           "sp": "haitham"}]

SPK["haitham"] = common.person("haitham", "the depot", "plant", "right",
                               placeAr="المستودع")

D = [
    ("rana", "Good morning, Mr. Haitham. It's Rana, from head office.",
     "صباح الخير سيد هيثم. معك رنا من المكتب الرئيسي.", "warm",
     [cue("Rana", "clerk", "a new administrator, week one")]),
    ("haitham", "Good morning, Rana. How is the first week?",
     "صباح الخير رنا. كيف هو الأسبوع الأول؟", "warm",
     [cue("week", "calendar2", "her first week")]),
    ("rana", "Long. I have a small question. Who orders the packing bags?",
     "طويل. عندي سؤال صغير. من يطلب أكياس التغليف؟", "neutral",
     [cue("orders", "question", "Who orders them?", tone="key", term=True)]),
    ("haitham", "Not the depot. We have never ordered them.",
     "ليس المستودع. نحن لم نطلبها قط.", "neutral",
     [cue("never", "no_stamp", "have never ordered", tone="warn")]),
    ("rana", "Never?",
     "قط؟", "surprised",
     [cue("Never", "flag_alert", "Never?")]),
    ("haitham", "Never. Bashak has always ordered them, I think.",
     "قط. أظن أن باشاك هي التي كانت تطلبها دائماً.", "neutral",
     [cue("always", "swap", "“Bashak does it”")]),
    ("rana", "Thank you. I'll call Rami.",
     "شكراً لك. سأتصل برامي.", "warm",
     [cue("call", "phone_call", "call two")]),
    ("haitham", "Ask him about the blue ones too. We have 200 left.",
     "اسأليه عن الزرقاء أيضاً. بقي لدينا مئتان.", "neutral",
     [cue("200", "cash_tight", "200 left", tone="warn")]),
    ("rana", "Mr. Rami? It's Rana. Does Bashak order the packing bags?",
     "سيد رامي؟ معك رنا. هل تطلب باشاك أكياس التغليف؟", "neutral",
     [cue("Bashak", "factory", "the same question, the other end")]),
    ("rami", "We did. We stopped in March.",
     "كنا نطلبها. توقفنا في آذار.", "neutral",
     [cue("stopped", "freeze", "stopped in March", tone="warn")]),
    ("rana", "Why did you stop?",
     "لماذا توقفتم؟", "concerned",
     [cue("Why", "question", "past simple: a finished time")]),
    ("rami", "The depot asked us to. They wanted their own supplier.",
     "المستودع طلب منا ذلك. أرادوا مورّدهم الخاص.", "neutral",
     [cue("supplier", "handshake", "their own supplier")]),
    ("rana", "Mr. Haitham says the depot has never ordered them.",
     "السيد هيثم يقول إن المستودع لم يطلبها قط.", "concerned",
     [cue("never", "variance", "two answers, both honest", tone="bad")]),
    ("rami", "Then nobody has ordered them since March.",
     "إذاً لم يطلبها أحد منذ آذار.", "concerned",
     [cue("since", "clock_late", "nobody · since March", tone="bad",
          term=True)]),
    ("rana", "And there are 200 left.",
     "وبقي مئتان فقط.", "concerned",
     [cue("200", "empty_account", "200 left")]),
    ("rami", "How many do we use in a month?",
     "كم نستهلك في الشهر؟", "neutral",
     [cue("month", "calendar2", "how many a month?")]),
    ("rana", "About 300.",
     "حوالي ثلاثمئة.", "neutral",
     [cue("300", "variance", "300 a month vs 200 left", tone="bad")]),
    ("rami", "So we have already run out. Order them today, Rana. I'll sign "
     "it.",
     "إذاً نفدت لدينا فعلاً. اطلبيها اليوم يا رنا، وسأوقّع الطلب.",
     "concerned",
     [cue("already", "rush", "have already run out", tone="key",
          term=True)]),
    ("rana", "I'll put your name on the form. And I'll write this one down.",
     "سأضع اسمك على الطلب. وسأدوّن هذه الحالة.", "warm",
     [cue("write", "living_doc", "write it down", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[1], number="Listening 1 · Audio 1",
    mode="phone",
    title="Who orders the bags?",
    titleAr="من يطلب الأكياس؟",
    setting="two telephone calls on one morning · head office, the depot and "
            "Bashak",
    settingAr="مكالمتان هاتفيتان في صباح واحد · المكتب الرئيسي والمستودع وباشاك",
    speakers=SPK,
    extras=EXTRAS,
    extrasCap="also on the line",
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Who Rana asks first, and what he says",
          "من تسأل رنا أولاً، وماذا يجيب", "phone_call"),
         ("The month Bashak stopped ordering",
          "الشهر الذي توقفت فيه باشاك عن الطلب", "calendar2"),
         ("Two numbers: how many are left, how many a month",
          "رقمان: كم بقي، وكم يُستهلك شهرياً", "variance"),
         ("The sentence with ALREADY at the end",
          "الجملة التي تحوي already في النهاية", "rush")],
        "Two honest people give two different answers, and between the two "
        "answers a whole order disappeared for five months.",
        "شخصان صادقان يعطيان إجابتين مختلفتين، وبين الإجابتين اختفت طلبية "
        "كاملة طوال خمسة أشهر."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("to order", "to ask a supplier to send goods", "يطلب",
          "يطلب من المورّد إرسال بضاعة", "po"),
         ("packing bags", "the bags goods are packed in", "أكياس التغليف",
          "الأكياس التي تُعبّأ فيها البضاعة", "pouch"),
         ("the depot", "the building where stock is kept", "المستودع",
          "المبنى الذي يُخزَّن فيه المخزون", "crate"),
         ("to run out", "to have none left", "ينفد",
          "لا يبقى منه شيء", "empty_account"),
         ("to sign", "to put your name on a form to approve it", "يوقّع",
          "يضع اسمه على الطلب للموافقة عليه", "handwritten")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Nobody lied on either call. Mr. Haitham has never ordered the bags "
        "and Bashak stopped in March, so both sentences are true — and the "
        "bags ran out between them.",
        "لم يكذب أحد في المكالمتين. السيد هيثم لم يطلب الأكياس قط، وباشاك "
        "توقفت في آذار، فالجملتان صحيحتان — ونفدت الأكياس بينهما.",
        "variance"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("Who does Rana telephone first, and what does he tell her?",
          "بمن تتصل رنا أولاً، وماذا يقول لها؟"),
         ("When did Bashak stop ordering the bags, and why?",
          "متى توقفت باشاك عن طلب الأكياس، ولماذا؟"),
         ("How many bags are left, and how many are used in a month?",
          "كم كيساً بقي، وكم يُستهلك في الشهر؟"),
         ("Why does Rami say “we have already run out”?",
          "لماذا يقول رامي «لقد نفدت لدينا فعلاً»؟"),
         ("What two things does Rana promise to do at the end?",
          "ما الأمران اللذان تَعِد رنا بفعلهما في النهاية؟")]),
    discussion=common.talk(
        "Both men answered honestly and the order still disappeared. What "
        "should a company write down so that this cannot happen again — and "
        "whose job is it to write it?",
        "أجاب الرجلان بصدق ومع ذلك اختفت الطلبية. ما الذي ينبغي أن تدوّنه "
        "الشركة كي لا يتكرر هذا — ومن مسؤول عن تدوينه؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u1a1")
