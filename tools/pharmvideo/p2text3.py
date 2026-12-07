# -*- coding: utf-8 -*-
"""Unit 2 · Text 3 — A taxi with its meter running."""
import pcommon as P

PAR = [
 P.para("counter", "Four o'clock exactly", "الرابعة تماماً", [
  ("A woman arrived at four o'clock exactly. Grace had told her that morning that the bag would be ready after four.",
   "وصلت امرأة في الرابعة تماماً. وكانت غريس قد أخبرتها صباحاً أن الكيس سيكون جاهزاً بعد الرابعة.",
   [{"at": "four", "prop": "clock", "label": "four o’clock, exactly as promised", "tone": "neutral"}]),
  ("It was not ready. The surgery had answered the query at three, and the bench — the place where medicines are put together — was still on it.",
   "لم يكن جاهزاً. فقد أجابت العيادة عن الاستفسار في الثالثة، وما زال المنضد — المكان الذي تُجهَّز فيه الأدوية — يعمل عليه.",
   [{"at": "bench", "prop": "basket", "label": "the bench · where it is put together", "tone": "key", "term": True}]),
  ("Grace had gone home at two. Rosa was at the counter.",
   "كانت غريس قد ذهبت إلى بيتها في الثانية. وكانت روزا عند الكاونتر.",
   [{"at": "home", "prop": "promise_handover", "label": "the promiser has gone home", "tone": "warn", "big": True}]),
  ("There was a taxi outside with its meter running.",
   "وكانت هناك سيارة أجرة في الخارج وعدّادها يعمل.",
   [{"at": "meter", "prop": "taxi_meter", "label": "a meter, running", "tone": "bad", "big": True}])]),

 P.para("counter", "We, not Grace", "نحن، لا غريس", [
  ("There is a sentence people reach for here, and it is the wrong one: “My colleague told you that, not me.”",
   "هناك جملة يلجأ إليها الناس هنا، وهي الخاطئة: «زميلتي قالت لك ذلك، لا أنا».",
   [{"at": "wrong", "prop": "stop_hand", "label": "true, and no use at all", "tone": "bad", "big": True}]),
  ("It is true. It also tells her this pharmacy is a set of separate people rather than one place.",
   "إنها صحيحة. وهي أيضاً تخبرها أن هذه الصيدلية مجموعة أشخاص منفصلين لا مكان واحد.",
   [{"at": "separate", "icon": "split", "label": "separate people, not one place", "tone": "warn"}]),
  ("Rosa said, “We said after four, and it is not ready. I am sorry.”",
   "قالت روزا: «نحن قلنا بعد الرابعة، وهو ليس جاهزاً. أنا آسفة».",
   [{"at": "We", "prop": "we_said", "label": "we said · not she said", "tone": "key", "big": True, "term": True}]),
  ("A promise made at this counter belongs to this counter.",
   "فالوعد الذي يُقطع عند هذا الكاونتر يخصّ هذا الكاونتر.",
   [{"at": "belongs", "prop": "green_cross", "label": "the promise belongs to the counter", "tone": "good"}])]),

 P.para("counter", "A number, not soon", "رقم، لا «قريباً»", [
  ("Then the number. “It needs about twenty more minutes.”",
   "ثم الرقم: «يحتاج نحو عشرين دقيقة أخرى».",
   [{"at": "twenty", "prop": "clock", "label": "twenty more minutes", "tone": "good", "big": True}]),
  ("Not soon. Not shortly. A number, because a number can be planned around and soon cannot.",
   "لا «قريباً». ولا «بعد قليل». رقم، لأن الرقم يمكن التخطيط حوله و«قريباً» لا يمكن.",
   [{"at": "planned", "prop": "honest_time", "label": "a number can be planned around", "tone": "key", "big": True}]),
  ("Then something real about the taxi, because sorry does not pay a meter.",
   "ثم شيء حقيقي بشأن سيارة الأجرة، لأن الاعتذار لا يدفع العدّاد.",
   [{"at": "real", "prop": "taxi_meter", "label": "sorry does not pay a meter", "tone": "warn", "big": True}]),
  ("“We can deliver it this evening and you keep your taxi. Or you let it go, and we telephone you a cab and pay for it. Your choice.”",
   "«يمكننا توصيله هذا المساء وتحتفظين بسيارتك. أو تصرفينها، فنطلب لك سيارة وندفع ثمنها. الخيار لك».",
   [{"at": "choice", "prop": "van", "label": "two real choices · neither is waiting", "tone": "good", "big": True}])]),

 P.para("dispensary", "The next morning", "صباح اليوم التالي", [
  ("She took the delivery. The bag reached her at seven.",
   "اختارت التوصيل. ووصلها الكيس في السابعة.",
   [{"at": "seven", "prop": "van", "label": "delivered at seven", "tone": "good"}]),
  ("The next morning Rosa spoke to Grace, in the back, with the door shut.",
   "وفي صباح اليوم التالي تحدّثت روزا إلى غريس في الغرفة الخلفية والباب مغلق.",
   [{"at": "door", "prop": "chair", "label": "in the back, door shut", "tone": "neutral"}]),
  ("Not about the promise. The promise had been reasonable when it was made.",
   "لا عن الوعد. فقد كان الوعد معقولاً حين قُطع.",
   [{"at": "reasonable", "icon": "scale_fair", "label": "the promise was reasonable", "tone": "good"}]),
  ("About the handover: a time promised at nine has to be written somewhere the two o'clock person will find it.",
   "بل عن التسليم: الموعد الذي يُوعَد به في التاسعة يجب أن يُكتب حيث يجده من يعمل في الثانية.",
   [{"at": "written", "prop": "promise_handover", "label": "written where the next person finds it", "tone": "key", "big": True, "term": True}])]),
]

P.write(P.reading(
 id="p2text3", unit=P.UNIT2, number="Text 3",
 title="A taxi with its meter running", titleAr="سيارة أجرة وعدّادها يعمل",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Somebody who has gone home promised a patient a time.", "ar": "شخص ذهب إلى بيته وعد مريضة بموعد.", "icon": "clock_late"},
   {"en": "The time has come and the bag is not ready.", "ar": "جاء الموعد والكيس ليس جاهزاً.", "icon": "alert_mail"},
   {"en": "Listen for the first word out of Rosa's mouth.", "ar": "انتبه لأول كلمة تخرج من فم روزا.", "icon": "question"}],
  "teaser": {"en": "We said after four, and it is not ready.",
             "ar": "نحن قلنا بعد الرابعة، وهو ليس جاهزاً."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "the bench", "ipa": "/bentʃ/",
    "def": "the place in the dispensary where medicines are put together",
    "ar": "المنضد", "arDef": "المكان في غرفة التحضير حيث تُجهَّز الأدوية", "icon": "factory"},
   {"term": "to deliver", "ipa": "/dɪˈlɪv.ər/",
    "def": "to take a medicine to somebody's home",
    "ar": "يوصّل", "arDef": "أن تأخذ الدواء إلى بيت أحدهم", "icon": "lorry"},
   {"term": "a handover", "ipa": "/ˈhæn.dəʊ.vər/",
    "def": "telling the next person what they need to know",
    "ar": "تسليم", "arDef": "إخبار الشخص التالي بما يحتاج معرفته", "icon": "handshake"},
   {"term": "We said after four.", "ipa": "",
    "def": "owning a promise somebody else made",
    "ar": "نحن قلنا بعد الرابعة.",
    "arDef": "تحمّل وعد قطعه شخص آخر", "icon": "role_card"},
   {"term": "It needs about twenty more minutes.", "ipa": "",
    "def": "a number, because soon cannot be planned around",
    "ar": "يحتاج نحو عشرين دقيقة أخرى.",
    "arDef": "رقم، لأن «قريباً» لا يمكن التخطيط حولها", "icon": "clock_fast"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Own the promise with we, give a number rather than soon, and offer something that costs the pharmacy rather than the patient. Then fix the handover, not the person.",
  "ar": "تحمّل الوعد بـ«نحن»، وأعطِ رقماً لا «قريباً»، واعرض شيئاً يكلّف الصيدلية لا المريضة. ثم أصلِح التسليم، لا الشخص.",
  "icon": "handshake"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What had Grace promised, and what was the position at four?",
    "ar": "بماذا وعدت غريس، وما كان الوضع في الرابعة؟"},
   {"en": "What sentence does the text call the wrong one, and why?",
    "ar": "أي جملة يسمّيها النص الخاطئة، ولماذا؟"},
   {"en": "What did Rosa say first, and what is the point of “we”?",
    "ar": "ماذا قالت روزا أولاً، وما فائدة «نحن»؟"},
   {"en": "Why a number rather than “soon”?",
    "ar": "لماذا رقم بدل «قريباً»؟"},
   {"en": "What two choices did Rosa offer, and which was taken?",
    "ar": "ما الخياران اللذان عرضتهما روزا، وأيهما اختير؟"},
   {"en": "What did Rosa raise the next day, and what did she not raise?",
    "ar": "ما الذي أثارته روزا في اليوم التالي، وما الذي لم تُثِره؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Rosa decided the promise itself had been reasonable and only the handover was at fault. Do you agree? Name a promise your own counter makes every day that depends on somebody else being told about it, and say how it gets passed on.",
  "ar": "رأت روزا أن الوعد نفسه كان معقولاً وأن الخلل في التسليم وحده. هل توافق؟ اذكر وعداً يقطعه كاونترك يومياً ويعتمد على إخبار شخص آخر به، وبيّن كيف يُنقل."},
), "p2text3")
