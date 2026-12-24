# -*- coding: utf-8 -*-
"""Companion Unit 2, Vocabulary practice — the words of finding a supplier."""
import common
from common import teach

Q = common.blocks([
    (teach("An ENQUIRY asks what a company can supply. A QUOTATION is the "
           "written answer, with a price.",
           "enquiry تسأل عمّا تستطيع الشركة توريده، و quotation هي الجواب "
           "المكتوب مع السعر.",
           icon="email_doc",
           note="enquiry → quotation → order",
           noteAr="طلب عرض ← عرض سعر ← طلبية"),
     "You write first, to ask what they can supply. That letter is…",
     "تكتب أولاً لتسأل عمّا يستطيعون توريده. تلك الرسالة هي…",
     ["a quotation", "an enquiry"], 1, 4,
     "An enquiry. The quotation is what comes back.",
     "طلب عرض. أما عرض السعر فهو ما يعود إليك.",
     "email_doc", True),

    (None,
     "They write back with goods and a price. That letter is…",
     "يردّون ببضاعة وسعر. تلك الرسالة هي…",
     ["a quotation", "an enquiry"], 0, 4,
     "A quotation: a written offer of goods at a price.",
     "عرض سعر: عرض مكتوب ببضاعة وسعر.",
     "price_tag", True),

    (teach("A SAMPLE is one of something, sent so you can see it. A TRIAL "
           "ORDER is a small first order, to see what happens.",
           "العيّنة قطعة تُرسل كي تراها. والطلبية التجريبية طلبية أولى صغيرة "
           "لمعرفة ما سيحدث.",
           icon="crate",
           note="one bag → 200 bags → 4,000 bags",
           noteAr="كيس واحد ← مئتا كيس ← أربعة آلاف كيس"),
     "Delta sends ONE bag for Rami to look at. That is…",
     "ترسل دلتا كيساً واحداً لينظر إليه رامي. هذه…",
     ["a trial order", "a sample"], 1, 4,
     "A sample. Nobody pays for it and nobody delivers it to a site.",
     "عيّنة. لا أحد يدفع ثمنها ولا تُسلَّم إلى موقع.",
     "crate", True),

    (None,
     "Bashak then buys 200 bags, not 4,000. That is…",
     "ثم تشتري باشاك مئتي كيس لا أربعة آلاف. هذه…",
     ["a trial order", "a sample"], 0, 4,
     "A trial order: real money, real delivery, small size.",
     "طلبية تجريبية: مال حقيقي وتسليم حقيقي بحجم صغير.",
     "po", True),

    (teach("A CERTIFICATE shows that goods meet a standard. A REFERENCE is "
           "another customer who will talk about the supplier.",
           "الشهادة تثبت مطابقة البضاعة للمواصفة. والمرجع زبون آخر يتحدث عن "
           "المورّد.",
           icon="stamp_ok",
           note="paper about the goods · a person about the company",
           noteAr="ورقة عن البضاعة · شخص عن الشركة"),
     "Which one is a person, not a paper?",
     "أيهما شخص لا ورقة؟",
     ["a certificate", "a reference"], 1, 4,
     "A reference. You telephone them and ask one question.",
     "المرجع. تتصل به وتسأله سؤالاً واحداً.",
     "role_card", True),

    (teach("LEAD TIME is the number of days between the order and the "
           "delivery. It is not how long the goods take to make.",
           "lead time عدد الأيام بين الطلب والتسليم، وليست مدة تصنيع البضاعة.",
           icon="clock_fast",
           note="18 days from order to delivery",
           noteAr="ثمانية عشر يوماً من الطلب إلى التسليم"),
     "You order on 1 March and the goods arrive on 19 March. The lead time "
     "is…",
     "تطلب في الأول من آذار وتصل البضاعة في التاسع عشر منه. مدة التوريد هي…",
     ["18 days", "19 days", "1 day"], 0, 5,
     "Eighteen days, counted from the order to the delivery.",
     "ثمانية عشر يوماً، تُحسب من الطلب إلى التسليم.",
     "calendar2", True),

    (teach("TERMS are the rules of a deal: when and how we pay. They are "
           "agreed before the first order, not after it.",
           "terms هي شروط الصفقة: متى وكيف ندفع. يُتفق عليها قبل الطلبية "
           "الأولى لا بعدها.",
           icon="contract",
           note="30 days from the invoice",
           noteAr="ثلاثون يوماً من تاريخ الفاتورة"),
     "“Thirty days from the invoice” is an example of…",
     "«ثلاثون يوماً من تاريخ الفاتورة» مثال على…",
     ["a lead time", "terms"], 1, 4,
     "Terms: they are about paying, not about delivering.",
     "شروط. فهي عن الدفع لا عن التسليم.",
     "contract", True),

    (teach("To APPROVE is to say officially that something may happen. A "
           "CONDITION is something that must be true first.",
           "to approve أن تقول رسمياً إن الأمر مسموح. و condition أمر يجب أن "
           "يتحقق أولاً.",
           icon="approve",
           note="approved, on condition that the certificate arrives",
           noteAr="مُعتمد، شريطة وصول الشهادة"),
     "“We will order, if the certificate comes first.” The certificate is…",
     "«سنطلب، إن وصلت الشهادة أولاً.» الشهادة هنا…",
     ["a condition", "a reference"], 0, 4,
     "A condition: it must be true before the rest can happen.",
     "شرط: يجب أن يتحقق قبل أن يحدث الباقي.",
     "block_rule", True),

    (teach("A STANDARD is the level goods must reach. A certificate is the "
           "paper that proves it.",
           "المواصفة هي المستوى الذي يجب أن تبلغه البضاعة، والشهادة هي الورقة "
           "التي تثبت ذلك.",
           icon="shield",
           note="the standard is the level · the certificate is the proof",
           noteAr="المواصفة مستوى · والشهادة إثبات"),
     "Which is the proof, and which is the level?",
     "أيهما الإثبات وأيهما المستوى؟",
     ["standard = proof, certificate = level",
      "certificate = proof, standard = level"],
     1, 5,
     "The standard is what must be reached; the certificate says it was.",
     "المواصفة ما يجب بلوغه، والشهادة تقول إنه بُلغ.",
     "stamp_ok", True),

    (teach("Now the five checks, in the order Rami asks for them.",
           "والآن التدقيقات الخمسة بالترتيب الذي يطلبه رامي.",
           icon="match_docs",
           note="sample · certificate · lead time · reference · terms",
           noteAr="عيّنة · شهادة · مدة توريد · مرجع · شروط"),
     "Which of the five did Delta already send before the call?",
     "أي من الخمسة أرسلته دلتا قبل المكالمة؟",
     ["the certificate", "the sample", "the reference"], 1, 5,
     "The sample. It arrived the week before, which is why the call "
     "happened at all.",
     "العيّنة. وصلت في الأسبوع السابق، ولهذا جرت المكالمة أصلاً.",
     "crate", True),

    (None,
     "And which one was Rami still waiting for at the end of the unit?",
     "وأي واحد كان رامي ما زال ينتظره في نهاية الوحدة؟",
     ["the reference", "the lead time", "the sample"], 0, 5,
     "The reference. Qasioun Mills never called back.",
     "المرجع. مطاحن قاسيون لم تعاود الاتصال أبداً.",
     "phone_off", True),

    (teach("Put the whole process in order. This is the shape of the unit.",
           "رتّب العملية كاملة. هذا هو شكل الوحدة.",
           icon="exchange",
           note="enquiry → sample → checks → trial order → full order",
           noteAr="طلب عرض ← عيّنة ← تدقيقات ← طلبية تجريبية ← طلبية كاملة"),
     "Which order is right?",
     "أي ترتيب صحيح؟",
     ["sample → enquiry → trial order", "enquiry → sample → trial order"],
     1, 5,
     "You ask first, then they send one, then you buy a few.",
     "تسأل أولاً، ثم يرسلون واحدة، ثم تشتري القليل.",
     "exchange", True),
])

LESSON = common.quiz(
    unit=common.UNIT[2], number="Vocabulary practice",
    title="The words of finding a supplier",
    titleAr="مفردات البحث عن مورّد",
    setting="Lesson 1 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الأول من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Enquiry and quotation, and which comes first",
          "طلب العرض وعرض السعر، وأيهما أولاً", "email_doc"),
         ("Sample and trial order, and the difference in money",
          "العيّنة والطلبية التجريبية، والفرق في المال", "crate"),
         ("Certificate, reference, lead time and terms",
          "الشهادة والمرجع ومدة التوريد والشروط", "match_docs"),
         ("The five checks, in order",
          "التدقيقات الخمسة بالترتيب", "agenda")],
        "Every one of these words is a step, and the steps only work in one "
        "order.",
        "كل كلمة من هذه خطوة، والخطوات لا تعمل إلا بترتيب واحد."),
    vocab=common.words(
        "Eight words you will practise", "ثماني كلمات ستتدرّب عليها",
        [("an enquiry", "a letter asking what a company can supply",
          "طلب عرض", "رسالة تسأل عمّا تستطيع الشركة توريده", "email_doc"),
         ("a quotation", "a written offer of goods at a price", "عرض سعر",
          "عرض مكتوب ببضاعة وسعر", "price_tag"),
         ("a sample", "one of something, sent so you can see it", "عيّنة",
          "قطعة تُرسل كي تراها", "crate"),
         ("a certificate", "a paper that shows goods meet a standard",
          "شهادة", "ورقة تثبت مطابقة البضاعة للمواصفة", "stamp_ok"),
         ("a lead time", "the days between the order and the delivery",
          "مدة التوريد", "الأيام بين الطلب والتسليم", "clock_fast"),
         ("a reference", "another customer who will talk about them",
          "مرجع", "زبون آخر يتحدث عنهم", "role_card"),
         ("terms", "the rules of a deal: when and how we pay", "شروط",
          "قواعد الصفقة: متى وكيف ندفع", "contract"),
         ("a trial order", "a small first order, to see what happens",
          "طلبية تجريبية", "طلبية أولى صغيرة لمعرفة ما سيحدث", "po")]),
    quiz=Q,
    takeaway=common.takeaway(
        "A certificate is about the goods. A reference is about the company. "
        "A trial order is about neither — it is about whether they will "
        "telephone you when something goes wrong.",
        "الشهادة عن البضاعة، والمرجع عن الشركة، والطلبية التجريبية ليست عن "
        "أيّهما: هي عن هل سيتصلون بك حين يحدث خطأ.",
        "match_docs"),
    discussion=common.talk(
        "Which of the five checks does your own company do? Which does it "
        "skip, and what happened the last time it did?",
        "أي التدقيقات الخمسة تجريه شركتك؟ وأيها تتجاوزه، وماذا حدث في آخر مرة "
        "تجاوزته؟",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u2vocab")
