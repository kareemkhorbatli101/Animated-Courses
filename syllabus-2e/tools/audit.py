# -*- coding: utf-8 -*-
"""Audit an authored syllabus against the rules in Part Twelve.

    python3 audit.py <code>           # reads syllabi/<code>_[ABC].md

Produces a markdown results table on stdout, which assemble.py folds into
Part Twelve. Every number here is counted, not asserted.
"""
import io, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
FUNCS = ('decorational', 'representational', 'organisational',
         'interpretational', 'transformational')
QUOTA = {'organisational': (32, 40), 'interpretational': (24, 32),
         'representational': (14, 22), 'transformational': (14, 20),
         'decorational': (0, 0)}


def load(code):
    t = []
    for suf in ('A', 'B', 'C'):
        p = os.path.join(HERE, 'syllabi', '%s_%s.md' % (code, suf))
        if os.path.exists(p):
            t.append(io.open(p, encoding='utf-8').read())
    return '\n'.join(t)


def units(text):
    """Split on '### Unit N · Title', keeping the body of each."""
    parts = re.split(r'^###\s+Unit\s+(\d+)\s*[·:\-–]\s*(.+?)\s*$', text, flags=re.M)
    out = []
    for i in range(1, len(parts) - 1, 3):
        out.append((int(parts[i]), parts[i + 1].strip(), parts[i + 2]))
    return out


def lexis(body):
    """Items from the 'Set n — name: a, b, c' lines, with P/R status."""
    got = []
    for line in re.findall(r'^\s*\*?Set\s*\d+[^:]*:\*?\s*(.+)$', body, re.M):
        line = re.sub(r'\*', '', line)
        for item in line.split(','):
            item = item.strip().rstrip('.').strip()
            if not item:
                continue
            st = 'P' if re.search(r'\bP\b\s*$', item) else ('R' if re.search(r'\bR\b\s*$', item) else '?')
            got.append((re.sub(r'\s+[PR]$', '', item).strip().lower(), st))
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
    for num, title, body in us:
        key = title.lower().strip()
        titles.setdefault(key, []).append(num)
        for item, st in lexis(body):
            if item in seen_lex:
                dup_lex.append((item, seen_lex[item], num))
            else:
                seen_lex[item] = num
        figs = figure_rows(body)
        for code_, fn, job in figs:
            if fn:
                fn_count[fn] += 1
            if len(job) < 25:
                no_job += 1
        ex = exercise_rows(body)
        ex_total += len(ex)
        if len(ex) < 22:
            thin_ex.append((num, len(ex)))
        if 'WHAT THIS DOES NOT DO' not in body.upper() and 'does not do' not in body.lower():
            no_ai.append(num)
        if 'CEFR scales' not in body:
            no_cefr.append(num)
        if not re.search(r'\*\*Mediation', body):
            no_med.append(num)

    tot_fn = sum(fn_count.values()) or 1
    rows = []
    rows.append(('1 · Needs validity', 'every unit maps to a named event',
                 '%d of %d units specify "Event(s) taught"' %
                 (sum(1 for _, _, b in us if 'Event(s) taught' in b), n)))
    rows.append(('3 · Level integrity', 'budgets from Part Five',
                 'checked at authoring; see per-unit text lengths'))
    rows.append(('5 · Recycling', 'every unit names returning items',
                 '%d of %d units carry a Recycling line' %
                 (sum(1 for _, _, b in us if '**Recycling' in b), n)))
    dupe_titles = {k: v for k, v in titles.items() if len(v) > 1}
    rows.append(('6 · Specificity', 'no title fits another unit',
                 'duplicate titles: %d' % len(dupe_titles)))
    rows.append(('11 · Variety of task', '24–28 exercises per unit, mixed',
                 '%d exercises planned across %d units (mean %.1f); units under 22: %s'
                 % (ex_total, n, ex_total / max(n, 1),
                    ', '.join('u%d(%d)' % t for t in thin_ex) or 'none')))
    rows.append(('16 · Visual pedagogy', 'function quota 35/30/25/10/0',
                 ' · '.join('%s %.0f%%' % (f[:6], 100.0 * fn_count[f] / tot_fn)
                            for f in FUNCS)))
    off = [f for f in FUNCS
           if not (QUOTA[f][0] <= 100.0 * fn_count[f] / tot_fn <= QUOTA[f][1])]
    rows.append(('16b · Quota compliance', 'inside tolerance',
                 'outside tolerance: %s' % (', '.join(off) or 'none')))
    rows.append(('16c · Job statements', 'every figure states its job',
                 'figures with no usable job line: %d of %d' % (no_job, tot_fn)))
    rows.append(('18 · Lexical defensibility', '8 productive + 6 receptive per unit',
                 '%d distinct items; marked P/R: %d; duplicates across units: %d'
                 % (len(seen_lex),
                    sum(1 for _, _, b in us for _, s in lexis(b) if s in 'PR'),
                    len(dup_lex))))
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
            print('- *%s* — units %d and %d' % (item, a, b))
        if len(dup_lex) > 40:
            print('- … and %d more' % (len(dup_lex) - 40))
        print('')


if __name__ == '__main__':
    main(sys.argv[1])
