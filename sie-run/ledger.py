#!/usr/bin/env python3
"""Rebuild each volume's ledger from the chapters written so far.
An agent writing chapter N reads its volume's ledger to avoid redefining
what earlier chapters established, to reuse cases within the C12b cap,
and to avoid repeating an artefact kind."""
import re, glob, os, collections
os.makedirs('ledger', exist_ok=True)
vols = collections.defaultdict(list)
for p in sorted(glob.glob('pilot/SIE_*_ch*.md')):
    m = re.match(r'pilot/SIE_(\d+)_ch(\d+)\.md', p)
    vols[m.group(1)].append((int(m.group(2)), p))

for vol, chs in sorted(vols.items()):
    out = [f"# SIE {vol} — volume ledger",
           "",
           "What earlier chapters of this volume have already established.",
           "Binding: do not redefine these, do not exceed 4 placements of one",
           "case across the volume, and do not repeat an artefact kind within a",
           "chapter. **You may reuse any case below without searching for it",
           "again** — copy its register row and add your own placement note.",
           ""]
    for n, p in sorted(chs):
        t = open(p).read()
        title = (re.search(r'^# Chapter \d+ [—-] (.+)$', t, re.M) or [None, '?'])[1]
        out += [f"## Chapter {n} — {title}", ""]
        secs = re.findall(r'^## (1?\d\.\d+) (.+)$', t, re.M)
        ids = re.findall(r'^id: (\S+)', t, re.M)
        out.append("**Sections:** " + "; ".join(f"{a} {b}" for a, b in secs))
        if ids: out.append("**Section ids:** " + ", ".join(ids))
        arts = re.findall(r'^### (ART-[\w-]+)[ —:-]*(.*)$', t, re.M) or \
               [(k, '') for k in sorted(set(re.findall(r'ART-[\w-]+', t)))]
        out += ["", "**Artefacts:** " + "; ".join(f"`{k}` {v}".strip() for k, v in arts), ""]
        reg = re.split(r'^## Case register', t, flags=re.M)
        if len(reg) > 1:
            rows = [l.rstrip() for l in reg[1].split('\n')
                    if l.strip().startswith('|')]
            if rows:
                out += ["**Case register (reusable):**", ""] + rows + [""]
        hb = re.split(r'^## Handback note', t, flags=re.M)
        if len(hb) > 1:
            note = hb[1].strip()[:450]
            out += ["**Author's handback note:**", "", note, ""]
    open(f'ledger/SIE_{vol}.md', 'w').write("\n".join(out))
    print(f"ledger/SIE_{vol}.md  {len(chs)} chapter(s), "
          f"{len(open(f'ledger/SIE_{vol}.md').read().split())} words")
