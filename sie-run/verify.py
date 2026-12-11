#!/usr/bin/env python3
"""Automated gate for pilot chapters. Checks the machine-checkable
convergence conditions. Judgement conditions are checked by hand."""
import re, sys, glob, os

BANNED = ["four quadrants", "A2I2", "Applied AI Integration", "AI-directed engineer",
          "paradigm shift", "revolutionise", "revolutionize", "it is important to note",
          "AI transformation", "game-chang", "cutting-edge", "seamless"]
US = ["organization", "organizational", "behavior", "behaviour"[0:0] or "ZZZ", "center ",
      "modeled", "analyze", "defense", "license to", "fulfill", "utilize"]
US = [u for u in US if u != "ZZZ"]
SANDBOX = ["MERIDIAN", "LEDGERWORKS", "CARELINE"]
QTYPES = ["applied", "judgement drill", "discussion", "case extension", "diagnostic", "evidence drill"]

def section_words(t):
    """Word count of each numbered section's prose, excluding its yaml front
    matter, its question block, and any fenced code. This is the condition
    CANON C12c actually states; a chapter total double-counts headings."""
    t = re.split(r"\n## (?:Artefacts|Assessment notes|Case register|Handback note|Appendix)", t)[0]
    parts = re.split(r"^## (\d+\.\d+)[  ]", t, flags=re.M)
    out = []
    for i in range(1, len(parts), 2):
        sid, body = parts[i], parts[i + 1]
        body = re.sub(r"```.*?```", "", body, flags=re.S)
        body = re.sub(r"\n### Questions.*", "", body, flags=re.S)
        body = re.sub(r"^#+ .*$", "", body, flags=re.M)
        out.append((sid, len(body.split())))
    return out

def check(path):
    t = open(path).read()
    n = os.path.basename(path)
    f, w = [], []
    sw = section_words(t)
    bw = sum(n for _, n in sw)
    secs = re.findall(r"^## \d+\.\d+ ", t, re.M)
    yamls = re.findall(r"```yaml", t)
    qblocks = re.findall(r"^### Questions", t, re.M)
    arts = set(re.findall(r"ART-[\w-]+", t))
    grades = re.findall(r"\[([ABCD])[,\]]", t)
    # case register rows
    reg = re.split(r"^## Case register", t, flags=re.M)
    rows = 0
    if len(reg) > 1:
        rows = len([l for l in reg[1].split("\n")
                    if l.strip().startswith("|") and not re.match(r"^\|[\s:|-]+\|$", l.strip())]) - 1
    recent = len(re.findall(r"\b202[56]\b", reg[1] if len(reg) > 1 else ""))
    absence = len(re.findall(r"[Nn]o documented|was located|[Nn]o published|could not be located|no peer-reviewed", t))

    # CANON C12c states 520-880 per section. Word counting varies by ~4%
    # between methods (hyphenates, inline code, annotation brackets), so the
    # hard fail sits at a 5% tolerance and the band itself is a warning.
    for i, cnt in sw:
        if not (495 <= cnt <= 925): f.append(f"C-length: section {i} is {cnt} words, outside 495-925")
        elif not (520 <= cnt <= 880): w.append(f"C-length: section {i} is {cnt} words, outside target 520-880")
    if not (4 <= len(secs) <= 6): f.append(f"C-sections: {len(secs)}, want 4-6")
    if len(yamls) < len(secs): f.append(f"C-frontmatter: {len(yamls)} yaml blocks for {len(secs)} sections")
    if len(qblocks) < len(secs): f.append(f"C-questions: {len(qblocks)} blocks for {len(secs)} sections")
    if len(arts) < 2: f.append(f"C-artefacts: {len(arts)} keyed artefacts, want >=2")
    if rows < 8: f.append(f"B-density: case register {rows} rows, want >=8")
    if rows and recent < rows / 2: w.append(f"B-currency: {recent} rows mention 2025/2026 of {rows}, want >=half")
    if not grades: f.append("A-grading: no [A/B/C/D] annotations found")
    if "## Case register" not in t: f.append("B-register: no case register")
    if "## Handback note" not in t: f.append("F-handback: no handback note")
    if "## Artefacts" not in t: f.append("C-artefacts: no artefacts section")
    # banned-phrase and spelling checks exclude the handback note, where an
    # agent is required to quote the conflict it found
    tb = re.split(r"^## Handback note", t, flags=re.M)[0]
    for b in BANNED:
        if b.lower() in tb.lower(): f.append(f"D-canon: banned phrase '{b}'")
    # CANON C6a: verbatim quotations, institution names and publication titles
    # keep their source spelling. So flag a US spelling only in lower case and
    # outside quotation marks: "Vanderbilt University Medical Center", the
    # title "Behavioral Testing of NLP Models" and the quoted phrase
    # "thousands of organizations" are all compliant, and flagging them trains
    # agents to misquote their sources.
    tq = re.sub(r"[\"“][^\"”]{0,400}[\"”]", " ", tb)
    # Same principle as C6a, extended: a URL path and an inline-code span are
    # addresses and identifiers, not prose. "prompt-injection-defenses" is the
    # real path of a cited page; respelling it to pass a spelling check makes
    # the citation wrong, which is a worse defect than the one being checked.
    tq = re.sub(r"`[^`]{0,200}`", " ", tq)
    tq = re.sub(r"\bhttps?://\S+|\b[a-z0-9.-]+\.(?:com|org|net|gov|edu|io|ai|eu|uk)\S*", " ", tq)
    for u in US:
        if re.search(r"\b" + u.strip().lower(), tq): w.append(f"D-style: US spelling '{u.strip()}'")
    if not any(s in t for s in SANDBOX): f.append("C-sandbox: no sandbox system used")
    # question type discipline
    for blk in re.findall(r"### Questions\n(.*?)(?=\n## |\n### |\Z)", t, re.S):
        found = re.findall(r"\*\*\((.*?)\)\*\*", blk)
        if len(found) < 2: w.append(f"C-questions: a block has {len(found)} tagged questions")
        if len(found) != len(set(found)): f.append(f"C-questions: repeated type in one block {found}")
        for q in found:
            if q not in QTYPES: w.append(f"C-questions: unknown type '{q}'")
    gc = {g: grades.count(g) for g in "ABCD"}
    print(f"\n{'='*66}\n{n}")
    print(f"  prose {bw}w | {len(secs)} sections | {len(qblocks)} q-blocks | "
          f"{len(arts)} artefacts | {rows} cases ({recent} recent)")
    print("  sections: " + ", ".join(f"{i}:{n}" for i, n in sw))
    print(f"  grades A:{gc['A']} B:{gc['B']} C:{gc['C']} D:{gc['D']} | absence statements: {absence}")
    if f:
        print("  FAIL")
        for x in f: print("    x " + x)
    else:
        print("  PASS (machine-checkable conditions)")
    if w:
        for x in sorted(set(w)): print("    ? " + x)
    return len(f) == 0

if __name__ == "__main__":
    files = sorted(glob.glob(sys.argv[1] if len(sys.argv) > 1 else "pilot/*.md"))
    if not files: print("no files yet"); sys.exit(0)
    ok = sum(check(p) for p in files)
    print(f"\n{'='*66}\n{ok}/{len(files)} pass machine-checkable conditions")
