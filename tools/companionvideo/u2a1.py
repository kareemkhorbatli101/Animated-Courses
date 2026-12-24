# -*- coding: utf-8 -*-
"""Companion Unit 2, Listening 1 — Audio 1: What do you need from us?"""
import common
from common import cue

SPK = {
    "fouad": common.guest(
        "Mr. Fouad", "Delta Packaging, Homs", "دلتا للتغليف، حمص",
        "mansour", "en-US-AndrewNeural", "Homs", "plant", "left",
        color="#c9a05e", placeAr="حمص"),
    "rami": common.person("rami", "Bashak, Damascus", "port", "right",
                          placeAr="باشاك، دمشق"),
}

D = [
    ("fouad", "Good morning. Fouad Haddad, from Delta Packaging. Am I "
     "speaking to Mr. Rami?",
     "صباح الخير. فؤاد حداد من دلتا للتغليف. هل أتحدث إلى السيد رامي؟",
     "warm", [cue("Delta", "factory", "a new supplier calls")]),
    ("rami", "Speaking. You sent us a sample last week.",
     "نعم، معك. أرسلتم لنا عيّنة الأسبوع الماضي.", "neutral",
     [cue("sample", "crate", "a sample came", term=True)]),
    ("fouad", "I did. May I ask what you thought of it?",
     "نعم أرسلت. هل لي أن أسأل عن رأيكم فيها؟", "neutral",
     [cue("May", "question", "May I …? · polite permission", tone="key")]),
    ("rami", "The bag is good. Your price is good too.",
     "الكيس جيد. وسعركم جيد أيضاً.", "warm",
     [cue("price", "price_tag", "bag good · price good", tone="good")]),
    ("fouad", "Then can we talk about a first order?",
     "إذاً هل يمكننا الحديث عن طلبية أولى؟", "warm",
     [cue("can", "question", "can we …? · asking")]),
    ("rami", "Not yet. You have to send us some papers first.",
     "ليس بعد. عليكم أن ترسلوا لنا بعض الأوراق أولاً.", "neutral",
     [cue("have", "block_rule", "have to · necessary", tone="key",
          term=True)]),
    ("fouad", "Of course. Which ones?",
     "بالطبع. أيها؟", "neutral",
     [cue("Which", "three_docs", "which papers?")]),
    ("rami", "The certificate for the material. That one is not optional.",
     "شهادة المادة. هذه ليست اختيارية.", "neutral",
     [cue("certificate", "stamp_ok", "the certificate · not optional",
          tone="key")]),
    ("fouad", "I can send it today. What else?",
     "أستطيع إرسالها اليوم. وماذا أيضاً؟", "warm",
     [cue("can", "approve", "can · ability")]),
    ("rami", "Your lead time, in writing. Days from order to delivery.",
     "مدة التوريد، كتابةً. الأيام من الطلب إلى التسليم.", "neutral",
     [cue("lead", "clock_fast", "lead time · in writing", term=True)]),
    ("fouad", "It is 18 days. Must I put that in an email?",
     "ثمانية عشر يوماً. هل يجب أن أضعها في رسالة؟", "neutral",
     [cue("Must", "email_doc", "Must I …?", tone="key")]),
    ("rami", "You must. A number in a telephone call is not a number.",
     "يجب. الرقم في مكالمة هاتفية ليس رقماً.", "neutral",
     [cue("must", "no_edit", "say it in writing", tone="warn")]),
    ("fouad", "Understood. And a reference?",
     "مفهوم. وماذا عن المرجع؟", "neutral",
     [cue("reference", "role_card", "a reference")]),
    ("rami", "One customer, with a telephone number. We will call them.",
     "زبون واحد، مع رقم هاتفه. سنتصل به.", "neutral",
     [cue("customer", "phone_call", "one customer, one number")]),
    ("fouad", "May I ask what you will ask them?",
     "هل لي أن أسأل عما ستسألونهم عنه؟", "concerned",
     [cue("May", "question", "May I …? again")]),
    ("rami", "One question. Did you deliver on the day you promised?",
     "سؤال واحد: هل سلّمتم في اليوم الذي وعدتم به؟", "neutral",
     [cue("promised", "due_date", "the only question", tone="key",
          term=True)]),
    ("fouad", "That is a fair question. Do I have to send a price list?",
     "سؤال عادل. هل عليّ إرسال قائمة أسعار؟", "neutral",
     [cue("have", "question", "Do I have to …?")]),
    ("rami", "You don't have to. The price is on the sample letter already.",
     "لستم مضطرين. السعر موجود أصلاً في رسالة العيّنة.", "neutral",
     [cue("don't", "approve", "don't have to ≠ mustn't", tone="good",
          term=True)]),
    ("fouad", "Then you will have everything this afternoon.",
     "إذاً ستصلكم كل الأوراق بعد ظهر اليوم.", "warm",
     [cue("everything", "match_docs", "all five, today", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[2], number="Listening 1 · Audio 1",
    mode="phone",
    title="What do you need from us?",
    titleAr="ماذا تحتاجون منا؟",
    setting="a telephone call · Delta Packaging in Homs and the import desk "
            "in Damascus",
    settingAr="مكالمة هاتفية · دلتا للتغليف في حمص ومكتب الاستيراد في دمشق",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Why Rami says “not yet” to a first order",
          "لماذا يقول رامي «ليس بعد» للطلبية الأولى", "freeze"),
         ("The papers he asks for, one by one",
          "الأوراق التي يطلبها، واحدة واحدة", "three_docs"),
         ("The one thing Delta does NOT have to send",
          "الشيء الوحيد الذي لا يلزم دلتا إرساله", "approve"),
         ("The single question he will ask the reference",
          "السؤال الوحيد الذي سيطرحه على المرجع", "due_date")],
        "A good bag at a good price, and the answer is still no — because "
        "four pieces of paper are missing.",
        "كيس جيد بسعر جيد، ومع ذلك الجواب لا — لأن أربع أوراق ناقصة."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a sample", "one of something, sent so you can see it", "عيّنة",
          "قطعة تُرسل كي تراها", "crate"),
         ("a certificate", "a paper that shows goods meet a standard",
          "شهادة", "ورقة تثبت أن البضاعة تطابق المواصفة", "stamp_ok"),
         ("a lead time", "the days between the order and the delivery",
          "مدة التوريد", "الأيام بين الطلب والتسليم", "clock_fast"),
         ("a reference", "another customer who will talk about them",
          "مرجع", "زبون آخر يتحدث عنهم", "role_card"),
         ("optional", "you may do it, but you do not have to", "اختياري",
          "يمكنك فعله لكنك غير مضطر", "approve")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "You have to send the certificate. You don't have to send a price "
        "list. Those two sentences are not degrees of the same thing — one "
        "is a rule and the other is a free choice.",
        "عليك إرسال الشهادة. ولست مضطراً لإرسال قائمة الأسعار. الجملتان ليستا "
        "درجتين من شيء واحد: الأولى قاعدة والثانية خيار حر.",
        "split"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What did Delta send last week, and what did Rami think of it?",
          "ماذا أرسلت دلتا الأسبوع الماضي، وما رأي رامي فيه؟"),
         ("Which paper does Rami call “not optional”?",
          "أي ورقة يصفها رامي بأنها «ليست اختيارية»؟"),
         ("What is Delta's lead time, and why must it be in writing?",
          "ما مدة التوريد لدى دلتا، ولماذا يجب أن تكون كتابةً؟"),
         ("What one question will Rami ask the reference?",
          "ما السؤال الوحيد الذي سيطرحه رامي على المرجع؟"),
         ("What does Delta NOT have to send, and why not?",
          "ما الذي لا يلزم دلتا إرساله، ولماذا؟")]),
    discussion=common.talk(
        "Rami says a number in a telephone call is not a number. Is that "
        "fair to a supplier who is telling the truth?",
        "يقول رامي إن الرقم في مكالمة هاتفية ليس رقماً. هل هذا منصف لمورّد "
        "يقول الحقيقة؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u2a1")
