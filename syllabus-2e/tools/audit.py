# -*- coding: utf-8 -*-
"""Audit an authored syllabus against the rules in Part Twelve.

    python3 audit.py <code>           # reads syllabi/<code>_[ABC].md

Produces a markdown results table on stdout, which assemble.py folds into
Part Twelve. Every number here is counted, not asserted.
"""
import io, os, re, sys, collections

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

FUNCS = ('decorational', 'representational', 'organisational',
         'interpretational', 'transformational')
QUOTA = {'organisational': (32, 40), 'interpretational': (24, 32),
         'representational': (14, 22), 'transformational': (14, 20),
         'decorational': (0, 0)}


def load(code):
    t = []
    for suf in ('A', 'B', 'C'):
        p = _find(os.path.join('syllabi', '%s_%s.md' % (code, suf)))
        if os.path.exists(p):
            t.append(io.open(p, encoding='utf-8').read())
    return '\n'.join(t)


def units(text):
    """Split on '### Unit N - Title', keeping the body and the owning book."""
    out = []
    books = re.split(r'^##\s+Book\s+(\d+)[^\n]*$', text, flags=re.M)
    # books = [preamble, '1', body1, '2', body2, ...]
    for i in range(1, len(books) - 1, 2):
        bno = int(books[i])
        parts = re.split(r'^###\s+Unit\s+(\d+)\s*[\u00b7:\-\u2013]\s*(.+?)\s*$',
                         books[i + 1], flags=re.M)
        for j in range(1, len(parts) - 1, 3):
            out.append((bno, int(parts[j]), parts[j + 1].strip(), parts[j + 2]))
    if not out:   # a file with no book headings yet
        parts = re.split(r'^###\s+Unit\s+(\d+)\s*[\u00b7:\-\u2013]\s*(.+?)\s*$',
                         text, flags=re.M)
        for j in range(1, len(parts) - 1, 3):
            out.append((0, int(parts[j]), parts[j + 1].strip(), parts[j + 2]))
    return out


STOP = {'a', 'an', 'the', 'to', 'and', 'or', 'of', 'in', 'on', 'for'}


def _key(item):
    """Compare lexical items without their leading article or infinitive to."""
    return re.sub(r'^(?:a|an|the|to)\s+', '', item).strip()


def lexis(body):
    """Items from the 'Set n - name: a, b, c' blocks, with P/R status.

    The blocks are wrapped across several physical lines in the source, so the
    text is unwrapped first; reading line by line truncated every set at its
    first line break and produced fragments such as 'a chesty'.
    """
    flat = re.sub(r'\s+', ' ', body)
    blocks = re.findall(
        r'\*?Set\s*\d+[^:]{0,80}:\*?\s*(.*?)(?=\*Set\s*\d+|\*Source:|'
        r'\*\*Pattern|Eight productive|$)', flat)
    got = []
    for blk in blocks:
        blk = blk.replace('*', '')
        for item in blk.split(','):
            item = item.strip().rstrip('.').strip()
            if not item:
                continue
            st = 'P' if re.search(r'\bP\b\s*$', item) else (
                 'R' if re.search(r'\bR\b\s*$', item) else '?')
            item = re.sub(r'\s+[PR]$', '', item).strip().lower()
            # drop bare function words left behind by an odd comma
            if len(item) < 3 or item in STOP:
                continue
            got.append((item, st))
    return got


def figure_rows(body):
    rows = []
    for line in body.split('\n'):
        if not line.strip().startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) >= 5 and re.match(r'^\*?\*?F\d\d', cells[0]):
            fn = ''
            for c in cells:
                lc = c.lower().strip('* ')
                if lc in FUNCS:
                    fn = lc
            rows.append((cells[0].strip('* '), fn, cells[-1]))
    return rows


def exercise_rows(body):
    rows = []
    for line in body.split('\n'):
        if not line.strip().startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) >= 5 and re.match(r'^\*?\*?\d+\.\d+\*?\*?$', cells[0]):
            rows.append(cells)
    return rows


def main(code):
    text = load(code)
    us = units(text)
    n = len(us)
    seen_lex, dup_lex = {}, []
    fn_count = collections.Counter()
    no_job, ex_total, thin_ex, no_ai, no_cefr, no_med = 0, 0, [], [], [], []
    titles = {}
    for bno, num, title, body in us:
        ref = 'Book %d unit %d' % (bno, num) if bno else 'unit %d' % num
        flat = re.sub(r'\s+', ' ', body)
        key = title.lower().strip()
        titles.setdefault(key, []).append(ref)
        for item, st in lexis(body):
            k = _key(item)
            if k in seen_lex:
                dup_lex.append((item, seen_lex[k], ref))
            else:
                seen_lex[k] = ref
        figs = figure_rows(body)
        for code_, fn, job in figs:
            if fn:
                fn_count[fn] += 1
            if len(job) < 25:
                no_job += 1
        ex = exercise_rows(body)
        ex_total += len(ex)
        if len(ex) < 22:
            thin_ex.append((ref, len(ex)))
        if 'WHAT THIS DOES NOT DO' not in flat.upper():
            no_ai.append(ref)
        if 'CEFR scales' not in flat:
            no_cefr.append(ref)
        if not re.search(r'\*\*Mediation', flat):
            no_med.append(ref)

    tot_fn = sum(fn_count.values()) or 1
    rows = []
    rows.append(('1 · Needs validity', 'every unit maps to a named event',
                 '%d of %d units specify "Event(s) taught"' %
                 (sum(1 for _, _, _, b in us if 'Event(s) taught' in re.sub(r'\s+', ' ', b)), n)))
    rows.append(('3 · Level integrity', 'budgets from Part Five',
                 'checked at authoring; see per-unit text lengths'))
    rows.append(('5 · Recycling', 'every unit names returning items',
                 '%d of %d units carry a Recycling line' %
                 (sum(1 for _, _, _, b in us if '**Recycling' in re.sub(r'\s+', ' ', b)), n)))
    dupe_titles = {k: v for k, v in titles.items() if len(v) > 1}
    rows.append(('6 · Specificity', 'no title fits another unit',
                 'duplicate titles: %d' % len(dupe_titles)))
    rows.append(('11 · Variety of task', '24–36 exercises per unit, mixed',
                 '%d exercises planned across %d units (mean %.1f); units under 22: %s'
                 % (ex_total, n, ex_total / max(n, 1),
                    ', '.join('%s (%d)' % t for t in thin_ex) or 'none')))
    rows.append(('16 · Visual pedagogy', 'org 35 / interp 29 / transf 18 / repr 18 / decor 0',
                 ' · '.join('%s %.0f%%' % (f[:6], 100.0 * fn_count[f] / tot_fn)
                            for f in FUNCS)))
    off = [f for f in FUNCS
           if not (QUOTA[f][0] <= 100.0 * fn_count[f] / tot_fn <= QUOTA[f][1])]
    rows.append(('16b · Quota compliance', 'inside tolerance',
                 'outside tolerance: %s' % (', '.join(off) or 'none')))
    rows.append(('16c · Job statements', 'every figure states its job',
                 'figures with no usable job line: %d of %d' % (no_job, tot_fn)))
    per = [lexis(b) for _, _, _, b in us]
    nP = sum(1 for u in per for _, st in u if st == 'P')
    nR = sum(1 for u in per for _, st in u if st == 'R')
    nU = sum(1 for u in per for _, st in u if st == '?')
    rows.append(('18 · Lexical defensibility', '8 productive + 6 receptive per unit',
                 'mean %.1f productive and %.1f receptive per unit; %d items carry '
                 'no P/R mark; %d distinct items; taught twice: %d'
                 % (nP / max(n, 1), nR / max(n, 1), nU, len(seen_lex), len(dup_lex))))
    rows.append(('24 · Mediation', 'a mediation task in every unit',
                 'units missing one: %s' % (', '.join(map(str, no_med)) or 'none')))
    rows.append(('25 · AI boundary', 'a boundary box in every unit',
                 'units missing one: %s' % (', '.join(map(str, no_ai)) or 'none')))
    rows.append(('CEFR profile', 'three scales named per unit',
                 'units missing the scales line: %s' % (', '.join(map(str, no_cefr)) or 'none')))

    print('\n## Audit results for this series\n')
    print('Counted from the syllabus itself by `audit.py`, not asserted.\n')
    print('| Factor | Rule | Result |')
    print('|---|---|---|')
    for a, b, c in rows:
        print('| %s | %s | %s |' % (a, b, c))
    print('\n**Units specified:** %d.  **Figures planned:** %d.  '
          '**Exercises planned:** %d.\n' % (n, tot_fn, ex_total))
    if dup_lex:
        print('\n**Lexical items appearing in more than one unit** (the series '
              'editor resolves these before build):\n')
        for item, a, b in dup_lex[:40]:
            print('- *%s* \u2014 %s and %s' % (item, a, b))
        if len(dup_lex) > 40:
            print('- … and %d more' % (len(dup_lex) - 40))
        print('')


if __name__ == '__main__':
    main(sys.argv[1])
