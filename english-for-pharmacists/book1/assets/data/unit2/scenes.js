/* Unit 2 — staged conversations, every line with its Arabic. */
EFP1.scene("u2-I", {
 "set": "counter",
 "cast": {
  "suhaila": {
   "rig": "f-50s-a",
   "name": "Mrs Suhaila",
   "at": [
    0.2,
    0.52
   ],
   "scale": 0.96,
   "voice": "f",
   "rate": 0.9,
   "pitch": 0.95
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
  "faris": {
   "rig": "m-50s-a",
   "name": "Mr Faris",
   "at": [
    0.8,
    0.52
   ],
   "scale": 0.96,
   "voice": "m",
   "rate": 0.94,
   "pitch": 0.9
  }
 },
 "lines": [
  {
   "who": "suhaila",
   "en": "Good morning, Nour. My medicine, please. My sister Nadia is coming for hers later.",
   "ar": "صباح الخير يا نور. دوائي من فضلكِ. أختي نادية ستأتي لتأخذ دواءها لاحقاً.",
   "face": "warm",
   "cam": {
    "shot": "mid"
   }
  },
  {
   "who": "nour",
   "en": "Good morning! One moment, please… Here we are. Oraibi?",
   "ar": "صباح الخير! لحظة من فضلكِ... ها هو. عريبي؟"
  },
  {
   "who": "suhaila",
   "en": "Yes, that’s me. Thank you, dear.",
   "ar": "نعم، أنا هي. شكراً يا عزيزتي."
  },
  {
   "who": "nour",
   "en": "You’re welcome. Have a nice day!",
   "ar": "عفواً. أتمنى لكِ يوماً سعيداً!"
  },
  {
   "who": "suhaila",
   "en": "You too. Goodbye!",
   "ar": "ولكِ أيضاً. مع السلامة!"
  },
  {
   "who": "faris",
   "en": "Nour, this bag says Suhaila Oraibi. Which Oraibi did you just give her?",
   "ar": "نور، هذا الكيس مكتوب عليه سهيلة عريبي. أيّ عريبي أعطيتِها قبل قليل؟"
  },
  {
   "who": "nour",
   "en": "The one on top… Oh no. That was Nadia’s.",
   "ar": "الذي كان في الأعلى... يا إلهي. كان كيس نادية."
  },
  {
   "who": "faris",
   "en": "So Mrs Suhaila has her sister’s medicine. Please call her now, before she opens it.",
   "ar": "إذن السيدة سهيلة معها دواء أختها. اتصلي بها الآن من فضلكِ، قبل أن تفتحه."
  },
  {
   "who": "nour",
   "en": "I’m calling her now. I’m so sorry, Mr Faris.",
   "ar": "سأتصل بها الآن. أنا آسفة جداً يا سيد فارس."
  }
 ]
});
EFP1.scene("u2-A", {
 "set": "counter",
 "cast": {
  "suhaila": {
   "rig": "f-50s-a",
   "name": "Mrs Suhaila",
   "at": [
    0.3,
    0.52
   ],
   "scale": 1.0,
   "voice": "f",
   "rate": 0.9,
   "pitch": 0.95
  },
  "nour": {
   "rig": "f-20s-b",
   "name": "Nour",
   "at": [
    0.7,
    0.52
   ],
   "scale": 1.0,
   "voice": "f",
   "rate": 1.04,
   "pitch": 1.08
  }
 },
 "lines": [
  {
   "who": "suhaila",
   "en": "Good morning, Nour. My medicine, please. My sister Nadia is coming for hers later.",
   "ar": "صباح الخير يا نور. دوائي من فضلكِ. أختي نادية ستأتي لتأخذ دواءها لاحقاً.",
   "face": "warm",
   "cam": {
    "shot": "mid"
   }
  },
  {
   "who": "nour",
   "en": "Good morning! Of course. Can I take your full name, please?",
   "ar": "صباح الخير! طبعاً. ما اسمكِ الكامل من فضلكِ؟"
  },
  {
   "who": "suhaila",
   "en": "Suhaila Oraibi. You know me, dear!",
   "ar": "سهيلة عريبي. أنتِ تعرفينني يا عزيزتي!"
  },
  {
   "who": "nour",
   "en": "I do! It’s just routine, for every bag. And your date of birth?",
   "ar": "طبعاً أعرفكِ! إنه إجراء روتيني لكل كيس. وما تاريخ ميلادكِ؟"
  },
  {
   "who": "suhaila",
   "en": "The ninth of October, nineteen forty-nine.",
   "ar": "التاسع من تشرين الأول (أكتوبر)، عام 1949."
  },
  {
   "who": "nour",
   "en": "Thank you. That isn’t the date on your bag. Can you check it for me?",
   "ar": "شكراً. هذا ليس التاريخ المكتوب على كيسكِ. هل يمكنكِ أن تتأكّدي منه؟"
  },
  {
   "who": "suhaila",
   "en": "Oh, sorry! That’s Nadia’s birthday. Mine is the fourteenth of March, nineteen fifty-two.",
   "ar": "أوه، آسفة! هذا تاريخ ميلاد نادية. تاريخ ميلادي الرابع عشر من آذار (مارس)، عام 1952."
  },
  {
   "who": "nour",
   "en": "So that’s Suhaila Oraibi, the fourteenth of March, nineteen fifty-two. Is that right?",
   "ar": "إذن: سهيلة عريبي، الرابع عشر من آذار، عام 1952. هل هذا صحيح؟"
  },
  {
   "who": "suhaila",
   "en": "Yes, that’s right.",
   "ar": "نعم، صحيح."
  },
  {
   "who": "nour",
   "en": "Thank you. That matches. Here’s your bag, with your name on it.",
   "ar": "شكراً. هذا مطابق. تفضّلي كيسكِ، وعليه اسمكِ."
  },
  {
   "who": "suhaila",
   "en": "You’re very careful, Nour. Good!",
   "ar": "أنتِ حريصة جداً يا نور. هذا جيد!"
  },
  {
   "who": "nour",
   "en": "Thank you. And Nadia’s bag is here for her, when she comes.",
   "ar": "شكراً. وكيس نادية هنا ينتظرها عندما تأتي."
  }
 ]
});
EFP1.scene("u2-B", {
 "set": "counter",
 "cast": {
  "suhaila": {
   "rig": "f-50s-a",
   "name": "Mrs Suhaila",
   "at": [
    0.3,
    0.52
   ],
   "scale": 1.0,
   "voice": "f",
   "rate": 0.9,
   "pitch": 0.95
  },
  "nour": {
   "rig": "f-20s-b",
   "name": "Nour",
   "at": [
    0.7,
    0.52
   ],
   "scale": 1.0,
   "voice": "f",
   "rate": 1.04,
   "pitch": 1.08
  }
 },
 "lines": [
  {
   "who": "suhaila",
   "en": "Good morning, Nour. My medicine, please. Jad is waiting outside in the car.",
   "ar": "صباح الخير يا نور. دوائي من فضلكِ. جاد ينتظر في السيارة في الخارج.",
   "face": "warm",
   "cam": {
    "shot": "mid"
   }
  },
  {
   "who": "nour",
   "en": "Good morning, Mrs Oraibi! One moment, please.",
   "ar": "صباح الخير يا سيدة عريبي! لحظة من فضلكِ."
  },
  {
   "who": "suhaila",
   "en": "Thank you, dear. Sorry, I’m in a hurry today.",
   "ar": "شكراً يا عزيزتي. آسفة، أنا مستعجلة اليوم."
  },
  {
   "who": "nour",
   "en": "No problem. Here we are. Oraibi? This one.",
   "ar": "لا مشكلة. ها هو. عريبي؟ هذا هو."
  },
  {
   "who": "suhaila",
   "en": "Yes, that’s me. Thank you.",
   "ar": "نعم، أنا هي. شكراً."
  },
  {
   "who": "nour",
   "en": "You’re welcome. Is there anything else today?",
   "ar": "عفواً. هل تحتاجين إلى شيء آخر اليوم؟"
  },
  {
   "who": "suhaila",
   "en": "No, that’s all. Oh — Nadia is coming for hers at eleven. Is it ready?",
   "ar": "لا، هذا كل شيء. آه، نادية ستأتي لتأخذ دواءها الساعة الحادية عشرة. هل هو جاهز؟"
  },
  {
   "who": "nour",
   "en": "Yes, it’s here. It’s the other Oraibi bag.",
   "ar": "نعم، إنه هنا. إنه كيس عريبي الآخر."
  },
  {
   "who": "suhaila",
   "en": "Lovely. Goodbye, dear!",
   "ar": "رائع. مع السلامة يا عزيزتي!"
  }
 ]
});
EFP1.scene("u2-R", {
 "set": "counter",
 "cast": {
  "jad": {
   "rig": "m-20s-a",
   "name": "Jad",
   "at": [
    0.3,
    0.52
   ],
   "scale": 1.0,
   "voice": "m",
   "rate": 1.06,
   "pitch": 1.06
  },
  "nour": {
   "rig": "f-20s-b",
   "name": "Nour",
   "at": [
    0.7,
    0.52
   ],
   "scale": 1.0,
   "voice": "f",
   "rate": 1.04,
   "pitch": 1.08
  }
 },
 "lines": [
  {
   "who": "jad",
   "en": "Hi, Nour. I’m collecting for my grandmother today. She’s at home with a cold.",
   "ar": "مرحباً يا نور. جئت اليوم لأستلم دواء جدّتي. هي في البيت، عندها زكام.",
   "face": "warm",
   "cam": {
    "shot": "mid"
   }
  },
  {
   "who": "nour",
   "en": "Hello, Jad. Of course. Can I take her full name, please?",
   "ar": "أهلاً يا جاد. طبعاً. ما اسمها الكامل من فضلك؟"
  },
  {
   "who": "jad",
   "en": "Suhaila Oraibi.",
   "ar": "سهيلة عريبي."
  },
  {
   "who": "nour",
   "en": "Thank you. And her date of birth?",
   "ar": "شكراً. وما تاريخ ميلادها؟"
  },
  {
   "who": "jad",
   "en": "The fourteenth of March, nineteen fifty-two.",
   "ar": "الرابع عشر من آذار، عام 1952."
  },
  {
   "who": "nour",
   "en": "So that’s Suhaila Oraibi, the fourteenth of March, nineteen fifty-two. That matches. Here’s your grandmother’s bag.",
   "ar": "إذن سهيلة عريبي، الرابع عشر من آذار، عام 1952. هذا مطابق. تفضّل كيس جدّتك."
  },
  {
   "who": "jad",
   "en": "Thanks. And Auntie Nadia’s bag, please. I always take hers too.",
   "ar": "شكراً. وكيس الخالة نادية أيضاً من فضلك. أنا آخذ كيسها أيضاً دائماً."
  },
  {
   "who": "nour",
   "en": "Can I take her full name? And can you spell the first name, letter by letter?",
   "ar": "ما اسمها الكامل؟ وهل يمكنك أن تتهجّى الاسم الأول حرفاً حرفاً؟"
  },
  {
   "who": "jad",
   "en": "Nadia Oraibi. N, A, D, I, A.",
   "ar": "نادية عريبي. N، A، D، I، A."
  },
  {
   "who": "nour",
   "en": "N, A, D, I, A. Thank you. And her date of birth?",
   "ar": "N، A، D، I، A. شكراً. وما تاريخ ميلادها؟"
  },
  {
   "who": "jad",
   "en": "Sorry, I don’t know it. October, I think?",
   "ar": "آسف، لا أعرفه. في تشرين الأول، على ما أظن؟"
  },
  {
   "who": "nour",
   "en": "I need the full name and the date of birth for every bag. So I’ll put Nadia’s bag to one side.",
   "ar": "أحتاج إلى الاسم الكامل وتاريخ الميلاد لكل كيس. لذلك سأضع كيس نادية جانباً."
  },
  {
   "who": "jad",
   "en": "But she’s my grandmother’s sister! It’s fine.",
   "ar": "لكنها أخت جدّتي! لا مشكلة في ذلك."
  },
  {
   "who": "nour",
   "en": "It’s the same for everyone. I’ll call her now, and if she says yes, you can take it.",
   "ar": "هذا الإجراء نفسه مع الجميع. سأتصل بها الآن، وإذا وافقت يمكنك أن تأخذه."
  },
  {
   "who": "jad",
   "en": "OK. Thanks, Nour.",
   "ar": "حسناً. شكراً يا نور."
  }
 ]
});
