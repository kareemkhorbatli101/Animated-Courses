#!/usr/bin/env python3
"""Shared machinery for the basic-B1 editions of the Unit 9 reading videos.

A text module supplies the rewritten strings; this applies them to the
original lesson and writes content/<id>_b1.json. The original is never
touched, and the derived file regenerates, so a correction to the source
lesson cannot leave an edition behind saying something else.
"""
import json
import os

# This file sits at tools/simplify/, one level under tools/, so the video
# tool is one hop up — not two, as it was from tools/<pack>/simple/.
VID = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "..", "unit7video"))


def derive(src_id, scale, *, preview, teaser, vocab_def, paras,
           takeaway, discussion, questions=None, cue_fixes=()):
    with open(os.path.join(VID, "content", src_id + ".json"), encoding="utf-8") as f:
        c = json.load(f)

    c["id"] = src_id + "_b1"
    c["speechScale"] = scale
    if "· basic B1" not in c["number"]:
        c["number"] = c["number"] + " · basic B1"

    for ln, (en, ar) in zip(c["preview"]["lines"], preview):
        ln["en"], ln["ar"] = en, ar
    c["preview"]["teaser"]["en"], c["preview"]["teaser"]["ar"] = teaser

    for it in c["vocab"]["items"]:
        if it["term"] in vocab_def:
            it["def"], it["arDef"] = vocab_def[it["term"]]

    for para, (ch, ch_ar, lines) in zip(c["paragraphs"], paras):
        para["chapter"], para["chapterAr"] = ch, ch_ar
        old = para["lines"]
        new = []
        for i, (en, ar) in enumerate(lines):
            base = dict(old[i]) if i < len(old) else dict(old[-1])
            base["en"], base["ar"] = en, ar
            if i >= len(old):      # a line gained by splitting inherits no cues
                base["cues"] = []
            new.append(base)
        para["lines"] = new

    # Cue triggers must be words the rewritten line still contains.
    for pi, li, ci, trigger in cue_fixes:
        c["paragraphs"][pi]["lines"][li]["cues"][ci]["at"] = trigger

    if questions:
        for i, (en, ar) in questions.items():
            c["questions"]["items"][i]["en"] = en
            c["questions"]["items"][i]["ar"] = ar

    c["takeaway"]["en"], c["takeaway"]["ar"] = takeaway
    c["discussion"]["en"], c["discussion"]["ar"] = discussion

    out = os.path.join(VID, "content", c["id"] + ".json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(c, f, ensure_ascii=False, indent=2)
    return out


def verify(src_id):
    """Report any cue trigger that the rewrite dropped."""
    with open(os.path.join(VID, "content", src_id + "_b1.json"), encoding="utf-8") as f:
        c = json.load(f)
    bad = []
    for pi, p in enumerate(c["paragraphs"]):
        for li, ln in enumerate(p["lines"]):
            for ci, cu in enumerate(ln.get("cues", [])):
                if cu["at"].lower() not in ln["en"].lower():
                    bad.append(f"p{pi}l{li} cue{ci}: {cu['at']!r} missing")
    return bad
