#!/usr/bin/env python3
"""Rebuild each volume's ledger from the chapters written so far.

Growth control: the full case register is carried for the most recent
chapters only. Older chapters condense to a one-line index per case (key,
tier, grade, subject, placements) which is enough to reuse or avoid a case
without carrying its whole row. Without this the ledger reaches ~15k words
by chapter 10 and dominates each agent's input cost."""
import re, glob, os, collections
os.makedirs('ledger', exist_ok=True)
vols = collections.defaultdict(list)
for p in sorted(glob.glob('pilot/SIE_*_ch*.md')):
    m = re.match(r'pilot/SIE_(\d+)_ch(\d+)\.md', p)
    vols[m.group(1)].append((int(m.group(2)), p))

def rows(t):
    reg = re.split(r'^## Case register', t, flags=re.M)
    if len(reg) < 2: return []
    return [l.rstrip() for l in reg[1].split('\n')
            if l.strip().startswith('|') and not re.match(r'^\|[\s:|-]+\|$', l.strip())]

def condense(r):
    c = [x.strip() for x in r.strip('|').split('|')]
    if not c or c[0].lower().startswith(('key', 'case key')): return None
    key = c[0].strip('`')
    rest = [x for x in c[1:] if x]
    # A tier cell reads "T1 (published commercial and technical terms)" and a
    # grade cell reads "A as documentation of the terms as published, consulted
    # 2026-12-10; D for any availability claim". fullmatch found neither, so
    # the GRADE WAS SILENTLY DROPPED from every condensed line and the tier
    # survived only by the rest[0] fallback. Eleven rows in one chapter were
    # then re-graded upward by an agent drafting a reuse from this index --
    # C17a's defect in another costume: the index looked authoritative and
    # was lossy. Match on the leading token instead, and carry the grade
    # qualifier and the consultation date, because a reuse needs to know how
    # strong the row was and when it was last checked.
    tier = next((x for x in rest if re.match(r'^[PFMTS]\d\b', x)), rest[0] if rest else '')
    graw = next((x for x in rest if re.match(r'^[ABCD]\b|^[ABCD]/[ABCD]\b', x)), '')
    grade = graw[:70].rstrip(' ,;') + ('...' if len(graw) > 70 else '')
    date = ''
    m = re.search(r'\b(20\d\d-\d\d(?:-\d\d)?)\b', r)
    if m: date = f" [{m.group(1)}]"
    subj = max((x for x in rest if x not in (tier, graw)), key=len, default='')
    return f"- `{key}` {tier} | {grade or 'GRADE NOT RECORDED - re-read the chapter'}{date} — {subj[:110]}"

for vol, chs in sorted(vols.items()):
    chs.sort()
    recent = {n for n, _ in chs[-1:]}
    out = [f"# SIE {vol} — volume ledger", "",
           "What earlier chapters established. Binding: do not redefine these;",
           "no case may exceed 4 placements across the volume; do not repeat an",
           "artefact kind inside one chapter. **Reuse any case below without",
           "searching for it again.** Recent chapters carry full register rows;",
           "earlier ones carry a one-line index — if you need a condensed case's",
           "full row, it is in its chapter file under `## Case register`.", ""]
    index = []
    for n, p in chs:
        t = open(p).read()
        title = (re.search(r'^# Chapter \d+ [—-] (.+)$', t, re.M) or [None, '?'])[1]
        secs = re.findall(r'^## (\d+\.\d+) (.+)$', t, re.M)
        arts = sorted(set(re.findall(r'ART-[\w-]+', t)))
        out += [f"## Chapter {n} — {title}",
                "**Sections:** " + "; ".join(f"{a} {b}" for a, b in secs),
                "**Artefacts:** " + ", ".join(f"`{k}`" for k in arts), ""]
        if n in recent:
            rr = rows(t)
            if rr: out += ["**Case register:**", ""] + rr + [""]
            hb = re.split(r'^## Handback note', t, flags=re.M)
            if len(hb) > 1:
                out += ["**Handback (extract):**", hb[1].strip()[:600], ""]
        else:
            for r in rows(t):
                c = condense(r)
                if c: index.append(c)
    if index:
        seen, uniq = set(), []
        for c in index:
            k = c.split('`')[1]
            if k not in seen: seen.add(k); uniq.append(c)
        out += ["## Case index — earlier chapters (condensed)", ""] + uniq + [""]
    # CANON C17a: placement counts are computed from the chapters' own yaml,
    # never from the condensed index above, whose one-line-per-appearance form
    # made counts read off it disagree with the chapters. Three waves of agents
    # hit that divergence and each had to take a conservative reading; this
    # section is the authority instead.
    # python3 -I isolates, which drops the script's own directory from
    # sys.path, so the import needs the path put back explicitly.
    import sys as _sys, os as _os
    _here = _os.path.dirname(_os.path.abspath(__file__))
    if _here not in _sys.path:
        _sys.path.insert(0, _here)
    import placements as _pl
    pr = _pl.placements_by_volume().get(vol, [])
    spent = [r for r in pr if r['n'] >= 4 and not r['exempt']]
    near = [r for r in pr if r['n'] == 3 and not r['exempt']]
    if pr:
        out += ["## Placement counts — computed from chapter yaml (authoritative)", ""]
        out += ["Counts exclude grading references and back-references (C12k) and",
                "statutory/standards keys, which carry no ceiling (C12o).", ""]
        out += [f"**Exhausted at four — do not place again ({len(spent)}):** " +
                ", ".join(f"`{r['key']}`" for r in spent) if spent else
                "**Exhausted at four:** none", ""]
        out += [f"**One placement left ({len(near)}):** " +
                ", ".join(f"`{r['key']}`" for r in near) if near else
                "**One placement left:** none", ""]
        over = [r for r in pr if r['n'] > 4 and not r['exempt']]
        if over:
            out += ["**CEILING BREACH, recorded not hidden:** " + ", ".join(
                f"`{r['key']}` at {r['n']} placements in chapters "
                f"{', '.join(str(c) for c in r['chapters'])}" for r in over), ""]
    open(f'ledger/SIE_{vol}.md', 'w').write("\n".join(out))

for f in sorted(glob.glob('ledger/*.md')):
    print(f"{f}  {len(open(f).read().split())} words")
