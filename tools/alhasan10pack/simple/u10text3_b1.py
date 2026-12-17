#!/usr/bin/env python3
"""Basic-B1 edition of Unit 10, Text 3 — "One job twice, one job never"."""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "simplify"))
import derive as _derive  # noqa: E402

PREVIEW = [
    ("A team of six runs a big project. Two jobs have two people each.",
     "فريق من ستة يدير مشروعاً كبيراً. وعملان لكل منهما شخصان."),
    ("Nobody does two other jobs. And everybody is busy.",
     "ولا أحد يقوم بعملين آخرين. والجميع مشغول."),
    ("What is wrong?",
     "ما الخطأ؟"),
]
TEASER = ("Busy is not the same as covered. Six busy people can still leave a job on the floor.",
          "المشغول ليس كالمغطّى. ستة أشخاص مشغولين قد يتركون عملاً على الأرض.")

VOCAB_DEF = {}

# The rewrite says "ran every quarter" instead of "was now a quarterly
# machine", so the chapter's first cue fires on "quarter".
CUE_FIXES = [(0, 0, 0, "quarter")]

PARAS = [
    ("The quarterly machine", "آلة الربع", [
        ("The partnership with NorthBridge ran every quarter in the same five steps. Deliver, invoice, confirm payment, review, repeat. Six people kept it running, and all six were busy.",
         "كانت الشراكة مع نورث بريدج تسير كل ربع بالخطوات الخمس نفسها. التسليم، الفوترة، تأكيد الدفع، المراجعة، ثم الإعادة. ستة أشخاص يبقونها تعمل، وكان الستة جميعاً مشغولين."),
    ]),
    ("Two small failures", "إخفاقان صغيران", [
        ("In the second quarter, two small things went wrong in the same week. Together they told a story.",
         "في الربع الثاني، أخفق أمران صغيران في الأسبوع نفسه. ومعاً رويا حكاية."),
        ("First, NorthBridge got two identical payment reminders for the same invoice. One came from Huda. One came from Karim. Neither of them knew about the other.",
         "أولاً، وصل نورث بريدج تذكيران متطابقان بالدفع للفاتورة نفسها. واحد من هدى. وواحد من كريم. ولم يعرف أي منهما بالآخر."),
        ("Second, nobody sent the quarterly shipping summary at all. Lina assumed Fadi owned it. Fadi assumed Rami owned it. Rami assumed Lina owned it.",
         "وثانياً، لم يرسل أحد ملخّص الشحن الربعي إطلاقاً. ظنّت لينا أنه من مهام فادي. وظنّ فادي أنه من مهام رامي. وظنّ رامي أنه من مهام لينا."),
    ]),
    ("The same root", "الجذر نفسه", [
        ("So two people did one job. Nobody did the other job. Both problems had the same root. Nobody ever wrote the roles down.",
         "إذاً قام شخصان بعمل واحد. ولم يقم أحد بالعمل الآخر. وللمشكلتين الجذر نفسه. لم يكتب أحد الأدوار قط."),
        ("Everyone knew their work. But nobody agreed the edges of it.",
         "كان كل واحد يعرف عمله. لكن لم يتّفق أحد على حدوده."),
    ]),
    ("The role card", "بطاقة الأدوار", [
        ("Lina fixed it in an hour with one page. She called it the role card. Down one side, every task that comes back every quarter. Beside each task, one name. Not a department. A name.",
         "أصلحتها لينا في ساعة بصفحة واحدة. وسمّتها بطاقة الأدوار. على جانب منها، كل مهمة تعود في كل ربع. وبجانب كل مهمة، اسم واحد. لا قسم. بل اسم."),
        ("At the bottom were the tasks nobody claimed before. Now they had names too. Lina read the role card aloud at the next meeting. Each person confirmed their own lines. It took four minutes.",
         "وفي الأسفل كانت المهام التي لم يطالب بها أحد من قبل. والآن صار لها أسماء أيضاً. قرأت لينا بطاقة الأدوار بصوت عالٍ في الاجتماع التالي. وأكّد كل شخص سطوره. استغرق ذلك أربع دقائق."),
        ("Nobody sent the reminder twice again. Nobody missed the shipping summary again. \"Busy is not the same as covered,\" Lina said. \"Six busy people can still leave a job on the floor, if no name is on it.\"",
         "لم يرسل أحد التذكير مرتين بعدها. ولم يفت أحداً ملخّص الشحن بعدها. قالت لينا: \"المشغول ليس كالمغطّى. ستة أشخاص مشغولين قد يتركون عملاً على الأرض، إن لم يكن عليه اسم.\""),
    ]),
]

TAKEAWAY = ("A task with no name belongs to nobody, however busy the team is. List every job that comes back. Put one name beside each. Read it aloud until everyone confirms their own lines.",
            "المهمة بلا اسم لا تخصّ أحداً، مهما كان الفريق مشغولاً. اكتب كل عمل يعود. وضع اسماً واحداً بجانب كل عمل. واقرأها بصوت عالٍ حتى يؤكّد كل واحد سطوره.")

DISCUSSION = ("Lina wants one name for each task, never a department. But one name can feel like blame waiting to happen. How do you give a task a clear owner without making that person afraid?",
              "تريد لينا اسماً واحداً لكل مهمة، لا قسماً أبداً. لكن الاسم الواحد قد يبدو لوماً ينتظر أن يقع. فكيف تمنح المهمة مالكاً واضحاً دون أن تجعله خائفاً؟")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--scale", type=float, default=0.64)
    a = ap.parse_args()
    print("[b1]", _derive.derive(
        "u10text3", a.scale, preview=PREVIEW, teaser=TEASER,
        vocab_def=VOCAB_DEF, paras=PARAS, cue_fixes=CUE_FIXES,
        takeaway=TAKEAWAY, discussion=DISCUSSION))
    for p in _derive.verify("u10text3"):
        print("  !!", p)
