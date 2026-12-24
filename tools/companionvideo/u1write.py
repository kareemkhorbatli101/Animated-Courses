# -*- coding: utf-8 -*-
"""Companion Unit 1, Writing scaffolding — an email to a new colleague.

The video builds Rana's email one paragraph at a time. Each question asks
the learner to choose the line that belongs in that paragraph, so by the end
they have watched the whole email assembled and know why each part is where
it is.
"""
import common
from common import teach

Q = common.blocks([
    (teach("An introduction email has four short paragraphs and nothing "
           "else. Decide the four before you write a word.",
           "رسالة التعريف أربع فقرات قصيرة لا غير. حدّدها قبل أن تكتب كلمة.",
           icon="agenda",
           note="who you are · what the company does · the history · the "
                "offer",
           noteAr="من أنت · ماذا تفعل الشركة · التاريخ المشترك · العرض"),
     "Which paragraph comes FIRST?",
     "أي فقرة تأتي أولاً؟",
     ["What the company does", "Who you are and when you started"],
     1, 4,
     "The reader needs to know who is writing before anything else.",
     "يحتاج القارئ أن يعرف من يكتب إليه قبل أي شيء آخر.",
     "role_card", True),

    (teach("Paragraph 1 answers three things in two sentences: your name, "
           "your job, and when you started.",
           "الفقرة الأولى تجيب عن ثلاثة أمور في جملتين: اسمك، وعملك، ومتى "
           "بدأت.",
           icon="clerk",
           note="My name is Rana. I have joined head office as an assistant.",
           noteAr="اسمي رنا. انضممت إلى المكتب الرئيسي مساعدةً."),
     "Which sentence belongs in paragraph 1?",
     "أي جملة تنتمي إلى الفقرة الأولى؟",
     ["Bashak imports our steel and fuel.",
      "I started three weeks ago, and I now look after questions about "
      "orders."],
     1, 5,
     "It gives the date of starting and the job — both belong to you, not "
     "to the company.",
     "تعطي تاريخ البدء والمهمة، وكلاهما يخصّك أنت لا الشركة.",
     "clerk", True),

    (teach("Paragraph 2 is the company, in two sentences at most. Name the "
           "jobs, then name one or two companies.",
           "الفقرة الثانية عن الشركة، في جملتين على الأكثر: اذكر الوظائف ثم "
           "شركة أو شركتين.",
           icon="split",
           note="We buy, move, sell and make.",
           noteAr="نحن نشتري وننقل ونبيع ونصنع."),
     "Which is the better second paragraph?",
     "أيهما فقرة ثانية أفضل؟",
     ["Al-Hasan Holding Group has twelve companies. We buy, move, sell and "
      "make.",
      "Al-Hasan Holding Group has twelve companies, which are Bashak, "
      "Komosh, Chemco, Chemac, Alten IL, Maham and Altintash."],
     0, 5,
     "Four jobs are easier to hold in the head than twelve names.",
     "أربع وظائف أسهل على الذاكرة من اثني عشر اسماً.",
     "split", True),

    (None,
     "Add ONE example sentence after it. Which one?",
     "أضف جملة مثال واحدة بعدها. أيها؟",
     ["Bashak imports our steel and fuel, and Chemac makes cement in Aleppo.",
      "Bashak is a very important company for all of us at Al-Hasan."],
     0, 5,
     "An example names what is bought and what is made. The other sentence "
     "says nothing the reader can use.",
     "المثال يذكر ما يُشترى وما يُصنع. أما الجملة الأخرى فلا تعطي القارئ شيئاً.",
     "factory", True),

    (teach("Paragraph 3 is the history between you. This is where the "
           "grammar of the unit does real work.",
           "الفقرة الثالثة عن التاريخ المشترك بينكما، وهنا تعمل قواعد الوحدة "
           "عملاً حقيقياً.",
           icon="two_clocks",
           note="We have worked with NorthBridge since last year.",
           noteAr="نعمل مع نورثبريدج منذ العام الماضي."),
     "The relationship is still going on. Which tense?",
     "العلاقة ما زالت قائمة. أي زمن؟",
     ["We worked with NorthBridge since last year.",
      "We have worked with NorthBridge since last year."],
     1, 4,
     "Still going on, and SINCE a point in time — present perfect.",
     "ما زالت قائمة، و since مع نقطة زمنية — المضارع التام.",
     "two_clocks", True),

    (None,
     "Now one finished event in the same paragraph. Which is right?",
     "والآن حدث منتهٍ في الفقرة نفسها. أيهما صحيح؟",
     ["Last April you have visited Damascus.",
      "Last April you visited Damascus."],
     1, 4,
     "Last April is a finished time, so the past simple. Never the present "
     "perfect with a finished time.",
     "«نيسان الماضي» زمن منتهٍ، فالماضي البسيط. ولا يصح المضارع التام مع زمن "
     "منتهٍ أبداً.",
     "history_good", True),

    (teach("Paragraph 4 is one line. Offer something specific, not "
           "everything.",
           "الفقرة الرابعة سطر واحد: اعرض شيئاً محدداً لا كل شيء.",
           icon="thanks",
           note="If you need anything about an order, please write to me.",
           noteAr="إن احتجت شيئاً يخص الطلبيات فاكتب إليّ."),
     "Which closing line is better?",
     "أي سطر ختامي أفضل؟",
     ["If you need anything at all, I am always here for everything.",
      "If you need anything about an order, please write to me."],
     1, 4,
     "A narrow offer is believed and used. A wide one is not.",
     "العرض المحدد يُصدَّق ويُستخدم، أما الواسع فلا.",
     "email_confirm", True),

    (teach("Sign with your job and your company under your name. The reader "
           "may never have heard of you.",
           "وقّع باسمك ثم عملك وشركتك تحته، فقد لا يكون القارئ سمع بك من قبل.",
           icon="role_card",
           note="Rana · Assistant, Head Office · Al-Hasan Holding Group",
           noteAr="رنا · مساعدة، المكتب الرئيسي · مجموعة الحسن القابضة"),
     "What is missing here?  “Kind regards, Rana”",
     "ما الناقص هنا؟ «مع التحية، رنا»",
     ["the date", "her job and her company", "a telephone number"],
     1, 4,
     "Her job and her company. Without them the reader does not know who to "
     "send the next question to.",
     "عملها وشركتها. بدونهما لا يعرف القارئ إلى من يرسل السؤال التالي.",
     "role_card", True),

    (teach("Now check the length. Seventy to a hundred words is four short "
           "paragraphs, and no more.",
           "تحقق الآن من الطول: من سبعين إلى مئة كلمة، أي أربع فقرات قصيرة "
           "لا أكثر.",
           icon="agenda",
           note="70–100 words",
           noteAr="٧٠–١٠٠ كلمة"),
     "Your draft is 160 words. What do you cut first?",
     "مسودتك ١٦٠ كلمة. ماذا تحذف أولاً؟",
     ["the list of all twelve company names",
      "the sentence saying when you started",
      "your job under your name"],
     0, 5,
     "The twelve names. Nobody reads a list in an introduction, and the "
     "four jobs already said it.",
     "الأسماء الاثنا عشر. لا أحد يقرأ قائمة في رسالة تعريف، والوظائف الأربع "
     "قالتها أصلاً.",
     "scissors", True),

    (None,
     "Check the grammar rule of this unit. Which line fails it?",
     "تحقق من قاعدة الوحدة. أي سطر يخالفها؟",
     ["I have joined head office in Damascus.",
      "I have started three weeks ago.",
      "We have worked with you since last year."],
     1, 5,
     "Three weeks ago is a finished time, so it must be “I started three "
     "weeks ago.”",
     "«قبل ثلاثة أسابيع» زمن منتهٍ، فالصواب «I started three weeks ago».",
     "no_edit", True),

    (None,
     "FOR or SINCE?  “I have worked here ____ three weeks.”",
     "for أم since؟ «أعمل هنا ____ ثلاثة أسابيع».",
     ["for", "since"], 0, 4,
     "Three weeks is a length of time, so FOR.",
     "ثلاثة أسابيع مدة زمنية، إذاً for.",
     "calendar2", True),

    (teach("Six checks before you send. Run them in order, every time.",
           "ست مراجعات قبل الإرسال، نفّذها بالترتيب في كل مرة.",
           icon="approve",
           note="present perfect once · past simple once · for/since · "
                "70–100 words · job under your name",
           noteAr="مضارع تام مرة · ماضٍ بسيط مرة · for/since · ٧٠–١٠٠ كلمة · "
                  "عملك تحت اسمك"),
     "Which check does the printed lesson NOT ask for?",
     "أي مراجعة لا يطلبها الدرس المطبوع؟",
     ["I used the present perfect at least once.",
      "I used three different tenses.",
      "My email is between 70 and 100 words."],
     1, 5,
     "Two tenses, used correctly, is the whole task. Three is not asked "
     "for and usually goes wrong.",
     "زمنان مستخدمان بدقة هما المطلوب كله. أما ثلاثة فلم تُطلب وغالباً ما "
     "تُخطئ.",
     "approve", True),
])

LESSON = common.quiz(
    unit=common.UNIT[1], number="Writing",
    title="Building an email to a new colleague",
    titleAr="بناء رسالة إلى زميل جديد",
    setting="Lesson 6 of the unit · the model email assembled one paragraph "
            "at a time",
    settingAr="الدرس السادس من الوحدة · بناء الرسالة النموذجية فقرة فقرة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("The four paragraphs, and why they are in that order",
          "الفقرات الأربع، ولماذا جاءت بهذا الترتيب", "agenda"),
         ("Where the present perfect does real work",
          "أين يعمل المضارع التام عملاً حقيقياً", "two_clocks"),
         ("How to close with an offer the reader will use",
          "كيف تختم بعرض يستخدمه القارئ", "email_confirm"),
         ("What to cut when the draft runs long",
          "ماذا تحذف حين تطول المسودة", "scissors")],
        "You are not writing an email. You are filling four boxes, in order, "
        "and then checking six things.",
        "أنت لا تكتب رسالة، بل تملأ أربع خانات بالترتيب ثم تتحقق من ستة أمور."),
    vocab=common.words(
        "Five words for writing", "خمس كلمات للكتابة",
        [("a draft", "a first version, before you check it", "مسودة",
          "نسخة أولى قبل المراجعة", "handwritten"),
         ("a paragraph", "a short block of sentences about one thing",
          "فقرة", "كتلة قصيرة من الجمل عن أمر واحد", "two_docs"),
         ("to introduce yourself", "to say who you are to somebody new",
          "يعرّف بنفسه", "يقول من هو لشخص جديد", "role_card"),
         ("a checklist", "a short list you run before you send", "قائمة تحقق",
          "قائمة قصيرة تراجعها قبل الإرسال", "approve"),
         ("to cut", "to take words out to make it shorter", "يحذف",
          "يُخرج كلمات ليصبح النص أقصر", "scissors")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Four paragraphs, two tenses and one narrow offer. The hard part of "
        "writing is not the English — it is deciding what does not go in.",
        "أربع فقرات، وزمنان، وعرض واحد محدد. الصعب في الكتابة ليس الإنكليزية، "
        "بل تقرير ما لا يدخل فيها.",
        "agenda"),
    discussion=common.talk(
        "Write your own four paragraphs now. Then give them to the person "
        "beside you and ask them one question: what did you want to know "
        "that I did not say?",
        "اكتب فقراتك الأربع الآن، ثم أعطها لمن بجانبك واسأله سؤالاً واحداً: "
        "ما الذي أردت معرفته ولم أقله؟",
        headline="Now write it", headlineAr="اكتبها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u1write")
