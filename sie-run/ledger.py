#!/usr/bin/env python3
"""Rebuild each volume's ledger from the chapters written so far.

Growth control: full case registers are carried for the two most recent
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
    tier = next((x for x in rest if re.fullmatch(r'[PFMTS]\d(/\w+)?', x)), rest[0] if rest else '')
    grade = next((x for x in rest if re.fullmatch(r'[ABCD](/[ABCD])?', x)), '')
    subj = max((x for x in rest if x not in (tier, grade)), key=len, default='')
    return f"- `{key}` {tier} {grade} — {subj[:110]}"

for vol, chs in sorted(vols.items()):
    chs.sort()
    recent = {n for n, _ in chs[-2:]}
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
    open(f'ledger/SIE_{vol}.md', 'w').write("\n".join(out))

for f in sorted(glob.glob('ledger/*.md')):
    print(f"{f}  {len(open(f).read().split())} words")
