/* Unit 8 — staged conversations, every line with its Arabic. */
EFP1.scene("u8-I", {
 "set": "counter",
 "cast": {
  "karim": {
   "rig": "m-20s-b",
   "name": "Mr Karim",
   "at": [
    0.15,
    0.52
   ],
   "scale": 0.92,
   "voice": "m",
   "rate": 1.02,
   "pitch": 1.04
  },
  "lina": {
   "rig": "f-30s-h",
   "name": "Lina",
   "at": [
    0.38,
    0.52
   ],
   "scale": 0.92,
   "voice": "f",
   "rate": 1.08,
   "pitch": 1.02
  },
  "tomas": {
   "rig": "m-50s-b",
   "name": "Mr Brennan",
   "at": [
    0.62,
    0.52
   ],
   "scale": 0.92,
   "voice": "m",
   "rate": 0.96,
   "pitch": 0.97
  },
  "nour": {
   "rig": "f-20s-b",
   "name": "Nour",
   "at": [
    0.85,
    0.52
   ],
   "scale": 0.92,
   "voice": "f",
   "rate": 1.04,
   "pitch": 1.08
  }
 },
 "lines": [
  {
   "who": "karim",
   "en": "Hello. I’m Karim, Mr Brennan’s colleague from the port. He was here an hour ago. I came to translate.",
   "ar": "مرحباً. أنا كريم، زميل السيد برينان في الميناء. كان هنا قبل ساعة. جئتُ لأترجم.",
   "face": "warm",
   "cam": {
    "shot": "mid"
   }
  },
  {
   "who": "lina",
   "en": "I remember. I told him: no prescription, no medicine. It’s the same answer in Arabic.",
   "ar": "أتذكّر. قلتُ له: لا وصفة، لا دواء. والجواب نفسه بالعربية."
  },
  {
   "who": "karim",
   "en": "He understood the words. He thought you didn’t understand him.",
   "ar": "هو فهم الكلمات. لكنه ظنّ أنكم لم تفهموه."
  },
  {
   "who": "tomas",
   "en": "I’m sorry. It’s my tablet for my blood pressure. Every morning, for nine years. And now I have nothing.",
   "ar": "أنا آسف. إنها حبّتي للضغط. كل صباح، منذ تسع سنوات. والآن ليس معي شيء."
  },
  {
   "who": "nour",
   "en": "Lina, when did he finish it? And where’s the rest of it?",
   "ar": "لينا، متى أنهى دواءه؟ وأين بقيّته؟"
  },
  {
   "who": "lina",
   "en": "I don’t know. I didn’t ask. He has no prescription, so the answer is no.",
   "ar": "لا أعرف. لم أسأل. ليس معه وصفة، إذن الجواب لا."
  },
  {
   "who": "nour",
   "en": "Maybe. But nobody asked him what happened, or when. Mr Brennan, I’m Nour. Can we start again?",
   "ar": "ربما. لكن أحداً لم يسأله ماذا حدث، ولا متى. سيد برينان، أنا نور. هل نبدأ من جديد؟"
  }
 ]
});
EFP1.scene("u8-A", {
 "set": "counter",
 "cast": {
  "karim": {
   "rig": "m-20s-b",
   "name": "Mr Karim",
   "at": [
    0.2,
    0.52
   ],
   "scale": 0.96,
   "voice": "m",
   "rate": 1.02,
   "pitch": 1.04
  },
  "nour": {
   "rig": "f-20s-b",
   "name": "Nour",
   "at": [
    0.5,
    0.52
   ],
   "scale": 0.96,
   "voice": "f",
   "rate": 1.04,
   "pitch": 1.08
  },
  "tomas": {
   "rig": "m-50s-b",
   "name": "Mr Brennan",
   "at": [
    0.8,
    0.52
   ],
   "scale": 0.96,
   "voice": "m",
   "rate": 0.96,
   "pitch": 0.97
  }
 },
 "lines": [
  {
   "who": "karim",
   "en": "Hello again. I’m Karim, Mr Brennan’s colleague from the port. I came to translate for him.",
   "ar": "مرحباً مجدداً. أنا كريم، زميل السيد برينان في الميناء. جئتُ لأترجم له.",
   "face": "warm",
   "cam": {
    "shot": "mid"
   }
  },
  {
   "who": "nour",
   "en": "Thank you, Mr Karim. Mr Brennan, I’m Nour, the pharmacist. Can I ask you a few questions first?",
   "ar": "شكراً لك يا سيد كريم. سيد برينان، أنا نور، الصيدلانية. هل يمكنني أن أطرح عليك بعض الأسئلة أولاً؟"
  },
  {
   "who": "tomas",
   "en": "Yes, of course. Thank you.",
   "ar": "نعم، طبعاً. شكراً لكِ."
  },
  {
   "who": "nour",
   "en": "When did you finish your medicine?",
   "ar": "متى أنهيتَ دواءك؟"
  },
  {
   "who": "karim",
   "en": "He finished it a few days ago.",
   "ar": "أنهاه قبل بضعة أيام."
  },
  {
   "who": "nour",
   "en": "Thank you. Mr Brennan, which day did you take your last tablet?",
   "ar": "شكراً. سيد برينان، في أي يوم أخذتَ آخر حبّة؟"
  },
  {
   "who": "tomas",
   "en": "On Friday. Last Friday, in the morning.",
   "ar": "يوم الجمعة. الجمعة الماضية، في الصباح."
  },
  {
   "who": "nour",
   "en": "So no tablet on Saturday, Sunday or today. Did you bring any more with you?",
   "ar": "إذن لم تأخذ أي حبّة يوم السبت ولا الأحد ولا اليوم. هل أحضرتَ معك كمية أخرى؟"
  },
  {
   "who": "tomas",
   "en": "No. I left it at home. My wife is sending it, but the post takes two weeks.",
   "ar": "لا. تركتُه في البيت. زوجتي سترسله، لكن البريد يستغرق أسبوعين."
  },
  {
   "who": "nour",
   "en": "When did you last see your doctor?",
   "ar": "متى رأيتَ طبيبك آخر مرة؟"
  },
  {
   "who": "tomas",
   "en": "Four months ago, before I travelled.",
   "ar": "قبل أربعة أشهر، قبل أن أسافر."
  },
  {
   "who": "nour",
   "en": "What did the doctor give you? A prescription, or a letter?",
   "ar": "ماذا أعطاك الطبيب؟ وصفة طبية، أم رسالة؟"
  },
  {
   "who": "tomas",
   "en": "A prescription for three months. My pharmacy at home kept it. I only have this photo.",
   "ar": "وصفة لثلاثة أشهر. صيدليتي في بلدي احتفظت بها. ليس معي إلا هذه الصورة."
  },
  {
   "who": "nour",
   "en": "Thank you. For this medicine, we need two things: a prescription and your passport. A photo isn’t a prescription.",
   "ar": "شكراً. لهذا الدواء نحتاج إلى شيئين: وصفة طبية وجواز سفرك. الصورة ليست وصفة طبية."
  },
  {
   "who": "karim",
   "en": "Can you give him an emergency supply? Just a few tablets?",
   "ar": "هل يمكنكِ أن تعطيه صرفاً طارئاً؟ بضع حبّات فقط؟"
  },
  {
   "who": "nour",
   "en": "Only our responsible pharmacist can decide, and only when the law here allows it.",
   "ar": "لا يقرّر ذلك إلا الصيدلي المسؤول عندنا، وفقط إذا سمح القانون هنا بذلك."
  },
  {
   "who": "tomas",
   "en": "I understand. So what can I do?",
   "ar": "فهمت. إذن ماذا أستطيع أن أفعل؟"
  },
  {
   "who": "nour",
   "en": "I can’t give you the medicine today. Please go to the walk-in clinic, two streets away. It’s open until six.",
   "ar": "لا أستطيع أن أعطيك الدواء اليوم. من فضلك اذهب إلى العيادة التي تستقبل دون موعد، على بُعد شارعين. إنها مفتوحة حتى السادسة."
  },
  {
   "who": "karim",
   "en": "The Rawda clinic? I know it. Does he need an appointment?",
   "ar": "عيادة الروضة؟ أعرفها. هل يحتاج إلى موعد؟"
  },
  {
   "who": "nour",
   "en": "No. Mr Brennan, take your passport and the photo. A doctor there can write a prescription. Then come back to us.",
   "ar": "لا. سيد برينان، خذ جواز سفرك والصورة. يستطيع الطبيب هناك أن يكتب لك وصفة. ثم عُد إلينا."
  },
  {
   "who": "nour",
   "en": "One more thing, Mr Brennan. You had no tablet for three days. How do you feel today?",
   "ar": "شيء آخر يا سيد برينان. لم تأخذ أي حبّة منذ ثلاثة أيام. كيف تشعر اليوم؟"
  },
  {
   "who": "tomas",
   "en": "Fine, I think. A little tired.",
   "ar": "بخير، على ما أظن. متعب قليلاً."
  },
  {
   "who": "nour",
   "en": "If you get a bad headache or chest pain, go to the hospital now. Don’t wait.",
   "ar": "إذا أصابك صداع شديد أو ألم في الصدر، فاذهب إلى المستشفى فوراً. لا تنتظر."
  },
  {
   "who": "tomas",
   "en": "Thank you. I’ll go to the clinic now, and I’ll bring the prescription back here.",
   "ar": "شكراً لكِ. سأذهب إلى العيادة الآن، وسأحضر الوصفة إلى هنا."
  }
 ]
});
EFP1.scene("u8-B", {
 "set": "counter",
 "cast": {
  "tomas": {
   "rig": "m-50s-b",
   "name": "Mr Brennan",
   "at": [
    0.3,
    0.52
   ],
   "scale": 1.0,
   "voice": "m",
   "rate": 0.96,
   "pitch": 0.97
  },
  "lina": {
   "rig": "f-30s-h",
   "name": "Lina",
   "at": [
    0.7,
    0.52
   ],
   "scale": 1.0,
   "voice": "f",
   "rate": 1.08,
   "pitch": 1.02
  }
 },
 "lines": [
  {
   "who": "tomas",
   "en": "Excuse me. I need this medicine, please. This is a photo of the box.",
   "ar": "عفواً. أحتاج إلى هذا الدواء من فضلك. هذه صورة العلبة.",
   "face": "warm",
   "cam": {
    "shot": "mid"
   }
  },
  {
   "who": "lina",
   "en": "Have you got a prescription?",
   "ar": "هل معك وصفة طبية؟"
  },
  {
   "who": "tomas",
   "en": "No, I haven’t. I only have the photo. I’m a visitor here.",
   "ar": "لا، ليس معي. معي الصورة فقط. أنا زائر هنا."
  },
  {
   "who": "lina",
   "en": "No prescription, no medicine.",
   "ar": "لا وصفة، لا دواء."
  },
  {
   "who": "tomas",
   "en": "But I take it every day. It’s for my blood pressure.",
   "ar": "لكنني آخذه كل يوم. إنه للضغط."
  },
  {
   "who": "lina",
   "en": "Sorry, that’s the rule. Next, please!",
   "ar": "آسفة، هذه هي القاعدة. التالي من فضلك!"
  },
  {
   "who": "tomas",
   "en": "Oh. OK. Thank you.",
   "ar": "آه. حسناً. شكراً."
  }
 ]
});
EFP1.scene("u8-R", {
 "set": "counter",
 "cast": {
  "karim": {
   "rig": "m-20s-b",
   "name": "Mr Karim",
   "at": [
    0.2,
    0.52
   ],
   "scale": 0.96,
   "voice": "m",
   "rate": 1.02,
   "pitch": 1.04
  },
  "nour": {
   "rig": "f-20s-b",
   "name": "Nour",
   "at": [
    0.5,
    0.52
   ],
   "scale": 0.96,
   "voice": "f",
   "rate": 1.04,
   "pitch": 1.08
  },
  "ines": {
   "rig": "f-20s-a",
   "name": "Mrs Duarte",
   "at": [
    0.8,
    0.52
   ],
   "scale": 0.96,
   "voice": "f",
   "rate": 0.98,
   "pitch": 1.12
  }
 },
 "lines": [
  {
   "who": "karim",
   "en": "Good morning, Nour. This is Mrs Duarte. She works with us at the port. She needs some help.",
   "ar": "صباح الخير يا نور. هذه السيدة دوارتي. تعمل معنا في الميناء. تحتاج إلى بعض المساعدة.",
   "face": "warm",
   "cam": {
    "shot": "mid"
   }
  },
  {
   "who": "nour",
   "en": "Good morning. Mrs Duarte, I’m Nour, the pharmacist. What happened?",
   "ar": "صباح الخير. سيدة دوارتي، أنا نور، الصيدلانية. ماذا حدث؟"
  },
  {
   "who": "ines",
   "en": "I ran out of my tablets. I take one every evening.",
   "ar": "نفدت حبوبي. آخذ حبّة كل مساء."
  },
  {
   "who": "nour",
   "en": "I see. When did you take the last one?",
   "ar": "فهمت. متى أخذتِ آخر حبّة؟"
  },
  {
   "who": "karim",
   "en": "She finished them a few days ago.",
   "ar": "أنهتها قبل بضعة أيام."
  },
  {
   "who": "nour",
   "en": "Thank you, Mr Karim. Mrs Duarte, which day was your last tablet?",
   "ar": "شكراً يا سيد كريم. سيدة دوارتي، في أي يوم كانت آخر حبّة؟"
  },
  {
   "who": "ines",
   "en": "On Wednesday, in the evening.",
   "ar": "يوم الأربعاء، في المساء."
  },
  {
   "who": "nour",
   "en": "Did you bring any more with you?",
   "ar": "هل أحضرتِ معكِ كمية أخرى؟"
  },
  {
   "who": "ines",
   "en": "No. I left the box in my flat, at home.",
   "ar": "لا. تركتُ العلبة في شقّتي، في بلدي."
  },
  {
   "who": "nour",
   "en": "When did you last see your doctor?",
   "ar": "متى رأيتِ طبيبكِ آخر مرة؟"
  },
  {
   "who": "karim",
   "en": "In January. She has no paper from him.",
   "ar": "في كانون الثاني. ليس معها أي ورقة منه."
  },
  {
   "who": "nour",
   "en": "Thank you. Mrs Duarte, is that right? What did the doctor give you?",
   "ar": "شكراً. سيدة دوارتي، هل هذا صحيح؟ ماذا أعطاكِ الطبيب؟"
  },
  {
   "who": "ines",
   "en": "Yes, January. He gave me a prescription, but my pharmacy at home kept it.",
   "ar": "نعم، في كانون الثاني. أعطاني وصفة، لكن صيدليتي في بلدي احتفظت بها."
  },
  {
   "who": "nour",
   "en": "Thank you. I can’t give you the tablets today. Please go to the walk-in clinic, two streets away. It’s open until one today.",
   "ar": "شكراً. لا أستطيع أن أعطيكِ الحبوب اليوم. من فضلكِ اذهبي إلى العيادة التي تستقبل دون موعد، على بُعد شارعين. إنها مفتوحة اليوم حتى الواحدة."
  },
  {
   "who": "ines",
   "en": "Do I need an appointment?",
   "ar": "هل أحتاج إلى موعد؟"
  },
  {
   "who": "nour",
   "en": "No. Take your passport. A doctor there can write a prescription. Then bring it back here.",
   "ar": "لا. خذي جواز سفركِ. يستطيع الطبيب هناك أن يكتب لكِ وصفة. ثم أحضريها إلى هنا."
  },
  {
   "who": "ines",
   "en": "Thank you. That’s very clear.",
   "ar": "شكراً لكِ. هذا واضح جداً."
  }
 ]
});
