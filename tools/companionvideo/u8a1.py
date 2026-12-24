# -*- coding: utf-8 -*-
"""Companion Unit 8, Listening 1 — Audio 1: It is eleven days overdue."""
import common
from common import cue

SPK = {
    "huda": common.person("huda", "accounts, Damascus", "bank", "left",
                          placeAr="المحاسبة، دمشق"),
    "nabil": common.guest(
        "Mr. Nabil", "A trade customer", "زبون تجاري",
        "delgado", "en-US-AndrewNeural", "his own office", "boardroom",
        "right", color="#7d6fa8", placeAr="مكتبه"),
}

D = [
    ("huda", "Good morning, Mr. Nabil. Huda from Al-Hasan.",
     "صباح الخير سيد نبيل. هدى من الحسن.", "warm",
     [cue("Huda", "phone_call", "she names herself first")]),
    ("nabil", "Good morning. How can I help?",
     "صباح الخير. كيف أساعد؟", "neutral",
     [cue("help", "question", "how can I help?")]),
    ("huda", "Invoice 4417. It is eleven days overdue.",
     "الفاتورة ٤٤١٧. متأخرة أحد عشر يوماً.", "neutral",
     [cue("overdue", "invoice_due", "4417 · 11 days overdue", tone="key",
          term=True)]),
    ("nabil", "Is it? I thought that one had gone out.",
     "حقاً؟ ظننت أنها خرجت.", "surprised",
     [cue("thought", "question", "he thought it had gone")]),
    ("huda", "It may have been raised and not sent. Could you check with "
     "your accounts office?",
     "قد تكون أُصدرت ولم تُرسل. هل يمكنك التحقق من قسم المحاسبة عندكم؟",
     "neutral",
     [cue("may", "question", "MAY have been raised · nobody's fault",
          tone="key", term=True),
      cue("Could", "handshake", "COULD you · the polite ask", tone="key")]),
    ("nabil", "I will ask this morning.",
     "سأسأل هذا الصباح.", "neutral",
     [cue("ask", "approve", "he will ask today", tone="good")]),
    ("huda", "Thank you. Should I send you a copy of the invoice?",
     "شكراً. هل أرسل لك نسخة من الفاتورة؟", "warm",
     [cue("Should", "invoice_send", "SHOULD I · offering, not pushing",
          tone="key")]),
    ("nabil", "Please do. It might be sitting with somebody on leave.",
     "أرجو ذلك. قد تكون عند شخص في إجازة.", "neutral",
     [cue("might", "freeze", "MIGHT be with somebody on leave",
          tone="key")]),
    ("huda", "I will send it in ten minutes. When might the payment go?",
     "سأرسلها خلال عشر دقائق. متى قد تُرسل الدفعة؟", "neutral",
     [cue("might", "calendar2", "when MIGHT it go?", tone="key")]),
    ("nabil", "This week, I should think.",
     "هذا الأسبوع على ما أظن.", "neutral",
     [cue("week", "clock_late", "“this week” · still vague", tone="warn")]),
    ("huda", "This week is good. Which day, so I can watch for it?",
     "هذا الأسبوع جيد. أي يوم، لأتابعها؟", "neutral",
     [cue("Which", "due_date", "she asks for a day", tone="key")]),
    ("nabil", "Say Wednesday.",
     "لنقل الأربعاء.", "neutral",
     [cue("Wednesday", "calendar2", "Wednesday", tone="good")]),
    ("huda", "Wednesday. If it has not arrived by Thursday, I should "
     "telephone you again.",
     "الأربعاء. وإن لم تصل بحلول الخميس، ينبغي أن أتصل بك ثانية.", "neutral",
     [cue("should", "reminder", "she names the next step herself",
          tone="good")]),
    ("nabil", "You should. I would rather you did.",
     "ينبغي أن تفعلي. أفضّل ذلك.", "warm",
     [cue("rather", "handshake", "he prefers to be chased", tone="good")]),
    ("huda", "There is one more thing on the file. A pallet was damaged in "
     "April.",
     "هناك أمر آخر في الملف: منصة تلفت في نيسان.", "neutral",
     [cue("damaged", "invoice_bad", "a second, separate matter",
          tone="key")]),
    ("nabil", "There was. Nobody has answered me about it.",
     "نعم كانت. ولم يجبني أحد بشأنها.", "concerned",
     [cue("answered", "phone_off", "nobody answered him", tone="bad")]),
    ("huda", "That is a separate matter and I will chase it today. It "
     "should not hold up the invoice.",
     "هذا أمر منفصل وسأتابعه اليوم. ولا ينبغي أن يعطّل الفاتورة.", "neutral",
     [cue("separate", "split", "two matters, never mixed", tone="key",
          term=True)]),
    ("nabil", "Agreed. One at a time.",
     "متفقان. واحد تلو الآخر.", "warm",
     [cue("One", "approve", "one at a time", tone="good")]),
    ("huda", "Thank you. Wednesday for 4417, and I will call you about the "
     "pallet before Tuesday.",
     "شكراً. الأربعاء للفاتورة ٤٤١٧، وسأتصل بك عن المنصة قبل الثلاثاء.",
     "warm",
     [cue("Wednesday", "match_docs", "two dates, two matters",
          tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[8], number="Listening 1 · Audio 1",
    mode="phone",
    title="It is eleven days overdue",
    titleAr="متأخرة أحد عشر يوماً",
    setting="a telephone call · chasing a payment without losing a customer",
    settingAr="مكالمة هاتفية · متابعة دفعة دون خسارة زبون",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("How Huda offers a reason before she asks for one",
          "كيف تقدّم هدى عذراً قبل أن تطلبه", "question"),
         ("Why she insists on a day, not a week",
          "لماذا تصرّ على يوم لا أسبوع", "due_date"),
         ("Who names the next telephone call",
          "من يسمّي المكالمة التالية", "reminder"),
         ("What she does with the damaged pallet",
          "ماذا تفعل بالمنصة التالفة", "split")],
        "Not one sentence in this call accuses anybody, and the payment "
        "still gets a day on it.",
        "لا جملة واحدة في هذه المكالمة تتهم أحداً، ومع ذلك تحصل الدفعة على "
        "يوم محدد."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("an invoice", "the bill we send after we deliver", "فاتورة",
          "الفاتورة التي نرسلها بعد التسليم", "invoice"),
         ("overdue", "not paid by the day it was due", "متأخرة",
          "لم تُدفع في يوم استحقاقها", "invoice_due"),
         ("to raise an invoice", "to make it in the system", "يصدر فاتورة",
          "ينشئها في النظام", "invoice_new"),
         ("on leave", "away from work for some days", "في إجازة",
          "غائب عن العمل أياماً", "freeze"),
         ("to chase", "to follow something up until it is done", "يتابع",
          "يلاحق الأمر حتى يُنجز", "reminder")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Offer the excuse yourself — it may have been raised and not sent — "
        "and then ask for a day, not a week. And never let a claim and an "
        "invoice travel in the same conversation.",
        "قدّم العذر بنفسك — قد تكون أُصدرت ولم تُرسل — ثم اطلب يوماً لا "
        "أسبوعاً. ولا تدع مطالبة وفاتورة تسافران في محادثة واحدة أبداً.",
        "split"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("Which invoice is overdue, and by how many days?",
          "أي فاتورة متأخرة، وبكم يوماً؟"),
         ("What two reasons does Huda offer for the delay?",
          "ما العذران اللذان تقدمهما هدى للتأخير؟"),
         ("Why is “this week” not good enough for her?",
          "لماذا لا يكفيها «هذا الأسبوع»؟"),
         ("What will she do if nothing arrives by Thursday?",
          "ماذا ستفعل إن لم يصل شيء بحلول الخميس؟"),
         ("How does she handle the damaged pallet?",
          "كيف تعالج المنصة التالفة؟")]),
    discussion=common.talk(
        "Mr. Nabil says he would rather be telephoned again. Why would a "
        "customer prefer to be chased?",
        "يقول السيد نبيل إنه يفضّل أن يُتصل به ثانية. لماذا يفضّل زبون أن "
        "يُتابَع؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u8a1")
