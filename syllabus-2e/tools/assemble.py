# -*- coding: utf-8 -*-
"""Assemble one series' syllabus Markdown from the shared architecture and the
authored parts, then hand it to pandoc.

    python3 assemble.py <code>

Shared parts carry the programme's design; authored parts carry the series.
The level table is split by band so a six-book A2-B2 series is not shipped
with a B1-C1 table it never uses.
"""
import io, os, re, sys, subprocess, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
# --- resume-pack path resolution -------------------------------------------
# Tools live in tools/; content lives in ../architecture, ../research,
# ../syllabi. ROOT is the pack root whichever layout is in use.
_T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_T) if os.path.basename(_T) == 'tools' else _T
_SUBS = ('', 'architecture', 'research', 'syllabi', 'tools')


def _find(rel):
    """Locate a pack file by its name, wherever the layout puts it."""
    cand = os.path.join(ROOT, rel)
    if os.path.exists(cand):
        return cand
    base = os.path.basename(rel)
    for s in _SUBS:
        p = os.path.join(ROOT, s, base) if s else os.path.join(ROOT, base)
        if os.path.exists(p):
            return p
    return cand          # let the caller raise with the obvious path
# ---------------------------------------------------------------------------

R = lambda p: io.open(_find(p), encoding='utf-8').read()

SERIES = {
 # code : (title, subtitle-suffix, band, research file)
 'med':  ('English for Doctors',                  '',                      'A', 'med.md'),
 'nur':  ('English for Nurses',                   '',                      'A', 'nur.md'),
 'pha':  ('English for Pharmacists',              '',                      'A', 'pha.md'),
 'den':  ('English for Dentists',                 '',                      'A', 'den.md'),
 'hos':  ('English for Hospital Management',      '',                      'A', 'hos.md'),
 'cyb':  ('English for Cybersecurity',            '',                      'A', 'cyb.md'),
 'ngo':  ('English for NGOs',                     '',                      'A', 'ngo.md'),
 'ogs':  ('English for the Oil and Gas Industries','',                     'A', 'ogs.md'),
 'col':  ('English for College Students',         '',                      'A', 'col.md'),
 'hsc':  ('English for High School Students',     '',                      'A', 'hsc.md'),
 'dip':  ('English for Diplomats',                'Syria Edition',         'A', 'dip.md'),
 'intl': ('English for Diplomats',                'International Edition', 'A', 'intl.md'),
 'comm': ('English for Commercial Correspondence','Syria Edition',         'A', 'comm.md'),
 'cci':  ('English for Commercial Correspondence','International Edition', 'A', 'cci.md'),
 'mgmt': ('English for Management with AI',       '',                      'B', 'mgmt.md'),
 'mfa':  ('English for the Foreign Ministry with AI', 'Syria Edition',     'B', 'mfa.md'),
}
LEVELS = {'A': 'A2.1 – B2.2', 'B': 'B1.1 – C1.2'}


def level_part(band):
    t = R('ARCH_05_levels.md')
    a = t.index('### Band A')
    b = t.index('### Band B')
    c = t.index('**Total programme per series:**')
    keep = t[:a] + (t[a:b] if band == 'A' else t[b:c]) + t[c:]
    return keep.replace('### Band A — A2.1 to B2.2 (fourteen of the sixteen series)',
                        '### The six levels of this series')\
               .replace('### Band B — B1.1 to C1.2 (the two "with AI" series)',
                        '### The six levels of this series')


def sources_part(research_md):
    """Part Fourteen is the research brief's own source list, carried over."""
    t = R(os.path.join('research', research_md))
    m = re.search(r'^##\s*10\.\s*Sources\s*$', t, re.M)
    if not m:
        m = re.search(r'^##\s*Sources', t, re.M)
    body = t[m.end():].strip() if m else '_No source list was supplied._'
    return '# Part Fourteen · Sources\n\n' + \
           'These are the sources behind Parts Two to Four and Thirteen, as ' \
           'gathered during the research phase. Where a claim could not be ' \
           'verified it is marked as such.\n\n' + body + '\n'


def main(code):
    title, ed, band, rf = SERIES[code]
    sub = 'Second Edition · Complete syllabus and visual plan'
    if ed:
        sub = ed + ' · ' + sub
    sub += ' · Six books, ' + LEVELS[band]
    today = datetime.date.today().strftime('%d %B %Y')

    out = []
    out.append('---\ntitle: "%s"\nsubtitle: "%s"\nauthor: "Syllabus specification · for review"\ndate: "%s"\nlang: en-GB\n---\n'
               % (title, sub, today))
    out.append(R('ARCH_01_frame.md').replace('one series', 'this series'))
    for part in ('B', 'C', 'D'):          # authored front matter, books, back
        pass
    A = os.path.join('syllabi', code + '_A.md')
    B = os.path.join('syllabi', code + '_B.md')
    C = os.path.join('syllabi', code + '_C.md')
    a = R(A)
    # Parts Two-Four come from file A, ahead of the shared design parts.
    cut = a.index('# Part Eight')
    out.append(a[:cut])
    out.append(level_part(band))
    out.append(R('ARCH_06_unit.md'))
    out.append(R('ARCH_07_visual.md'))
    out.append('\n\n' + R('WORKED_EXAMPLE.md').split('---\n', 1)[0]
               .replace('# The standard: one unit, specified in full',
                        '## How to read a unit specification')
               + '\nA unit written to this standard appears as Unit 3 of Book 3 '
                 'below; every other unit in this document reaches the same depth.\n')
    out.append(a[cut:])
    dating = ''
    for f in (B, C):
        if not os.path.exists(_find(f)):
            continue
        t = R(f)
        # The last writer ends with the series' own list of datable content;
        # it belongs in Part Thirteen, not at the end of Book 6.
        k = t.find('## What would date this series')
        if k > 0:
            dating = t[k:]
            t = t[:k]
        out.append(t)
    out.append(R('ARCH_1011_assess.md'))

    proof = R('ARCH_12_proof.md')
    try:
        import subprocess
        res = subprocess.check_output([sys.executable,
                                       os.path.join(_T, 'audit.py'), code],
                                      stderr=subprocess.STDOUT).decode('utf-8')
    except Exception as e:
        res = '\n_The audit did not run: %s_\n' % e
    proof = proof.replace(
        'The audit results for this series are reported here once the syllabus '
        'is approved and the books are built. Until then the table carries the '
        'target for each factor and the method that will produce the number, so '
        'that nothing in this list is a promise without a test behind it.',
        'These numbers are counted from the syllabus itself. Factors that can '
        'only be measured against a built book are marked as such and are '
        're-run at the build gate in Part Thirteen.') + '\n' + res
    out.append(proof)
    out.append(R('ARCH_13_production.md'))
    if dating:
        out.append(dating)
    out.append(sources_part(rf))

    md = '\n\n'.join(x.strip() + '\n' for x in out)
    mdp = os.path.join(ROOT, 'syllabi', code + '_FULL.md')
    io.open(mdp, 'w', encoding='utf-8').write(md)

    name = (title + (' — ' + ed if ed else '')).replace(' ', '_').replace('—', '-')
    ddir = os.path.join(ROOT, 'docx')
    if not os.path.isdir(ddir):      # first run in a fresh checkout
        os.makedirs(ddir)
    docx = os.path.join(ddir, name + '_Syllabus_2e.docx')
    subprocess.check_call(['pandoc', mdp, '-o', docx,
                           '--reference-doc=' + _find('reference.docx'),
                           '--toc', '--toc-depth=3',
                           '--metadata', 'lang=en-GB'])
    print('%-5s %7d words  ->  %s' % (code, len(md.split()), os.path.basename(docx)))


if __name__ == '__main__':
    main(sys.argv[1])
