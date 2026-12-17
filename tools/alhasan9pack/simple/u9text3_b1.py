#!/usr/bin/env python3
"""Basic-B1 edition of Unit 9, Text 3 — "The third time is not bad luck"."""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "simplify"))
import derive as _derive  # noqa: E402

PREVIEW = [
    ("The same document goes missing on three shipments, one after the other.",
     "الوثيقة نفسها تضيع في ثلاث شحنات، واحدة تلو الأخرى."),
    ("Each time, somebody fixes it in one afternoon.",
     "في كل مرة، يحلّها أحدهم في فترة بعد الظهر."),
    ("Is that good service, or a warning?",
     "هل هذه خدمة جيدة، أم إنذار؟"),
]
TEASER = ("A problem fixed three times is not three problems. It is one problem, three times.",
          "مشكلة تُحلّ ثلاث مرات ليست ثلاث مشكلات. إنها مشكلة واحدة، ثلاث مرات.")

VOCAB_DEF = {
    "a certificate of origin": ("a document that shows where goods were made",
                               "وثيقة تبيّن أين صُنعت البضاعة"),
    "the root cause": ("the real reason why a problem comes back again and again",
                       "السبب الحقيقي لعودة المشكلة مرة بعد مرة"),
}

PARAS = [
    ("Three afternoons", "ثلاث فترات بعد الظهر", [
        ("In February, Shanghai customs stopped a shipment to NorthBridge. The certificate of origin was missing.",
         "في شباط، أوقفت جمارك شنغهاي شحنة إلى نورث بريدج. كانت شهادة المنشأ مفقودة."),
        ("Huda found a copy and emailed it. Customs released the container the same afternoon. Everyone was happy with the quick work.",
         "وجدت هدى نسخة وأرسلتها بالبريد الإلكتروني. أفرجت الجمارك عن الحاوية في اليوم نفسه بعد الظهر. وسُرّ الجميع بسرعة العمل."),
        ("In April, the same thing happened. The same certificate, the same customs office, the same quick rescue. In June it happened a third time.",
         "في نيسان، حدث الأمر نفسه. الشهادة نفسها، ومكتب الجمارك نفسه، والإنقاذ السريع نفسه. وفي حزيران حدث للمرة الثالثة."),
    ]),
    ("A different question", "سؤال مختلف", [
        ("This time Karim did not thank anyone. He asked a different question. Not \"who can fix it today?\" but \"why does this keep happening?\"",
         "هذه المرة لم يشكر كريم أحداً. طرح سؤالاً مختلفاً. ليس \"من يستطيع إصلاحها اليوم؟\" بل \"لماذا يتكرر هذا؟\""),
        ("The answer took one afternoon to find. It was not where anyone expected.",
         "استغرق العثور على الجواب فترة بعد ظهر واحدة. ولم يكن في المكان الذي توقّعه أحد."),
    ]),
    ("The papers went one way", "الأوراق ذهبت في اتجاه", [
        ("The Aleppo plant made the certificate. The plant sent it to Damascus by internal mail, with the other shipping papers.",
         "أصدر مصنع حلب الشهادة. وأرسلها المصنع إلى دمشق بالبريد الداخلي، مع بقية أوراق الشحن."),
        ("But NorthBridge's shipments travelled by a different route. Mr. Samir collected them from the plant and sent them straight to the port, bypassing the Damascus office.",
         "لكن شحنات نورث بريدج سلكت طريقاً مختلفاً. كان السيد سمير يستلمها من المصنع ويرسلها مباشرة إلى الميناء، متجاوزاً مكتب دمشق."),
        ("So the certificate went to Damascus, and the goods went to Lattakia. Nobody planned this.",
         "فذهبت الشهادة إلى دمشق، وذهبت البضاعة إلى اللاذقية. لم يخطّط أحد لهذا."),
        ("The route changed eighteen months before, and there was a good reason for it. But nobody changed the paper system.",
         "تغيّر الطريق قبل ثمانية عشر شهراً، وكان لذلك سبب وجيه. لكن لم يغيّر أحد نظام الأوراق."),
    ]),
    ("Paid in relief", "الأجر راحةً", [
        ("The fix was small. Now the plant scans the certificate and puts it in the shipping file when the lorry is loaded. This happens for every route.",
         "كان الإصلاح صغيراً. الآن يمسح المصنع الشهادة ضوئياً ويضعها في ملف الشحن عند تحميل الشاحنة. ويحدث هذا في كل طريق."),
        ("Karim wrote a note for the quality file. \"A problem fixed three times is not three problems. It is one problem, three times. Every time, we felt relief. But relief is not information.\"",
         "كتب كريم مذكّرة لملف الجودة. \"مشكلة تُحلّ ثلاث مرات ليست ثلاث مشكلات. إنها مشكلة واحدة، ثلاث مرات. في كل مرة شعرنا بالراحة. لكن الراحة ليست معلومة.\""),
    ]),
]

QUESTIONS = {
    1: ("How many times did the same problem happen before anyone looked for the cause?",
        "كم مرة تكررت المشكلة نفسها قبل أن يبحث أحد عن السبب؟"),
}

TAKEAWAY = ("A quick, cheap fix is the easiest problem to keep for ever. Count how often it comes back. Then ask why, not who.",
            "الإصلاح السريع الرخيص هو أسهل مشكلة تبقى معك إلى الأبد. احسب كم مرة تعود. ثم اسأل: لماذا، لا مَن.")

DISCUSSION = ("A quick fix feels like good service, and customers thank you for it. But Karim says a quick fix can hide a bigger problem. How can a team thank people for fast fixes and still find the real cause?",
              "الإصلاح السريع يبدو خدمة جيدة، والزبائن يشكرونك عليه. لكن كريم يقول إن الإصلاح السريع قد يخفي مشكلة أكبر. كيف يشكر الفريق من يصلحون بسرعة ويجد السبب الحقيقي في الوقت نفسه؟")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--scale", type=float, default=0.64)
    a = ap.parse_args()
    print("[b1]", _derive.derive(
        "u9text3", a.scale, preview=PREVIEW, teaser=TEASER,
        vocab_def=VOCAB_DEF, paras=PARAS, questions=QUESTIONS,
        takeaway=TAKEAWAY, discussion=DISCUSSION))
    for p in _derive.verify("u9text3"):
        print("  !!", p)
