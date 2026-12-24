# -*- coding: utf-8 -*-
"""Companion Unit 7, Listening 3 — Audio 3: Ms. Maya explains the read-back."""
import common
from common import cue

MAYA = {"voice": common.CAST["maya"]["voice"], "rate": common.RATE,
        "look": common.CAST["maya"]["look"]}

P = common.paras([
    ("Before he leaves", "قبل أن يغادر", "damascus", [
        ("Read it back before he leaves the shop.",
         "اقرأ ما سجّلت قبل أن يغادر المتجر.",
         [cue("back", "log_list", "read it back, in the shop", tone="key")]),
    ]),
    ("Three things, in one order", "ثلاثة أمور بترتيب واحد", "damascus", [
        ("Size, quantity, date, in that order, out loud.",
         "القياس والكمية والتاريخ، بهذا الترتيب، بصوت مسموع.",
         [cue("order", "agenda", "size · quantity · date", tone="key")]),
    ]),
    ("Do not ask. Read.", "لا تسأل. اقرأ.", "damascus", [
        ("Do not ask him if it is right. Just read it, and watch his face.",
         "لا تسأله إن كان صحيحاً. اقرأه فحسب، وراقب وجهه.",
         [cue("watch", "inspect", "read it · watch his face", tone="key")]),
        ("If he nods at all three, you are finished.",
         "إن أومأ للثلاثة جميعاً فقد انتهيت.",
         [cue("nods", "approve", "three nods = finished", tone="good")]),
        ("If he corrects one, it was never finished.",
         "وإن صحّح واحداً فلم تكن قد انتهيت أصلاً.",
         [cue("corrects", "variance", "one correction = not finished",
              tone="bad")]),
    ]),
    ("What it costs", "ما كلفته", "damascus", [
        ("It takes thirty seconds. The lorry takes a whole day.",
         "يستغرق ثلاثين ثانية. أما الشاحنة فتستغرق يوماً كاملاً.",
         [cue("seconds", "clock_fast", "30 seconds vs a whole day",
              tone="key")]),
    ]),
])

LESSON = common.monologue(
    unit=common.UNIT[7], number="Listening 3 · Audio 3",
    narrator=MAYA,
    title="Ms. Maya explains the read-back",
    titleAr="السيدة مايا تشرح إعادة القراءة",
    setting="the shop counter · the smallest habit in the unit, and the "
            "most valuable",
    settingAr="شباك المتجر · أصغر عادة في الوحدة وأثمنها",
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("When to do it",
          "متى تفعلها", "shop"),
         ("The three details, and their order",
          "التفاصيل الثلاثة وترتيبها", "agenda"),
         ("Why you must not ask if it is right",
          "لماذا يجب ألا تسأل إن كان صحيحاً", "inspect"),
         ("What thirty seconds buys you",
          "ماذا تشتري لك ثلاثون ثانية", "clock_fast")],
        "The difference between reading an order back and asking whether it "
        "is right is the difference between finding a mistake and being "
        "told there isn't one.",
        "الفرق بين قراءة الطلبية والسؤال إن كانت صحيحة هو الفرق بين اكتشاف "
        "خطأ وأن يُقال لك إنه لا خطأ."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a read-back", "repeating an order out loud to check it",
          "إعادة قراءة", "تكرار الطلبية بصوت عالٍ للتحقق", "log_list"),
         ("a detail", "one small, exact piece of information", "تفصيل",
          "معلومة صغيرة دقيقة", "ref_line"),
         ("to correct", "to change something that was wrong", "يصحح",
          "يغيّر ما كان خاطئاً", "no_edit"),
         ("to nod", "to move your head to mean yes", "يومئ",
          "يحرك رأسه بمعنى نعم", "approve"),
         ("out loud", "so that other people can hear", "بصوت مسموع",
          "بحيث يسمعه الآخرون", "broadcast")]),
    paragraphs=P,
    takeaway=common.takeaway(
        "Do not ask whether the order is right — people say yes to that "
        "without listening. Read the three details out loud instead, and "
        "let the customer hear his own mistake.",
        "لا تسأل إن كانت الطلبية صحيحة، فالناس يقولون نعم دون أن يسمعوا. "
        "اقرأ التفاصيل الثلاثة بصوت مسموع، ودع الزبون يسمع خطأه بنفسه.",
        "log_list"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("When must the read-back happen?",
          "متى يجب أن تجري إعادة القراءة؟"),
         ("Which three details, and in what order?",
          "أي ثلاثة تفاصيل وبأي ترتيب؟"),
         ("Why must you not ask whether it is right?",
          "لماذا يجب ألا تسأل إن كان صحيحاً؟"),
         ("How do you know you have finished?",
          "كيف تعرف أنك انتهيت؟"),
         ("How long does it take, and what does it save?",
          "كم يستغرق، وماذا يوفّر؟")]),
    discussion=common.talk(
        "Ms. Maya says to watch his face, not to wait for an answer. What "
        "does a face tell you that a yes does not?",
        "تقول السيدة مايا راقب وجهه ولا تنتظر جواباً. فماذا يخبرك الوجه ولا "
        "تخبرك به كلمة نعم؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u7a3")
