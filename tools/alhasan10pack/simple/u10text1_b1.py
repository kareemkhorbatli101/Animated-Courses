#!/usr/bin/env python3
"""Basic-B1 edition of Unit 10, Text 1 — "Price is not the issue"."""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "simplify"))
import derive as _derive  # noqa: E402

PREVIEW = [
    ("For six weeks there is not enough cement in the region. Buyers will pay almost anything.",
     "ستة أسابيع والإسمنت لا يكفي في المنطقة. والمشترون سيدفعون أي شيء تقريباً."),
    ("A new customer says it openly: price is not the issue.",
     "زبون جديد يقولها صراحةً: السعر ليس المشكلة."),
    ("What do you charge him?",
     "فكم تطلب منه؟"),
]
TEASER = ("Every buyer we quote this month will remember our number for ten years.",
          "كل مشترٍ نسعّر له هذا الشهر سيتذكّر رقمنا عشر سنوات.")

VOCAB_DEF = {
    "a shortage": ("a time when there is not enough of something to buy",
                   "وقت لا يكفي فيه شيء للشراء"),
    "what the market will bear": ("the highest price buyers will agree to pay",
                                  "أعلى سعر يوافق المشترون على دفعه"),
    "a windfall": ("a big profit that comes from luck, not from work",
                   "ربح كبير يأتي من الحظّ لا من العمل"),
}

PARAS = [
    ("The shortage", "الشُّحّ", [
        ("In May, two cement plants in the region stopped for repairs. They stopped in the same week. For about six weeks there was not enough cement for everybody.",
         "في أيار، توقّف مصنعا إسمنت في المنطقة للإصلاح. توقّفا في الأسبوع نفسه. ونحو ستة أسابيع لم يكن الإسمنت يكفي الجميع."),
        ("A construction company asked for eight hundred tonnes, urgently. It was a new customer. It never bought from Al-Hasan before. Their purchasing director said the sentence every seller wants to hear: \"Price is not the issue.\"",
         "طلبت شركة بناء ثمانمئة طن، بشكل عاجل. كانت زبوناً جديداً. ولم تشترِ من الحسن من قبل. قال مدير مشترياتها الجملة التي يريد كل بائع سماعها: \"السعر ليس المشكلة.\""),
    ]),
    ("The tempting sum", "الحساب المغري", [
        ("Around the table, the numbers looked very good. At that month's prices, this one order could earn as much as a normal quarter.",
         "حول الطاولة، بدت الأرقام جيدة جداً. فبأسعار ذلك الشهر، قد تكسب هذه الطلبية وحدها بقدر ربع عادي كامل."),
        ("The shortage was real. The customer's hurry was real. And charging the market price is not dishonest.",
         "كان الشحّ حقيقياً. وكانت عجلة الزبون حقيقية. وطلب سعر السوق ليس أمراً غير شريف."),
        ("Mr. Tarek asked one question before anyone named a number. \"What do we want from this buyer in three years?\"",
         "سأل السيد طارق سؤالاً واحداً قبل أن يذكر أحد رقماً. \"ماذا نريد من هذا المشتري بعد ثلاث سنوات؟\""),
    ]),
    ("The standard price", "السعر المعتاد", [
        ("The quotation went out at Al-Hasan's standard price list. It carried three short sentences. The market is difficult this month. This is our normal price. It will still be our normal price when the market is calm again.",
         "خرج عرض السعر بقائمة أسعار الحسن المعتادة. وحمل ثلاث جمل قصيرة. السوق صعب هذا الشهر. هذا سعرنا العادي. وسيبقى سعرنا العادي حين يهدأ السوق."),
        ("The purchasing director telephoned the same day. He wanted to confirm the order. He also wanted to check that the price was not a mistake. All that week, companies he knew for years quoted him double.",
         "هاتف مدير المشتريات في اليوم نفسه. أراد أن يؤكّد الطلبية. وأراد أيضاً أن يتأكّد أن السعر ليس خطأً. فطوال ذلك الأسبوع، سعّرت له شركات يعرفها منذ سنوات الضعف."),
    ]),
    ("The number they remember", "الرقم الذي يتذكّرونه", [
        ("The shortage ended in July. In September the same company came back to Al-Hasan. This time it was not one urgent order. It was a standing contract.",
         "انتهى الشحّ في تموز. وفي أيلول عادت الشركة نفسها إلى الحسن. ولم تكن هذه المرة طلبية عاجلة واحدة. كانت عقداً دائماً."),
        ("The purchasing director wrote his reason down. Lina pinned the line to the wall of the finance office. \"We learned your prices when you could have charged us anything. Now we know what they will be forever.\"",
         "كتب مدير المشتريات سببه. وعلّقت لينا السطر على جدار مكتب المالية. \"عرفنا أسعاركم حين كان بإمكانكم أن تطلبوا منا أي شيء. والآن نعرف ماذا ستكون دائماً.\""),
        ("\"The shortage was a test,\" Mr. Tarek told the team. \"Not of the market. Of us. Every buyer we quoted that month will remember the number for ten years.\"",
         "قال السيد طارق للفريق: \"كان الشحّ اختباراً. لا للسوق. بل لنا. كل مشترٍ سعّرنا له ذلك الشهر سيتذكّر الرقم عشر سنوات.\""),
    ]),
]

QUESTIONS = {
    2: ("Why was the temptation real, and why was a high price not dishonest?",
        "لماذا كان الإغراء حقيقياً، ولماذا لم يكن السعر المرتفع أمراً غير شريف؟"),
}

TAKEAWAY = ("A windfall gives you one quarter of profit. A customer who trusts your prices gives you ten years. Charge the normal price.",
            "الربح المفاجئ يعطيك ربعاً واحداً من الأرباح. والزبون الذي يثق بأسعارك يعطيك عشر سنوات. اطلب السعر العادي.")

DISCUSSION = ("A high price in a shortage is legal and common. Many people say it is fair, because the goods are few. Mr. Tarek still said no. Was that good ethics, good business, or both? What price would you charge?",
              "السعر المرتفع وقت الشحّ قانوني وشائع. ويقول كثيرون إنه عادل، لأن البضاعة قليلة. ومع ذلك رفض السيد طارق. هل كان ذلك أخلاقاً حسنة، أم عملاً ذكياً، أم الاثنين؟ وما السعر الذي كنت ستطلبه؟")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--scale", type=float, default=0.64)
    a = ap.parse_args()
    print("[b1]", _derive.derive(
        "u10text1", a.scale, preview=PREVIEW, teaser=TEASER,
        vocab_def=VOCAB_DEF, paras=PARAS, questions=QUESTIONS,
        takeaway=TAKEAWAY, discussion=DISCUSSION))
    for p in _derive.verify("u10text1"):
        print("  !!", p)
