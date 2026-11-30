/* Unit 3 — Grammar — 4.2 and 4.3.

   Built by tools/dent/build_unit.py from the book and its teacher edition. Every item,
   option, model line and answer is the book's own. */
DENT.page("u3-s06", {
 "book": {
  "source": "English for Dentists · In the Chair · A2-1",
  "ref": "Unit 3 · Grammar — 4.2 and 4.3",
  "part": "4",
  "section": "6",
  "lesson": "Grammar — 4.2 and 4.3",
  "title": "Grammar — 4.2 and 4.3"
 },
 "objective": "This screen carries the book's own Part 4 — GRAMMAR  ·  asking about the past: when did it start, did it hurt, how long — of Unit 3, with the book's answers behind every marked task.",
 "guide": {
  "purpose": "Part 4 of Unit 3, Grammar  ·  Asking About the Past: When Did It Start, Did It Hurt, How Long. Every task on this page is the book's own, and so is every answer it marks you against.",
  "steps": [
   {
    "ref": "4.2",
    "what": "Match the question with the answer it asks for: click a meaning, then click the word it belongs to"
   },
   {
    "ref": "4.3",
    "what": "Read the answer. Write the question that was asked: type a short answer to each question"
   }
  ],
  "marking": [
   "2 cards here are marked against the answer key printed in the teacher's edition of this book.",
   "Show me reveals the answer and is never counted as a right answer — it is there for after you have tried."
  ],
  "solo": "",
  "minutes": "Part 4 takes about 8 minutes on the teacher's own core route through this unit.",
  "arabic": "The العربية button at the top of this page opens the author's own Arabic for this unit, with the notes he wrote for Syrian teachers.",
  "first": false
 },
 "cards": [
  {
   "id": "c1",
   "ref": "4.2",
   "bookRef": "Unit 3 · 4.2",
   "type": "dragmatch",
   "title": "Match the question with the answer it asks for.",
   "instruction": "Example:  When did it start?  —  a time in the past. Match 1-6 with a-f. The answers are not in order.",
   "poolLabel": "Click a meaning, then click the word it belongs to.",
   "cols": 2,
   "say": false,
   "chips": [
    {
     "id": "m-a",
     "label": "a. a place in the mouth"
    },
    {
     "id": "m-b",
     "label": "b. a thing the patient does"
    },
    {
     "id": "m-c",
     "label": "c. a number"
    },
    {
     "id": "m-d",
     "label": "d. yes or no"
    },
    {
     "id": "m-e",
     "label": "e. a length of time"
    },
    {
     "id": "m-f",
     "label": "f. a time in the past"
    }
   ],
   "targets": [
    {
     "id": "t1",
     "num": 1,
     "label": "When did it start?",
     "accept": "m-f",
     "why": "<b>When did it start?</b> &mdash; a time in the past"
    },
    {
     "id": "t2",
     "num": 2,
     "label": "Did it hurt in the night?",
     "accept": "m-d",
     "why": "<b>Did it hurt in the night?</b> &mdash; yes or no"
    },
    {
     "id": "t3",
     "num": 3,
     "label": "How long does it hurt for?",
     "accept": "m-e",
     "why": "<b>How long does it hurt for?</b> &mdash; a length of time"
    },
    {
     "id": "t4",
     "num": 4,
     "label": "How many painkillers did you take?",
     "accept": "m-c",
     "why": "<b>How many painkillers did you take?</b> &mdash; a number"
    },
    {
     "id": "t5",
     "num": 5,
     "label": "What makes it worse?",
     "accept": "m-b",
     "why": "<b>What makes it worse?</b> &mdash; a thing the patient does"
    },
    {
     "id": "t6",
     "num": 6,
     "label": "Where is the pain?",
     "accept": "m-a",
     "why": "<b>Where is the pain?</b> &mdash; a place in the mouth"
    }
   ],
   "whyTitle": "The answer that goes with it"
  },
  {
   "id": "c2",
   "ref": "4.3",
   "bookRef": "Unit 3 · 4.3",
   "type": "shortanswer",
   "title": "Read the answer. Write the question that was asked.",
   "instruction": "Example:  “On Friday night.”  (When did it start?)",
   "items": [
    {
     "accept": "How long does it hurt for?",
     "keys": [
      "long",
      "hurt"
     ],
     "need": 2,
     "q": "“About a minute.”"
    },
    {
     "accept": "Does it hurt when you bite?",
     "keys": [
      "hurt",
      "bite"
     ],
     "need": 2,
     "q": "“Yes, when I bite on it.”"
    },
    {
     "accept": "How many painkillers did you take?",
     "keys": [
      "many",
      "painkillers",
      "take"
     ],
     "need": 3,
     "q": "“Four, yesterday.”"
    },
    {
     "accept": "Are you taking any medicine?",
     "keys": [
      "taking",
      "any",
      "medicine"
     ],
     "need": 3,
     "q": "“One for the heart.”"
    }
   ]
  }
 ]
});
