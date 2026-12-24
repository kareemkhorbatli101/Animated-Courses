# -*- coding: utf-8 -*-
"""Companion Unit 2, Writing scaffolding — a first enquiry to a supplier."""
import common
from common import teach

Q = common.blocks([
    (teach("An enquiry has five parts and fits on half a page. Decide the "
           "five before you write a word.",
           "طلب العرض خمسة أجزاء يتسع لها نصف صفحة. حدّدها قبل أن تكتب كلمة.",
           icon="agenda",
           note="what you want · how much · what to send · what not to "
                "send · by when",
           noteAr="ما تريد · الكمية · ما يُرسل · ما لا يُرسل · الموعد"),
     "Which comes FIRST in an enquiry?",
     "ما الذي يأتي أولاً في طلب العرض؟",
     ["The date you need it by", "What you are looking for"],
     1, 4,
     "Say what you want before anything else. The reader is deciding "
     "whether to keep reading.",
     "قل ما تريد قبل أي شيء، فالقارئ يقرر هل يتابع القراءة.",
     "po", True),

    (teach("Paragraph 1: what you want, and how much. A quantity turns a "
           "letter into a real enquiry.",
           "الفقرة الأولى: ما تريد وكميته. الكمية تحوّل الرسالة إلى طلب حقيقي.",
           icon="crate",
           note="50 kg packing bags · about 4,000 a month",
           noteAr="أكياس تغليف ٥٠ كغ · نحو أربعة آلاف شهرياً"),
     "Which opening is better?",
     "أي افتتاح أفضل؟",
     ["We are looking for a new supplier of packing bags.",
      "We are looking for a new supplier of 50 kg packing bags. We buy "
      "about 4,000 bags a month."],
     1, 5,
     "The second gives a size and a weight. The supplier can price it "
     "without writing back.",
     "الثانية تعطي حجماً ووزناً، فيستطيع المورّد التسعير دون أن يكتب إليك.",
     "price_tag", True),

    (teach("Paragraph 2: what they must send. This is where the modal verbs "
           "of the unit do their work.",
           "الفقرة الثانية: ما يجب أن يرسلوه. وهنا تعمل أفعال الوحدة الناقصة.",
           icon="block_rule",
           note="you must send the certificate and your lead time",
           noteAr="يجب أن ترسلوا الشهادة ومدة التوريد"),
     "Which is right for something that is NOT optional?",
     "أيها يصلح لأمر ليس اختيارياً؟",
     ["You could send the certificate.", "You must send the certificate."],
     1, 4,
     "A rule is not a suggestion. MUST, in writing, on the first letter.",
     "القاعدة ليست اقتراحاً. must، كتابةً، في الرسالة الأولى.",
     "block_rule", True),

    (None,
     "Name the two things the model enquiry calls necessary.",
     "اذكر الأمرين اللذين يصفهما النموذج بأنهما ضروريان.",
     ["the sample and the price list",
      "the certificate for the material and the lead time in days"],
     1, 5,
     "The certificate and the lead time. Those two are the rule.",
     "الشهادة ومدة التوريد. هذان هما القاعدة.",
     "match_docs", True),

    (teach("Paragraph 3: what they do NOT have to send. Saying this saves "
           "them a day and saves you a letter.",
           "الفقرة الثالثة: ما لا يلزمهم إرساله. قول هذا يوفّر عليهم يوماً "
           "وعليك رسالة.",
           icon="approve",
           note="You do not have to send a price list yet.",
           noteAr="لا يلزمكم إرسال قائمة أسعار بعد."),
     "Why tell a supplier what he does NOT have to send?",
     "لماذا تخبر المورّد بما لا يلزمه إرساله؟",
     ["To be polite.",
      "So that he does not wait, collecting papers you never wanted."],
     1, 5,
     "An enquiry that lists only requirements makes a careful supplier slow.",
     "طلب العرض الذي يذكر المطلوب فقط يجعل المورّد الحريص بطيئاً.",
     "clock_fast", True),

    (None,
     "Which sentence says “allowed, but not needed”?",
     "أي جملة تقول «مسموح لكنه غير مطلوب»؟",
     ["You mustn't send a price list yet.",
      "You do not have to send a price list yet."],
     1, 4,
     "MUSTN'T would forbid it. DON'T HAVE TO simply releases him.",
     "mustn’t تمنعه، أما don’t have to فتعفيه فحسب.",
     "padlock_open", True),

    (teach("Paragraph 4: the date, and the reason for the date. A deadline "
           "with a reason is kept; one without is negotiated.",
           "الفقرة الرابعة: الموعد وسببه. الموعد المعلّل يُحترم، وغير المعلّل "
           "يُساوَم عليه.",
           icon="due_date",
           note="before 30 March · our next order goes out in April",
           noteAr="قبل ٣٠ آذار · طلبيتنا التالية تخرج في نيسان"),
     "Which ending is stronger?",
     "أي خاتمة أقوى؟",
     ["Can you send everything before 30 March? Our next order goes out in "
      "April.",
      "Please send everything as soon as possible."],
     0, 5,
     "A date and a reason. As soon as possible is not a date.",
     "تاريخ وسبب. أما «بأسرع وقت» فليس تاريخاً.",
     "calendar2", True),

    (teach("CAN YOU …? is the normal way to ask in a business letter. It is "
           "a request, not a test of ability.",
           "Can you…? هي الطريقة المعتادة للطلب في الرسائل التجارية، وهي طلب "
           "لا اختبار للقدرة.",
           icon="handshake",
           note="Can you send everything before 30 March?",
           noteAr="هل يمكنكم إرسال كل شيء قبل ٣٠ آذار؟"),
     "Which is right for a first letter to a stranger?",
     "أيها يصلح لرسالة أولى إلى غريب؟",
     ["Send everything before 30 March.",
      "Can you send everything before 30 March?"],
     1, 4,
     "The question form. The order form is for a supplier you already use.",
     "صيغة السؤال. أما صيغة الأمر فللمورّد الذي تتعامل معه أصلاً.",
     "email_confirm", True),

    (teach("Sign with your job and your company, as in Unit 1. A supplier "
           "needs to know whether he is talking to the buyer.",
           "وقّع بعملك وشركتك كما في الوحدة الأولى، فالمورّد يحتاج أن يعرف هل "
           "يخاطب المشتري.",
           icon="role_card",
           note="Rami · Import Manager, Bashak · Al-Hasan Holding Group",
           noteAr="رامي · مدير الاستيراد، باشاك · مجموعة الحسن القابضة"),
     "What does the signature tell the supplier that the letter does not?",
     "ماذا يخبر التوقيعُ المورّدَ مما لا تخبره به الرسالة؟",
     ["where the company is", "whether this person can actually buy"],
     1, 5,
     "That he is writing to the import manager, not to an assistant "
     "collecting prices.",
     "أنه يكتب إلى مدير الاستيراد لا إلى مساعد يجمع الأسعار.",
     "role_card", True),

    (teach("Check the length before you send. Seventy to a hundred words is "
           "the whole enquiry.",
           "تحقق من الطول قبل الإرسال: من سبعين إلى مئة كلمة هي الطلب كله.",
           icon="scissors",
           note="70–100 words",
           noteAr="٧٠–١٠٠ كلمة"),
     "Your draft runs to 150 words. What goes first?",
     "بلغت مسودتك ١٥٠ كلمة. ما الذي يُحذف أولاً؟",
     ["the quantity you buy each month",
      "two sentences explaining how large Al-Hasan is",
      "the date you need everything by"],
     1, 5,
     "Nobody chooses a supplier by telling him how big you are. The "
     "quantity already said it.",
     "لا أحد يختار مورّداً بإخباره كم أنت كبير. الكمية قالت ذلك أصلاً.",
     "scissors", True),

    (None,
     "Find the mistake: “You must to send the certificate.”",
     "جد الخطأ: «You must to send the certificate».",
     ["You must send the certificate.",
      "You must sending the certificate."],
     0, 4,
     "MUST takes the bare verb: must send.",
     "must تأخذ الفعل مجرداً: must send.",
     "no_edit", True),

    (teach("Six checks before you send. Run them in order, every time.",
           "ست مراجعات قبل الإرسال، نفّذها بالترتيب في كل مرة.",
           icon="approve",
           note="quantity · must × 2 · don't have to × 1 · a date with a "
                "reason · job under your name",
           noteAr="كمية · must مرتين · don’t have to مرة · تاريخ معلّل · "
                  "عملك تحت اسمك"),
     "Which check does the printed lesson NOT ask for?",
     "أي مراجعة لا يطلبها الدرس المطبوع؟",
     ["I gave a quantity.",
      "I said what they do not have to send.",
      "I offered them a price."],
     2, 5,
     "You are asking, not offering. Price comes back in the quotation.",
     "أنت تسأل لا تعرض. السعر يعود في عرض السعر.",
     "price_gap", True),
])

LESSON = common.quiz(
    unit=common.UNIT[2], number="Writing",
    title="Building a first enquiry",
    titleAr="بناء طلب عرض أول",
    setting="Lesson 6 of the unit · the model enquiry assembled one "
            "paragraph at a time",
    settingAr="الدرس السادس من الوحدة · بناء طلب العرض النموذجي فقرة فقرة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("The five parts of an enquiry, in order",
          "أجزاء طلب العرض الخمسة بالترتيب", "agenda"),
         ("Where MUST belongs, and where DON'T HAVE TO does",
          "أين تقع must وأين don’t have to", "block_rule"),
         ("Why a deadline needs a reason beside it",
          "لماذا يحتاج الموعد إلى سبب بجانبه", "due_date"),
         ("What to cut when the draft runs long",
          "ماذا تحذف حين تطول المسودة", "scissors")],
        "The sentence most enquiries leave out is the one that says what "
        "the supplier does not have to send.",
        "الجملة التي تغيب عن معظم طلبات العرض هي التي تقول ما لا يلزم "
        "المورّد إرساله."),
    vocab=common.words(
        "Five words for writing", "خمس كلمات للكتابة",
        [("an enquiry", "a letter asking what a company can supply",
          "طلب عرض", "رسالة تسأل عمّا تستطيع الشركة توريده", "email_doc"),
         ("a quantity", "how much or how many", "كمية", "كم المقدار أو العدد",
          "crate"),
         ("a requirement", "something you must provide", "متطلّب",
          "أمر يجب أن تقدّمه", "block_rule"),
         ("a deadline", "the day by which it must be done", "موعد نهائي",
          "اليوم الذي يجب أن يتم فيه", "due_date"),
         ("a draft", "a first version, before you check it", "مسودة",
          "نسخة أولى قبل المراجعة", "handwritten")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Say what you want, say what is necessary, say what is not, and "
        "give a date with a reason. The sentence that saves the most time "
        "is “you do not have to”.",
        "قل ما تريد، وقل ما هو ضروري، وقل ما ليس ضرورياً، وأعطِ تاريخاً "
        "معلّلاً. والجملة التي توفّر أكبر وقت هي «لا يلزمكم».",
        "approve"),
    discussion=common.talk(
        "Write your own enquiry for something your company really buys. "
        "Then show it to a partner and ask: what would you have sent me "
        "that I did not ask for?",
        "اكتب طلب عرض لشيء تشتريه شركتك فعلاً. ثم أعطه لزميل واسأله: ما الذي "
        "كنت سترسله لي ولم أطلبه؟",
        headline="Now write it", headlineAr="اكتبه الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u2write")
