#!/usr/bin/env python3
"""
Derive a basic-B1 edition of Al-Hasan Book 1, Unit 9, Text 2
("Sorry is not a signature") from the original lesson.

The original is left untouched. This writes content/u9text2_b1.json with:
  * every narration line rewritten to basic B1 (shorter sentences, past
    simple instead of past perfect, no figurative phrasing), meaning intact
  * a slower speaking rate, set by SCALE below
  * a new id, so the original video is never overwritten

    python3 u9text2_b1.py --scale 0.64
"""
import argparse, json, os

VID = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "..", "..", "unit7video"))

# --- preview -------------------------------------------------------------
PREVIEW = [
    ("A customer's goods arrive damaged. You feel sorry, and you say so.",
     "تصل بضاعة الزبون تالفة. تشعر بالأسف، فتقول ذلك."),
    ("Six weeks later, your words are in a legal claim.",
     "بعد ستة أسابيع، تصبح كلماتك جزءاً من مطالبة قانونية."),
    ("Should you have said nothing?",
     "هل كان عليك ألّا تقول شيئاً؟"),
]
TEASER = ("Say the first sentence at once. Say the second one only when you know it is true.",
          "قل الجملة الأولى فوراً. ولا تقل الثانية إلا حين تعرف أنها صحيحة.")

# --- vocabulary (terms unchanged; two definitions made plainer) ----------
VOCAB_DEF = {
    "a pallet": ("a flat wooden base for stacking goods",
                 "قاعدة خشبية مسطحة تُرصّ عليها البضائع"),
    "an inspection": ("an official check to find out what happened",
                      "فحص رسمي لمعرفة ما حدث"),
}

# --- paragraphs ----------------------------------------------------------
PARAS = [
    ("A kind sentence", "جملة طيّبة", [
        ("On Thursday, Ms. Maya telephoned from Alten IL. A pallet of industrial cleaner arrived with six broken containers. The shop shelves were leaking.",
         "يوم الخميس، اتصلت السيدة مايا من ألتِن. وصلت منصة من المنظّف الصناعي وفيها ست عبوات مكسورة. وكانت رفوف المتجر تسرّب."),
        ("She was angry, and she was right to be angry. Fadi answered the telephone. He felt sorry for her, and he told her so.",
         "كانت غاضبة، وكان من حقها أن تغضب. ردّ فادي على الهاتف. شعر بالأسف من أجلها، وقال لها ذلك."),
        ("\"I am very sorry, Ms. Maya. This is our mistake, and we will pay for all of it.\"",
         "\"أنا آسف جداً يا سيدة مايا. هذا خطأنا، وسندفع ثمنه كله.\""),
    ]),
    ("What the inspection found", "ما وجدته المعاينة", [
        ("He said it to be kind. But then the inspection finished, and the facts were different.",
         "قال ذلك ليكون لطيفاً. لكن المعاينة انتهت، وكانت الحقائق مختلفة."),
        ("Nobody damaged the containers in the Al-Hasan warehouse. The transport company's driver stacked the load wrongly, and the load crushed them inside the lorry.",
         "لم يُتلِف أحد العبوات في مستودع الحسن. رصّ سائق شركة النقل الحمولة بشكل خاطئ، فسحقتها الحمولة داخل الشاحنة."),
        ("But Fadi's sentence was already in writing. Alten IL's insurer wrote it down: the supplier says it is our mistake and will pay for all of it.",
         "لكن جملة فادي كانت مكتوبة بالفعل. دوّنتها شركة التأمين لدى ألتِن: المورّد يقول إنه خطأنا وسيدفع ثمنه كله."),
        ("The transport company read the same note. They said they did not need to pay anything.",
         "قرأت شركة النقل المذكّرة نفسها. فقالت إنها ليست مضطرة لدفع أي شيء."),
    ]),
    ("Three weeks of work", "ثلاثة أسابيع من العمل", [
        ("Lina worked on this problem for three weeks. In the end, Al-Hasan paid part of a bill that was not its own.",
         "عملت لينا على هذه المشكلة ثلاثة أسابيع. وفي النهاية، دفع الحسن جزءاً من فاتورة ليست فاتورته."),
        ("Fadi could take his sentence back. But then Ms. Maya would trust the company less, and that costs more than the money.",
         "كان بإمكان فادي أن يسحب جملته. لكن عندها ستثق السيدة مايا بالشركة أقل، وهذا يكلّف أكثر من المال."),
    ]),
    ("Two different sentences", "جملتان مختلفتان", [
        ("After that, Lina taught the team one simple rule. It takes one minute to learn, and it saves years of trouble. There are two sentences, and they are not the same.",
         "بعد ذلك، علّمت لينا الفريق قاعدة بسيطة واحدة. تعلُّمها يحتاج دقيقة، وتوفّر سنوات من المتاعب. هناك جملتان، وهما ليستا سواء."),
        ("The first sentence is sorry for the situation: \"I am very sorry this happened to you, and I will find out what went wrong.\" This sentence costs nothing, and it helps the customer feel better.",
         "الجملة الأولى هي الأسف للموقف: \"يؤسفني جداً أن هذا حدث لك، وسأعرف ما الذي حصل.\" هذه الجملة لا تكلّف شيئاً، وتساعد الزبون على الشعور بتحسّن."),
        ("The second sentence is an admission: \"This is our mistake and we will pay.\" This sentence is a promise about facts. Maybe you do not have those facts yet.",
         "الجملة الثانية هي الإقرار: \"هذا خطأنا وسندفع.\" هذه الجملة وعد بشأن حقائق. وربما لا تملك تلك الحقائق بعد."),
        ("\"Say the first sentence at once,\" Lina told them. \"Say the second one only when you know it is true.\"",
         "قالت لينا للفريق: \"قل الجملة الأولى فوراً. ولا تقل الثانية إلا حين تعرف أنها صحيحة.\""),
    ]),
]

TAKEAWAY = ("Sympathy and liability are two different things. Give sympathy in the first minute. Give liability only when you have the evidence.",
            "التعاطف والمسؤولية القانونية شيئان مختلفان. امنح التعاطف في الدقيقة الأولى. ولا تمنح المسؤولية إلا حين تملك الدليل.")

DISCUSSION = ("Fadi wanted to be kind, and kindness is good for business. But his sentence cost the company money. How can a team be warm with customers and still not promise things they do not know yet?",
              "أراد فادي أن يكون لطيفاً، واللطف مفيد للعمل. لكن جملته كلّفت الشركة مالاً. كيف يكون الفريق ودوداً مع الزبائن دون أن يَعِد بأشياء لا يعرفها بعد؟")


def derive(scale):
    src = os.path.join(VID, "content", "u9text2.json")
    with open(src, encoding="utf-8") as f:
        c = json.load(f)

    c["id"] = "u9text2_b1"
    c["speechScale"] = scale
    if "· basic B1" not in c["number"]:
        c["number"] = c["number"] + " · basic B1"

    for ln, (en, ar) in zip(c["preview"]["lines"], PREVIEW):
        ln["en"], ln["ar"] = en, ar
    c["preview"]["teaser"]["en"], c["preview"]["teaser"]["ar"] = TEASER

    for it in c["vocab"]["items"]:
        if it["term"] in VOCAB_DEF:
            it["def"], it["arDef"] = VOCAB_DEF[it["term"]]

    # paragraph 3 gains a line (one long sentence split in two), so rebuild
    # each paragraph's line list from the template instead of zipping.
    for para, (ch, chAr, lines) in zip(c["paragraphs"], PARAS):
        para["chapter"], para["chapterAr"] = ch, chAr
        old = para["lines"]
        new = []
        for i, (en, ar) in enumerate(lines):
            base = dict(old[i]) if i < len(old) else dict(old[-1])
            base["en"], base["ar"] = en, ar
            if i >= len(old):          # a split line keeps no inherited cues
                base["cues"] = []
            new.append(base)
        para["lines"] = new

    # Two cue triggers must be words that still occur in the rewritten line,
    # and the on-screen document rows should quote the new wording.
    p4 = c["paragraphs"][3]["lines"]
    p4[1]["cues"][0]["at"] = "nothing"          # was "comfort"
    p4[1]["cues"][0]["rows"] = [
        ["I am very sorry this happened to you", "say it now"],
        ["I will find out what went wrong", "say it now"],
    ]
    p4[3]["cues"][0]["at"] = "once"             # was "immediately"

    c["takeaway"]["en"], c["takeaway"]["ar"] = TAKEAWAY
    c["discussion"]["en"], c["discussion"]["ar"] = DISCUSSION

    out = os.path.join(VID, "content", c["id"] + ".json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(c, f, ensure_ascii=False, indent=2)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--scale", type=float, default=0.64)
    a = ap.parse_args()
    print("[b1]", derive(a.scale))
