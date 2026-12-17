#!/usr/bin/env python3
"""Basic-B1 edition of Unit 9, Text 4 — "The fast fix that cost a week"."""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "simplify"))
import derive as _derive  # noqa: E402

PREVIEW = [
    ("A customer is short of a hundred bags. You can send another lorry this afternoon.",
     "ينقص الزبون مئة كيس. يمكنك إرسال شاحنة أخرى بعد ظهر اليوم."),
    ("Everyone wants speed, and the loading has already started.",
     "الجميع يريد السرعة، والتحميل بدأ بالفعل."),
    ("What does a ten-minute check cost you?",
     "كم يكلّفك فحص من عشر دقائق؟"),
]
TEASER = ("The fast fix was right. It only needed ten minutes to learn what we were moving, and whose it was.",
          "كان الإصلاح السريع صحيحاً. لم يحتج إلا عشر دقائق لمعرفة ما ننقله، ولمن هو.")

VOCAB_DEF = {}

PARAS = [
    ("A good plan, quickly", "خطة جيدة، بسرعة", [
        ("Alten IL received nine hundred bags, not a thousand. Ms. Maya telephoned at ten in the morning.",
         "استلمت ألتِن تسعمئة كيس، لا ألفاً. اتصلت السيدة مايا في العاشرة صباحاً."),
        ("By half past ten the Damascus office had a plan. They would load a hundred bags onto the afternoon lorry, and the shortage would be gone by evening.",
         "بحلول العاشرة والنصف كان لدى مكتب دمشق خطة. سيحمّلون مئة كيس على شاحنة بعد الظهر، وينتهي النقص بحلول المساء."),
        ("It was a good plan, and everybody liked it. Rami approved it in a minute. The warehouse started loading.",
         "كانت خطة جيدة، وأعجبت الجميع. وافق عليها رامي في دقيقة. وبدأ المستودع التحميل."),
    ]),
    ("Ten minutes, please", "عشر دقائق، من فضلكم", [
        ("Huda asked for ten minutes before the lorry left. She wanted to know one thing. Why were there nine hundred bags and not a thousand? She did not want to blame anybody. She only wanted to know.",
         "طلبت هدى عشر دقائق قبل أن تغادر الشاحنة. أرادت أن تعرف شيئاً واحداً. لماذا كانت الأكياس تسعمئة لا ألفاً؟ لم تُرد أن تلوم أحداً. أرادت أن تعرف فقط."),
        ("Nobody was pleased about the delay, but she got her ten minutes.",
         "لم يكن أحد مسروراً بالتأخير، لكنها حصلت على عشر دقائقها."),
    ]),
    ("Under another label", "تحت بطاقة أخرى", [
        ("What she found changed the afternoon. The packing list said a thousand. The warehouse record said a thousand. But somebody counted the pallets by eye, in a hurry, during a shift change.",
         "ما وجدته غيّر ذلك اليوم بعد الظهر. قائمة التعبئة تقول ألفاً. وسجل المستودع يقول ألفاً. لكن أحدهم عدّ المنصّات بالعين، على عجل، أثناء تبديل الورديات."),
        ("Nobody loaded the hundred missing bags. They were still in the Aleppo warehouse, under a different order's label.",
         "لم يحمّل أحد الأكياس المئة المفقودة. كانت لا تزال في مستودع حلب، تحت بطاقة طلبية أخرى."),
        ("That label was important. Those hundred bags were already promised to Gulf Star. Gulf Star's lorry was coming on Saturday.",
         "كانت تلك البطاقة مهمة. فتلك الأكياس المئة كانت موعودة بالفعل لغلف ستار. وشاحنة غلف ستار قادمة يوم السبت."),
        ("What if the afternoon lorry took those bags? Alten IL's problem would end, and Gulf Star would get a new one. And nobody would know until Saturday.",
         "ماذا لو أخذت شاحنة بعد الظهر تلك الأكياس؟ ستنتهي مشكلة ألتِن، وتحصل غلف ستار على مشكلة جديدة. ولن يعرف أحد حتى يوم السبت."),
    ]),
    ("Ten cheap minutes", "عشر دقائق رخيصة", [
        ("Instead, the plant took a hundred bags from new production. The office supplied Alten IL by evening, as planned. And Gulf Star never knew there was a question.",
         "بدلاً من ذلك، أخذ المصنع مئة كيس من الإنتاج الجديد. وزوّد المكتب ألتِن بحلول المساء، كما هو مخطط. ولم تعرف غلف ستار أبداً أن سؤالاً قد طُرح."),
        ("\"The fast fix was right,\" Rami told the team later. \"It only needed ten minutes to learn what we were moving, and whose it was.\"",
         "قال رامي للفريق لاحقاً: \"كان الإصلاح السريع صحيحاً. لم يحتج إلا عشر دقائق لمعرفة ما ننقله، ولمن هو.\""),
    ]),
]

# "created" left the line when the third conditional was rewritten as a
# question; the same cue now fires on "new".
CUE_FIXES = [(2, 3, 0, "new")]

TAKEAWAY = ("Speed is usually right. But before you move stock to help one customer, check whose stock it is. If you do not check, you only move the problem to a later day.",
            "السرعة صحيحة في الغالب. لكن قبل أن تنقل بضاعة لمساعدة زبون، تحقّق لمن هذه البضاعة. إن لم تتحقّق، فأنت تنقل المشكلة إلى يوم لاحق فقط.")

DISCUSSION = ("Huda almost did not get her ten minutes, because everybody wanted speed. In your work, who can slow down a fix that everyone has already agreed? Should anybody be able to?",
              "كادت هدى ألّا تحصل على عشر دقائقها، لأن الجميع أراد السرعة. في عملك، من يستطيع أن يبطّئ إصلاحاً وافق عليه الجميع؟ وهل ينبغي أن يستطيع أحد ذلك؟")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--scale", type=float, default=0.64)
    a = ap.parse_args()
    print("[b1]", _derive.derive(
        "u9text4", a.scale, preview=PREVIEW, teaser=TEASER,
        vocab_def=VOCAB_DEF, paras=PARAS, cue_fixes=CUE_FIXES,
        takeaway=TAKEAWAY, discussion=DISCUSSION))
    for p in _derive.verify("u9text4"):
        print("  !!", p)
