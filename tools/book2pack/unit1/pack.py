# -*- coding: utf-8 -*-
"""
Book 2, Unit 1 case pack: extends Student Book 2 Unit 1 (The Group and Its
Companies) at CEFR B1. The book shows a group that buys, moves and sells,
and a founder who asks whether what we buy matches what we sell. These
twelve pieces are about the places where that question gets uncomfortable.
"""

TITLE = ("Al-Hasan International — One Group, Two Directions: "
         "When Buying and Selling Stop Matching")
COURSE = ("Al-Hasan International — English for Trade, Industry & "
          "Global Partnerships")
STRAP = ("CEFR B1 · Book 2, Unit 1 · the group structure, the annual review "
         "and the gap between a full depot and an empty shop · "
         "six texts and six conversations, with comprehension")

TEACHER_NOTE = [
    ("Level.", "CEFR B1 — the register of the Book 2 case packs, extending "
     "Student Book 2 Unit 1 (The Group and Its Companies). It can be taught "
     "alongside Unit 1 or immediately after it, and it recycles the unit's "
     "grammar — present perfect against past simple — in every piece."),
    ("The people.", "Head office, Damascus: Mr. Adnan (Founder) · Mr. Tarek "
     "(General Manager) · Lina (Finance Manager) · Karim (Finance & Accounts) · "
     "Huda (Accountant) · Fadi (Admin) · Rami (Import Manager, Bashak). "
     "Operations: Mr. Samir (Freight and Customs, Komosh) · Ms. Dana (the Chemco "
     "depot) · Ms. Maya (Alten IL, retail) · Eng. Bilal (site engineer, Maham). "
     "Abroad: Ms. Chen (NorthBridge, Shanghai)."),
    ("The twelve pieces, one problem each.", "A full depot and an empty shop, "
     "both reported as a good year · a subsidiary that quietly undersells its "
     "own group customer · a year of growth where the margin did not grow · a "
     "supplier who asks to become a seller, and what that costs · the twelve "
     "companies as a newcomer sees them · and the annual review where every "
     "number is true and the story is still wrong. Then: reporting a year "
     "without hiding the bad half · asking a colleague for stock you have "
     "already asked for three times · explaining the group structure to someone "
     "outside it · saying what you have not done yet · checking a figure that "
     "two departments count differently · and telling a founder something he "
     "does not want to hear."),
    ("How to run one piece (about 35 minutes).", "Ask the Before you read "
     "question with books closed · read once for the story · read again for the "
     "detail · comprehension in pairs · check as a class · the Words in the text "
     "task · finish with Talk about it or the Role-play, where there is no single "
     "right answer and the class has to decide."),
    ("Grammar to listen for.", "Every piece uses the unit's grammar in earnest. "
     "Make students notice the difference between what has happened (and is "
     "still true) and what happened (and is finished). The arguments in Text 3 "
     "and Conversation 6 turn on exactly that distinction."),
    ("Answer key.", "At the end, from the Answer Key section onwards."),
]

# --------------------------------------------------------------------------
TEXTS = [
 {
  "n": "Text 1", "title": "A full depot and an empty shop",
  "before": "Two managers report a good year. One has sold everything he had. "
            "The other has everything he bought. Can both of them be right?",
  "body": [
    "At the annual review, Ms. Dana reported from the Chemco depot. She had "
    "reason to be pleased. The depot has taken in more steel this year than in "
    "any year before it, and nothing has been damaged, and nothing has been "
    "lost. \"We have four thousand tonnes on the floor,\" she said. \"Everything "
    "that arrived is still here and still perfect.\"",

    "Ms. Maya reported next, from the shops. She was pleased too. \"We have sold "
    "out of cement twice this month,\" she said. \"People queue outside. We "
    "opened a third shop in May and it has already paid for itself.\"",

    "Mr. Adnan listened to both reports and did not smile. He asked one "
    "question. \"Dana, why is the steel still on your floor? Maya, why are your "
    "shelves empty?\" Nobody answered, because each of them had answered for "
    "their own company and not for the Group.",

    "The two facts are the same fact, seen from two ends. The depot is full "
    "because the shops did not receive what they asked for. The shops are empty "
    "because the depot did not send it. Ms. Maya had written three times. Ms. "
    "Dana had not answered, because the depot measures its year by what it "
    "keeps safe, and the shops measure theirs by what they sell.",

    "Mr. Tarek put it plainly afterwards. \"We have twelve companies and twelve "
    "scoreboards. Every one of them can win while the Group loses.\" Nobody in "
    "the room had lied. Nobody had made a mistake in their own job. The year was "
    "still worse than it looked.",
  ],
  "comp": [
    "What did Ms. Dana report, and why was she pleased?",
    "What did Ms. Maya report, and why was she pleased?",
    "What single question did Mr. Adnan ask, and why did nobody answer it?",
    "Explain how the full depot and the empty shop are the same fact.",
    "What does Mr. Tarek mean by \"twelve scoreboards\"?",
    "Who made a mistake in this text? Give a reason for your answer.",
  ],
  "words": "a) the goods a company has in store · b) to stand in a line and "
           "wait · c) to earn back what it cost · d) a way of measuring success",
  "talk": "Mr. Tarek says every company can win while the Group loses. Is that "
          "the fault of the people, or of the way the Group measures them? What "
          "one number would you ask all twelve companies to report?",
  "key": [
    "That the depot has taken in more steel than in any previous year, that "
    "nothing has been damaged or lost, and that four thousand tonnes are on the "
    "floor. She was pleased because the depot's job is to keep stock safe and "
    "it had done that perfectly.",
    "That the shops have sold out of cement twice this month, that people queue "
    "outside, and that the third shop opened in May and has already paid for "
    "itself. She was pleased because the shops' job is to sell, and they had.",
    "He asked why the steel was still on the depot floor while the shop shelves "
    "were empty. Nobody answered because each manager had reported for their "
    "own company, and the question was about the Group.",
    "The depot is full precisely because it did not send stock to the shops, "
    "and the shops are empty for the same reason. One stock, two places, and "
    "it is in the wrong one.",
    "That each of the twelve companies measures its own success separately, so "
    "each can record a good year by its own measure even when the Group as a "
    "whole has done badly.",
    "Nobody made a mistake inside their own job — which is the point. Ms. Dana "
    "kept stock safe and Ms. Maya sold what she had. The failure belongs to the "
    "Group, which asked each of them the wrong question. (Accept also: Ms. Dana, "
    "for not answering three written requests.)",
  ],
  "wordskey": "a) stock · b) to queue · c) to pay for itself · d) a scoreboard "
              "(a measure of success).",
 },
 {
  "n": "Text 2", "title": "The subsidiary that undersold its own customer",
  "before": "Two companies inside the same group both sell cement. One of them "
            "sold to a builder more cheaply than the other. The money stayed "
            "inside the Group either way. So where is the problem?",
  "body": [
    "Maham is a construction company, and it is part of the Al-Hasan Group. It "
    "builds, and it buys from the Group too. Eng. Bilal runs a site for Maham "
    "outside Damascus, and in March he needed six hundred bags of cement.",

    "He asked Chemco, the Group's wholesale company, and Chemco quoted him the "
    "wholesale price. Then, on the same afternoon, a salesman from Alten IL — "
    "the Group's retail chain — offered him the same cement for less, because "
    "Alten IL had taken too much stock that month and wanted to clear it.",

    "Eng. Bilal bought from Alten IL. He was right to: his job is to build "
    "cheaply, and he bought cheaply. Alten IL was pleased: it cleared its stock "
    "and recorded a sale. Nobody broke a rule. Both companies are inside the "
    "same Group, so the money did not leave the family.",

    "But the money did change shape. Chemco lost a wholesale customer it had "
    "spent two years building, and that customer was its own group. Alten IL "
    "won a sale at a price it will now find hard to raise, because Eng. Bilal "
    "has learned what the cement can cost. And the Group as a whole sold the "
    "same cement for less than it had planned to.",

    "When Lina found it in the accounts, she did not blame anybody. She asked a "
    "different question: who inside the Group is allowed to sell to whom, and "
    "at what price? Nobody had written that down, because for eleven years "
    "nobody had needed to.",
  ],
  "comp": [
    "What did Eng. Bilal need, and who did he ask first?",
    "Why did Alten IL offer the cement more cheaply?",
    "Why was Eng. Bilal right to buy from Alten IL?",
    "What did Chemco lose, even though the money stayed inside the Group?",
    "What question did Lina ask instead of blaming somebody?",
    "Why had nobody written the rule down before?",
  ],
  "words": "a) to give a price for goods · b) to sell stock you do not want · "
           "c) the price for large amounts sold to businesses · d) a place "
           "where building work happens",
  "talk": "Should companies inside one group be allowed to compete with each "
          "other? What would you lose if you forbade it?",
  "key": [
    "Six hundred bags of cement for a site outside Damascus. He asked Chemco, "
    "the Group's wholesale company, first.",
    "Because it had taken too much stock that month and wanted to clear it.",
    "Because his job is to build as cheaply as he can, and that was the cheaper "
    "offer. He broke no rule.",
    "A wholesale customer it had spent two years building — and that customer "
    "was inside its own group. It also lost the wholesale price on that cement.",
    "She asked who inside the Group is allowed to sell to whom, and at what "
    "price.",
    "Because for eleven years nobody had needed it: the companies had not "
    "overlapped until now.",
  ],
  "wordskey": "a) to quote · b) to clear stock · c) the wholesale price · "
              "d) a (building) site.",
 },
 {
  "n": "Text 3", "title": "We have grown. Have we?",
  "before": "The Group sold more this year than last year. Everybody agrees on "
            "that. Lina still says it was not a better year. How can both be true?",
  "body": [
    "\"We have sold more than last year,\" Lina said at the review, and the room "
    "was pleased. It was true. The depot has sold nine thousand tonnes of steel "
    "against seven thousand last year. Alten IL has opened a third shop. On "
    "every count that the Group has always counted, this year beat last year.",

    "Then Lina turned her page over. \"We sold more,\" she said, \"and we kept "
    "less.\" Last year the Group bought its steel at one price and sold it at "
    "another, and the difference — the margin — paid for everything: the "
    "trucks, the depot, the offices, the salaries. This year the buying price "
    "rose and the selling price did not.",

    "There were good reasons. Rami had to take two suppliers he had not used "
    "before, because the usual one was full. The new ones were dearer. And in "
    "Syria the shops could not raise their prices, because customers compare "
    "and leave. So the Group bought dearer and sold at the same price, and did "
    "it nine thousand times instead of seven thousand.",

    "\"Growth that costs more than it earns is not growth,\" Lina said. \"It is "
    "a bigger version of the same year.\" Mr. Tarek asked whether that meant "
    "they should have sold less. She said no: it meant they should have known "
    "sooner, because the first month the margin fell was February, and it is now "
    "December.",

    "This is the difference between two sentences that sound the same. \"We have "
    "sold more\" is about volume, and it is true. \"We have done better\" is "
    "about margin, and it is not. For ten months the Group reported the first "
    "and believed the second.",
  ],
  "comp": [
    "What figures show that the Group sold more than last year?",
    "What is the margin, and what does it pay for?",
    "Why did the buying price rise this year?",
    "Why could the shops not raise their selling prices?",
    "What does Lina mean by \"a bigger version of the same year\"?",
    "What was the real failure, according to Lina?",
  ],
  "words": "a) the money left after the cost is paid · b) how much you sell, "
           "counted in tonnes or units · c) more expensive · d) to compare "
           "prices and go elsewhere",
  "talk": "Lina says the Group should have known in February. Whose job is it "
          "to notice that a margin is falling — finance, sales, or the "
          "founder? What would you have to measure every month to catch it?",
  "key": [
    "The depot has sold nine thousand tonnes of steel against seven thousand "
    "last year, and Alten IL has opened a third shop.",
    "The margin is the difference between the buying price and the selling "
    "price. It pays for the trucks, the depot, the offices and the salaries.",
    "Because Rami had to use two new suppliers — the usual one was full — and "
    "the new ones were dearer.",
    "Because customers in Syria compare prices and go elsewhere.",
    "That the Group did the same business on a larger scale without earning "
    "more from it: more volume, no more margin.",
    "Not that they sold more, but that they did not notice sooner. The margin "
    "first fell in February and it is now December.",
  ],
  "wordskey": "a) the margin · b) volume · c) dearer · d) to compare and leave "
              "(to shop around).",
 },
 {
  "n": "Text 4", "title": "The supplier who wants to be a seller",
  "before": "NorthBridge has bought cement from Al-Hasan for a year. Now it "
            "wants to sell machines to Al-Hasan as well. Mr. Adnan is pleased. "
            "Rami is not sure.",
  "body": [
    "For one year the relationship has been simple. NorthBridge buys cement "
    "from Al-Hasan, pays on time, and Ms. Chen telephones Rami when there is "
    "news. Rami has placed eleven orders with her group since January, and nine "
    "have shipped.",

    "Now NorthBridge has opened a machines division, and Ms. Chen would like to "
    "sell packing machines to Al-Hasan. Chemac has asked for two, so the timing "
    "is good. At the review Mr. Adnan smiled and said, \"So now they are our "
    "customer and our supplier. Good. That is how a group grows.\"",

    "Rami agrees that it is good, and he can also see what it changes. Today, "
    "when a shipment is late, he can telephone Ms. Chen and complain, and she "
    "will apologise and fix it, because she wants to keep selling cement to "
    "her own customers. Tomorrow, when a shipment is late, he will be "
    "complaining to a company that he also owes money to.",

    "There is a word for this in trade, and the word is leverage. Rami has had "
    "it for a year without noticing, because the money only moved one way. "
    "When money moves both ways, a complaint about a late ship can be answered "
    "with a question about an unpaid invoice.",

    "None of this is a reason to refuse. It is a reason to write things down "
    "before the first problem instead of after it: which contract covers what, "
    "who pays whom first, and what happens if one side is late. Mr. Adnan "
    "agreed, and asked Karim to draft it. \"A good partner,\" he said, \"is "
    "one you have agreed with while you still like each other.\"",
  ],
  "comp": [
    "How has the relationship with NorthBridge worked for the last year?",
    "What has NorthBridge now opened, and what does it want to sell?",
    "Why is the timing good?",
    "In your own words, what is leverage, and why has Rami had it until now?",
    "What can go wrong when money moves in both directions?",
    "What did Mr. Adnan ask Karim to do, and why does he want it done now?",
  ],
  "words": "a) one part of a larger company · b) the power you have in a "
           "negotiation · c) a bill that has not been paid · d) to write a "
           "first version of a document",
  "talk": "Mr. Adnan says a good partner is one you have agreed with while you "
          "still like each other. Is it rude to ask for a written agreement "
          "from somebody who has never let you down?",
  "key": [
    "NorthBridge buys cement from Al-Hasan, pays on time, and Ms. Chen "
    "telephones Rami with news. Rami has placed eleven orders since January and "
    "nine have shipped.",
    "A machines division. It wants to sell packing machines to Al-Hasan.",
    "Because Chemac has already asked for two packing machines.",
    "Leverage is the power you hold in a negotiation. Rami has had it because "
    "the money moved only one way: NorthBridge needed to keep him happy to keep "
    "selling cement.",
    "A complaint from one side can be answered with a complaint from the other "
    "— a late ship against an unpaid invoice — so neither side can simply "
    "insist.",
    "To draft a written agreement covering which contract covers what, who pays "
    "whom first, and what happens if one side is late. He wants it done before "
    "the first problem, while the two sides still get on.",
  ],
  "wordskey": "a) a division · b) leverage · c) an unpaid invoice · d) to draft.",
 },
 {
  "n": "Text 5", "title": "Twelve companies, seen from outside",
  "before": "A new assistant joins head office and is given a list of twelve "
            "company names. Everybody inside the Group knows what each one "
            "does. Nobody can explain it to her.",
  "body": [
    "Fadi joined the admin desk in September, and on his first morning he was "
    "given a list. Bashak. Komosh. Chemco. Chemac. Alten IL. Altintash. Khalifa "
    "Iron. Khalifa Concrete. Maham. And three more. He asked what they did, and "
    "the answers he received were all correct and none of them helped.",

    "\"Bashak is Rami,\" somebody told him. \"Komosh is Samir.\" This is how "
    "people inside a company actually talk: they name the person, because the "
    "person is who you telephone. But Fadi did not yet know Rami or Samir, so "
    "the answer told him nothing except that there were people.",

    "He tried a different question. Instead of asking what each company is, he "
    "asked what each company does to a crate of steel. The answers came in "
    "order, and they made a line: Bashak finds it and buys it. Komosh brings it "
    "in, clears it at customs and drives it. The depot keeps it. Chemco sells it "
    "to a factory, or Alten IL sells it in a shop. Maham buys it back to build "
    "with.",

    "In one afternoon Fadi had understood the Group better than the list could "
    "ever have taught him, because a list is a set of names and a chain is an "
    "explanation. The twelve names had looked like twelve separate things; they "
    "were four jobs — buy, move, sell, make — done by twelve companies.",

    "He wrote the chain on one page and pinned it above his desk. Within a "
    "month three other people had asked for a copy, and two of them had worked "
    "there for years.",
  ],
  "comp": [
    "What was Fadi given on his first morning, and what did he ask?",
    "Why was \"Bashak is Rami\" a correct answer that did not help?",
    "What better question did Fadi ask?",
    "Put the chain in order, from buying to building.",
    "What are the four jobs the twelve companies do?",
    "Why did people who had worked there for years want a copy of his page?",
  ],
  "words": "a) the office where the managers work · b) a large box of goods · "
           "c) to take goods through customs · d) a series of steps, each one "
           "joined to the next",
  "talk": "Fadi learned more by asking what each company does to one crate than "
          "by asking what each company is. Where else does that trick work? Try "
          "it on your own organisation.",
  "key": [
    "A list of twelve company names. He asked what they did.",
    "Because it named a person rather than a job, and Fadi did not yet know "
    "Rami. Inside a company people talk that way because the person is who you "
    "telephone.",
    "He asked what each company does to a crate of steel.",
    "Bashak finds and buys it · Komosh brings it in, clears customs and drives "
    "it · the depot keeps it · Chemco or Alten IL sells it · Maham buys it back "
    "to build with.",
    "Buy, move, sell and make.",
    "Because nobody had ever written the chain down; they knew their own part "
    "of it but not the whole line.",
  ],
  "wordskey": "a) head office · b) a crate · c) to clear (goods) · d) a chain.",
 },
 {
  "n": "Text 6", "title": "Every number was true",
  "before": "At the end of the annual review, not one figure on the table was "
            "wrong. Mr. Adnan still left the room unhappy. What had the numbers "
            "not said?",
  "body": [
    "Check the review again, line by line, and every number holds. Eleven "
    "orders placed. Nine shipped, two still open. Two new supplier accounts "
    "since March. Nine thousand tonnes of steel sold against seven thousand. A "
    "third shop opened in May. Forty containers cleared and none lost. "
    "Altintash short of its target, and close.",

    "Each of those sentences was prepared by the person who knew it best, and "
    "each of them is exactly true. If you had audited the review that evening "
    "you would have found nothing to correct. And yet the Group had had a worse "
    "year than the room believed, and three people in it already knew.",

    "Ms. Maya knew, because she had written to the depot three times and had no "
    "answer, and she only said so when Karim asked her directly. Lina knew, "
    "because she had watched the margin fall from February. Rami knew that two "
    "of his eleven orders were open because the supplier was unreliable, not "
    "because the ship was slow.",

    "None of them hid anything. Each of them answered the question they were "
    "asked, accurately, and no more. A review that asks twelve managers \"what "
    "have you done this year?\" will get twelve true answers and no picture, "
    "because nobody is asked the only question that matters: what has gone "
    "wrong that I have not told you about?",

    "Mr. Adnan added that question to the agenda for next year. Mr. Tarek "
    "suggested something harder: that each manager should report one number "
    "from another manager's company. If the shops report the depot's stock, "
    "somebody will notice when four thousand tonnes sit still.",
  ],
  "comp": [
    "List three figures from the review that were exactly true.",
    "What did Ms. Maya know, and why did she not say it earlier?",
    "What had Lina watched happen since February?",
    "Why were Rami's two open orders worse news than they sounded?",
    "Why does a review of twelve true answers still give no picture?",
    "What did Mr. Tarek suggest, and why would it work?",
  ],
  "words": "a) to check accounts or records officially · b) a list of things to "
           "discuss at a meeting · c) not able to be depended on · d) a figure "
           "you are trying to reach",
  "talk": "Mr. Tarek wants each manager to report a number from somebody else's "
          "company. What would that cost, and what would it catch? Would it "
          "work where you work?",
  "key": [
    "Any three of: eleven orders placed; nine shipped and two open; two new "
    "supplier accounts since March; nine thousand tonnes sold against seven "
    "thousand; a third shop opened in May; forty containers cleared and none "
    "lost; Altintash short of target.",
    "That she had written to the depot three times with no answer. She said it "
    "only when Karim asked her directly — she answered the question she was "
    "asked and no more.",
    "The margin falling, from February onwards.",
    "Because they were open due to an unreliable supplier rather than a slow "
    "ship, which is a problem that will happen again.",
    "Because each manager answers only for their own company, and nobody is "
    "asked what has gone wrong that they have not reported.",
    "That each manager should report one number from another manager's company. "
    "It would work because somebody outside the depot would then notice stock "
    "sitting still.",
  ],
  "wordskey": "a) to audit · b) an agenda · c) unreliable · d) a target.",
 },
]

# --------------------------------------------------------------------------
CONVS = [
 {
  "n": "Conversation 1", "title": "I have written three times",
  "who": "Ms. Maya (Alten IL, retail) and Ms. Dana (the Chemco depot), face to "
         "face at head office, the day after the annual review.",
  "lines": [
    ("Ms. Maya", "Dana, can I ask you something directly? I have written to you "
     "three times since October about cement."),
    ("Ms. Dana", "Three times? I have one message from you. Let me look again."),
    ("Ms. Maya", "The first was the eighth of October. The second was the "
     "twenty-first. The third was last Tuesday."),
    ("Ms. Dana", "I have the one from Tuesday. The others are not in my inbox — "
     "did you send them to me, or to the depot address?"),
    ("Ms. Maya", "To the depot address. That is the address on your signature."),
    ("Ms. Dana", "Ah. That address goes to the warehouse office, and nobody has "
     "read it since Haitham left in September."),
    ("Ms. Maya", "So for two months I have been writing to an empty room."),
    ("Ms. Dana", "You have. I am sorry — that is ours, not yours. Send me "
     "anything urgent directly from now on, and I will have the old address "
     "closed this week."),
    ("Ms. Maya", "Thank you. And the cement?"),
    ("Ms. Dana", "I have four thousand tonnes of steel and not much cement, "
     "which is its own problem. I will tell you today what I can send and when "
     "— a real date, not a maybe."),
    ("Ms. Maya", "A real date is all I have ever wanted."),
  ],
  "comp": [
    "How many times has Ms. Maya written, and how many messages has Ms. Dana "
    "received?",
    "Why did the first two messages never arrive?",
    "What does Ms. Dana take responsibility for, and what does she refuse to "
    "take responsibility for?",
    "What two things does Ms. Dana promise to do?",
    "What does Ms. Maya mean by \"a real date, not a maybe\"?",
  ],
  "phrases": "Can I ask you something directly? · I have written three times "
             "since October. · That is ours, not yours. · a real date, not a "
             "maybe · I will tell you today what I can send and when.",
  "role": "Student A has asked another department for something three times and "
          "had no reply, and has just discovered the messages went to a dead "
          "address. Student B is that department. Find out what happened "
          "without accusing anybody, agree who fixes the address, and leave "
          "with a date.",
  "key": [
    "Ms. Maya has written three times; Ms. Dana has received one.",
    "They went to the depot address, which goes to the warehouse office, and "
    "nobody has read that inbox since Haitham left in September.",
    "She takes responsibility for the dead address — \"that is ours, not yours\" "
    "— but she does not accept that Ms. Maya did anything wrong.",
    "She will have the old address closed this week, and she will tell Ms. Maya "
    "today what she can send and when.",
    "A date that will actually happen, rather than a vague promise she cannot "
    "plan around.",
  ],
 },
 {
  "n": "Conversation 2", "title": "Who is allowed to sell to whom?",
  "who": "Lina (Finance Manager) and Ms. Maya (Alten IL), in Lina's office, "
         "after Lina finds the cement sale in the accounts.",
  "lines": [
    ("Lina", "Maya, in March one of your salesmen sold six hundred bags of "
     "cement to Eng. Bilal at Maham. Do you remember it?"),
    ("Ms. Maya", "I do. We had taken too much stock and we cleared it. Is "
     "something wrong?"),
    ("Lina", "Nothing is wrong in your books. You sold stock you did not want, "
     "at a price above your cost. By your measure it was a good sale."),
    ("Ms. Maya", "But not by yours."),
    ("Lina", "Not by the Group's. Chemco had quoted Bilal that morning at the "
     "wholesale price. You sold under it, so the Group received less for the "
     "same cement, and Chemco lost a customer it had worked two years for."),
    ("Ms. Maya", "Nobody told me Chemco had quoted him. I have never seen their "
     "quotations."),
    ("Lina", "I know. That is why I am not blaming you. I am asking a question "
     "nobody has answered in eleven years: who inside the Group may sell to "
     "whom, and at what price?"),
    ("Ms. Maya", "And until somebody answers it, we will all keep doing what we "
     "are measured on."),
    ("Lina", "Exactly. So help me write it. What rule would you accept?"),
    ("Ms. Maya", "That I check with Chemco before I sell to any company inside "
     "the Group. But then Chemco must answer me the same day."),
    ("Lina", "That is fair. I will put both halves in."),
  ],
  "comp": [
    "What did Ms. Maya's salesman do in March?",
    "Why was it a good sale by Alten IL's measure?",
    "What did the Group and Chemco each lose?",
    "Why does Lina say she is not blaming Ms. Maya?",
    "What rule does Ms. Maya propose, and what does she ask for in return?",
  ],
  "phrases": "Nothing is wrong in your books. · By your measure it was a good "
             "sale. · That is why I am not blaming you. · So help me write it. "
             "· That is fair — I will put both halves in.",
  "role": "Student A has found that a colleague's correct decision cost the "
          "company money, because a rule that should exist does not. Student B "
          "made that decision. Agree the rule together — and Student B must "
          "name what they need in return for following it.",
  "key": [
    "He sold six hundred bags of cement to Eng. Bilal at Maham, below the "
    "wholesale price, to clear stock they had over-ordered.",
    "Because Alten IL sold stock it did not want at a price above its own cost.",
    "The Group received less for the same cement; Chemco lost a wholesale "
    "customer it had spent two years building.",
    "Because Ms. Maya had never seen Chemco's quotations and nobody had told "
    "her — there was no rule to break.",
    "That she will check with Chemco before selling to any company inside the "
    "Group, provided Chemco answers her the same day.",
  ],
 },
 {
  "n": "Conversation 3", "title": "What has gone wrong that you have not told me?",
  "who": "Mr. Adnan (Founder) and Rami (Import Manager, Bashak), in Mr. Adnan's "
         "office, a week after the review.",
  "lines": [
    ("Mr. Adnan", "Rami, at the review you told me eleven orders, nine shipped, "
     "two open. All true?"),
    ("Rami", "All true."),
    ("Mr. Adnan", "Then I want to ask you the question I did not ask. What has "
     "gone wrong this year that you have not told me about?"),
    ("Rami", "That is a harder question."),
    ("Mr. Adnan", "It is meant to be. Take your time."),
    ("Rami", "The two open orders. I said they were open. I did not say they "
     "are open because the supplier is unreliable, not because the ship is "
     "slow. I have chased both four times."),
    ("Mr. Adnan", "Which supplier?"),
    ("Rami", "One of the two new ones I opened in March, when Westgate was "
     "full. I took them because I had to, and I have regretted it since the "
     "second order."),
    ("Mr. Adnan", "Why did you not say so in March?"),
    ("Rami", "Because in March it was a guess, and by June it was a pattern, "
     "and by then I had already told you we had opened two new accounts. It "
     "felt like going back on good news."),
    ("Mr. Adnan", "I would rather have bad news in March than a good story in "
     "December. Close that account, and tell me the next one in the week you "
     "first doubt it."),
  ],
  "comp": [
    "What figures did Rami report at the review, and were they true?",
    "What question does Mr. Adnan ask that he did not ask at the review?",
    "Why are the two orders really still open?",
    "Why did Rami not report his doubt in March?",
    "What does Mr. Adnan ask him to do differently next time?",
  ],
  "phrases": "What has gone wrong that you have not told me about? · That is a "
             "harder question. · I have chased both four times. · It felt like "
             "going back on good news. · Tell me the next one in the week you "
             "first doubt it.",
  "role": "Student A is a manager who suspects a decision they announced "
          "proudly three months ago was wrong. Student B is their boss, who "
          "has just asked what has gone wrong that they have not been told. "
          "Student A must say it plainly; Student B must make it safe to.",
  "key": [
    "Eleven orders placed, nine shipped, two still open — and yes, all true.",
    "What has gone wrong this year that Rami has not told him about.",
    "Because the supplier is unreliable, not because the ship is slow. Rami has "
    "chased both orders four times.",
    "Because in March it was only a guess; by June it was a pattern, and by "
    "then he had already announced the two new accounts as good news.",
    "Close that account, and report the next doubt in the week he first has it.",
  ],
 },
 {
  "n": "Conversation 4", "title": "Explain the Group to somebody outside it",
  "who": "Fadi (Admin, three months in) and Ms. Chen (NorthBridge, Shanghai), "
         "on a video call, while Rami is held up.",
  "lines": [
    ("Ms. Chen", "Fadi, while we wait for Rami — can you tell me something? I "
     "have twelve Al-Hasan company names on my contract list and I do not know "
     "which one I am actually dealing with."),
    ("Fadi", "I had exactly that list in September. May I explain it the way "
     "somebody explained it to me?"),
    ("Ms. Chen", "Please."),
    ("Fadi", "Do not ask what each company is. Ask what each one does to one "
     "crate of your machines, from the day you ship it."),
    ("Ms. Chen", "All right. Who buys it?"),
    ("Fadi", "Bashak. That is Rami. Your contract is with Bashak, and every "
     "order you receive comes from him."),
    ("Ms. Chen", "And when the crate reaches Lattakia?"),
    ("Fadi", "Komosh. They book the ship, clear it at customs, and drive it "
     "themselves — the trucks are ours. If you want to know where a crate is, "
     "Komosh can tell you to the hour."),
    ("Ms. Chen", "That is unusual. Most of my customers have to telephone a "
     "freight company and wait."),
    ("Fadi", "It is the reason Mr. Adnan gives for owning them. After that the "
     "depot keeps it, Chemco sells it to factories, Alten IL sells in the shops. "
     "Four jobs — buy, move, sell, make — twelve companies."),
    ("Ms. Chen", "Thank you. That is the first time anybody has drawn me the "
     "line instead of reading me the list."),
  ],
  "comp": [
    "What is Ms. Chen's problem with her contract list?",
    "What method does Fadi use to explain the Group?",
    "Which company holds Ms. Chen's contract, and who runs it?",
    "Why can Komosh say where a crate is to the hour?",
    "What are the four jobs Fadi names?",
  ],
  "phrases": "May I explain it the way somebody explained it to me? · Do not "
             "ask what each company is — ask what it does to one crate. · "
             "Komosh can tell you to the hour. · Four jobs, twelve companies. · "
             "You drew me the line instead of reading me the list.",
  "role": "Student A works for a company with many departments or branches. "
          "Student B is a new supplier who does not understand the structure. "
          "Student A must explain it by following one order through, from "
          "arrival to delivery — no lists of names.",
  "key": [
    "She has twelve Al-Hasan company names on her contract list and does not "
    "know which one she is dealing with.",
    "He asks what each company does to one crate of her machines, following it "
    "from shipment to sale, instead of defining each company.",
    "Bashak, run by Rami. Every order she receives comes from him.",
    "Because the Group owns the trucks, so the information stays inside the "
    "Group.",
    "Buy, move, sell and make.",
  ],
 },
 {
  "n": "Conversation 5", "title": "Your eleven and my nine",
  "who": "Karim (Finance & Accounts) and Rami (Import Manager, Bashak), at "
         "Karim's desk, closing the year's figures.",
  "lines": [
    ("Karim", "Rami, I need one number agreed before I close. How many orders "
     "have we placed with NorthBridge this year?"),
    ("Rami", "Eleven."),
    ("Karim", "Finance has nine. Ms. Chen also had nine when you spoke to her "
     "in January."),
    ("Rami", "Nine have shipped. Eleven have been placed. Two are still open."),
    ("Karim", "Then we are both right and the year has two different totals, "
     "which is worse than one of us being wrong."),
    ("Rami", "Why worse?"),
    ("Karim", "Because next year somebody will compare my nine with your "
     "eleven and conclude that orders fell, when they did not. A wrong number "
     "gets corrected. Two true numbers argue forever."),
    ("Rami", "So which do you want?"),
    ("Karim", "I want both, with names on them. Orders placed: eleven. Orders "
     "received: nine. Never the word \"orders\" on its own again, in any "
     "report, from either of us."),
    ("Rami", "Agreed. And at the review?"),
    ("Karim", "At the review you say both, in that order, every year. It takes "
     "four extra words and it will save somebody an argument in 2027."),
  ],
  "comp": [
    "Why do Karim and Rami have different totals?",
    "Why does Karim say two true numbers are worse than one wrong one?",
    "What does Karim want reported instead?",
    "What word does he want to ban, and why?",
    "What does Rami agree to do at future reviews?",
  ],
  "phrases": "I need one number agreed before I close. · We are both right. · "
             "A wrong number gets corrected; two true numbers argue forever. · "
             "I want both, with names on them. · It takes four extra words.",
  "role": "Student A and Student B each hold a different figure for the same "
          "thing, and both figures are correct. Do not argue about which is "
          "right. Agree what each figure will be called from now on, and who "
          "reports which.",
  "key": [
    "Rami counts orders placed (eleven); finance counts orders received (nine). "
    "Two are still open.",
    "Because a wrong number gets corrected, while two true numbers can be "
    "compared against each other forever and will suggest a fall that never "
    "happened.",
    "Both figures, each with a name: orders placed, eleven; orders received, "
    "nine.",
    "The word \"orders\" on its own, because it does not say which of the two "
    "it means.",
    "Say both figures, in that order, at every review.",
  ],
 },
 {
  "n": "Conversation 6", "title": "We have sold more. We have not done better.",
  "who": "Lina (Finance Manager) and Mr. Tarek (General Manager), in the "
         "boardroom after the others have left.",
  "lines": [
    ("Mr. Tarek", "Lina, the room heard \"we have sold more than last year\" "
     "and went home happy. You did not."),
    ("Lina", "Because both halves of my sentence are true and the room only "
     "kept the first. We have sold more. We have not done better."),
    ("Mr. Tarek", "Explain it to me as you would to the shops."),
    ("Lina", "Last year we bought steel at one price and sold it at another, "
     "and the gap paid for the trucks, the depot and all of us. This year the "
     "buying price rose and the selling price did not move."),
    ("Mr. Tarek", "Because Rami had to take dearer suppliers."),
    ("Lina", "And because the shops cannot raise prices — customers compare and "
     "leave. So we bought dearer and sold at the same price, nine thousand "
     "times instead of seven thousand."),
    ("Mr. Tarek", "Should we have sold less?"),
    ("Lina", "No. We should have known in February. That is the month the "
     "margin first fell, and it is December."),
    ("Mr. Tarek", "What stopped you saying so in February?"),
    ("Lina", "Nothing stopped me. I saw one bad month and waited for a second, "
     "and then I was busy, and then it was a pattern that everybody could see "
     "except the people being congratulated."),
    ("Mr. Tarek", "Then put the margin on the monthly sheet, above the sales "
     "figure. If it is under the sales figure, nobody reads it."),
  ],
  "comp": [
    "What two sentences does Lina insist on keeping together?",
    "What is the gap she describes, and what does it pay for?",
    "Name the two reasons the margin fell.",
    "Does Lina think the Group should have sold less? What does she think "
    "instead?",
    "Why did Lina not raise it in February, and what does Mr. Tarek change?",
  ],
  "phrases": "We have sold more. We have not done better. · Explain it to me as "
             "you would to the shops. · We should have known in February. · "
             "Nothing stopped me. · Put it above the sales figure, or nobody "
             "reads it.",
  "role": "Student A has a figure that contradicts good news everybody has "
          "already celebrated. Student B is their manager. Student A must make "
          "the point without taking the credit away from the people who earned "
          "it — and must answer honestly why they did not say it sooner.",
  "key": [
    "\"We have sold more\" and \"we have not done better.\"",
    "The gap between the buying price and the selling price — the margin. It "
    "pays for the trucks, the depot, the offices and the salaries.",
    "The buying price rose, because Rami had to take dearer suppliers; and the "
    "selling price could not rise, because customers compare prices and leave.",
    "No. She thinks they should have noticed in February, when the margin first "
    "fell.",
    "She saw one bad month, waited for a second, then was busy. Mr. Tarek moves "
    "the margin above the sales figure on the monthly sheet.",
  ],
 },
]
