# -*- coding: utf-8 -*-
"""
Book 2, Unit 6 case pack: extends Student Book 2 Unit 6 (Goods In: Quality,
Quantity and Stock) at CEFR B1. The book teaches the gate — the seal, the
count, the gauge, the batch number, the goods-received note, the claim —
and then turns round and looks at the shelf: weeks of cover, fast and slow
lines, the reorder level, and the fact that a level nobody owns is a
decoration. It ends with Mr. Tarek telling Ms. Dana to write a stock card
for every line she sells: a rate, a lead time, a level and her name at the
bottom. These twelve pieces are about what that card catches and what it
does not: a tolerance nobody ever agreed, a seal number one digit wrong, a
second count that was not a second count, a lead time quoted in weeks that
contained a ten-day holiday, four months of cover hiding two dead lines,
and two hundred and forty tonnes that were counted every quarter and never
once valued.
"""

TITLE = ("Al-Hasan International — Two Tenths of a Millimetre: "
         "What the Gauge Found and What the Shelf Forgot")
COURSE = ("Al-Hasan International — English for Trade, Industry & "
          "Global Partnerships")
STRAP = ("CEFR B1 · Book 2, Unit 6 · goods in, quality, quantity and stock · "
         "the tolerance nobody agreed, the count that checked itself, and "
         "the four months of cover that was really two dead lines · six "
         "texts and six conversations, with comprehension")

TEACHER_NOTE = [
    ("Level.", "CEFR B1 — the register of the Book 2 case packs, extending "
     "Student Book 2 Unit 6 (Goods In: Quality, Quantity and Stock). Teach "
     "it alongside Unit 6 or straight after it. Every piece recycles the "
     "unit's grammar — defining relative clauses with who, which, that and "
     "where — in situations where a relative clause is doing real work: "
     "saying exactly which coils, exactly which container, exactly which "
     "shelf, at the moment when a vaguer sentence would cost money."),
    ("The people.", "Head office, Damascus: Mr. Adnan (Founder) · Mr. Tarek "
     "(General Manager) · Lina (Financial Manager) · Karim (Finance & "
     "Accounts) · Fadi (Admin) · Rami (Import Manager, Bashak). Logistics: "
     "Mr. Samir (Komosh freight, Lattakia) · Ms. Dana (depot supervisor, "
     "outside Damascus) · Hani (gate clerk at the depot). Abroad: Mr. "
     "Delgado (Westgate Metals) · Ms. Chen (NorthBridge, Shanghai). Sales: "
     "Ms. Maya (Alten IL) · Eng. Bilal (site engineer, Maham)."),
    ("Where this picks up.", "The book ends on a Friday morning with two "
     "reports on one desk: Westgate's shortage, which somebody owes the "
     "Group, and the depot's stock count, which nobody owes anybody because "
     "the Group built it itself. Mr. Tarek's answer is the stock card — a "
     "rate, a lead time, a level and a name — and the sentence the unit was "
     "written to earn: a rule that anybody can ignore quietly is not a rule, "
     "it is a decoration. This pack is the next quarter, with the cards on "
     "the wall."),
    ("The twelve pieces, one problem each.", "Texts: a claim for two tenths "
     "of a millimetre against an order that never stated a tolerance · a "
     "seal number one digit out, accepted at the gate by a clerk who "
     "decided it was obvious · a goods-received note signed by two people "
     "who had both read the same packing list · a six-week lead time with a "
     "ten-day holiday inside it · four months of cover on a warehouse that "
     "had nine days of one line and three years of another · and two "
     "hundred and forty tonnes counted every quarter and valued never. "
     "Conversations: asking a supplier what tolerance his mill actually "
     "works to · a supervisor and a gate clerk on who is allowed to decide "
     "what is obvious · finding out that the second count read the first "
     "count's source · putting a public holiday into a reorder level · "
     "explaining to a General Manager why one average hid two emergencies · "
     "and telling a Financial Manager what the yard is worth, which is not "
     "what it cost."),
    ("How to run one piece (about 35 minutes).", "Ask the Before you read "
     "question cold and take two or three answers; do not correct them. "
     "Read the text once straight through, then once in halves with the "
     "comprehension questions in front of the class. Do Words in the text "
     "in pairs against the clock. Finish with Talk about it, which always "
     "has more than one defensible answer. For a conversation, read it "
     "aloud in pairs once for sense and once for the Useful phrases, then "
     "run the role-play with the books closed."),
    ("Grammar to listen for.", "Defining relative clauses, and in "
     "particular the two the unit warns about. First, WHERE after a place "
     "you would otherwise say in it or at it about — the corner where "
     "rejected stock goes, the shelf where the cement is kept — against "
     "WHICH when the place is the subject or object: the depot which Chemco "
     "keeps. Second, the double pronoun: the steel which we ordered, never "
     "the steel which we ordered it. In six of these twelve pieces the whole "
     "argument turns on a relative clause being exact: which coils, which "
     "container, which four weeks."),
    ("Answer key.", "Every comprehension question has a key, at the end of "
     "each piece. Words in the text has a key too. Talk about it and the "
     "role-plays do not, and should not."),
]

TEXTS = [
    {
     "n": "Text 1",
     "title": "The tolerance nobody agreed",
     "before": "If an order says five millimetre and the steel is 4.8, who "
               "decides whether that is close enough?",
     "body": [
        "Mr. Delgado's answer came back in four days, and it was polite and "
        "it was a refusal. The forty tonnes, he wrote, were within mill "
        "tolerance. Westgate's rolling line worked to plus or minus two "
        "tenths of a millimetre, as every mill in the region did, and the "
        "coils which came out of containers 31 to 34 were therefore not "
        "defective. He would, as a gesture, credit the missing coil.",
        "Rami took the letter to Mr. Tarek, who read it twice and asked the "
        "question that mattered. “Where does our order say what tolerance we "
        "accept?”",
        "It did not. The purchase order said 5 mm. It said the grade, the "
        "quantity, the delivery window and the price. It said nothing at all "
        "about how much difference was allowed, because for eleven years "
        "nobody had needed to say it.",
        "That silence had just been filled by somebody else. In the absence "
        "of a number in the contract, the only number in the room was "
        "Westgate's own mill standard, and Westgate had written it into its "
        "refusal as though it were a law.",
        "Ms. Dana was not interested in the law. “My customer is a builder "
        "who needs five,” she said. “He will not buy 4.8 at any tolerance.”",
        "So the claim changed shape. Rami stopped arguing that the steel was "
        "defective and started arguing that it was unusable for the purpose "
        "Westgate knew it was bought for — and offered Westgate a choice: "
        "take the forty tonnes back, or discount them to the price of the "
        "lower grade. Westgate took the discount, which was eleven per cent, "
        "and the Group sold the steel to a fabricator who did not care about "
        "two tenths.",
        "The money was almost recovered. The lesson cost nothing and was "
        "worth more: from that week the purchase order carried a line of its "
        "own — gauge tolerance, plus or minus 0.05 mm, measured at the "
        "point of delivery.",
     ],
     "comp": [
        "What was Mr. Delgado's answer, and what did he offer?",
        "What question did Mr. Tarek ask, and what was the answer?",
        "Why was Westgate's mill standard suddenly important?",
        "How did Rami change the argument?",
        "What did Westgate agree to in the end, and what did the Group do "
        "with the steel?",
        "What line was added to the purchase order afterwards?",
     ],
     "key": [
        "That the forty tonnes were within mill tolerance, plus or minus two "
        "tenths, and were therefore not defective; he offered a credit for "
        "the missing coil only.",
        "He asked where the Group's order said what tolerance it accepted. "
        "It did not say anywhere — the order gave the grade, quantity, "
        "window and price, and no tolerance.",
        "Because the contract was silent, so the only tolerance figure in "
        "existence was the supplier's own, and the supplier could quote it "
        "as if it were a rule.",
        "He stopped calling the steel defective and called it unusable for "
        "the purpose Westgate knew it was bought for, then offered a choice: "
        "take it back or discount it to the lower grade.",
        "Westgate discounted it by eleven per cent; the Group sold it to a "
        "fabricator who did not care about two tenths.",
        "Gauge tolerance, plus or minus 0.05 mm, measured at the point of "
        "delivery.",
     ],
     "words": ["tolerance", "within tolerance", "a mill standard",
               "defective", "fit for purpose", "to discount"],
     "wordskey": [
        "how much difference from the specification is allowed",
        "inside the allowed difference, so not a fault",
        "the accuracy a factory's own machines work to",
        "having something wrong with it",
        "good enough for the use the buyer bought it for",
        "to reduce the price of goods already delivered",
     ],
     "talk": "Westgate was not lying: its mill really does work to two "
             "tenths. The Group still lost money. Whose mistake was the "
             "bigger one — the mill's, for rolling to its own standard, or "
             "the buyer's, for never writing a number down?",
    },

    {
     "n": "Text 2",
     "title": "One digit at the gate",
     "before": "A seal number on the paperwork is MLS-4471. The number on "
               "the door is MLS-4417. What should happen next?",
     "body": [
        "Hani has been the gate clerk at the depot for six years, and he is "
        "good at it. On the Tuesday of the delivery he checked forty-eight "
        "seal numbers against forty-eight lines on the bill of lading, found "
        "forty-seven that matched, and found one that did not.",
        "The paper said MLS-4471. The door said MLS-4417. Hani looked at it "
        "for a while, decided that somebody in an office had reversed two "
        "digits, wrote the door number neatly beside the paper number, and "
        "let the container in.",
        "He was almost certainly right. Two digits reversed is the commonest "
        "typing mistake there is, and the container was intact, and the "
        "count inside it was correct, and nothing was ever stolen from it.",
        "Ms. Dana found the note eleven days later while she was assembling "
        "the claim file, and she stopped. Not because the container was "
        "wrong, but because of the sentence Hani had written in the margin: "
        "obviously a typing error.",
        "“Hani, you were right,” she said. “That is not the problem. The "
        "problem is that the gate is the one place in this company where "
        "nobody is allowed to be right on their own.”",
        "A seal is the only evidence that nobody opened a container between "
        "the mill and the yard. The moment a clerk may decide which seal "
        "mismatches are real and which are typing, the seal has stopped "
        "being evidence and become an opinion — and an opinion cannot be "
        "shown to an insurer.",
        "The rule that came out of it is three lines long. A seal number "
        "which does not match is photographed before the container is "
        "opened. The container waits. The supervisor, who is named on the "
        "gate board, decides — and if the decision is that it was a typing "
        "error, the supervisor signs that sentence, not the clerk.",
        "Hani liked the rule. “Now I do not have to be certain,” he said. "
        "“I only have to be accurate.”",
     ],
     "comp": [
        "What did Hani find on the Tuesday, and what did he do about it?",
        "Why was he almost certainly right?",
        "What exactly stopped Ms. Dana, eleven days later?",
        "Why does it matter who is allowed to decide that a mismatch is a "
        "typing error?",
        "What are the three lines of the new rule?",
        "What did Hani say he preferred about the new rule?",
     ],
     "key": [
        "One seal number out of forty-eight did not match — the paper said "
        "MLS-4471 and the door said MLS-4417. He decided two digits had been "
        "reversed, wrote the door number beside the paper number, and let "
        "the container in.",
        "Two reversed digits is the commonest typing mistake there is; the "
        "container was intact, the count was correct, and nothing was taken.",
        "Not the container, but the sentence in the margin: “obviously a "
        "typing error”.",
        "Because a seal is the only evidence that nobody opened the "
        "container on the way. If a clerk may decide which mismatches are "
        "real, the seal becomes an opinion, and an opinion cannot be shown "
        "to an insurer.",
        "A mismatching seal number is photographed before the container is "
        "opened; the container waits; the named supervisor decides and signs "
        "the sentence.",
        "That he no longer has to be certain — he only has to be accurate.",
     ],
     "words": ["a seal", "intact", "a mismatch", "evidence", "an insurer",
               "to be accurate"],
     "wordskey": [
        "a numbered lock that shows whether a container was opened",
        "unbroken, exactly as it was fitted",
        "two things that should be the same and are not",
        "facts that prove something to a stranger later",
        "a company that pays when goods are lost or damaged",
        "to record exactly what you saw, without deciding what it means",
     ],
     "talk": "Hani's judgement was correct and his authority was wrong. Can "
             "you think of a decision in your own job that you are right "
             "about and should still not be making alone?",
    },

    {
     "n": "Text 3",
     "title": "The second count that was not a second count",
     "before": "Two people counted the delivery and both wrote 576. How "
               "could that still be wrong?",
     "body": [
        "The goods-received note for the Westgate delivery said 576 coils, "
        "and it carried two signatures. Fadi had counted, and then Hani had "
        "counted, and the two of them had agreed, which is exactly what the "
        "procedure asks for.",
        "The true figure was 575.",
        "Ms. Dana worked out how in about four minutes, because she asked a "
        "question nobody asks: not what did you count, but what did you "
        "count against.",
        "Fadi had counted the containers — forty-eight — and multiplied by "
        "the twelve coils which the packing list said each one held. Hani, "
        "who came on at two, had not counted anything twice. He had added up "
        "the column of twelves on the same packing list and signed the "
        "total. Two people, two signatures, four minutes of work, and one "
        "source.",
        "A second count is only a check if it is independent. A second "
        "reading of the first count's paperwork is not a check at all; it is "
        "the same number written twice, and it is worse than one count, "
        "because it arrives wearing two signatures and nobody looks at it "
        "again.",
        "The container which held eleven coils was found four days later, by "
        "a forklift driver who ran out of steel before he ran out of pallet "
        "spaces.",
        "The new line on the note is one sentence: the second count is made "
        "from the goods, not from the papers, by somebody who has not seen "
        "the first count. Ms. Dana added a second sentence after a week, "
        "because Fadi asked her a fair question. If the two counts disagree, "
        "the goods are counted a third time, in front of both of them.",
        "Nothing about this was anybody's fault in the way a shortage is a "
        "supplier's fault. It was a procedure which asked for two counts and "
        "did not say two counts of what — and for eleven years that had been "
        "quite enough, because for eleven years the packing lists had "
        "happened to be right.",
     ],
     "comp": [
        "What did the goods-received note say, and what was the true figure?",
        "What question did Ms. Dana ask?",
        "What had Fadi actually done, and what had Hani actually done?",
        "Why is a second reading of the paperwork worse than a single count?",
        "How was the missing coil finally found?",
        "What two sentences were added to the procedure, and why the second "
        "one?",
     ],
     "key": [
        "It said 576 coils and carried two signatures; the true figure was "
        "575.",
        "Not what did you count, but what did you count against.",
        "Fadi counted the forty-eight containers and multiplied by the "
        "twelve coils the packing list claimed were in each. Hani added up "
        "the column of twelves on the same packing list and signed the "
        "total.",
        "Because it is the same number written twice, and it arrives with "
        "two signatures, so nobody ever checks it again.",
        "A forklift driver ran out of steel before he ran out of pallet "
        "spaces, four days later.",
        "First: the second count is made from the goods, not the papers, by "
        "somebody who has not seen the first count. Second, after Fadi's "
        "question: if the two counts disagree, the goods are counted a third "
        "time in front of both counters.",
     ],
     "words": ["a goods-received note", "independent", "a source",
               "a procedure", "to verify", "a pallet space"],
     "wordskey": [
        "the paper that records what actually arrived",
        "not taken from the same place as the first one",
        "where a figure originally came from",
        "the written steps a company says must be followed",
        "to check something against the thing itself",
        "one marked place on the floor where goods are stacked",
     ],
     "talk": "The procedure was followed exactly and produced a wrong "
             "number. Is that a failure of the people or of the sentence "
             "they were given? Who in your company writes sentences like "
             "that?",
    },
]

TEXTS += [
    {
     "n": "Text 4",
     "title": "Six weeks, and ten days of it a holiday",
     "before": "A supplier says the lead time is six weeks. What has he "
               "assumed, and what have you assumed?",
     "body": [
        "Ms. Dana's first stock card was for cement, and she built it the "
        "way Mr. Tarek had told her to. Rate of sale, two tonnes a week "
        "across Ms. Maya's shops. Lead time, six weeks, which was the figure "
        "the supplier had given for years. Twelve tonnes, plus two weeks of "
        "safety, made a reorder level of sixteen.",
        "The shelf showed eleven on the Monday, so she ordered on the "
        "Monday, which is precisely what the card is for. The cement arrived "
        "in nine weeks.",
        "Karim found the reason in the supplier's own confirmation, in a "
        "sentence everybody had read and nobody had used: the works close "
        "for ten days at the holiday, and orders in the period are "
        "despatched on resumption.",
        "Six weeks had never meant six weeks. It meant six working weeks, in "
        "a year that contains three closures — the holiday in the spring, "
        "ten days; the plant's own maintenance shutdown in August, five "
        "days; and the two days at the end of December when the loading bay "
        "is shut and nobody answers a telephone.",
        "The shops were empty for eleven days. Ms. Maya bought four hundred "
        "bags from a wholesaler in Rural Damascus at a price that was "
        "nineteen per cent above the Group's own cost, which is what an "
        "empty shelf always costs, and sold them at her normal price so that "
        "her customers did not learn where they came from.",
        "The card was rewritten with three numbers instead of one. Lead "
        "time, forty-two days, calendar. Known closures in the next quarter, "
        "ten days. Effective lead time, fifty-two days, which is seven and a "
        "half weeks — and a reorder level of nineteen tonnes, not sixteen.",
        "Ms. Dana wrote the sentence she wanted the next supervisor to read "
        "at the top of the card, where a heading goes. A lead time is a "
        "promise about working days, and a shelf empties on calendar days.",
     ],
     "comp": [
        "How did Ms. Dana calculate her first reorder level of sixteen "
        "tonnes?",
        "What actually happened when she ordered?",
        "What sentence had everybody read and nobody used?",
        "What three closures does the supplier's year contain?",
        "What did Ms. Maya do, and what did it cost?",
        "What are the three numbers on the rewritten card?",
     ],
     "key": [
        "Two tonnes a week multiplied by a six-week lead time is twelve, "
        "plus two weeks of safety — sixteen tonnes.",
        "She ordered on the Monday the shelf showed eleven, and the cement "
        "took nine weeks to arrive.",
        "That the works close for ten days at the holiday, and orders in the "
        "period are despatched on resumption.",
        "Ten days at the spring holiday, five days of maintenance shutdown "
        "in August, and two days at the end of December.",
        "She bought four hundred bags from a wholesaler at nineteen per cent "
        "above the Group's own cost, and sold them at the normal price.",
        "Lead time forty-two calendar days; known closures ten days; "
        "effective lead time fifty-two days — giving a reorder level of "
        "nineteen tonnes.",
     ],
     "words": ["a lead time", "a working week", "a closure",
               "to be despatched", "on resumption", "an effective lead time"],
     "wordskey": [
        "how long a new order takes to arrive",
        "a week in which the factory is actually open",
        "days on which a works does not operate",
        "to be sent out from the factory",
        "when work starts again after a closure",
        "the lead time with known closures added in",
     ],
     "talk": "The supplier never promised calendar weeks and never said he "
             "meant working weeks. If you had to put one question into "
             "every order your company places, to stop this happening, what "
             "would the question be?",
    },

    {
     "n": "Text 5",
     "title": "Four months of cover, and nine days of it",
     "before": "A warehouse holds four months of cover on average. What can "
               "that sentence hide?",
     "body": [
        "Karim's quarterly line said what it had said for two years. Total "
        "stock, 6,400 tonnes of steel. Rate of sale, sixteen hundred tonnes "
        "a quarter. Cover, four months. Mr. Tarek had stopped reading that "
        "line some time ago, because a number which does not move is not "
        "information.",
        "Then Ms. Dana sent him the same figure split into the six grades "
        "the Group actually sells, and the four months disappeared.",
        "Two of the six lines were healthy: eight and nine weeks of cover, "
        "which is roughly what the business wants. One line, the 8 mm rebar "
        "that every site in the country uses, held nine days. And two "
        "lines — the 4.8 mm which came back from Westgate as a discount, and "
        "the 12 mm the Group stopped quoting eighteen months ago — together "
        "held nineteen hundred tonnes, which at their current rate of sale "
        "is about three years.",
        "The average was arithmetically perfect and commercially "
        "meaningless. Nineteen hundred tonnes of stock which nobody is "
        "asking for had been quietly subsidising the number that described "
        "the stock everybody is asking for.",
        "Nobody had hidden anything. The figure had simply been calculated "
        "at the level of the warehouse, and a warehouse does not have a rate "
        "of sale. Only a line does.",
        "The decisions were not difficult once the figure was honest. The "
        "8 mm was ordered the same afternoon, by air for the first forty "
        "tonnes, which is expensive and was cheaper than Ms. Maya's shops "
        "standing still. The 12 mm was offered to two fabricators at a "
        "discount which Mr. Tarek approved in one line, because stock which "
        "takes three years to sell will cost more in storage than the "
        "discount costs now.",
        "Karim's report has six lines instead of one. It is longer, it is "
        "less comfortable, and for the first time in two years somebody "
        "reads it.",
     ],
     "comp": [
        "What had Karim's quarterly line said, and why had Mr. Tarek stopped "
        "reading it?",
        "What happened when the figure was split into six grades?",
        "Which line was the emergency, and which two were the dead weight?",
        "Why was the four-month average “commercially meaningless”?",
        "Why can cover not be calculated at the level of a warehouse?",
        "What two decisions were taken, and what was the reasoning for each?",
     ],
     "key": [
        "Total stock 6,400 tonnes, rate of sale sixteen hundred a quarter, "
        "cover four months. He had stopped reading it because a number that "
        "never moves is not information.",
        "The four months disappeared: two lines were healthy at eight and "
        "nine weeks, one held nine days, and two together held about three "
        "years.",
        "The 8 mm rebar, at nine days, was the emergency; the 4.8 mm "
        "discount steel and the discontinued 12 mm, nineteen hundred tonnes "
        "between them, were the dead weight.",
        "Because nineteen hundred tonnes nobody wants was subsidising the "
        "figure that described the stock everybody wants.",
        "Because a warehouse has no rate of sale. Only a line does.",
        "The 8 mm was ordered at once, partly by air, because that was "
        "cheaper than the shops standing still; the 12 mm was discounted to "
        "two fabricators, because three years of storage costs more than the "
        "discount.",
     ],
     "words": ["cover", "a line", "an average", "to subsidise",
               "dead stock", "to discontinue"],
     "wordskey": [
        "how long the stock will last at the current rate of sale",
        "one grade or product the company sells",
        "one number standing for several different ones",
        "to make another number look better than it is",
        "goods nobody is asking for any more",
        "to stop selling a product",
     ],
     "talk": "The average was not a lie and nobody was blamed. Yet it cost "
             "the Group two years. What single report in your company is "
             "calculated at the wrong level, and who would have to agree to "
             "split it?",
    },

    {
     "n": "Text 6",
     "title": "Counted every quarter, valued never",
     "before": "The yard holds 240 tonnes of coil that cost $139,000. What "
               "is it worth?",
     "body": [
        "Lina asked a question in the April review which had not been asked "
        "in the eleven years she had been reading these accounts. “The two "
        "hundred and forty tonnes in the north bay. When did somebody last "
        "put a price on it?”",
        "It had been counted nine times. Every quarterly count had found "
        "240 tonnes, written 240 tonnes, agreed with the previous count and "
        "closed. It appeared in the accounts at cost: one hundred and "
        "thirty-nine thousand dollars, the figure on the invoice from "
        "fourteen months earlier.",
        "A stock count answers how much. It has never once answered what is "
        "it worth, and the two questions had been quietly treated as the "
        "same question for fourteen months.",
        "Ms. Dana walked the bay with Karim on the Thursday. The market "
        "price of that grade had fallen; two hundred and forty tonnes at "
        "today's price was a hundred and four thousand dollars. Then there "
        "was the bay itself. The coil on the two outside rows had stood "
        "under a roof which leaks at one corner, and the edges of perhaps "
        "thirty tonnes were rusted — not scrap, but not sellable at full "
        "price either.",
        "The honest figure was ninety-six thousand dollars. The accounts "
        "said a hundred and thirty-nine. The difference, forty-three "
        "thousand dollars, was not money anybody had stolen or spent. It "
        "was money that had stopped existing, slowly, while nine separate "
        "counts agreed with each other about something else.",
        "Mr. Adnan wrote it off in a single meeting and said one sentence "
        "about it, which Karim wrote on the front of the stock file: a "
        "count tells you what is there, and only a price tells you what you "
        "have.",
        "The quarterly count now carries a third column. Quantity, as "
        "before. Age, in months, which costs nothing to record and explains "
        "almost everything. And value at today's market price, for any line "
        "which has been in the yard more than six months.",
     ],
     "comp": [
        "What question did Lina ask, and why was it unusual?",
        "What had the nine previous counts established?",
        "What is the difference between the two questions that had been "
        "treated as one?",
        "What two separate things had reduced the value of the coil?",
        "What was the honest figure, and what had the accounts said?",
        "What three columns does the quarterly count now carry?",
     ],
     "key": [
        "When somebody last put a price on the 240 tonnes in the north bay. "
        "It had not been asked in the eleven years she had read the accounts.",
        "That there were 240 tonnes — nine times, each count agreeing with "
        "the last, and the value carried at cost, $139,000.",
        "“How much is there” and “what is it worth”. A count answers only "
        "the first.",
        "The market price of the grade had fallen, and about thirty tonnes "
        "on the outside rows had rusted under a roof that leaks at one "
        "corner.",
        "The honest figure was $96,000; the accounts said $139,000, a "
        "difference of $43,000.",
        "Quantity, age in months, and value at today's market price for any "
        "line more than six months old.",
     ],
     "words": ["at cost", "market price", "to write off", "scrap",
               "the age of stock", "to carry a figure"],
     "wordskey": [
        "valued at the price originally paid for it",
        "what the goods would sell for today",
        "to accept in the accounts that money is gone",
        "metal worth only its weight, not its shape",
        "how long goods have been in the warehouse",
        "to keep a number in the accounts",
     ],
     "talk": "Nine counts were all correct and the accounts were still "
             "wrong by forty-three thousand dollars. Which figure in your "
             "own company has been copied forward so long that nobody "
             "remembers when it was last tested?",
    },
]

CONVS = [
    {
     "n": "Conversation 1",
     "title": "What tolerance does your mill work to?",
     "who": "Rami in Damascus and Mr. Delgado (Westgate Metals) abroad, on "
            "the telephone, the morning after the refusal letter arrived.",
     "lines": [
        ("Rami", "Mr. Delgado, I am not going to argue about whether your "
                 "line is accurate. I want to ask you something I should "
                 "have asked two years ago. What tolerance does your mill "
                 "actually work to?"),
        ("Mr. Delgado", "Plus or minus two tenths of a millimetre on cold "
                        "rolled coil. It is in the mill certificate which "
                        "goes with every shipment."),
        ("Rami", "And on your precision line? The one you quoted us for the "
                 "automotive customer last year?"),
        ("Mr. Delgado", "Five hundredths. But that line is slower and it is "
                        "about four per cent more expensive."),
        ("Rami", "Four per cent. So the tolerance I needed was available, "
                 "and it was never discussed, because my order did not ask "
                 "for it."),
        ("Mr. Delgado", "Your order said five millimetre. I sold you five "
                        "millimetre, to the standard of the line that "
                        "quotes that price."),
        ("Rami", "I accept that. It is a fair answer and it is an expensive "
                 "one for me. Now tell me what you will do about forty "
                 "tonnes my customer will not take."),
        ("Mr. Delgado", "I will not call it defective. I will discount it. "
                        "What would make it sellable for you?"),
        ("Rami", "The price of the next grade down. That is eleven per "
                 "cent, and I will find a fabricator who does not measure."),
        ("Mr. Delgado", "Eleven is high. Nine, and I will carry the "
                        "difference on the next order."),
        ("Rami", "Eleven on this one, and no credit on the next. I would "
                 "rather close it than carry it. And from the next purchase "
                 "order there will be a line about tolerance, with a number "
                 "in it."),
        ("Mr. Delgado", "Put the number in and I will tell you honestly "
                        "which line can hold it and what it costs. That is "
                        "a better conversation than this one."),
     ],
     "comp": [
        "What does Rami say he is not going to argue about?",
        "What two tolerances does Mr. Delgado's mill offer, and at what "
        "difference in price?",
        "What does Rami conclude about his own order?",
        "What does Mr. Delgado refuse to do, and what does he offer "
        "instead?",
        "How is the discount settled in the end?",
        "Find two relative clauses in the conversation — one with “which” "
        "and one with “who”.",
     ],
     "key": [
        "Whether Westgate's rolling line is accurate.",
        "Plus or minus two tenths on cold rolled coil, and five hundredths "
        "on the precision line, which is about four per cent more expensive.",
        "That the tolerance he needed was available and was never discussed, "
        "because his order did not ask for it.",
        "He refuses to call the steel defective; he offers to discount it.",
        "Eleven per cent on this shipment, with no credit on the next — "
        "Rami would rather close it than carry it.",
        "“the mill certificate which goes with every shipment” · “a "
        "fabricator who does not measure” (also “the line that quotes that "
        "price”).",
     ],
     "phrases": [
        "I want to ask you something I should have asked two years ago.",
        "What tolerance does your mill actually work to?",
        "It is a fair answer and it is an expensive one for me.",
        "What would make it sellable for you?",
        "I would rather close it than carry it.",
        "Put the number in and I will tell you which line can hold it.",
     ],
     "role": "Student A has been refused a quality claim and accepts that "
             "the refusal is technically correct. Student B is the supplier "
             "and will not admit a fault, but will trade. A must get a "
             "commercial settlement without calling anybody a liar, and both "
             "must leave the call with one change to how future orders are "
             "written.",
    },

    {
     "n": "Conversation 2",
     "title": "Who decides what is obvious",
     "who": "Ms. Dana and Hani (gate clerk) at the depot gate, eleven days "
            "after the delivery, with the claim file open on the desk.",
     "lines": [
        ("Ms. Dana", "Hani, container twenty-two. The paper says MLS-4471 "
                     "and you have written MLS-4417 beside it, and then "
                     "three words."),
        ("Hani", "Obviously a typing error. Two digits turned round. Ms. "
                 "Dana, I have seen it forty times."),
        ("Ms. Dana", "I think you are right. I am almost certain you are "
                     "right. That is not what I came out here about."),
        ("Hani", "Then what?"),
        ("Ms. Dana", "The word obviously. Who in this company is allowed to "
                     "write it on a seal?"),
        ("Hani", "Somebody has to decide. The lorry was waiting and the "
                 "driver had two more drops."),
        ("Ms. Dana", "Somebody does have to decide, and it is not the person "
                     "the driver is standing in front of. That is the whole "
                     "reason it is not you."),
        ("Hani", "So I stop a container for a reversed digit, and we lose an "
                 "hour."),
        ("Ms. Dana", "You photograph it before it is opened, and you "
                     "telephone me, and you lose four minutes. The seal is "
                     "the only thing which proves nobody opened that "
                     "container between the mill and this gate. If a clerk "
                     "can decide which mismatches are real, it proves "
                     "nothing."),
        ("Hani", "And if you are not here?"),
        ("Ms. Dana", "Then it is whoever is named on the gate board that "
                     "shift, and the name is up there before the shift "
                     "starts, not after the problem."),
        ("Hani", "I will take that. Honestly, it is easier. Now I do not "
                 "have to be certain. I only have to be accurate."),
     ],
     "comp": [
        "What has Hani written beside the paper seal number?",
        "Does Ms. Dana think he was wrong? What is she objecting to?",
        "What is Hani's practical defence?",
        "Why does Ms. Dana say the decision must not be the gate clerk's?",
        "What is the four-minute procedure she describes?",
        "What happens when Ms. Dana is not at the depot?",
     ],
     "key": [
        "The door number MLS-4417, and the words “obviously a typing error”.",
        "No — she says she is almost certain he was right. She objects to "
        "the word “obviously” and to who is allowed to write it.",
        "That somebody has to decide, the lorry was waiting and the driver "
        "had two more drops.",
        "Because the decision must not belong to the person the driver is "
        "standing in front of.",
        "Photograph the seal before the container is opened, and telephone "
        "the supervisor.",
        "Whoever is named on the gate board for that shift decides — and the "
        "name goes up before the shift, not after the problem.",
     ],
     "phrases": [
        "I think you are right. That is not what I came out here about.",
        "Who is allowed to write that on a seal?",
        "It is not the person the driver is standing in front of.",
        "You lose four minutes, not an hour.",
        "If a clerk can decide which mismatches are real, it proves nothing.",
        "The name is up there before the shift starts, not after the "
        "problem.",
     ],
     "role": "Student A is a supervisor who must take a decision away from "
             "a good employee without suggesting the employee was careless. "
             "Student B did the sensible thing under time pressure and feels "
             "slightly accused. A must separate judgement from authority, and "
             "both must agree what happens when A is not on site.",
    },

    {
     "n": "Conversation 3",
     "title": "What did you count against?",
     "who": "Ms. Dana, Fadi and Hani in the depot office, four days after a "
            "forklift driver ran out of steel.",
     "lines": [
        ("Ms. Dana", "The note says 576 and it has both your signatures on "
                     "it. There are 575 coils in this yard. I am not asking "
                     "who was careless. I am asking a different question."),
        ("Fadi", "I counted the containers. Forty-eight, every one of them, "
                 "twice."),
        ("Ms. Dana", "I believe you. And then?"),
        ("Fadi", "Twelve coils in each, from the packing list. Forty-eight "
                 "twelves is five hundred and seventy-six."),
        ("Ms. Dana", "Hani, you signed at two o'clock. What did you count?"),
        ("Hani", "I added the column. Every line on the packing list said "
                 "twelve, and the total at the bottom said 576, and it "
                 "agreed."),
        ("Ms. Dana", "So between you, you counted the containers once and "
                     "the packing list twice, and nobody counted a coil."),
        ("Fadi", "The procedure says two counts. We did two counts."),
        ("Ms. Dana", "It does say that, and that is my fault, not yours. It "
                     "does not say two counts of what. A second count is "
                     "only a check if it comes from somewhere else."),
        ("Hani", "Then write it so it cannot be read our way."),
        ("Ms. Dana", "I will. The second count is made from the goods, by "
                     "somebody who has not seen the first count."),
        ("Fadi", "And if the two counts disagree? Because one of us is then "
                 "going to be told he is wrong by a piece of paper."),
        ("Ms. Dana", "Then the goods are counted a third time, in front of "
                     "both of you. That is a fair question and it goes on "
                     "the note as well."),
     ],
     "comp": [
        "What is the discrepancy, and what does Ms. Dana say she is not "
        "asking?",
        "What exactly did Fadi count, and what did he multiply it by?",
        "What exactly did Hani count?",
        "What is Ms. Dana's summary of what the two of them did?",
        "Why does she say the procedure is her fault?",
        "What does Fadi ask for, and what is agreed?",
     ],
     "key": [
        "The note says 576 and there are 575 coils. She is not asking who "
        "was careless.",
        "The forty-eight containers, twice, multiplied by the twelve coils "
        "the packing list said each held.",
        "He added up the column of twelves on the same packing list and "
        "checked it against the printed total.",
        "That between them they counted the containers once and the packing "
        "list twice, and nobody counted a coil.",
        "Because it says “two counts” and does not say two counts of what.",
        "He asks what happens if the two counts disagree; it is agreed that "
        "the goods are counted a third time in front of both counters.",
     ],
     "phrases": [
        "I am not asking who was careless.",
        "What did you count against?",
        "Nobody counted a coil.",
        "That is my fault, not yours.",
        "A second count is only a check if it comes from somewhere else.",
        "Write it so it cannot be read our way.",
     ],
     "role": "Student A must investigate a wrong figure without accusing "
             "either of two people who both followed the written procedure. "
             "Students B and C each did exactly what they were told. The "
             "three must rewrite one sentence of the procedure so that it "
             "cannot be followed the wrong way, and B or C must raise one "
             "fair objection to the new wording.",
    },
]

CONVS += [
    {
     "n": "Conversation 4",
     "title": "Putting a holiday into the level",
     "who": "Karim and Ms. Dana in the depot office, the week the cement "
            "arrived three weeks late.",
     "lines": [
        ("Karim", "Dana, the card worked. You ordered on the day the shelf "
                  "showed eleven. That is exactly what we asked for, and the "
                  "shops were still empty for eleven days."),
        ("Ms. Dana", "Then the card is wrong, not the ordering."),
        ("Karim", "The card is wrong. Read the line in their order "
                  "confirmation. The works close for ten days at the "
                  "holiday, and orders in the period are despatched on "
                  "resumption."),
        ("Ms. Dana", "Ten days. So six weeks was never six weeks."),
        ("Karim", "It was six working weeks. We put a working number into a "
                  "calendar sentence."),
        ("Ms. Dana", "How many closures are there in their year?"),
        ("Karim", "Three that I can find. Ten days in the spring. Five days "
                  "of maintenance in August. Two days at the end of "
                  "December, when the loading bay is shut."),
        ("Ms. Dana", "Then the card needs three numbers, not one. Forty-two "
                     "days calendar, ten days of known closure, fifty-two "
                     "days effective. That is seven and a half weeks."),
        ("Karim", "Which takes the level from sixteen tonnes to nineteen. "
                  "You will be holding more cement than you want to."),
        ("Ms. Dana", "I will be holding three tonnes more cement than I "
                     "want to. Maya paid nineteen per cent over our own cost "
                     "for four hundred bags. Three tonnes is cheaper than "
                     "that every time."),
        ("Karim", "I will put the closure dates on the card and review them "
                  "each quarter. They move."),
        ("Ms. Dana", "Put them where the next supervisor will see them. And "
                     "write the sentence at the top: a lead time is a "
                     "promise about working days, and a shelf empties on "
                     "calendar days."),
     ],
     "comp": [
        "Why does Ms. Dana say the card is wrong rather than the ordering?",
        "What sentence in the order confirmation explains the delay?",
        "What does Karim mean by “a working number in a calendar sentence”?",
        "What are the three numbers the card now carries?",
        "Why is Ms. Dana content to hold three tonnes more than she wants?",
        "What does she want written at the top of the card?",
     ],
     "key": [
        "Because she ordered on exactly the day the card told her to, and "
        "the shops were still empty — so the fault is in the figure, not the "
        "action.",
        "That the works close for ten days at the holiday and orders in the "
        "period are despatched on resumption.",
        "The supplier's six weeks meant six weeks in which the factory is "
        "open; the card treated it as six calendar weeks.",
        "Forty-two days calendar, ten days of known closure, fifty-two days "
        "effective — seven and a half weeks.",
        "Because Ms. Maya paid nineteen per cent above the Group's own cost "
        "for four hundred bags, and three tonnes of cement is cheaper than "
        "that.",
        "“A lead time is a promise about working days, and a shelf empties "
        "on calendar days.”",
     ],
     "phrases": [
        "Then the card is wrong, not the ordering.",
        "It was six working weeks.",
        "We put a working number into a calendar sentence.",
        "The card needs three numbers, not one.",
        "Three tonnes is cheaper than that every time.",
        "Put them where the next supervisor will see them.",
     ],
     "role": "Student A followed a rule exactly and the rule failed. "
             "Student B wrote the rule. Neither may blame the other. "
             "Together they must find the hidden assumption, put a number on "
             "it, and agree who reviews that number and how often.",
    },

    {
     "n": "Conversation 5",
     "title": "One average, two emergencies",
     "who": "Karim and Mr. Tarek in the boardroom at head office, with the "
            "quarterly stock report on the table.",
     "lines": [
        ("Karim", "Mr. Tarek, the cover line. Four months. It has said four "
                  "months for eight quarters."),
        ("Mr. Tarek", "Which is why I stopped reading it. A number which "
                      "never moves is not telling me anything."),
        ("Karim", "It was telling you something and I was averaging it out. "
                  "Here is the same tonnage split by grade."),
        ("Mr. Tarek", "Six lines. Nine days on the 8 mm?"),
        ("Karim", "Nine days on the line that every site in the country "
                  "buys. And nineteen hundred tonnes across the 4.8 and the "
                  "12, which at their current rate is about three years."),
        ("Mr. Tarek", "So the three years was paying for the nine days, on "
                      "paper."),
        ("Karim", "On paper. The warehouse averaged to four months. The "
                  "warehouse does not have a rate of sale. Only a grade "
                  "does."),
        ("Mr. Tarek", "The 8 mm is ordered today. What is the fastest?"),
        ("Karim", "Forty tonnes by air, and the rest by sea behind it. The "
                  "air freight is about six thousand dollars."),
        ("Mr. Tarek", "Order it. Maya's shops standing still for a fortnight "
                      "costs more than six thousand and it costs it twice, "
                      "because the second time the customer goes somewhere "
                      "else. Now the 12 mm."),
        ("Karim", "Two fabricators will take it at a discount. It is not a "
                  "good price."),
        ("Mr. Tarek", "Three years of storage is not a good price either, "
                      "and at least the discount is a number we choose. "
                      "Approved. And Karim — six lines from now on. I would "
                      "rather read something uncomfortable than something "
                      "tidy."),
     ],
     "comp": [
        "Why had Mr. Tarek stopped reading the cover line?",
        "What does Karim admit he had been doing?",
        "What does the split by grade show?",
        "What does Karim mean by “the warehouse does not have a rate of "
        "sale”?",
        "Why does Mr. Tarek approve six thousand dollars of air freight?",
        "What is his reasoning on the 12 mm, and what does he ask for in "
        "future?",
     ],
     "key": [
        "Because it had said four months for eight quarters, and a number "
        "that never moves is not information.",
        "Averaging out something the line was actually telling them.",
        "Nine days of cover on the 8 mm that every site buys, and about "
        "three years across the 4.8 and the 12 — nineteen hundred tonnes.",
        "Cover must be calculated per grade, because only a grade has a rate "
        "of sale; a warehouse total hides both extremes.",
        "Because the shops standing still for a fortnight costs more than "
        "six thousand, and costs it twice, since the customer goes elsewhere "
        "the second time.",
        "Three years of storage costs more than the discount, and the "
        "discount is at least a number they choose. In future he wants six "
        "lines, not one.",
     ],
     "phrases": [
        "A number which never moves is not telling me anything.",
        "I was averaging it out.",
        "The warehouse does not have a rate of sale. Only a grade does.",
        "It costs it twice, because the second time the customer goes "
        "somewhere else.",
        "At least the discount is a number we choose.",
        "I would rather read something uncomfortable than something tidy.",
     ],
     "role": "Student A must tell a senior manager that a report A has been "
             "producing for two years was calculated at the wrong level. "
             "Student B is the manager and wants two decisions out of the "
             "meeting, not an apology. A must bring the split figure, the "
             "cost of each option, and a recommendation.",
    },

    {
     "n": "Conversation 6",
     "title": "What the yard is worth",
     "who": "Lina (Financial Manager) in Damascus and Ms. Dana at the "
            "depot, on the telephone the day after the April review.",
     "lines": [
        ("Lina", "Dana, the north bay. Two hundred and forty tonnes, and "
                 "nine counts in a row have agreed with each other."),
        ("Ms. Dana", "Because there are two hundred and forty tonnes. I "
                     "would sign that today."),
        ("Lina", "I am sure of it. I am asking a different question. What is "
                 "it worth?"),
        ("Ms. Dana", "Nobody has ever asked me that. It is in the books at "
                     "what we paid, is it not?"),
        ("Lina", "A hundred and thirty-nine thousand dollars, from an "
                 "invoice fourteen months old. Walk the bay for me."),
        ("Ms. Dana", "Give me until Thursday and I will walk it with Karim. "
                     "I can tell you one thing now. The roof over the two "
                     "outside rows leaks at the north corner."),
        ("Lina", "How much steel is standing under it?"),
        ("Ms. Dana", "Perhaps thirty tonnes. The edges are rusted. It is not "
                     "scrap, but no builder who has a choice will pay full "
                     "price for it."),
        ("Lina", "And the market on that grade has come down since we bought "
                 "it. Two hundred and forty tonnes today is about a hundred "
                 "and four."),
        ("Ms. Dana", "Then with the rust, call it ninety-six. I would rather "
                     "tell you ninety-six and be believed than tell you a "
                     "hundred and thirty-nine and be counted."),
        ("Lina", "Mr. Adnan will write off the difference and he will not "
                 "enjoy it. What stops this happening again?"),
        ("Ms. Dana", "Two columns on the count sheet. The age in months, "
                     "which costs me nothing. And a price for anything which "
                     "has been in this yard more than six months. A count "
                     "tells you what is there. Only a price tells you what "
                     "you have."),
     ],
     "comp": [
        "What have the nine counts established, and what have they not?",
        "At what figure does the coil appear in the accounts, and where does "
        "that figure come from?",
        "What two things has Ms. Dana already noticed about the north bay?",
        "How does the market price change the picture?",
        "What figure do they settle on, and how does Ms. Dana justify it?",
        "What two columns does Ms. Dana want added, and what is her closing "
        "sentence?",
     ],
     "key": [
        "That there are 240 tonnes. They have not established what it is "
        "worth.",
        "At cost — $139,000, from an invoice fourteen months old.",
        "That the roof over the two outside rows leaks at the north corner, "
        "and about thirty tonnes have rusted edges.",
        "The market on that grade has fallen, so 240 tonnes is about "
        "$104,000 today.",
        "About $96,000 — she would rather be believed at ninety-six than "
        "counted at a hundred and thirty-nine.",
        "The age in months, and a price for any line more than six months "
        "in the yard. “A count tells you what is there. Only a price tells "
        "you what you have.”",
     ],
     "phrases": [
        "Nine counts in a row have agreed with each other.",
        "I am asking a different question. What is it worth?",
        "Walk the bay for me.",
        "It is not scrap, but no builder who has a choice will pay full "
        "price.",
        "I would rather tell you ninety-six and be believed.",
        "A count tells you what is there. Only a price tells you what you "
        "have.",
     ],
     "role": "Student A is in finance and needs an honest valuation, not a "
             "defence of a count. Student B runs the yard, is confident "
             "about the quantity and has never been asked about the value. "
             "Together they must produce one figure A can put in the "
             "accounts and one change that stops the question being asked "
             "again in a year.",
    },
]

_L = "abcdefghijklmnop"


def _letter(items, end=""):
    return " · ".join("%s) %s" % (_L[i], x) for i, x in enumerate(items)) + end


for _t in TEXTS:
    if isinstance(_t["words"], list):
        _terms, _defs = _t["words"], _t["wordskey"]
        _t["words"] = _letter(_defs)
        _t["wordskey"] = _letter(_terms, ".")

for _c in CONVS:
    if isinstance(_c["phrases"], list):
        _c["phrases"] = " · ".join(_c["phrases"])
