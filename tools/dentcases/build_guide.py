#!/usr/bin/env python3
"""Render 'What each case teaches' to a Word document.

    python3 build_guide.py out/What_Each_Case_Teaches.docx

Every explanation opens with the action the learner performs.
"""
import os
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, RGBColor, Inches

INK = RGBColor(0x1A, 0x1A, 0x1A)
ACCENT = RGBColor(0x1F, 0x4E, 0x79)
MUTED = RGBColor(0x5A, 0x5A, 0x5A)

TITLE = "English for Dentists"
SUB = "What each case teaches"
STRAP = ("Thirty-six study cases under twelve scenarios, three applied levels. "
         "Conversations only. Each description begins with what the learner does.")

LEVELS = [
 ("Level 1 — The Patient in Front of You", [
  ("Scenario 1 · Reception and the first two minutes", [
   ("Case 1 — I have never actually been to a dentist", "receptionist",
    "Taking a full name and a date of birth from a first-time patient. Asking "
    "once, slowly, for a name you cannot pronounce and then stopping "
    "apologising, and telling him to leave the medication line blank rather "
    "than write a guess."),
   ("Case 2 — I can give you twenty minutes, or I can give you Thursday",
    "practice manager",
    "Offering a late patient exactly two options — part of the work now, or all "
    "of it on a named day — and refusing to begin a filling with twenty minutes "
    "left. Asking her to telephone from the car next time, and saying what that "
    "call would have bought her."),
   ("Case 3 — I am going to ask your mother, and you tell me what she says",
    "relative interpreting",
    "Asking the patient directly while her daughter interprets, instead of "
    "letting the daughter answer for her. Checking which half of an answer came "
    "from the patient and which was the daughter's own opinion, then handing "
    "back two sentences to pass on."),
  ]),
  ("Scenario 2 · Taking the medical history", [
   ("Case 1 — No, nothing — oh, except the valve", "dentist",
    "Asking 'have you ever stayed overnight in a hospital?' when the form says "
    "no to everything, and 'what do you take in the morning?' instead of 'are "
    "you on any medication?'. Sending the patient to telephone his wife and "
    "read the drug names off the boxes before you start."),
   ("Case 2 — It is not a tablet, it is a thinner", "hygienist",
    "Naming categories — injections, patches, anything from the hospital — to "
    "find the anticoagulant a patient does not count as a tablet. Telling him "
    "plainly what changes about today's appointment, and writing the exact name "
    "and dose into the record while he is still in the chair."),
   ("Case 3 — I need a date, not a maybe", "physician, by telephone",
    "Telephoning a physician inside four minutes: giving your name and "
    "practice, identifying the patient by date of birth, asking what a drug is "
    "without asking for it to be changed, requesting exactly two things, and "
    "repeating the agreement back with a deadline."),
  ]),
  ("Scenario 3 · Pain, and the word for it", [
   ("Case 1 — Is it sharp, or is it an ache?", "dentist",
    "Replacing 'describe the pain' with two-option questions — sharp or an "
    "ache, seconds or hours — then getting a number out of ten, a count of "
    "nights it has woken him, and one thing that makes it better. All of it "
    "before looking in the mouth."),
   ("Case 2 — It feels like a wasp is in there", "child of nine, and a parent",
    "Asking the child rather than his father, offering 'a wasp or a bruise' "
    "instead of clinical words, building on the simile he gives you, and using "
    "the parent only to turn 'since the holidays' into a date."),
   ("Case 3 — I have three appointments and nine people who want them",
    "nurse triaging by telephone",
    "Triaging a caller in five questions, asking her to compare both sides of "
    "her face with her hand so she can judge swelling, then giving a decision, "
    "a named time, and the two signs that mean hospital instead of the "
    "practice."),
  ]),
  ("Scenario 4 · Before you do it, say it", [
   ("Case 1 — You will feel pressure, and then nothing", "anxious adult",
    "Narrating the whole procedure in order before picking anything up, naming "
    "each sensation honestly instead of promising no pain, then giving a stop "
    "signal and testing it so the patient has seen it work rather than been "
    "told it will."),
   ("Case 2 — Say it so she can hear it", "dental nurse, patient awake",
    "Telling the patient you are about to speak to the nurse and that she "
    "should hear all of it, then translating every instruction you give the "
    "nurse in the same breath — and saying out loud that nothing has been added "
    "to the bill."),
   ("Case 3 — There will be a third person in the room", "student observer",
    "Asking permission for a student to watch before the patient is seated, "
    "stating exactly what she will and will not do, making refusal anonymous "
    "and free of cost, and giving a one-word signal that removes her without "
    "discussion."),
  ]),
 ]),
 ("Level 2 — The Plan, the Money, the Record", [
  ("Scenario 5 · The treatment plan", [
   ("Case 1 — You have three choices, and I will tell you mine", "dentist",
    "Raising the chair before saying any number, giving three options each with "
    "a price and a consequence, then recommending one with three reasons — and "
    "making the cheapest option sound like a decision rather than neglect."),
   ("Case 2 — Treat the one that hurts, and write the rest down",
    "patient with sixty pounds",
    "Answering a patient who has sixty pounds by changing the order rather than "
    "the standard: finishing one tooth completely instead of four partly, then "
    "sorting the rest into urgent and not urgent on paper, with the one sign "
    "that would move something to the front."),
   ("Case 3 — She is in the chair, but you are asking the questions",
    "spouse who is paying",
    "Asking the patient's permission before discussing her plan in front of the "
    "husband who pays, breaking the total into its parts, and refusing to "
    "answer 'what does she want?' on her behalf."),
  ]),
  ("Scenario 6 · Costs, and what is covered", [
   ("Case 1 — Say the number back to me", "dentist",
    "Giving two separate figures in writing before treatment, naming the one "
    "thing that could change them and what you would do if it happened, then "
    "making the patient say all three numbers back to you."),
   ("Case 2 — Nobody told me that one was private", "practice manager",
    "Admitting the practice's failure when the plan sheet carries no signature, "
    "taking the charge off inside the conversation instead of deferring it, and "
    "separating the question about the bill from the question about whether the "
    "filling is sound."),
   ("Case 3 — I want the code, the percentage and a reference number",
    "insurance administrator, by telephone",
    "Telephoning an insurer with a treatment code rather than a description, "
    "establishing whose fee the percentage applies to, asking for the annual "
    "limit, the amount already used, any waiting period and whether "
    "pre-authorisation is needed — and never ending the call without a "
    "reference number."),
  ]),
  ("Scenario 7 · Consent", [
   ("Case 1 — Tell me what you think is going to happen", "competent adult",
    "Asking the patient to say what he thinks will happen before accepting his "
    "yes, giving the main risk as two numbers adjusted for his own radiograph, "
    "describing what numbness would actually feel like, and saying out loud "
    "that no is available today."),
   ("Case 2 — You sign it, but he gets told first", "parent, for a child",
    "Telling the eight-year-old the plan before the parent signs anything, "
    "using comparisons he can picture, getting the plan repeated back by the "
    "child himself, then giving the parent the risks — and stating that her "
    "signature does not overrule his raised hand."),
   ("Case 3 — You cannot sign for her, and I still need you", "carer",
    "Refusing a carer's offer to sign while explaining why nobody may consent "
    "for an adult who cannot, then asking three questions about the patient's "
    "day — eating, holding her face, letting him brush — that produce better "
    "evidence than she could give you herself."),
  ]),
  ("Scenario 8 · Writing it down", [
   ("Case 1 — Say it in words, and I will read it back",
    "dental nurse, dictation",
    "Dictating a laboratory instruction out loud and having the nurse read it "
    "back: the tooth in words rather than letters, 'not applicable' in place of "
    "a blank, 'intentional — do not correct' on a deliberate contradiction, and "
    "a return date tied to the fitting date."),
   ("Case 2 — Your note says a nice natural shade",
    "laboratory technician, by telephone",
    "Taking a call from a technician who refuses to guess at 'a nice natural "
    "shade': saying which tooth to match, admitting the shade was taken under "
    "the wrong light, choosing strength over appearance when the space allows "
    "only one, and holding the case until the rewritten note arrives."),
   ("Case 3 — I am not sending it back, I am asking for two lines",
    "oral surgeon, by telephone",
    "Answering a specialist's call about an incomplete referral: naming which "
    "drug and since when, moving the tooth into words in the first line, and "
    "telling him what the patient has already been told so that the two of you "
    "do not contradict each other."),
  ]),
 ]),
 ("Level 3 — Pressure, Professionals, and When It Goes Wrong", [
  ("Scenario 9 · Fear in the chair", [
   ("Case 1 — Eleven years, and you are here", "adult after a long absence",
    "Answering 'it has been eleven years' without a lecture, finding out that "
    "he avoided one bad dentist rather than dentistry itself, listing what will "
    "not happen today, and promising that anything urgent gets booked rather "
    "than sprung on him."),
   ("Case 2 — Tell, show, do", "child of seven",
    "Letting the child hear each instrument in the air and feel it on her "
    "fingernail before it goes near her mouth, promising that nothing she has "
    "not already met will appear, admitting it when she spots the one you "
    "skipped, and testing the stop signal before you begin."),
   ("Case 3 — I am going to ask him, and you can correct me afterwards",
    "parent who answers for the child",
    "Asking the parent to hold her corrections until the end, waiting out a "
    "ten-year-old's silence instead of filling it, getting three facts from the "
    "child himself, then formally giving her a turn and accepting the date she "
    "supplies."),
  ]),
  ("Scenario 10 · Talking to other professionals", [
   ("Case 1 — I am not asking you to change it", "physician, by telephone",
    "Asking a physician what a drug is and whether the blood counts are "
    "current, without appearing to prescribe; then asking her practice to flag "
    "the patient for a week so that a fever after the extraction is not triaged "
    "as his arthritis."),
   ("Case 2 — Ninety seconds, and then she is yours", "hygienist, handover",
    "Handing a patient to the hygienist in ninety seconds: the findings, one "
    "thing not to do and why, one specific task with a reporting deadline, and "
    "what the patient has already been told — then having all of it repeated "
    "back to you."),
   ("Case 3 — You are asking me whether to wait",
    "orthodontist, by telephone",
    "Asking an orthodontist whether to extract and being told no in the first "
    "thirty seconds: stating your hesitation once, listening to the reason "
    "without arguing, pulling out a concrete requirement with a timescale, and "
    "changing the plan."),
  ]),
  ("Scenario 11 · Afterwards: instructions, and the telephone call", [
   ("Case 1 — Three things, and one of them is a time",
    "patient still in the chair",
    "Giving exactly three instructions before raising the chair, attaching a "
    "reason to each, putting a clock time in one, correcting one thing the "
    "patient believes, getting all three repeated back, and leaving the other "
    "six on a card."),
   ("Case 2 — You were right to ring",
    "patient by telephone, eleven at night",
    "Saying 'you were right to ring' before asking anything, measuring the "
    "bleeding in eggcups rather than millilitres, answering without reproach "
    "when he admits he rinsed, and naming the two signs that override "
    "everything else you have just said."),
   ("Case 3 — She will not be doing any of this, you will", "full-time carer",
    "Establishing that the carer and not the patient will carry the "
    "instructions out, asking what the patient's evening actually looks like, "
    "then rewriting each printed instruction to fit it — and inviting the carer "
    "to reject anything that will not work."),
  ]),
  ("Scenario 12 · When something goes wrong", [
   ("Case 1 — I am going to tell you before you ask", "patient",
    "Speaking first, before the patient asks: apologising with a full stop and "
    "no 'but', answering the money next, separating what you know from what you "
    "cannot judge about your own work, and naming the colleague who will review "
    "you."),
   ("Case 2 — Stop. The chart says upper right",
    "colleague, mid-procedure",
    "Stopping a colleague with one word and no explanation — and, as the one "
    "stopped, moving your hands away before asking why. Owning only your own "
    "share of the error, telling the patient although nothing happened to her, "
    "and filing one line with no names in it."),
   ("Case 3 — Am I getting my money back?", "practice manager",
    "Answering 'am I getting my money back?' in the first sentence and giving "
    "the reason in the second, quoting the guarantee period from memory, "
    "counting the failed crown and the four days of worry as two separate "
    "faults, and writing the restarted guarantee down before he leaves."),
  ]),
 ]),
]


def style_base(doc):
    st = doc.styles["Normal"]
    st.font.name = "Georgia"
    st.font.size = Pt(11)
    st.paragraph_format.space_after = Pt(6)


def para(doc, text="", size=11, bold=False, italic=False, color=INK,
         after=6, before=0, align=None, indent=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(before)
    if indent:
        p.paragraph_format.left_indent = Inches(indent)
    if align:
        p.alignment = align
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    r.font.color.rgb = color
    return p


def rule(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(10)
    pr = p._p.get_or_add_pPr()
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    bd = OxmlElement("w:pBdr")
    bot = OxmlElement("w:bottom")
    bot.set(qn("w:val"), "single")
    bot.set(qn("w:sz"), "6")
    bot.set(qn("w:color"), "1F4E79")
    bd.append(bot)
    pr.append(bd)


def build(path):
    doc = Document()
    style_base(doc)
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(0.9)
        s.left_margin = s.right_margin = Inches(0.95)

    para(doc, TITLE, size=24, bold=True, color=ACCENT, after=2)
    para(doc, SUB, size=15, bold=True, after=6)
    para(doc, STRAP, size=10.5, italic=True, color=MUTED, after=4)
    rule(doc)

    n = 0
    for li, (lvl, scenarios) in enumerate(LEVELS):
        if li:
            doc.add_page_break()
        para(doc, lvl, size=16, bold=True, color=ACCENT,
             before=0 if li else 10, after=2)
        rule(doc)
        for name, cases in scenarios:
            para(doc, name, size=13, bold=True, before=12, after=5)
            for title, who, what in cases:
                n += 1
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Inches(0.28)
                p.paragraph_format.space_before = Pt(7)
                p.paragraph_format.space_after = Pt(1)
                r = p.add_run(title)
                r.bold = True
                r.font.size = Pt(11)
                r2 = p.add_run("   with " + who)
                r2.italic = True
                r2.font.size = Pt(9.5)
                r2.font.color.rgb = MUTED
                para(doc, what, size=10.5, indent=0.28, after=3)

    doc.add_page_break()
    para(doc, "How to read these descriptions", size=13, bold=True,
         color=ACCENT, after=4)
    para(doc, "Every description begins with the action the learner performs, "
              "because that is what the case trains. Nothing here describes a "
              "situation the learner watches; each one names something they do "
              "with their own mouth.", size=10.5, after=6)
    para(doc, "Within each scenario the three cases use three different "
              "interlocutors on purpose, so that the English changes with the "
              "role and not only with the topic. Five of the thirty-six are "
              "professional-to-professional telephone calls — a physician, an "
              "insurer, a laboratory technician, an oral surgeon and an "
              "orthodontist — because that register is unlike anything said to "
              "a patient.", size=10.5, after=6)
    para(doc, "%d cases · 12 scenarios · 3 levels of one month" % n,
         size=10.5, italic=True, color=MUTED, before=6)

    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    doc.save(path)
    print("[docx] %s" % path)
    print("       %d cases described" % n)
    starts = {}
    for _, scenarios in LEVELS:
        for _, cases in scenarios:
            for _, _, what in cases:
                starts[what.split()[0]] = starts.get(what.split()[0], 0) + 1
    print("       opening verbs: %s" % ", ".join(
        "%s x%d" % (k, v) for k, v in sorted(starts.items())))


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "out/What_Each_Case_Teaches.docx")
