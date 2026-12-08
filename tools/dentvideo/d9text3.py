# -*- coding: utf-8 -*-
"""Text 3 — Which of these means ring us."""
import common

P = [
 ("practice_office", "Two ways it goes wrong", "طريقتان للخطأ", [
   ("Two things can go wrong after treatment. The patient rings about something that does not matter.",
    "أمران يمكن أن يسوءا بعد العلاج. أن يتّصل المريض عن شيء لا يهمّ.",
    [{"at": "rings", "prop": "ring_us_three", "label": "ringing about nothing",
      "tone": "neutral", "big": True}]),
   ("Or the patient does not ring about something that does. That is the dangerous one.",
    "أو ألّا يتّصل عن شيء يهمّ. وهذا هو الخطر.",
    [{"at": "not", "prop": "ring_us_three", "label": "not ringing · the dangerous one",
      "tone": "bad", "big": True}]),
   ("And practices accidentally train for the dangerous one, by saying ring if you are worried.",
    "والعيادات تدرّب على الخطر بالخطأ، بقولها: اتّصل إن قلقت.",
    [{"at": "worried", "prop": "closed_question", "label": "“ring if you are worried”",
      "tone": "bad", "big": True}]),
 ]),
 ("dental_surgery", "Worry is not a clinical sign", "القلق ليس علامة سريرية", [
   ("Ring if you are worried puts the whole decision on the person with the least information in the building.",
    "«اتّصل إن قلقت» تضع القرار كله على أقلّ من يملك معلومات في المبنى.",
    [{"at": "decision", "prop": "ring_us_three", "label": "the decision, on the wrong person",
      "tone": "bad", "big": True}]),
   ("Marguerite Vance bit her own numb lip badly in a sandwich shop, two hours after a lower injection.",
    "عضّت مارغريت فانس شفتها المخدَّرة بشدّة في متجر شطائر، بعد ساعتين من حُقنة سفلية.",
    [{"at": "bit", "prop": "the_clot", "label": "a numb lip, bitten",
      "tone": "bad", "big": True}]),
   ("She did not ring, because it was her own fault and she was embarrassed. Nobody had warned her it could happen.",
    "ولم تتّصل، لأنه خطؤها وكانت محرَجة. ولم يحذّرها أحد من إمكانية حدوثه.",
    [{"at": "embarrassed", "prop": "never_nuisance", "label": "her own fault · so no call",
      "tone": "bad", "big": True}]),
 ]),
 ("dental_surgery", "Three signs, named out loud", "ثلاث علامات، تُسمّى بصوت مسموع", [
   ("So Fairgate stopped saying ring if you are worried, and started naming three signs in the chair.",
    "فتوقّفت فيرغيت عن قول «اتّصل إن قلقت»، وبدأت تسمّي ثلاث علامات في الكرسي.",
    [{"at": "three", "prop": "ring_us_three", "label": "three signs, not worry",
      "tone": "good", "big": True, "term": True}]),
   ("Bleeding that is still soaking gauze after an hour. Swelling that is worse on the second day rather than better.",
    "نزف لا يزال يُشبع الشاش بعد ساعة. وتورّم يسوء في اليوم الثاني لا يتحسّن.",
    [{"at": "soaking", "prop": "ring_us_three", "label": "bleeding · swelling",
      "tone": "warn", "big": True}]),
   ("And a temperature, which here means a fever — the body hot all over, not the face hot in one place.",
    "وحرارة، وتعني هنا حُمّى — الجسد حارّ كلّه، لا الوجه حارّ في موضع.",
    [{"at": "fever", "icon": "flag_alert", "label": "all over, not one place",
      "tone": "warn", "big": True, "term": True}]),
 ]),
 ("practice_office", "The last five words", "الكلمات الخمس الأخيرة", [
   ("Then the sentence that goes with them: if any of those three happen, ring, even at midnight.",
    "ثم الجملة التي ترافقها: إن حدث أيّ من هذه الثلاثة، فاتّصل، ولو في منتصف الليل.",
    [{"at": "midnight", "prop": "ring_us_three", "label": "ring, even at midnight",
      "tone": "good", "big": True}]),
   ("And you will not be a nuisance. Those five words are not politeness — they are why the call gets made.",
    "ولن تكون مُثقلاً. وهذه الكلمات الخمس ليست تأدّباً — بل هي سبب إجراء الاتصال.",
    [{"at": "nuisance", "prop": "never_nuisance", "label": "the five words that matter",
      "tone": "key", "big": True}]),
   ("Every patient who did not ring says the same thing afterwards. I did not want to bother anybody.",
    "وكل مريض لم يتّصل يقول الأمر نفسه بعد ذلك: لم أرد أن أُزعج أحداً.",
    [{"at": "bother", "prop": "never_nuisance", "label": "“I did not want to bother anybody”",
      "tone": "bad", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d9text3", unit=common.UNIT9, number="Text 3",
 title="Which of these means ring us", titleAr="أيّ من هذه يعني اتّصل بنا",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "One patient did not ring. Another rang at eleven at night.",
    "ar": "مريضة لم تتّصل. وآخر اتّصل في الحادية عشرة ليلاً.", "icon": "phone_call"},
   {"en": "Both of them nearly made the other decision.",
    "ar": "وكلاهما كاد يتّخذ القرار الآخر.", "icon": "variance"},
   {"en": "Listen for the three named signs.",
    "ar": "انتبه للعلامات الثلاث المسمّاة.", "icon": "flag_alert"}],
  "teaser": {"en": "Worry is not a clinical sign.",
             "ar": "القلق ليس علامة سريرية."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "swelling", "ipa": "/ˈswel.ɪŋ/",
    "def": "a part of the body becoming larger",
    "ar": "تورّم", "arDef": "جزء من الجسد يكبر", "icon": "growth_arrow"},
   {"term": "a temperature", "ipa": "/ˈtem.prə.tʃər/",
    "def": "a fever — the body hot all over",
    "ar": "حرارة", "arDef": "حُمّى — الجسد حارّ كلّه", "icon": "flag_alert"},
   {"term": "a nuisance", "ipa": "/ˈnjuː.səns/",
    "def": "somebody who is a trouble or a bother",
    "ar": "مُثقِل", "arDef": "من يكون عبئاً أو إزعاجاً", "icon": "question"},
   {"term": "to soak through", "ipa": "/səʊk/",
    "def": "to pass through and wet something completely",
    "ar": "أن يتشبّع", "arDef": "أن ينفذ ويبلّل شيئاً تماماً", "icon": "water"},
   {"term": "If any of those three happen, ring, even at midnight.", "ipa": "",
    "def": "the sentence that replaces ring if you are worried",
    "ar": "إن حدث أيّ من هذه الثلاثة، فاتّصل، ولو في منتصف الليل.",
    "arDef": "الجملة التي تحلّ محلّ «اتّصل إن قلقت»", "icon": "phone_call"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "Ring if you are worried hands the decision to the person with the least information, and worry is not a clinical sign. Name three signs out loud, say ring even at midnight, and finish with you will not be a nuisance — that is the part that makes the call happen.",
  "ar": "«اتّصل إن قلقت» تسلّم القرار لأقلّ من يملك معلومات، والقلق ليس علامة سريرية. سمِّ ثلاث علامات بصوت مسموع، وقل «اتّصل ولو في منتصف الليل»، واختم بـ«لن تكون مُثقلاً» — فهذا هو الجزء الذي يُنجز الاتصال.",
  "icon": "phone_call"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What are the two things that can go wrong after treatment?",
    "ar": "ما الأمران اللذان يمكن أن يسوءا بعد العلاج؟"},
   {"en": "What is wrong with ring if you are worried?",
    "ar": "ما العيب في «اتّصل إن قلقت»؟"},
   {"en": "What happened to Marguerite, and why did she not ring?",
    "ar": "ماذا حدث لمارغريت، ولماذا لم تتّصل؟"},
   {"en": "What are the three named signs?",
    "ar": "ما العلامات الثلاث المسمّاة؟"},
   {"en": "What does a temperature mean here, and what does it not mean?",
    "ar": "ماذا تعني الحرارة هنا، وماذا لا تعني؟"},
   {"en": "Why do the last five words matter?",
    "ar": "لماذا تهمّ الكلمات الخمس الأخيرة؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Name the three signs you would want a patient to telephone about after a procedure you do. Say them out loud as you would in the chair, and finish with the sentence that makes the call likely rather than polite.",
  "ar": "سمِّ العلامات الثلاث التي تريد أن يتّصل المريض بسببها بعد إجراء تجريه. وقلها بصوت مسموع كما تقولها في الكرسي، واختم بالجملة التي تجعل الاتصال مرجّحاً لا مؤدَّباً."},
)

if __name__ == "__main__":
    common.write(LESSON, "d9text3")
