# -*- coding: utf-8 -*-
"""Unit 3 · Conversation 1 — The query passes to me."""
import pcommon as P

G = {"name": "Grace", "role": "Counter assistant, Millbrook", "roleAr": "مساعدة الكاونتر، ميلبروك",
     "place": "the dispensary", "placeAr": "غرفة التحضير", "backdrop": "dispensary",
     "side": "left", "look": "chen", "color": "#6aa9f5",
     "voice": "en-US-JennyNeural", "rate": "-6%"}
R = {"name": "Rosa", "role": "Pharmacist", "roleAr": "صيدلانية",
     "place": "the dispensary", "placeAr": "غرفة التحضير", "backdrop": "dispensary",
     "side": "right", "look": "maya", "color": "#2fb9a8",
     "voice": "en-US-AvaNeural", "rate": "-6%"}

D = [
 ("G", "Rosa, before I go. I have one query open.", "روزا، قبل أن أذهب. عندي استفسار واحد مفتوح.", "neutral",
  [{"at": "open", "prop": "query_book", "label": "one query open", "tone": "key", "term": True}]),
 ("R", "Go on.", "تفضّلي.", "neutral", []),
 ("G", "Mrs Demir. There is no date on her prescription, so I rang Riverside at two.",
  "السيدة دمير. لا تاريخ على وصفتها، فاتصلت بريفرسايد في الثانية.", "neutral",
  [{"at": "date", "prop": "no_date", "label": "no date on the paper", "tone": "warn"}]),
 ("R", "And?", "و؟", "neutral", []),
 ("G", "They said they would ring back today. They have not.",
  "قالوا إنهم سيتصلون اليوم. ولم يتصلوا.", "concerned",
  [{"at": "not", "icon": "phone_off", "label": "no answer yet", "tone": "bad"}]),
 ("R", "And you are off tomorrow.", "وأنت في عطلة غداً.", "neutral",
  [{"at": "off", "icon": "calendar2", "label": "off tomorrow", "tone": "warn"}]),
 ("G", "Thursday too.", "والخميس أيضاً.", "neutral", []),
 ("R", "Then say the sentence.", "إذاً قولي الجملة.", "firm",
  [{"at": "sentence", "prop": "promise_handover", "label": "say it out loud", "tone": "key", "big": True}]),
 ("G", "The query on Mrs Demir's prescription passes to you.",
  "الاستفسار على وصفة السيدة دمير ينتقل إليك.", "neutral",
  [{"at": "passes", "prop": "query_held", "label": "it passes to you", "tone": "key", "big": True, "term": True}]),
 ("R", "I accept it. Say what I am waiting for.",
  "أقبله. قولي ما أنتظره.", "warm",
  [{"at": "accept", "icon": "approve", "label": "I accept it", "tone": "good", "big": True}]),
 ("G", "A date from Riverside Surgery, by telephone or in writing.",
  "تاريخاً من عيادة ريفرسايد، بالهاتف أو كتابةً.", "neutral",
  [{"at": "date", "prop": "channel_surgery", "label": "from the surgery, not the patient", "tone": "key", "term": True}]),
 ("R", "And if it has not come by ten tomorrow?",
  "وإن لم يأتِ حتى العاشرة غداً؟", "neutral", []),
 ("G", "Ring them again, and ring her.", "اتصلي بهم مرة أخرى، واتصلي بها.", "neutral",
  [{"at": "her", "prop": "handset", "label": "ring her as well", "tone": "good", "big": True}]),
 ("R", "Good. Write all four lines in the book under my name, not yours.",
  "جيد. اكتبي الأسطر الأربعة في الدفتر تحت اسمي، لا اسمك.", "firm",
  [{"at": "name", "prop": "tick_vs_name", "label": "under my name, not yours", "tone": "key", "big": True}]),
 ("G", "Why under yours? I raised it.", "لماذا تحت اسمك؟ أنا من رفعه.", "concerned", []),
 ("R", "Because your name on a Wednesday means nobody.",
  "لأن اسمك يوم الأربعاء يعني لا أحد.", "firm",
  [{"at": "nobody", "prop": "query_held", "label": "her name on a Wednesday means nobody", "tone": "bad", "big": True}]),
 ("G", "That is a horrible way to put it.", "طريقة بشعة في القول.", "neutral", []),
 ("R", "It is. It is also why she waited a day last month.",
  "نعم. وهو أيضاً سبب انتظارها يوماً كاملاً الشهر الماضي.", "concerned",
  [{"at": "waited", "icon": "clock_late", "label": "a day, last month", "tone": "bad"}]),
 ("G", "It is written. Your name, ten o'clock, two calls.",
  "كُتب. اسمك، العاشرة، مكالمتان.", "warm",
  [{"at": "written", "prop": "query_book", "label": "written, with a time and a plan", "tone": "good", "big": True}]),
 ("R", "Then enjoy your two days.", "إذاً استمتعي بيوميك.", "warm", []),
]

P.write(P.dialogue(
 id="p3conv1", unit=P.UNIT3, number="Conversation 1",
 title="The query passes to me", titleAr="الاستفسار ينتقل إليّ",
 setting="Millbrook Pharmacy, the dispensary, twenty to six on a Tuesday. Grace has her coat on.",
 settingAr="صيدلية ميلبروك، غرفة التحضير، السادسة إلا عشرين مساء الثلاثاء. غريس بمعطفها.",
 speakers={"G": G, "R": R},
 preview={
  "headline": "Before you listen", "headlineAr": "قبل الاستماع",
  "lines": [
   {"en": "A question to the surgery has had no answer.", "ar": "سؤال إلى العيادة لم يأتِ جوابه.", "icon": "phone_off"},
   {"en": "The person who asked it is going on leave.", "ar": "ومن سأله ذاهب في عطلة.", "icon": "calendar2"},
   {"en": "Listen for the four things Grace writes down.", "ar": "انتبه للأمور الأربعة التي تكتبها غريس.", "icon": "ledger"}],
  "teaser": {"en": "Your name on a Wednesday means nobody.", "ar": "اسمك يوم الأربعاء يعني لا أحد."}},
 vocab={
  "headline": "Useful language", "headlineAr": "لغة مفيدة",
  "items": [
   {"term": "I have one query open.", "ipa": "", "def": "declaring an unfinished question",
    "ar": "عندي استفسار واحد مفتوح.", "arDef": "الإعلان عن سؤال لم يُحسم", "icon": "hold_back"},
   {"term": "It passes to you.", "ipa": "", "def": "naming the new holder out loud",
    "ar": "ينتقل إليك.", "arDef": "تسمية الحامل الجديد بصوت مسموع", "icon": "delegate"},
   {"term": "I accept it.", "ipa": "", "def": "the other half of a handover",
    "ar": "أقبله.", "arDef": "النصف الآخر من التسليم", "icon": "approve"},
   {"term": "Say what I am waiting for.", "ipa": "", "def": "asking for the exact thing expected",
    "ar": "قل ما أنتظره.", "arDef": "طلب الشيء المنتظر بدقة", "icon": "question"},
   {"term": "And if it has not come by ten?", "ipa": "", "def": "fixing a time to act",
    "ar": "وإن لم يأتِ حتى العاشرة؟", "arDef": "تحديد وقت للتصرف", "icon": "clock_fast"}]},
 dialogue=P.turns(D),
 takeaway={
  "en": "A handover has two halves: it passes to you, and I accept it. Then four lines in the book — whose it is, what is awaited, from whom, and by when.",
  "ar": "التسليم نصفان: ينتقل إليك، وأقبله. ثم أربعة أسطر في الدفتر — لمن هو، وما المنتظر، وممّن، وحتى متى.",
  "icon": "delegate"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What is missing from Mrs Demir's prescription?", "ar": "ما الناقص في وصفة السيدة دمير؟"},
   {"en": "When did Grace ring, and what was she promised?", "ar": "متى اتصلت غريس، وبماذا وُعِدت؟"},
   {"en": "Which two days is Grace away?", "ar": "في أي يومين تغيب غريس؟"},
   {"en": "What are the two halves of the handover sentence?", "ar": "ما نصفا جملة التسليم؟"},
   {"en": "Why must the entry carry Rosa's name?", "ar": "لماذا يجب أن يحمل التدوين اسم روزا؟"},
   {"en": "What happens if no date has arrived by ten?", "ar": "ماذا يحدث إن لم يصل تاريخ حتى العاشرة؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "In threes, hand over one open query at the end of a shift. The holder must name four things; the receiver must repeat them back wrong once, so the holder has to correct them.",
  "ar": "في مجموعات ثلاثية، سلّموا استفساراً مفتوحاً واحداً في نهاية الدوام. على الحامل تسمية أربعة أمور، وعلى المستلم إعادتها خطأً مرة واحدة ليصحّحها الحامل."},
), "p3conv1")
