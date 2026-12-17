#!/usr/bin/env python3
"""Basic-B1 edition of Unit 10, Text 2 — "The partner we only called to sell"."""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "simplify"))
import derive as _derive  # noqa: E402

PREVIEW = [
    ("You have a good partner. This year you were busy.",
     "لديك شريك جيد. وهذا العام كنت مشغولاً."),
    ("You only wrote to them when you had something to sell.",
     "ولم تكتب له إلا حين كان لديك شيء تبيعه."),
    ("What does that feel like from their side?",
     "كيف يبدو ذلك من جهته؟"),
]
TEASER = ("A partner is someone you would still call if you had nothing to sell. Especially then.",
          "الشريك هو من تتصل به حتى لو لم يكن لديك شيء تبيعه. وخاصةً حينها.")

VOCAB_DEF = {
    "a pattern": ("something that keeps happening in the same way",
                  "شيء يتكرّر بالطريقة نفسها"),
}

PARAS = [
    ("A steady partner", "شريكٌ مستقر", [
        ("Gulf Star Trading was a steady partner for two years. The first trial order grew into regular business. Mr. Mansour paid on time and rarely complained.",
         "كانت غلف ستار للتجارة شريكاً مستقراً سنتين. ونمت الطلبية التجريبية الأولى إلى عمل منتظم. وكان السيد منصور يدفع في وقته ونادراً ما يشتكي."),
    ]),
    ("Eleven selling emails", "أحد عشر بريد بيع", [
        ("In the third year, Al-Hasan was busy. The relationship changed quietly. Now every email from Damascus was about a sale.",
         "في السنة الثالثة، كان الحسن مشغولاً. وتغيّرت العلاقة بهدوء. فصار كل بريد من دمشق عن بيع."),
        ("A new product. A price increase. An order to finish the quarter. Useful emails, all of them. And all of them asked for something.",
         "منتج جديد. زيادة سعر. طلبية لإنهاء الربع. رسائل مفيدة، كلها. وكلها تطلب شيئاً."),
        ("Rami did not see the pattern. Then Mr. Mansour said it gently, at the end of another call. \"Rami, in eight months you wrote to me eleven times. Every message wanted my money. Not one asked about my business.\"",
         "لم يرَ رامي النمط. ثم قاله السيد منصور بلطف، في نهاية مكالمة أخرى. \"رامي، في ثمانية أشهر كتبت لي إحدى عشرة مرة. كل رسالة أرادت مالي. ولا واحدة سألت عن عملي.\""),
    ]),
    ("A call with nothing to sell", "مكالمة بلا شيء للبيع", [
        ("Rami looked through the folder that evening. Mr. Mansour was right. The count was worse than he thought.",
         "راجع رامي الملف ذلك المساء. كان السيد منصور محقاً. وكان العدد أسوأ مما ظنّ."),
        ("The repair was not a discount or a gift. It was a diary entry. Once a month Rami telephoned Mr. Mansour with nothing to sell. He asked one real question. How is business, and is anything coming that we should prepare for?",
         "لم يكن العلاج حسماً ولا هدية. كان موعداً في المفكّرة. مرة في الشهر يهاتف رامي السيد منصور بلا شيء يبيعه. ويسأل سؤالاً حقيقياً واحداً. كيف العمل، وهل هناك شيء قادم ينبغي أن نستعدّ له؟"),
        ("The first call was a little awkward. A call with nothing to sell felt strange to both men. The third call was the most valuable conversation of the quarter.",
         "كانت المكالمة الأولى محرجة قليلاً. فمكالمة بلا شيء للبيع بدت غريبة للرجلين. وكانت المكالمة الثالثة أثمن حديث في ذلك الربع."),
    ]),
    ("The tip inside the relationship", "المعلومة داخل العلاقة", [
        ("Mr. Mansour mentioned something small. A large Gulf retailer was going to ask for a new product. Al-Hasan did not make it yet, but it could make it easily.",
         "ذكر السيد منصور أمراً صغيراً. متجر تجزئة خليجي كبير سيطلب منتجاً جديداً. والحسن لا يصنعه بعد، لكنه يستطيع صنعه بسهولة."),
        ("That tip became a new product line the next year. The news was sitting inside the relationship all the time. Eleven selling emails never opened it.",
         "صارت تلك المعلومة خط إنتاج جديداً في العام التالي. كان الخبر جالساً داخل العلاقة طوال الوقت. وأحد عشر بريد بيع لم تفتحه أبداً."),
        ("\"A partner is not a customer you bill,\" Rami wrote in his notebook. \"A partner is someone you would still call if you had nothing to sell. Especially then.\"",
         "كتب رامي في دفتره: \"الشريك ليس زبوناً ترسل له فاتورة. الشريك هو من تتصل به حتى لو لم يكن لديك شيء تبيعه. وخاصةً حينها.\""),
    ]),
]

TAKEAWAY = ("If every message asks for money, you have a customer, not a partner. Telephone once a month with nothing to sell. That is where the real news is.",
            "إن كانت كل رسالة تطلب مالاً، فلديك زبون لا شريك. هاتفه مرة في الشهر بلا شيء تبيعه. فهناك يكون الخبر الحقيقي.")

DISCUSSION = ("Rami's fix was a monthly call with nothing to sell. Some managers would say that wastes a busy hour. Is time on a partner with no sale a cost or an investment? How would you measure it?",
              "كان علاج رامي مكالمة شهرية بلا شيء للبيع. وسيقول بعض المديرين إن ذلك يضيّع ساعة مشغولة. فهل الوقت مع شريك بلا بيع تكلفة أم استثمار؟ وكيف تقيسه؟")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--scale", type=float, default=0.64)
    a = ap.parse_args()
    print("[b1]", _derive.derive(
        "u10text2", a.scale, preview=PREVIEW, teaser=TEASER,
        vocab_def=VOCAB_DEF, paras=PARAS,
        takeaway=TAKEAWAY, discussion=DISCUSSION))
    for p in _derive.verify("u10text2"):
        print("  !!", p)
