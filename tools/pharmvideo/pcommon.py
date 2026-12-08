# -*- coding: utf-8 -*-
"""Shared scaffolding for the Millbrook Pharmacy video lessons."""
import io, json, os

COURSE = "English for Pharmacists — At the Counter"
LEVEL = "CEFR A2.1"
UNIT1 = "Unit 1 · At the Counter"
UNIT2 = "Unit 2 · Taking In a Prescription"
UNIT3 = "Unit 3 · What Is Written, and What Is Missing"
UNIT4 = "Unit 4 · The Three Questions"
UNIT5 = "Unit 5 · Handing It Over"
UNIT6 = "Unit 6 · Saying No"
UNIT7 = "Unit 7 · The Medicine Is Not Here"
UNIT8 = "Unit 8 · The Thing That Should Not Happen"
UNIT9 = "Unit 9 · Every Day, for Years"
UNIT10 = "Unit 10 · When It Goes Wrong"


def reading(id, unit, number, title, titleAr, preview, vocab, paragraphs,
            takeaway, questions, discussion, look="rana", voice="en-US-AvaNeural"):
    return {
        "id": id, "kind": "reading", "visual": "set",
        "unit": unit, "number": number, "title": title, "titleAr": titleAr,
        "level": LEVEL, "course": COURSE,
        "narrator": {"voice": voice, "rate": "-6%", "look": look},
        "accent": "teal", "speechScale": 0.8,
        "preview": preview, "vocab": vocab, "paragraphs": paragraphs,
        "takeaway": takeaway, "questions": questions, "discussion": discussion,
    }


def dialogue(id, unit, number, title, titleAr, setting, settingAr, speakers,
             preview, vocab, dialogue, takeaway, questions, discussion):
    return {
        "id": id, "kind": "dialogue", "mode": "meeting", "visual": "set",
        "arabicAudio": False, "speechScale": 0.8,
        "unit": unit, "number": number, "title": title, "titleAr": titleAr,
        "level": LEVEL, "course": COURSE,
        "setting": setting, "settingAr": settingAr,
        "accent": "teal",
        "narrator": {"voice": "en-US-BrianNeural", "rate": "-6%"},
        "speakers": speakers,
        "preview": preview, "vocab": vocab, "dialogue": dialogue,
        "takeaway": takeaway, "questions": questions, "discussion": discussion,
    }


def para(scene, chapter, chapterAr, lines):
    return {"scene": scene, "chapter": chapter, "chapterAr": chapterAr,
            "lines": [{"en": e, "ar": a, "cues": c} for e, a, c in lines]}


def turns(D):
    return [{"sp": sp, "en": e, "ar": a, "mood": m, "cues": c} for sp, e, a, m, c in D]


def write(lesson, name):
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "unit7video", "content", name + ".json")
    io.open(out, "w", encoding="utf-8").write(
        json.dumps(lesson, ensure_ascii=False, indent=2) + "\n")
    if lesson["kind"] == "reading":
        n = sum(len(p["lines"]) for p in lesson["paragraphs"])
        c = sum(len(l.get("cues", [])) for p in lesson["paragraphs"] for l in p["lines"])
        print("%s: %d paragraphs, %d lines, %d cues"
              % (name, len(lesson["paragraphs"]), n, c))
    else:
        c = sum(len(t.get("cues", [])) for t in lesson["dialogue"])
        print("%s: %d turns, %d cues" % (name, len(lesson["dialogue"]), c))
