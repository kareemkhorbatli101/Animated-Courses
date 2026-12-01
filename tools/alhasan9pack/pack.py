# -*- coding: utf-8 -*-
"""
Unit 9 problem pack: extends Student Book Unit 9 (Problems, Delays & Solutions)
at CEFR B1. The book teaches the happy path - listen, say sorry, explain, fix,
learn. These twelve pieces are about where that path gets difficult.
"""

TITLE = ("Al-Hasan International — Problems: "
         "When Delays, Mistakes & Bad News Must Be Handled")
COURSE = "Al-Hasan International — English for Trade, Industry & Global Partnerships"
STRAP = ("CEFR B1 · Problems: bad news, apologies, root causes & ownership · "
         "six texts and six conversations, with comprehension")

TEACHER_NOTE = [
    ("Level.", "CEFR B1 — the register of the problem packs, extending Student Book "
     "Unit 9 (Problems, Delays & Solutions). It can be taught alongside or after "
     "Unit 9 as a real-world problem-solving supplement."),
    ("The people.", "Mr. Tarek (General Manager) · Lina (Finance Manager) · Fadi "
     "(Admin) · Karim (Finance & Accounts) · Rami (Import Manager, Bashak) · Huda "
     "(Accountant) · Mr. Samir (Freight and Customs, Komosh). Abroad: Ms. Chen "
     "(NorthBridge, Shanghai) · Mr. Mansour (Gulf Star Trading, Dubai) · Mr. Kamau "
     "(Savanna Build, East Africa) · Ms. Maya (Alten IL, retail)."),
    ("The twelve problems, one each.", "Two suppliers in the same storm, judged by "
     "how they spoke · an apology heard as an admission of fault · one certificate "
     "missing on three shipments in a row · a fast fix that skipped its checks · a "
     "complaint that visited four departments · and an angry letter that was really "
     "free advice. Then: delivering bad news before the customer finds it · saying "
     "sorry without accepting liability · asking why until the real cause appears · "
     "the ten-minute check before the quick fix · taking ownership of a wandering "
     "complaint · and thanking the customer who complained."),
    ("How to run one piece (about 35 minutes).", "Ask the Before you read question "
     "with books closed · read once for the story · read again for the detail · "
     "comprehension in pairs · check as a class · the Words in the text / Useful "
     "phrases task · finish with Talk about it or Role-play, where there is no "
     "single right answer and the class has to decide."),
    ("Answer key.", "At the end, from the Answer Key section onwards."),
]

# --------------------------------------------------------------------------
TEXTS = [
 {
  "n": "Text 1", "title": "The same storm, two suppliers",
  "before": "A storm closes a port, and two different suppliers are both four days late "
            "because of it. The weather is the same for both. Why does the buyer forgive "
            "one and drop the other?",
  "body": [
    "In March, a heavy storm closed the port at Mombasa for three days. Two suppliers "
    "were shipping to Savanna Build that week. One was Al-Hasan. The other was a steel "
    "company from another country. Both shipments were caught behind the same closed "
    "port, and both arrived four days late. The weather treated them exactly the same.",

    "The two suppliers did not behave the same. On the morning the storm began, Rami "
    "telephoned Mr. Kamau. He did not wait to be asked. \"There is a storm at Mombasa,\" "
    "he said. \"Your cement will be about four days late. I am sorry. Here is the new "
    "date, and here is the tracking link so you can watch the ship yourself.\"",

    "The steel company said nothing. Mr. Kamau found out about its delay himself, three "
    "days later, when he telephoned to ask where his steel was. The answer he received "
    "was slow and unclear, and it arrived only after he had spent a worried afternoon "
    "chasing it.",

    "At the end of the month, both orders were on Mr. Kamau's desk, both four days late. "
    "But in his mind the two suppliers were not in the same place at all. One had told "
    "him the truth before he asked. The other had made him dig for it.",

    "Mr. Kamau placed his next order with Al-Hasan, and he reduced his business with the "
    "steel company. He explained his reason to his own team in one sentence. \"The storm "
    "was nobody's fault,\" he said. \"But silence is a choice.\"",

    "Rami kept that sentence. He wrote it on the wall of the logistics office, where the "
    "team could see it when the next storm came. A late ship is an accident. A late "
    "phone call is a decision.",
  ],
  "comp": [
    "What problem did the storm cause, and to how many suppliers?",
    "What did Rami do on the morning the storm began?",
    "How did Mr. Kamau find out about the other supplier's delay?",
    "Both orders arrived four days late. Why did Mr. Kamau treat the two suppliers "
    "differently?",
    "What did Mr. Kamau do about his future business, and what reason did he give?",
    "What is the difference, in the last line, between a late ship and a late phone call?",
  ],
  "words": "Find the word or phrase that means: a) a website that shows where a ship is · "
           "b) to say sorry for a problem · c) when a shipment is not on time · d) saying "
           "nothing about a problem",
  "talk": "Mr. Kamau said 'silence is a choice.' Is it always wrong to wait a little "
          "before telling a customer about a delay — for example, to be sure the delay is "
          "real? Where is the line between checking your facts and hiding bad news?",
  "key": [
    "A storm closed the port at Mombasa for three days, and two suppliers shipping to "
    "Savanna Build were both delayed.",
    "He telephoned Mr. Kamau without being asked, told him about the storm, gave the new "
    "date and sent a tracking link.",
    "He found out himself three days later, when he telephoned to ask where his steel was; "
    "the answer was slow and unclear.",
    "One told him the truth before he asked, and the other made him dig for it, so he "
    "trusted the first and not the second.",
    "He placed his next order with Al-Hasan and reduced his business with the steel "
    "company, because 'the storm was nobody's fault, but silence is a choice.'",
    "A late ship is an accident that nobody chose; a late phone call is a decision the "
    "supplier made.",
  ],
  "wordskey": "a) a tracking link · b) to apologise · c) a delay · d) silence.",
 },

 {
  "n": "Text 2", "title": "Sorry is not a signature",
  "before": "A customer's goods arrive damaged. You feel sorry for them, and you say so. "
            "Six weeks later, your words appear in a legal claim. Should you have stayed "
            "silent?",
  "body": [
    "Ms. Maya telephoned from Alten IL on a Thursday. A pallet of industrial cleaner had "
    "arrived with six broken containers, and the retail shelves were leaking. She was "
    "upset, and she had every right to be.",

    "Fadi answered the call. He was sorry, and he said so warmly. \"I am very sorry, Ms. "
    "Maya. This is our mistake and we will pay for all of it.\"",

    "He meant it kindly. But when the inspection was finished, the picture was different "
    "from the one he had imagined. The containers had not been damaged in the Al-Hasan "
    "warehouse. They had been crushed in the transport company's lorry, by a load that "
    "the driver had stacked wrongly.",

    "By then, Fadi's sentence had travelled. Alten IL's insurer had a written note of it: "
    "the supplier says it is our mistake and will pay for all of it. The transport "
    "company, reading the same note, saw no reason to accept anything.",

    "Lina spent three weeks untangling it. In the end Al-Hasan paid part of a bill that "
    "was not really its own, because taking the sentence back would have cost more trust "
    "than the money was worth.",

    "Afterwards she taught the team a distinction that takes one minute to learn and "
    "saves years of trouble. There are two different sentences, and they are not the same.",

    "The first is sorry for the situation: I am very sorry this happened to you, and I "
    "will find out exactly what went wrong. That sentence costs nothing and gives "
    "comfort. The second is an admission: this is our mistake and we will pay. That "
    "sentence is a promise about facts you may not have yet.",

    "\"Say the first one immediately,\" Lina told them. \"Say the second one only when "
    "you know it is true.\"",
  ],
  "comp": [
    "What was the problem Ms. Maya telephoned about?",
    "What exactly did Fadi say to her, and why did he say it?",
    "What did the inspection discover about the damage?",
    "How did Fadi's sentence reach the insurer and the transport company?",
    "What did Al-Hasan have to do in the end, and why?",
    "Explain the difference between the two sentences Lina taught the team.",
  ],
  "words": "Find the word or phrase that means: a) saying that something was your fault · "
           "b) a company that pays when something is damaged or lost · c) a flat wooden "
           "base that goods are stacked on · d) an official examination to find out what "
           "happened",
  "talk": "Fadi's instinct was kind, and kindness is good for business. But his sentence "
          "cost the company money. How can a team stay warm with customers without "
          "promising things it does not yet know?",
  "key": [
    "A pallet of industrial cleaner arrived with six broken containers, leaking on the "
    "retail shelves.",
    "'I am very sorry, Ms. Maya. This is our mistake and we will pay for all of it.' He "
    "said it because he felt genuinely sorry and wanted to comfort her.",
    "The containers were not damaged in the Al-Hasan warehouse but crushed in the "
    "transport company's lorry, by a wrongly stacked load.",
    "Alten IL's insurer made a written note of it, and the transport company read the same "
    "note and saw no reason to accept any responsibility.",
    "It paid part of a bill that was not really its own, because withdrawing the sentence "
    "would have cost more trust than the money was worth.",
    "'Sorry for the situation' expresses sympathy and promises to find out what happened, "
    "and costs nothing. An admission accepts fault and promises payment, about facts you "
    "may not yet have.",
  ],
  "wordskey": "a) an admission · b) an insurer · c) a pallet · d) an inspection.",
 },

 {
  "n": "Text 3", "title": "The third time is not bad luck",
  "before": "The same document goes missing on three shipments in a row. Each time, "
            "somebody fixes it in an afternoon. Is that good service, or a warning?",
  "body": [
    "In February, a shipment to NorthBridge was held at Shanghai customs because the "
    "certificate of origin was missing. Huda found a copy, emailed it, and the container "
    "was released the same afternoon. Everyone was pleased with the quick work.",

    "In April, the same thing happened. Same certificate, same customs office, same quick "
    "rescue. Huda emailed the copy again, and again the container moved.",

    "In June it happened a third time.",

    "This time Karim did not congratulate anyone. He asked a different question. Not "
    "\"who can fix it today?\" but \"why does this keep happening?\"",

    "The answer took an afternoon to find, and it was not where anyone expected. The "
    "certificate was produced by the Aleppo plant and sent to Damascus by internal mail "
    "with the other shipping papers. But NorthBridge's shipments were booked by a "
    "different route: Mr. Samir collected them directly from the plant and sent them to "
    "the port, bypassing the Damascus office altogether.",

    "So the certificate went to Damascus while the goods went to Lattakia. Nobody had "
    "designed this. The route had changed eighteen months earlier for a good reason, and "
    "the paperwork had simply never been told.",

    "The fix was small: the plant now scans the certificate and attaches it to the "
    "shipping file at the moment the lorry is loaded, whichever route the goods take.",

    "Karim wrote a note for the quality file. \"A problem fixed three times is not three "
    "problems. It is one problem, three times — and we were being paid in relief instead "
    "of in information.\"",
  ],
  "comp": [
    "What happened to the February shipment, and how was it fixed?",
    "How many times did the same problem happen before anyone investigated?",
    "What question did Karim ask that nobody had asked before?",
    "What was the real cause of the missing certificate?",
    "Why had nobody noticed this cause for eighteen months?",
    "What was the fix, and what did Karim write in the quality file?",
  ],
  "words": "Find the word or phrase that means: a) a document proving where goods were "
           "made · b) the deep reason why a problem keeps returning · c) to go around "
           "something instead of through it · d) the government office that checks goods "
           "entering a country",
  "talk": "Fixing a problem quickly feels like good service, and customers thank you for "
          "it. But Karim says quick fixes can hide a bigger fault. How can a team reward "
          "fast fixes and still find the real cause?",
  "key": [
    "It was held at Shanghai customs because the certificate of origin was missing; Huda "
    "emailed a copy and the container was released the same afternoon.",
    "Three times — February, April and June.",
    "Not 'who can fix it today?' but 'why does this keep happening?'",
    "The certificate went by internal mail to Damascus, but NorthBridge's goods were "
    "collected from the plant and taken straight to Lattakia, bypassing Damascus.",
    "The route had changed eighteen months earlier for a good reason, and nobody had "
    "updated the paperwork process to match.",
    "The plant now scans the certificate into the shipping file when the lorry is loaded, "
    "whatever route the goods take. He wrote that a problem fixed three times is one "
    "problem three times, and they were being paid in relief instead of information.",
  ],
  "wordskey": "a) a certificate of origin · b) the root cause · c) to bypass · d) customs.",
 },

 {
  "n": "Text 4", "title": "The fast fix that cost a week",
  "before": "A customer is short of 100 bags. You can send a replacement lorry this "
            "afternoon. Everyone wants speed. What does the ten-minute check cost you?",
  "body": [
    "Alten IL had received 900 bags instead of 1,000. Ms. Maya telephoned at ten in the "
    "morning, and by half past ten the Damascus office had a plan: load 100 bags onto the "
    "afternoon lorry and the shortage would be gone by evening.",

    "It was a good plan, and everybody liked it. Rami approved it in a minute. The warehouse "
    "began loading.",

    "Huda asked for ten minutes before the lorry left. She wanted to know one thing: why were "
    "there 900 bags and not 1,000? Not to blame anybody — simply to know.",

    "Nobody was pleased about the delay, but she got her ten minutes.",

    "What she found changed the afternoon. The packing list said 1,000. The warehouse record "
    "said 1,000. But the pallets had been counted by eye, in a hurry, during a shift change. "
    "The 100 missing bags had never been loaded, and they were still in the Aleppo warehouse "
    "— sitting under a different order's label.",

    "That label mattered. Those 100 bags were already promised to Gulf Star, whose lorry was "
    "coming on Saturday. If the afternoon lorry had taken them, Alten IL's problem would have "
    "been solved and Gulf Star's would have been created, with nobody knowing until Saturday.",

    "Instead the plant released 100 bags from new production, Alten IL was supplied by "
    "evening as planned, and Gulf Star never knew there had been a question.",

    "\"The fast fix was right,\" Rami told the team afterwards. \"It just needed ten minutes "
    "of knowing what we were moving, and whose it was.\"",
  ],
  "comp": [
    "What was Alten IL's problem, and what plan did the office make?",
    "What did Huda ask for, and what did she want to know?",
    "Why were there only 900 bags on the delivery?",
    "Where were the 100 missing bags, and what was the problem with them?",
    "What would have happened if the afternoon lorry had taken those bags?",
    "How was the problem finally solved, and what did Rami conclude?",
  ],
  "words": "Find the word or phrase that means: a) when there is less than the right "
           "amount · b) a list of what is inside a shipment · c) the time when one team of "
           "workers replaces another · d) kept for a particular customer",
  "talk": "Huda's ten minutes nearly did not happen, because everybody wanted speed. In "
          "your work, who is allowed to slow down a fix that everyone has already agreed "
          "to? Should anybody be allowed to?",
  "key": [
    "Alten IL received 900 bags instead of 1,000. The office planned to send 100 bags on "
    "the afternoon lorry so the shortage would be gone by evening.",
    "Ten minutes before the lorry left, to find out why there were 900 bags and not 1,000 "
    "— not to blame anyone, simply to know.",
    "The pallets had been counted by eye, in a hurry, during a shift change, and 100 bags "
    "were never loaded.",
    "Still in the Aleppo warehouse, under a different order's label — already promised to "
    "Gulf Star, whose lorry was coming on Saturday.",
    "Alten IL's problem would have been solved but Gulf Star's created, and nobody would "
    "have known until Saturday.",
    "The plant released 100 bags from new production; Alten IL was supplied by evening and "
    "Gulf Star never knew. Rami said the fast fix was right but needed ten minutes of "
    "knowing what was being moved and whose it was.",
  ],
  "wordskey": "a) a shortage · b) a packing list · c) a shift change · d) reserved "
              "(promised / allocated).",
 },

 {
  "n": "Text 5", "title": "Four departments, no owner",
  "before": "A customer emails about a problem. The email is forwarded four times in nine "
            "days, and every forward is polite and correct. What does the customer "
            "experience?",
  "body": [
    "Mr. Mansour wrote a short, calm email on the first of the month. A pallet of "
    "industrial cleaner he had received was labelled in the wrong language for Gulf "
    "retail, and he could not put it on his shelves.",

    "The email reached sales. Sales read it carefully and forwarded it to the warehouse, "
    "because labelling is done at the warehouse. That was correct.",

    "The warehouse checked and found that these labels had come from the printing "
    "supplier, so they forwarded it to purchasing. That was also correct.",

    "Purchasing confirmed the printing order had been placed as written, and forwarded it "
    "to quality, who owned the label specification. Correct again.",

    "Quality found that the specification had been updated but the Gulf variant had never "
    "been added, and forwarded it to sales, who owned the customer relationship. Every "
    "single forward was the right thing to do.",

    "On the ninth day, Mr. Mansour wrote a second email. It was two lines long. \"I do not "
    "need to know which department is responsible. I need to know who is going to call "
    "me.\"",

    "Lina read it and understood the complaint behind the complaint. In nine days, four "
    "competent departments had handled the problem correctly, and not one person had "
    "spoken to the customer.",

    "She changed one rule. Whoever receives a customer complaint keeps it until it is "
    "closed. They may send the work anywhere in the company, but the complaint does not "
    "move. They telephone the customer within one working day, and again every three days "
    "until it is finished, even when there is nothing new to report.",

    "\"A complaint can be investigated by many people,\" she said. \"It can only be owned "
    "by one.\"",
  ],
  "comp": [
    "What was Mr. Mansour's original problem?",
    "List the four departments the email travelled through, in order.",
    "Why does the text say every forward was correct?",
    "What did Mr. Mansour's second email say, and what did he actually want?",
    "What had not happened in nine days?",
    "What is Lina's new rule, and what must the owner do even when there is no news?",
  ],
  "words": "Find the word or phrase that means: a) when a customer writes to say they are "
           "not satisfied · b) to send an email on to somebody else · c) the written "
           "description of exactly what a product must be · d) the person who keeps "
           "responsibility until the end",
  "talk": "Every person in this story did their job correctly, and the customer was still "
          "failed. Can a company be made of good people and still work badly? What does "
          "that say about rules versus effort?",
  "key": [
    "A pallet of industrial cleaner was labelled in the wrong language for Gulf retail, so "
    "he could not put it on his shelves.",
    "Sales, then the warehouse, then purchasing, then quality (and back to sales).",
    "Each department correctly identified that the next department owned that part of the "
    "problem, and passed it to the right place.",
    "'I do not need to know which department is responsible. I need to know who is going "
    "to call me.' He wanted one person to own it, not an explanation of the structure.",
    "Nobody had spoken to the customer at all.",
    "Whoever receives a complaint keeps it until it is closed; they may send the work "
    "anywhere but the complaint does not move. They telephone within one working day and "
    "every three days after, even with nothing new to report.",
  ],
  "wordskey": "a) a complaint · b) to forward · c) a specification · d) the owner.",
 },

 {
  "n": "Text 6", "title": "The angry letter was free advice",
  "before": "A customer writes a long, sharp letter listing everything wrong with your "
            "service. It is unpleasant to read. What is it worth?",
  "body": [
    "In October, Ms. Chen sent a letter that nobody enjoyed reading. It ran to two pages "
    "and it was not gentle. Invoices arriving with the wrong purchase order number. "
    "Shipping documents sent in three separate emails instead of one. A delivery note "
    "written in a font her warehouse scanner could not read.",

    "The first reaction in the Damascus office was defensive, and understandable. None of "
    "the three faults had ever caused a real loss. Each was small. Together, the letter "
    "felt like a list of complaints about nothing.",

    "Mr. Tarek read it twice, and then he asked the team a question. \"How much would a "
    "consultant charge us to study our paperwork from the customer's side and write this "
    "report?\"",

    "Nobody answered, because the answer was obvious. A consultant would have cost real "
    "money, taken weeks, and known the business less well than Ms. Chen did.",

    "She had done the work free, from the only position nobody inside the company can "
    "occupy — the receiving end.",

    "All three faults were fixed within a fortnight, and none of them was difficult. The "
    "purchase order field was moved to the top of the invoice template. The shipping "
    "documents were merged into one email. The delivery note font was changed to the one "
    "her scanner preferred.",

    "Mr. Tarek then wrote back, and his letter did something unusual. It thanked her — not "
    "politely, but specifically. It listed each of her three points, said what had been "
    "changed, and gave the date the change took effect.",

    "Ms. Chen's reply was one line, and the team kept it. \"In eleven years, you are the "
    "first supplier who answered my complaints with dates.\"",

    "The letter nobody wanted to read became the most useful document Al-Hasan received "
    "that year. It had arrived in the only form honest advice usually takes: unwelcome, "
    "and free.",
  ],
  "comp": [
    "What three faults did Ms. Chen list in her letter?",
    "Why was the office's first reaction defensive?",
    "What question did Mr. Tarek ask the team, and why did nobody answer?",
    "What position could Ms. Chen occupy that nobody inside the company could?",
    "How were the three faults fixed?",
    "What was unusual about Mr. Tarek's reply, and how did Ms. Chen respond?",
  ],
  "words": "Find the word or phrase that means: a) an expert paid to study a company and "
           "give advice · b) two weeks · c) the standard document a company fills in each "
           "time · d) protecting yourself instead of listening",
  "talk": "Ms. Chen's complaints had never caused a real loss, so the team could have "
          "ignored them. How do you tell the difference between a customer who is being "
          "difficult and a customer who is giving you free advice?",
  "key": [
    "Invoices with the wrong purchase order number, shipping documents sent in three "
    "separate emails instead of one, and a delivery note in a font her warehouse scanner "
    "could not read.",
    "None of the faults had ever caused a real loss and each was small, so the letter felt "
    "like complaints about nothing.",
    "'How much would a consultant charge us to study our paperwork from the customer's "
    "side and write this report?' Nobody answered because the answer was obvious — it "
    "would have cost real money and taken weeks.",
    "The receiving end — seeing the paperwork as the customer experiences it.",
    "The purchase order field moved to the top of the invoice template, shipping documents "
    "merged into one email, and the delivery note font changed to the one her scanner "
    "preferred.",
    "It thanked her specifically, listing each point, what was changed and the date it took "
    "effect. She replied that in eleven years he was the first supplier to answer her "
    "complaints with dates.",
  ],
  "wordskey": "a) a consultant · b) a fortnight · c) a template · d) defensive.",
 },
]

# --------------------------------------------------------------------------
CONVS = [
 {
  "n": "Conversation 1", "title": "I am calling before you ask",
  "who": "Rami (Import Manager, Bashak) and Mr. Kamau (Savanna Build, East Africa), "
         "by telephone, the morning the storm began.",
  "lines": [
    ("Rami", "Mr. Kamau, good morning. Nothing has gone wrong with your account — but I "
             "have news about your shipment and I would rather you heard it from me."),
    ("Mr. Kamau", "That is a careful way to begin. Go on."),
    ("Rami", "There is a storm at Mombasa and the port is closed. Your cement is on a "
             "vessel waiting outside the harbour. I expect about four days."),
    ("Mr. Kamau", "Four days. Is that a guess or a calculation?"),
    ("Rami", "It is a calculation, and it could be wrong. Three days of closure is what "
             "the port authority is saying, plus one day to clear the queue of ships ahead "
             "of ours. If the storm lasts longer, I will call you again."),
    ("Mr. Kamau", "I appreciate that. My concrete pour is scheduled for the fourteenth."),
    ("Rami", "Then let us look at the fourteenth now, while we still have time to move. "
             "If the ship docks on the eleventh, does the fourteenth still work?"),
    ("Mr. Kamau", "It works, but with nothing to spare."),
    ("Rami", "Then I will send you the tracking link, and I will telephone you on "
             "Wednesday whether there is news or not. If it slips past the eleventh, we "
             "should talk about air freight for part of the load — enough to start the "
             "pour."),
    ("Mr. Kamau", "You have already thought about my schedule."),
    ("Rami", "It is your schedule that makes the cement useful. A storm is nobody's "
             "fault, Mr. Kamau, but how late you hear about it is entirely mine."),
  ],
  "comp": [
    "How does Rami open the call, and why does he open it that way?",
    "What does Rami say has happened, and how long does he expect the delay to be?",
    "When Mr. Kamau asks if four days is a guess, how does Rami answer?",
    "Why does Rami ask about the fourteenth?",
    "What three things does Rami promise to do?",
  ],
  "phrases": "Nothing has gone wrong — but I have news. · I would rather you heard it from "
             "me. · Is that a guess or a calculation? · I will telephone you whether there "
             "is news or not. · A storm is nobody's fault, but how late you hear about it "
             "is mine.",
  "role": "Student A must tell a customer that an order will be a week late, before the "
          "customer has noticed. Student B is the customer, who has a deadline of their "
          "own. Student A must give facts, not comfort, and leave with a next call agreed.",
  "key": [
    "He says nothing has gone wrong with the account but he has news about the shipment, "
    "and would rather the customer heard it from him — so the customer is not alarmed "
    "before he knows what the news is.",
    "A storm has closed Mombasa port and the vessel is waiting outside the harbour; he "
    "expects about four days.",
    "He says it is a calculation and could be wrong: three days of closure announced by "
    "the port authority, plus one day to clear the queue of ships ahead.",
    "Because the concrete pour is scheduled for that date, and he wants to examine it "
    "while there is still time to change something.",
    "Send the tracking link, telephone on Wednesday whether there is news or not, and "
    "discuss air freight for part of the load if the ship slips past the eleventh.",
  ],
 },

 {
  "n": "Conversation 2", "title": "Sorry for the situation",
  "who": "Fadi (Admin, Al-Hasan) and Ms. Maya (Alten IL, retail), by telephone.",
  "lines": [
    ("Ms. Maya", "Fadi, six containers arrived crushed. My shelves are leaking and I have "
                 "customers in the shop."),
    ("Fadi", "I am very sorry, Ms. Maya. That is a bad morning and I am sorry you are "
             "having it. Tell me what you are looking at."),
    ("Ms. Maya", "Six five-litre containers, all on the same corner of the pallet, all "
                 "split at the base."),
    ("Fadi", "All on one corner. Thank you — that detail matters. Can you photograph the "
             "pallet before anything is moved, including the wrapping and the corner "
             "boards?"),
    ("Ms. Maya", "I can. So is this your packing or their driving?"),
    ("Fadi", "I genuinely do not know yet, and I would rather tell you that than guess. "
             "What I can tell you now is what happens regardless of the answer."),
    ("Ms. Maya", "Go on."),
    ("Fadi", "Six replacement containers leave Damascus this afternoon and reach you "
             "tomorrow morning. You are not paying for them while we find out what "
             "happened. That part is not conditional on anything."),
    ("Ms. Maya", "And the cause?"),
    ("Fadi", "The photographs go to our warehouse and to the transport company today. I "
             "will telephone you on Thursday with what we find, whichever way it points — "
             "and if it points at us, I will say so plainly."),
    ("Ms. Maya", "That is fair. I have had suppliers promise me the moon in the first "
                 "minute and argue for a month afterwards."),
    ("Fadi", "I would rather be slower in the first minute and keep what I say."),
  ],
  "comp": [
    "What has happened in Ms. Maya's shop?",
    "What does Fadi apologise for in his first answer — and what does he not say?",
    "Why does Fadi ask for photographs before anything is moved?",
    "When Ms. Maya asks whose fault it is, how does Fadi answer?",
    "What does Fadi promise that does not depend on finding the cause?",
  ],
  "phrases": "I am sorry you are having it. · Thank you — that detail matters. · I "
             "genuinely do not know yet. · That part is not conditional on anything. · I "
             "would rather be slower in the first minute and keep what I say.",
  "role": "Student A is a customer whose goods arrived damaged and wants somebody to admit "
          "fault immediately. Student B must apologise warmly, promise the replacement, "
          "and refuse to name a cause before the evidence is in.",
  "key": [
    "Six containers of industrial cleaner arrived crushed and her shelves are leaking, "
    "with customers in the shop.",
    "He apologises for the situation and for the morning she is having. He does not say "
    "that it is Al-Hasan's fault or promise to pay.",
    "So the evidence of how the damage happened — the wrapping, the corner boards, the "
    "position on the pallet — is captured before it is disturbed.",
    "He says he genuinely does not know yet and would rather say that than guess.",
    "Six replacement containers leaving that afternoon, arriving next morning, at no cost "
    "to her while the cause is investigated.",
  ],
 },

 {
  "n": "Conversation 3", "title": "Why did it happen?",
  "who": "Karim (Finance & Accounts) and Huda (Accountant), in the Damascus office, after "
         "the third missing certificate.",
  "lines": [
    ("Karim", "Huda, you fixed the Shanghai certificate again this morning. How long did "
              "it take you?"),
    ("Huda", "Twenty minutes. I have the template saved now, so it is quick."),
    ("Karim", "That is what worries me. Twenty minutes is cheap enough that we will never "
              "stop paying it. This is the third time since February."),
    ("Huda", "I had not counted."),
    ("Karim", "Neither had I, until today. So — why was the certificate missing?"),
    ("Huda", "Because it was not in the shipping file when Mr. Samir reached the port."),
    ("Karim", "And why was it not in the file?"),
    ("Huda", "Because the plant sends it by internal mail to Damascus, with the other "
             "papers."),
    ("Karim", "And why does that fail for NorthBridge and not for anyone else?"),
    ("Huda", "Oh. Because Mr. Samir collects NorthBridge shipments straight from the plant "
             "and goes to Lattakia. The goods never pass through Damascus. The papers do."),
    ("Karim", "There it is. Four questions deep. How long has that route been in place?"),
    ("Huda", "Eighteen months, I think."),
    ("Karim", "Eighteen months, and the paperwork was never told. Nobody was careless, "
              "Huda — we just kept answering 'who can fix it today?' instead of 'why is it "
              "broken?'"),
    ("Huda", "So the plant should scan the certificate into the file when the lorry is "
             "loaded, whichever way it goes."),
    ("Karim", "Write that down and send it to the plant today. And write the four "
              "questions down too — that is the part I want the next person to copy."),
  ],
  "comp": [
    "How long does Huda's fix take, and why does that worry Karim?",
    "How many times has the problem happened, and had anyone counted?",
    "Write out the chain of 'why' questions Karim asks and the answers he gets.",
    "What is the real cause, and how long had it existed?",
    "What two things does Karim ask Huda to write down, and why the second one?",
  ],
  "phrases": "How long did it take you? · That is what worries me. · And why was it not …? "
             "· Four questions deep. · Nobody was careless — we kept asking the wrong "
             "question.",
  "role": "Student A keeps fixing the same small problem every week and is proud of being "
          "fast. Student B must ask 'why' repeatedly, without sounding like an "
          "interrogation, until the real cause appears.",
  "key": [
    "Twenty minutes. It worries him because it is cheap enough that the company will never "
    "stop paying it and never fix the cause.",
    "Three times since February, and neither of them had counted until that day.",
    "Why was the certificate missing? — it was not in the shipping file. Why not? — the "
    "plant sends it by internal mail to Damascus. Why does that fail for NorthBridge? — "
    "because those shipments go straight from the plant to Lattakia, so the goods never "
    "pass through Damascus although the papers do.",
    "The collection route bypasses Damascus while the paperwork still goes there; it had "
    "been in place for about eighteen months.",
    "The new instruction for the plant, and the four questions themselves — so the next "
    "person can copy the method, not just the answer.",
  ],
 },

 {
  "n": "Conversation 4", "title": "Give me ten minutes",
  "who": "Huda (Accountant) and Rami (Import Manager), in the Damascus office, with a "
         "lorry waiting.",
  "lines": [
    ("Huda", "Rami, before the lorry leaves — may I have ten minutes?"),
    ("Rami", "The loading has started. Alten IL is short of a hundred bags and we can fix "
             "it today. What is the ten minutes for?"),
    ("Huda", "To find out why there were nine hundred bags and not a thousand."),
    ("Rami", "Does that change what we send?"),
    ("Huda", "It might. If a hundred bags went missing between the packing list and the "
             "lorry, they are somewhere. I would like to know where before we move another "
             "hundred."),
    ("Rami", "Ten minutes, then. Not fifteen."),
    ("Huda", "Thank you. … Rami, they are in Aleppo. They were never loaded. And they are "
             "standing under a Gulf Star label."),
    ("Rami", "Under a Gulf Star label. Whose lorry comes on Saturday."),
    ("Huda", "Exactly. If we had taken those hundred bags this afternoon, Alten IL would "
             "have been happy this evening and Mr. Mansour would have been short on "
             "Saturday."),
    ("Rami", "And nobody would have connected the two until Saturday afternoon. Right — "
             "leave the Gulf Star pallet alone. Ask the plant to release a hundred bags "
             "from today's production."),
    ("Huda", "That is what I would do."),
    ("Rami", "Your ten minutes were the cheapest ten minutes of the week. Keep taking "
             "them."),
  ],
  "comp": [
    "What does Huda ask for, and what is already happening?",
    "Why does Rami hesitate, and what does he ask her?",
    "What does Huda find out in her ten minutes?",
    "What would have happened if the lorry had taken those hundred bags?",
    "What does Rami decide instead, and what does he say about the ten minutes?",
  ],
  "phrases": "May I have ten minutes? · Does that change what we send? · It might. · They "
             "are standing under a Gulf Star label. · the cheapest ten minutes of the week",
  "role": "Student A wants to send an urgent replacement immediately to keep a customer "
          "happy. Student B wants to check where the shortage came from first. Both are "
          "right; they must agree how long the check gets.",
  "key": [
    "Ten minutes before the lorry leaves. Loading has already started and Alten IL is "
    "short of a hundred bags.",
    "He hesitates because loading has started and the problem can be fixed today; he asks "
    "whether knowing the cause changes what they send.",
    "The hundred bags are in Aleppo, were never loaded, and are standing under a Gulf Star "
    "label.",
    "Alten IL would have been satisfied that evening but Gulf Star would have been short "
    "on Saturday, and nobody would have connected the two until then.",
    "To leave the Gulf Star pallet alone and have the plant release a hundred bags from "
    "that day's production. He calls them the cheapest ten minutes of the week and tells "
    "her to keep taking them.",
  ],
 },

 {
  "n": "Conversation 5", "title": "I am the one who will call you",
  "who": "Lina (Finance Manager, Al-Hasan) and Mr. Mansour (Gulf Star Trading), by "
         "telephone, on the ninth day.",
  "lines": [
    ("Lina", "Mr. Mansour, this is Lina. I have read your two emails, including the one "
             "you sent this morning. You are right, and I am not going to explain our "
             "departments to you."),
    ("Mr. Mansour", "That would be a relief."),
    ("Lina", "Your pallet is labelled in the wrong language, you cannot sell it, and you "
             "have been waiting nine days to hear from a human being. I am sorry. That is "
             "a failure of ours, not of the labels."),
    ("Mr. Mansour", "Nine days, four replies, and every one of them told me which "
                    "department was looking at it."),
    ("Lina", "I know. From now there is one name on this, and it is mine. Whatever happens "
             "inside this company, you telephone me."),
    ("Mr. Mansour", "Good. And the pallet?"),
    ("Lina", "Two things, separately. Correct labels are being printed today and reach you "
             "on Tuesday — they are self-adhesive, so your staff can relabel the existing "
             "stock without returning it."),
    ("Mr. Mansour", "That solves this month. And the cause?"),
    ("Lina", "The label specification was updated last year and the Gulf variant was never "
             "added to it. That is being corrected this week, and I will send you the new "
             "specification so you can see it yourself."),
    ("Mr. Mansour", "You are sending me your internal specification?"),
    ("Lina", "You are the person who discovered it was wrong. It seems fair that you see "
             "it is right. I will call you on Tuesday when the labels land, and again on "
             "Friday — even if Friday has nothing new in it."),
    ("Mr. Mansour", "Call me on Friday anyway. After nine days of silence, a call with no "
                    "news is still news."),
  ],
  "comp": [
    "What does Lina say she is not going to do, and why is Mr. Mansour relieved?",
    "What does Lina call the real failure — the labels, or something else?",
    "What exactly does Lina take ownership of?",
    "What are the two separate things she describes, and what does each one solve?",
    "Why does Mr. Mansour want a call on Friday even if there is no news?",
  ],
  "phrases": "I am not going to explain our departments to you. · That is a failure of "
             "ours, not of the labels. · There is one name on this, and it is mine. · Two "
             "things, separately. · a call with no news is still news",
  "role": "Student A is a customer who has been passed between departments for a week. "
          "Student B must take ownership on the spot, separate the immediate fix from the "
          "root cause, and commit to specific call dates.",
  "key": [
    "She is not going to explain the company's departments to him; he is relieved because "
    "the four previous replies had done exactly that.",
    "The nine days of waiting to hear from a human being — a failure of the company, not "
    "of the labels.",
    "The complaint itself: there is one name on it, hers, and he telephones her whatever "
    "happens inside the company.",
    "Correct self-adhesive labels arriving Tuesday so staff can relabel existing stock "
    "(solves this month), and correcting the label specification to include the Gulf "
    "variant (solves the cause).",
    "Because after nine days of silence, a call with no news still proves somebody is "
    "holding the problem.",
  ],
 },

 {
  "n": "Conversation 6", "title": "Thank you for the complaint",
  "who": "Mr. Tarek (General Manager, Al-Hasan) and Ms. Chen (NorthBridge Industrial "
         "Trading), by telephone, a fortnight after her letter.",
  "lines": [
    ("Mr. Tarek", "Ms. Chen, I am telephoning about your letter of the third. I imagine "
                  "you expected either silence or an argument."),
    ("Ms. Chen", "I expected a polite paragraph saying my points had been noted."),
    ("Mr. Tarek", "You made three points. I would like to go through them with dates, if "
                  "you have four minutes."),
    ("Ms. Chen", "Go ahead."),
    ("Mr. Tarek", "One: the purchase order number buried at the bottom of our invoices. "
                  "The template was changed on the eleventh. It is now the first line "
                  "under the invoice number. You will see it on everything from this week."),
    ("Ms. Chen", "I did see it. I assumed it was a coincidence."),
    ("Mr. Tarek", "Two: shipping documents arriving in three emails. From the ninth, they "
                  "go out as one email with one attachment. Mr. Samir disliked it for two "
                  "days and now prefers it."),
    ("Ms. Chen", "And the font?"),
    ("Mr. Tarek", "Three: the delivery note your scanner could not read. We tested four "
                  "fonts against the scanner model your warehouse uses, and changed to the "
                  "one that scanned cleanest. That took effect on the fourteenth."),
    ("Ms. Chen", "You tested it against my scanner."),
    ("Mr. Tarek", "It seemed the only honest way to know it was fixed. Ms. Chen, may I say "
                  "the real reason I am calling? That letter was unpleasant to read and it "
                  "was the most useful document we received this year. A consultant would "
                  "have charged us for a worse version of it."),
    ("Ms. Chen", "Nobody has ever thanked me for complaining."),
    ("Mr. Tarek", "Then more people should. If there is a fourth thing, please write the "
                  "same letter again."),
  ],
  "comp": [
    "What did Ms. Chen expect in reply to her letter?",
    "What does Mr. Tarek offer to do, and how long does he say it will take?",
    "Describe the three changes and the date each one took effect.",
    "Why did Al-Hasan test four fonts against the scanner model in her warehouse?",
    "What does Mr. Tarek say is the real reason for his call?",
  ],
  "phrases": "I imagine you expected either silence or an argument. · I would like to go "
             "through them with dates. · It took effect on the fourteenth. · the most "
             "useful document we received this year · please write the same letter again",
  "role": "Student A is a customer who has complained about several small things and "
          "expects to be ignored. Student B must answer each point with a specific change "
          "and a date, and thank the customer sincerely.",
  "key": [
    "A polite paragraph saying her points had been noted.",
    "To go through her three points with dates; he says it will take four minutes.",
    "The purchase order number moved to the first line under the invoice number "
    "(eleventh); shipping documents sent as one email with one attachment (ninth); the "
    "delivery note font changed to the one that scanned cleanest (fourteenth).",
    "Because testing against her actual scanner model was the only honest way to know the "
    "problem was really fixed.",
    "That her letter was unpleasant to read but the most useful document the company "
    "received that year, and a consultant would have charged for a worse version of it.",
  ],
 },
]
