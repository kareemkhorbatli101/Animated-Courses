# -*- coding: utf-8 -*-
"""Companion Unit 5, Listening 3 — Audio 3: Mr. Samir explains the stamp."""
import common
from common import cue

SAMIR = {"voice": common.CAST["samir"]["voice"], "rate": common.RATE,
         "look": common.CAST["samir"]["look"]}

P = common.paras([
    ("Two different things", "شيئان مختلفان", "damascus", [
        ("A signature is a person. A stamp is a company.",
         "التوقيع شخص. والختم شركة.",
         [cue("stamp", "stamp_ok", "signature = person · stamp = company",
              tone="key", term=True)]),
    ]),
    ("Why the gate cannot decide", "لماذا لا تقرر البوابة", "port", [
        ("At the gate, nobody is allowed to decide whether a person speaks "
         "for a company.",
         "عند البوابة، لا يُسمح لأحد أن يقرر هل يتكلم شخص باسم شركة.",
         [cue("allowed", "no_name", "nobody decides at the gate",
              tone="key")]),
        ("The stamp is checked, and that is all.",
         "يُفحص الختم، وهذا كل شيء.",
         [cue("checked", "inspect", "the stamp is checked")]),
    ]),
    ("What happens without it", "ماذا يحدث بدونه", "port", [
        ("If it is not there, the file is held.",
         "إن لم يكن موجوداً، يُحجز الملف.",
         [cue("held", "freeze", "no stamp → file held", tone="bad")]),
        ("You will not be telephoned about it. You will find out when the "
         "container does not move.",
         "ولن يتصل بك أحد بشأنه. ستعرف حين لا تتحرك الحاوية.",
         [cue("telephoned", "phone_off", "nobody telephones", tone="bad")]),
    ]),
    ("The rule", "القاعدة", "damascus", [
        ("So check it before it leaves the office.",
         "لذلك افحصه قبل أن تغادر الورقة المكتب.",
         [cue("before", "approve", "check before it leaves", tone="good")]),
    ]),
])

LESSON = common.monologue(
    unit=common.UNIT[5], number="Listening 3 · Audio 3",
    narrator=SAMIR,
    title="Mr. Samir explains the stamp",
    titleAr="السيد سمير يشرح الختم",
    setting="the Komosh office · why a signature is not enough at a gate",
    settingAr="مكتب كوموش · لماذا لا يكفي التوقيع عند البوابة",
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("The difference between a signature and a stamp",
          "الفرق بين التوقيع والختم", "stamp_ok"),
         ("What nobody at the gate is allowed to do",
          "ما لا يُسمح لأحد عند البوابة بفعله", "no_name"),
         ("What happens when the stamp is missing",
          "ماذا يحدث حين يغيب الختم", "freeze"),
         ("How you will find out",
          "كيف ستكتشف الأمر", "phone_off")],
        "Nobody will telephone to tell you the stamp is missing. You find "
        "out because a container does not move.",
        "لن يتصل بك أحد ليخبرك أن الختم ناقص. ستعرف لأن حاوية لم تتحرك."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a signature", "a name written by one person", "توقيع",
          "اسم يكتبه شخص واحد", "handwritten"),
         ("a stamp", "the mark of a company on a paper", "ختم",
          "علامة الشركة على الورقة", "stamp_ok"),
         ("to be held", "to be kept and not allowed through", "يُحجز",
          "يُبقى ولا يُسمح بمروره", "freeze"),
         ("a file", "all the papers of one consignment", "ملف",
          "كل أوراق إرسالية واحدة", "three_docs"),
         ("to authorise", "to give official permission", "يفوّض",
          "يمنح إذناً رسمياً", "approve")]),
    paragraphs=P,
    takeaway=common.takeaway(
        "A gate cannot judge people, so it judges marks. Check the stamp "
        "while the paper is still on your desk, because afterwards nobody "
        "will tell you.",
        "البوابة لا تستطيع الحكم على الأشخاص، فتحكم على العلامات. افحص الختم "
        "والورقة ما زالت على مكتبك، فبعد ذلك لن يخبرك أحد.",
        "stamp_ok"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What is the difference between a signature and a stamp?",
          "ما الفرق بين التوقيع والختم؟"),
         ("What is nobody at the gate allowed to decide?",
          "ما الذي لا يُسمح لأحد عند البوابة أن يقرره؟"),
         ("What happens if the stamp is not there?",
          "ماذا يحدث إن لم يكن الختم موجوداً؟"),
         ("How will you find out that it is missing?",
          "كيف ستعرف أنه ناقص؟"),
         ("What does Mr. Samir tell the clerk to do?",
          "ماذا يطلب السيد سمير من الموظف أن يفعل؟")]),
    discussion=common.talk(
        "A rule that nobody will warn you about is a rule you must check "
        "yourself. What else at your work is like that?",
        "القاعدة التي لا ينبّهك إليها أحد هي قاعدة عليك فحصها بنفسك. ما الذي "
        "يشبه ذلك في عملك؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u5a3")
