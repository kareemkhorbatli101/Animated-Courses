# -*- coding: utf-8 -*-
"""Text 2 — Tell, show, do."""
import common

P = [
 ("dental_surgery", "Three words, and the middle one", "ثلاث كلمات، والوسطى", [
   ("Tell, show, do is the oldest sequence in children's dentistry.",
    "«أخبر، وأرِ، وافعل» أقدم تسلسل في طبّ أسنان الأطفال.",
    [{"at": "sequence", "prop": "first_then", "label": "tell · show · do",
      "tone": "key", "big": True, "term": True}]),
   ("Tell is saying what will happen in words the child owns. Show is letting them see and feel it somewhere safe.",
    "«أخبر» أن تقول ما سيحدث بكلمات يملكها الطفل. و«أرِ» أن تدعه يرى ويحسّ في مكان آمن.",
    [{"at": "safe", "prop": "hand_first", "label": "somewhere safe first",
      "tone": "good", "big": True}]),
   ("Most of the trouble in a surgery comes from skipping the middle word.",
    "ومعظم المشاكل في غرفة العلاج تأتي من تخطّي الكلمة الوسطى.",
    [{"at": "skipping", "prop": "one_line_missing", "label": "the step that gets skipped",
      "tone": "bad", "big": True}]),
 ]),
 ("dental_surgery", "The buzzy one, on a hand", "الطنّانة، على يد", [
   ("A handpiece is the instrument that spins. Nobody at Fairgate says drill to a child under ten.",
    "قبضة الحفر هي الأداة التي تدور. ولا يقول أحد في فيرغيت «مثقاب» لطفل دون العاشرة.",
    [{"at": "handpiece", "prop": "hand_first", "label": "a handpiece — never “drill”",
      "tone": "key", "big": True, "term": True}]),
   ("On the back of a hand, with no bur fitted, it is a buzz and a tickle.",
    "وعلى ظهر اليد، دون سنّ حفر، تكون طنيناً ودغدغة.",
    [{"at": "tickle", "prop": "hand_first", "label": "a buzz and a tickle",
      "tone": "good", "big": True}]),
   ("The child learns that the noise and the feeling belong together. An unexplained noise is frightening. The same noise, already felt, is boring.",
    "فيتعلّم الطفل أن الصوت والإحساس يتلازمان. فالصوت غير المفسَّر مخيف. والصوت نفسه، بعد أن أُحسّ، مُملّ.",
    [{"at": "boring", "prop": "two_readings", "label": "frightening · or boring",
      "tone": "key", "big": True}]),
 ]),
 ("dental_surgery", "One real job", "مهمّة واحدة حقيقية", [
   ("Lucas Ferreira is five. He was shown the mirror, the suction and the air, on his hand and his thumbnail.",
    "لوكاس فيريرا في الخامسة. وأُريَ المرآة والشافط والهواء، على يده وعلى ظفر إبهامه.",
    [{"at": "thumbnail", "prop": "hand_first", "label": "shown on a thumbnail",
      "tone": "good", "big": True}]),
   ("Then he asked to hold the mirror himself. Mei-Ling let him. It cost ninety seconds.",
    "ثم طلب أن يحمل المرآة بنفسه. فسمحت له مي-لينغ. وكلّف ذلك تسعين ثانية.",
    [{"at": "ninety", "prop": "ninety_seconds", "label": "ninety seconds",
      "tone": "good", "big": True}]),
   ("Giving a child one real job is the other half of the technique. A child with a job is not a passenger.",
    "وإعطاء الطفل مهمّة واحدة حقيقية هو النصف الآخر من الأسلوب. فالطفل الذي له مهمّة ليس راكباً.",
    [{"at": "job", "prop": "roles_list", "label": "one real job",
      "tone": "key", "big": True}]),
 ]),
 ("practice_office", "Nothing new in the mouth", "لا شيء جديد في الفم", [
   ("The step that is skipped under pressure is always show, because show takes time and the diary is behind.",
    "والخطوة التي تُتخطّى تحت الضغط هي «أرِ» دائماً، لأنها تستغرق وقتاً والمواعيد متأخّرة.",
    [{"at": "time", "prop": "thirty_late", "label": "show costs time",
      "tone": "warn", "big": True}]),
   ("Lena Brandt looked at every appointment in the group where a child went home without treatment.",
    "نظرت لينا براندت في كل موعد في المجموعة عاد فيه طفل إلى البيت دون علاج.",
    [{"at": "every", "prop": "count_220", "label": "every appointment, in the group",
      "tone": "neutral"}]),
   ("In most of them, something had appeared in the mouth that the child had never seen. Every instrument is now on a hand first.",
    "وفي معظمها ظهر في الفم شيء لم يره الطفل قطّ. وكل أداة الآن تُعرض على يد أولاً.",
    [{"at": "hand", "prop": "hand_first", "label": "nothing new in the mouth",
      "tone": "good", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d8text2", unit=common.UNIT8, number="Text 2",
 title="Tell, show, do", titleAr="أخبر، وأرِ، وافعل",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Three words, in that order.",
    "ar": "ثلاث كلمات، بهذا الترتيب.", "icon": "agenda"},
   {"en": "One of them is always the one that gets dropped.",
    "ar": "وإحداها هي التي تُحذف دائماً.", "icon": "question"},
   {"en": "Listen for what a five-year-old was allowed to hold.",
    "ar": "انتبه لما سُمح لطفل في الخامسة بحمله.", "icon": "inspect"}],
  "teaser": {"en": "An unexplained noise is frightening. The same noise, already felt, is boring.",
             "ar": "الصوت غير المفسَّر مخيف. والصوت نفسه، بعد أن أُحسّ، مُملّ."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a handpiece", "ipa": "/ˈhænd.piːs/",
    "def": "the instrument that spins",
    "ar": "قبضة حفر", "arDef": "الأداة التي تدور", "icon": "valve"},
   {"term": "suction", "ipa": "/ˈsʌk.ʃən/",
    "def": "the small tube that removes water from the mouth",
    "ar": "شافط", "arDef": "الأنبوب الصغير الذي يسحب الماء من الفم", "icon": "water"},
   {"term": "a tickle", "ipa": "/ˈtɪk.əl/",
    "def": "a light touching feeling",
    "ar": "دغدغة", "arDef": "إحساس لمس خفيف", "icon": "patch"},
   {"term": "a passenger", "ipa": "/ˈpæs.ɪn.dʒər/",
    "def": "somebody carried along with no part to play",
    "ar": "راكب", "arDef": "من يُحمل بلا دور يؤدّيه", "icon": "lorry"},
   {"term": "Nothing new in the mouth.", "ipa": "",
    "def": "the rule that every instrument goes on a hand first",
    "ar": "لا شيء جديد في الفم.",
    "arDef": "القاعدة التي تجعل كل أداة تُعرض على يد أولاً", "icon": "block_rule"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "Show is the step that gets skipped when the diary is behind, and it is the step whose absence produces a screaming child. Put every instrument on a hand first, give the child one real job, and let nothing appear in the mouth that they have not already seen.",
  "ar": "«أرِ» هي الخطوة التي تُتخطّى عند تأخّر المواعيد، وهي الخطوة التي يُنتج غيابها طفلاً يصرخ. اعرض كل أداة على يد أولاً، وأعطِ الطفل مهمّة واحدة حقيقية، ولا تدع شيئاً يظهر في الفم لم يره من قبل.",
  "icon": "block_rule"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What are the three words, and which one gets skipped?",
    "ar": "ما الكلمات الثلاث، وأيّها تُتخطّى؟"},
   {"en": "What is a handpiece, and what word is not used to young children?",
    "ar": "ما قبضة الحفر، وأيّ كلمة لا تُستعمل مع الأطفال الصغار؟"},
   {"en": "Why show it on the back of a hand first?",
    "ar": "لماذا تُعرض على ظهر اليد أولاً؟"},
   {"en": "Why is boring the goal?",
    "ar": "لماذا الهدف هو الإملال؟"},
   {"en": "What happened with Lucas and the mirror, and how long did it take?",
    "ar": "ماذا حدث مع لوكاس والمرآة، وكم استغرق؟"},
   {"en": "What did Lena find, and what rule came out of it?",
    "ar": "ماذا وجدت لينا، وأيّ قاعدة نتجت عن ذلك؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Choose one instrument. Say out loud how you would show it to a five-year-old before it goes near their mouth, name the one job you would give them, and say what you would cut from the appointment to buy the ninety seconds.",
  "ar": "اختر أداة واحدة. وبيّن بصوت مسموع كيف ستعرضها على طفل في الخامسة قبل أن تقترب من فمه، وسمِّ المهمّة الواحدة التي ستعطيه، وقل ما ستحذفه من الموعد لتوفّر التسعين ثانية."},
)

if __name__ == "__main__":
    common.write(LESSON, "d8text2")
