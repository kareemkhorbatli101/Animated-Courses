# -*- coding: utf-8 -*-
"""Build every finished series document, the programme overview, the research
appendix, and the zip.

    python3 pack.py            # build whatever is ready
"""
import io, os, subprocess, sys, datetime, zipfile, glob
import assemble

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

OUT = os.path.join(ROOT, 'docx')
R = lambda p: io.open(_find(p), encoding='utf-8').read()


def pandoc(md_path, docx_path, toc=True):
    cmd = ['pandoc', md_path, '-o', docx_path,
           '--reference-doc=' + _find('reference.docx'),
           '--metadata', 'lang=en-GB']
    if toc:
        cmd += ['--toc', '--toc-depth=3']
    subprocess.check_call(cmd)


def overview():
    md = '\n\n'.join([
        R('OVERVIEW_head.md'),
        R('ARCH_05_levels.md'),
        R('ARCH_06_unit.md'),
        R('ARCH_07_visual.md'),
        R('WORKED_EXAMPLE.md'),
        R('ARCH_1011_assess.md'),
        R('ARCH_12_proof.md'),
        R('ARCH_13_production.md'),
    ])
    p = os.path.join(ROOT, 'syllabi', '_OVERVIEW.md')
    io.open(p, 'w', encoding='utf-8').write(md)
    d = os.path.join(OUT, '00_Programme_Overview_and_Architecture.docx')
    pandoc(p, d)
    return d


def research_appendix():
    """The evidence base, as one document per brief."""
    made = []
    sub = os.path.join(OUT, 'Research briefs')
    if not os.path.isdir(sub):
        os.makedirs(sub)
    names = {'00_FOUNDATIONS': '00 Pedagogical foundations'}
    for p in sorted(glob.glob(os.path.join(ROOT, 'research', '*.md'))):
        code = os.path.splitext(os.path.basename(p))[0]
        title = names.get(code)
        if not title:
            t = assemble.SERIES.get(code)
            title = (t[0] + (' - ' + t[1] if t and t[1] else '')) if t else code
        d = os.path.join(sub, ('Research - %s.docx' % title).replace('/', '-'))
        try:
            pandoc(p, d, toc=False)
            made.append(d)
        except Exception as e:
            print('  research brief failed:', code, e)
    return made


def main():
    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    built, skipped = [], []
    for code in assemble.SERIES:
        a = os.path.join(ROOT, 'syllabi', code + '_A.md')
        if not os.path.exists(a):
            skipped.append(code); continue
        try:
            assemble.main(code)
            built.append(code)
        except Exception as e:
            print('  FAILED %s: %s' % (code, e)); skipped.append(code)
    print('\nbuilt:', ' '.join(built) or 'none')
    print('not ready:', ' '.join(skipped) or 'none')

    ov = overview()
    print('overview:', os.path.basename(ov))
    rb = research_appendix()
    print('research briefs:', len(rb))

    stamp = datetime.date.today().strftime('%Y-%m-%d')
    zpath = os.path.join(ROOT, 'English_Programme_Second_Edition_Syllabi_%s.zip' % stamp)
    readme = (
        "THE SECOND EDITION - SYLLABUS SPECIFICATIONS\n"
        "============================================\n\n"
        "Start with 00_Programme_Overview_and_Architecture.docx. It explains\n"
        "what these documents are, how the sixteen series relate, and how to\n"
        "read a specification without reading all of it.\n\n"
        "Then open any series document. Each is self-contained: the design\n"
        "brief, the benchmark position, the standards it maps to, sixty unit\n"
        "specifications with a plan for every figure and every exercise's\n"
        "visual treatment, the assessment design, the teacher's book, a\n"
        "twenty-eight-factor audit counted from the syllabus itself, the\n"
        "production risks, a register of what would date the series, and the\n"
        "sources.\n\n"
        "'Research briefs' holds the evidence each specification was built\n"
        "from, including each brief's own record of what could and could not\n"
        "be verified.\n\n"
        "The contents of a document's Part Twelve are counted, not asserted:\n"
        "a script reads the syllabus and reports the numbers, including the\n"
        "ones that fall outside target.\n\n"
        "Built %s.\n" % datetime.date.today().strftime('%d %B %Y'))
    io.open(os.path.join(OUT, 'READ ME FIRST.txt'), 'w', encoding='utf-8').write(readme)

    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(OUT):
            for f in sorted(files):
                full = os.path.join(root, f)
                z.write(full, os.path.relpath(full, OUT))
    mb = os.path.getsize(zpath) / 1e6
    print('\nzip: %s  (%.1f MB)' % (zpath, mb))


if __name__ == '__main__':
    main()
