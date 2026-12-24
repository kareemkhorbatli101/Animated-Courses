# -*- coding: utf-8 -*-
"""Companion Unit 7, Listening 2 — Audio 2: He said he would call back."""
import common
from common import cue

SPK = {
    "asst": common.guest(
        "The assistant", "Alten IL, Damascus", "ألتن إيل، دمشق",
        "huda", "en-GB-LibbyNeural", "the shop", "counter", "left",
        color="#c47a9c", placeAr="المتجر"),
    "maya": common.person("maya", "the shop", "counter", "right",
                          placeAr="المتجر"),
}

D = [
    ("asst", "Four messages while you were out.",
     "أربع رسائل في غيابك.", "neutral",
     [cue("Four", "reminder", "four messages", tone="key")]),
    ("maya", "Go on.",
     "تابعي.", "neutral",
     [cue("Go", "question", "go on")]),
    ("asst", "The builder from Jaramana telephoned. He said he would call "
     "back at four.",
     "اتصل البنّاء من جرمانا. قال إنه سيعاود الاتصال في الرابعة.", "neutral",
     [cue("would", "phone_call", "“I will call back” → he said he WOULD",
          tone="key", term=True)]),
    ("maya", "Did he say what about?",
     "هل قال بأي شأن؟", "neutral",
     [cue("about", "question", "what about?")]),
    ("asst", "He said the cement had arrived. He asked whether we could "
     "take two bags back.",
     "قال إن الإسمنت قد وصل. وسأل إن كنا نستطيع استرجاع كيسين.", "neutral",
     [cue("whether", "two_docs", "he ASKED WHETHER · no question mark",
          tone="key", term=True)]),
    ("maya", "Two out of fifty. Fine. Next?",
     "اثنان من خمسين. لا بأس. التالي؟", "neutral",
     [cue("Fine", "approve", "two of fifty · fine")]),
    ("asst", "A man from Homs asked how much 16-millimetre bar was. He did "
     "not give a quantity.",
     "سأل رجل من حمص عن سعر حديد ١٦ ملم. ولم يعطِ كمية.", "neutral",
     [cue("how", "price_tag", "asked HOW MUCH it WAS", tone="key"),
      cue("quantity", "flag_alert", "no quantity", tone="warn")]),
    ("maya", "Then telephone him and ask. A price without a quantity is a "
     "guess.",
     "إذاً اتصلي به واسأليه. فالسعر بلا كمية تخمين.", "neutral",
     [cue("guess", "price_gap", "price without quantity = a guess",
          tone="key")]),
    ("asst", "Third, the depot. Mr. Haitham said the Thursday lorry was "
     "full.",
     "ثالثاً المستودع. قال السيد هيثم إن شاحنة الخميس ممتلئة.", "concerned",
     [cue("was", "lorry", "“is full” → he said it WAS full", tone="key")]),
    ("maya", "Did he say what he would do about it?",
     "هل قال ماذا سيفعل بشأنها؟", "concerned",
     [cue("would", "question", "what he WOULD do")]),
    ("asst", "He said he would put our delivery on the Sunday one. He asked "
     "whether that was acceptable.",
     "قال إنه سيضع تسليمتنا على شاحنة الأحد. وسأل إن كان ذلك مقبولاً.",
     "neutral",
     [cue("Sunday", "calendar2", "Thursday → Sunday", tone="bad")]),
    ("maya", "It is not. Tell him I will telephone him myself.",
     "ليس مقبولاً. قولي له إنني سأتصل به بنفسي.", "concerned",
     [cue("Tell", "role_card", "TELL him · tell takes a person",
          tone="key", term=True)]),
    ("asst", "And a woman asked whether we sell paint.",
     "وسألت امرأة إن كنا نبيع دهاناً.", "neutral",
     [cue("paint", "question", "do we sell paint?")]),
    ("maya", "We do not. Did you tell her who does?",
     "لا نبيع. هل أخبرتها من يبيع؟", "neutral",
     [cue("who", "globe_scan", "did you tell her who does?",
          tone="key")]),
    ("asst", "I did not think of it.",
     "لم أفكر في ذلك.", "concerned",
     [cue("think", "no_edit", "she did not think of it")]),
    ("maya", "Always do. The answer no is worth nothing on its own.",
     "افعلي ذلك دائماً. فكلمة «لا» وحدها لا تساوي شيئاً.", "warm",
     [cue("nothing", "loyalty", "no, on its own, is worth nothing",
          tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[7], number="Listening 2 · Audio 2",
    mode="inPerson",
    title="He said he would call back",
    titleAr="قال إنه سيعاود الاتصال",
    setting="the Alten IL shop · four messages, reported one by one",
    settingAr="متجر ألتن إيل · أربع رسائل تُنقل واحدة واحدة",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("How WILL becomes WOULD in a reported message",
          "كيف تصير will إلى would في الرسالة المنقولة", "two_clocks"),
         ("The word that carries a yes-or-no question",
          "الكلمة التي تحمل سؤال نعم أو لا", "question"),
         ("Why a price without a quantity is useless",
          "لماذا السعر بلا كمية عديم الفائدة", "price_gap"),
         ("What should always follow the answer no",
          "ما الذي يجب أن يتبع كلمة لا دائماً", "loyalty")],
        "Four messages, and three of them need something done today. The "
        "fourth is the one Ms. Maya cares most about.",
        "أربع رسائل، ثلاث منها تحتاج إجراءً اليوم. والرابعة هي التي تهتم بها "
        "السيدة مايا أكثر."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("to report", "to tell somebody what another person said", "ينقل",
          "يخبر أحداً بما قاله شخص آخر", "broadcast"),
         ("whether", "the word that carries a yes-or-no question", "إن كان",
          "الكلمة التي تحمل سؤال نعم أو لا", "question"),
         ("a quantity", "how many or how much", "كمية",
          "كم عدداً أو كم مقداراً", "log_list"),
         ("acceptable", "good enough to agree to", "مقبول",
          "جيد بما يكفي للموافقة", "approve"),
         ("to forward", "to pass a message on to somebody else", "يحوّل",
          "ينقل الرسالة إلى شخص آخر", "invoice_send")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Reported speech steps one tense back: will becomes would, is "
        "becomes was. And a message is only finished when it carries what "
        "the person wanted done, not only what they said.",
        "الكلام المنقول يتراجع زمناً واحداً: will تصير would، و is تصير was. "
        "والرسالة لا تكتمل إلا إذا حملت ما أراده المتكلم أن يُفعل، لا ما "
        "قاله فحسب.",
        "two_clocks"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What did the builder from Jaramana say and ask?",
          "ماذا قال البنّاء من جرمانا وماذا سأل؟"),
         ("Why can the man from Homs not be given a price?",
          "لماذا لا يمكن إعطاء الرجل من حمص سعراً؟"),
         ("What did Mr. Haitham say about the Thursday lorry?",
          "ماذا قال السيد هيثم عن شاحنة الخميس؟"),
         ("What does Ms. Maya decide to do about it?",
          "ماذا تقرر السيدة مايا بشأنها؟"),
         ("What should the assistant have told the woman?",
          "ماذا كان على المساعِدة أن تقوله للمرأة؟")]),
    discussion=common.talk(
        "Ms. Maya says the answer no is worth nothing on its own. What "
        "should follow it, and who at your work already does that?",
        "تقول السيدة مايا إن كلمة «لا» وحدها لا تساوي شيئاً. فماذا ينبغي أن "
        "يتبعها، ومن في عملك يفعل ذلك أصلاً؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u7a2")
