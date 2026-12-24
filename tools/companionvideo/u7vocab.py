# -*- coding: utf-8 -*-
"""Companion Unit 7, Vocabulary practice — selling, quoting and messages."""
import common
from common import teach

Q = common.blocks([
    (teach("A TRADE CUSTOMER buys to build or to sell on. RETAIL is selling "
           "in small amounts, to ordinary people.",
           "زبون التجارة يشتري ليبني أو ليبيع، والتجزئة بيع بكميات صغيرة "
           "لعامة الناس.",
           icon="buyer",
           note="forty lengths → trade · two lengths → retail",
           noteAr="أربعون قضيباً ← تجارة · قضيبان ← تجزئة"),
     "A builder orders forty lengths for a site. He is…",
     "بنّاء يطلب أربعين قضيباً لورشة. هو…",
     ["a retail customer", "a trade customer"], 1, 4,
     "He buys to build. That is a trade customer.",
     "يشتري ليبني، وهذا زبون تجارة.",
     "city", True),

    (teach("A QUOTATION is a written price for a NAMED QUANTITY. Without "
           "the quantity it is not a quotation.",
           "عرض السعر سعر خطي لكمية محددة، وبدون الكمية ليس عرض سعر.",
           icon="price_tag",
           note="a price without a quantity is a guess",
           noteAr="السعر بلا كمية تخمين"),
     "A man asks what 16-millimetre bar costs, and gives no quantity. You…",
     "يسأل رجل عن سعر حديد ١٦ ملم ولا يعطي كمية. أنت…",
     ["send a price per length", "telephone him and ask the quantity"],
     1, 5,
     "Price depends on quantity. Guessing it loses either the order or the "
     "margin.",
     "السعر يتبع الكمية، وتخمينها يضيّع الطلبية أو الهامش.",
     "phone_call", True),

    (teach("INCLUDED means in the price, with nothing extra to pay. Say what "
           "is included AND what is not.",
           "«مشمول» يعني داخل السعر بلا إضافة، فقل ما هو مشمول وما ليس "
           "مشمولاً.",
           icon="approve",
           note="Delivery is included. Unloading is not.",
           noteAr="التسليم مشمول. والتفريغ ليس مشمولاً."),
     "Why name what is NOT included?",
     "لماذا تسمّي ما ليس مشمولاً؟",
     ["To look honest.",
      "Because the argument always happens over the thing nobody named."],
     1, 5,
     "Unloading is the classic one. Name it and there is no argument at the "
     "gate.",
     "التفريغ هو المثال الكلاسيكي. سمِّه فلا جدال عند البوابة.",
     "crane", True),

    (teach("A LEAD TIME is the days between the order and the delivery. IN "
           "STOCK means here now, ready to go.",
           "مهلة التوريد هي الأيام بين الطلب والتسليم، و«متوفر» تعني موجود "
           "الآن جاهزاً.",
           icon="clock_fast",
           note="in stock → two working days · not in stock → ask first",
           noteAr="متوفر ← يوما عمل · غير متوفر ← اسأل أولاً"),
     "“We will deliver two working days after your confirmation.” That "
     "names the…",
     "«سنسلّم بعد يومي عمل من تأكيدكم.» هذا يسمّي…",
     ["price", "lead time"], 1, 4,
     "The lead time, counted from the confirmation, not from the enquiry.",
     "مهلة التوريد، محسوبة من التأكيد لا من الاستفسار.",
     "calendar2", True),

    (teach("An ENQUIRY is a question from somebody who MAY buy. It is not "
           "yet an order.",
           "الاستفسار سؤال ممن قد يشتري، وليس طلبية بعد.",
           icon="question",
           note="enquiry → quotation → confirmation → order",
           noteAr="استفسار ← عرض سعر ← تأكيد ← طلبية"),
     "What comes straight after an enquiry?",
     "ما الذي يأتي مباشرة بعد الاستفسار؟",
     ["the order", "the quotation"], 1, 4,
     "You quote, he confirms, and only then is it an order.",
     "تعرض السعر فيؤكد، وعندئذ فقط تصير طلبية.",
     "contract", True),

    (teach("To FORWARD is to pass a message on. A DETAIL is one small, "
           "exact piece of information.",
           "to forward نقل الرسالة، والتفصيل معلومة صغيرة دقيقة.",
           icon="invoice_send",
           note="forward the message, with every detail in it",
           noteAr="حوّل الرسالة بكل تفاصيلها"),
     "Which message is worth forwarding?",
     "أي رسالة تستحق التحويل؟",
     ["Somebody rang about the cement.",
      "The builder said the cement had arrived and asked whether we could "
      "take two bags back."],
     1, 5,
     "A fact and a request. The first one makes somebody telephone back to "
     "find out.",
     "واقعة وطلب. أما الأولى فتجعل أحدهم يعاود الاتصال ليعرف.",
     "reminder", True),

    (teach("ACCURATE means exactly right, with nothing changed. A read-back "
           "is how you make a message accurate.",
           "«دقيق» يعني صحيح تماماً بلا تغيير، وإعادة القراءة هي كيف تجعل "
           "الرسالة دقيقة.",
           icon="match_docs",
           note="size, quantity, date — out loud, in that order",
           noteAr="القياس والكمية والتاريخ — بصوت مسموع بهذا الترتيب"),
     "What is the right order to read back?",
     "ما الترتيب الصحيح لإعادة القراءة؟",
     ["date, quantity, size", "size, quantity, date"], 1, 4,
     "Size first, because that is the one that cannot be fixed on the "
     "lorry.",
     "القياس أولاً لأنه الذي لا يمكن إصلاحه على الشاحنة.",
     "log_list", True),

    (None,
     "Why not simply ask “Is that right?”",
     "لماذا لا نسأل ببساطة «هل هذا صحيح؟»",
     ["Because it is rude.",
      "Because people say yes to that without listening."],
     1, 5,
     "Read the details instead, and let him hear his own mistake.",
     "اقرأ التفاصيل بدلاً من ذلك، ودعه يسمع خطأه بنفسه.",
     "inspect", True),

    (teach("A BRANCH is one of a company's shops or offices. Say which "
           "branch, always.",
           "الفرع أحد متاجر الشركة أو مكاتبها، فقل أي فرع دائماً.",
           icon="shop",
           note="the Jaramana site, the Damascus counter, the depot",
           noteAr="ورشة جرمانا، شباك دمشق، المستودع"),
     "Why name the branch in a quotation?",
     "لماذا تسمّي الفرع في عرض السعر؟",
     ["Because prices and stock differ between them.",
      "Because it looks professional."],
     0, 5,
     "Stock sits in one place. A price that ignores the place ignores the "
     "lorry.",
     "المخزون في مكان واحد، والسعر الذي يتجاهل المكان يتجاهل الشاحنة.",
     "lorry", True),

    (teach("Now the lesson of Audio 4: answer every question, in the "
           "customer's own order.",
           "والآن درس التسجيل الرابع: أجب كل سؤال بترتيب الزبون نفسه.",
           icon="agenda",
           note="three questions asked, three answered, in the first email",
           noteAr="ثلاثة أسئلة طُرحت وثلاثة أُجيبت، في الرسالة الأولى"),
     "Why did the customer pay two per cent more?",
     "لماذا دفع الزبون اثنين بالمئة أكثر؟",
     ["Because the other steel was better.",
      "Because the other quotation answered all three questions."],
     1, 5,
     "He paid to stop asking. That is what a complete answer is worth.",
     "دفع ليتوقف عن السؤال. هذه قيمة الجواب الكامل.",
     "price_gap", True),

    (None,
     "Where should the customer's questions go on your page?",
     "أين ينبغي أن تقع أسئلة الزبون في صفحتك؟",
     ["at the bottom, after the price", "at the top, before you write"],
     1, 5,
     "Write them first, then answer them in order. Nothing gets missed.",
     "اكتبها أولاً ثم أجبها بالترتيب، فلا يفوت شيء.",
     "agenda", True),

    (teach("One last habit: never answer NO on its own.",
           "عادة أخيرة: لا تجب بـ«لا» وحدها أبداً.",
           icon="loyalty",
           note="We do not sell paint. Hamdi on the corner does.",
           noteAr="لا نبيع دهاناً. لكن حمدي في الزاوية يبيع."),
     "A woman asks whether you sell paint. You do not. You say…",
     "تسأل امرأة إن كنت تبيع دهاناً. أنت لا تبيع. فتقول…",
     ["no", "no, and who does"], 1, 4,
     "The answer no is worth nothing on its own, and costs nothing to "
     "improve.",
     "كلمة «لا» وحدها لا تساوي شيئاً، وتحسينها لا يكلف شيئاً.",
     "handshake", True),
])

LESSON = common.quiz(
    unit=common.UNIT[7], number="Vocabulary practice",
    title="Selling, quoting and messages",
    titleAr="البيع وعروض الأسعار والرسائل",
    setting="Lesson 1 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الأول من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Trade and retail, enquiry and quotation",
          "التجارة والتجزئة والاستفسار وعرض السعر", "buyer"),
         ("Included, and the thing nobody names",
          "المشمول وما لا يسمّيه أحد", "approve"),
         ("Lead time, in stock, and which day you count from",
          "مهلة التوريد والتوفر ومن أي يوم تعدّ", "clock_fast"),
         ("What makes a message worth passing on",
          "ما يجعل الرسالة تستحق النقل", "reminder")],
        "Every word here is one you will use at a counter, with somebody "
        "standing in front of you and a lorry leaving at six.",
        "كل كلمة هنا ستستعملها عند شباك، وأمامك شخص واقف وشاحنة تغادر في "
        "السادسة."),
    vocab=common.words(
        "Eight words you will practise", "ثماني كلمات ستتدرّب عليها",
        [("a trade customer", "a business that buys to build or to sell on",
          "زبون تجارة", "شركة تشتري لتبني أو لتبيع", "buyer"),
         ("retail", "selling in small amounts, to ordinary people",
          "تجزئة", "بيع بكميات صغيرة لعامة الناس", "shop"),
         ("a quotation", "a written price for a named quantity", "عرض سعر",
          "سعر خطي لكمية محددة", "price_tag"),
         ("included", "in the price, with nothing extra to pay", "مشمول",
          "داخل السعر بلا إضافة", "approve"),
         ("a lead time", "the days between the order and the delivery",
          "مهلة توريد", "الأيام بين الطلب والتسليم", "clock_fast"),
         ("in stock", "here now, ready to go", "متوفر",
          "موجود الآن جاهزاً", "crate"),
         ("an enquiry", "a question from somebody who may buy", "استفسار",
          "سؤال ممن قد يشتري", "question"),
         ("a branch", "one of a company's shops or offices", "فرع",
          "أحد متاجر الشركة أو مكاتبها", "city")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Never quote without a quantity, never leave unloading unnamed, and "
        "never answer no on its own. Each of those costs nothing, and each "
        "one wins orders.",
        "لا تعرض سعراً بلا كمية، ولا تترك التفريغ بلا ذكر، ولا تجب بـ«لا» "
        "وحدها. كل واحدة لا تكلف شيئاً، وكل واحدة تكسب طلبيات.",
        "handshake"),
    discussion=common.talk(
        "Take the last quotation your branch sent. Count how many of the "
        "customer's questions it answered, and how many it left for a "
        "telephone call.",
        "خذ آخر عرض سعر أرسله فرعك. عُدّ كم سؤالاً من أسئلة الزبون أجاب، وكم "
        "ترك لمكالمة هاتفية.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u7vocab")
