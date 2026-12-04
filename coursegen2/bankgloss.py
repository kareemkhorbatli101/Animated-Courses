# -*- coding: utf-8 -*-
"""bankgloss.py — build the bilingual banking glossary from the books themselves.

    python3 bankgloss.py                 # all banking books
    python3 bankgloss.py bank B22        # one book

Every unit of every banking book declares eight core terms in U['set'] and
glosses all eight in T['glossary'] as [english, arabic, teaching note]. That is
already a bilingual glossary written by somebody who had to teach the term; this
tool collects it rather than inventing a second one.

Output, per book, in <pkg>/out/GLOSSARY_<CODE>.md:
  - the eighty core terms in the order the book teaches them, with the unit
    number, the Arabic, and the one-line definition from U['set'];
  - then the same eighty sorted A-Z for use as an appendix index;
  - then the receptive items of each unit, which carry no Arabic and are listed
    so that a trainer can see what the book expects to be recognised.

And, across the line, BANKING_GLOSSARY.md: every core term in the six books,
A-Z, with its Arabic, the book and unit that teach it, and a mark where two
books gloss the same term so that the Arabic can be held consistent.
"""
import importlib, io, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
BOOKS = [('bank', 'A22'), ('bankst', 'B11'),
         ('bank', 'B12'), ('bankst', 'B21'),
         ('bank', 'B22'), ('bankst', 'C11')]

# The three English headwords that do two different jobs across the line. Each book
# glosses the job it teaches and names that sense in brackets, so the divergence is
# the point rather than an inconsistency: a customer's mandate against a central
# bank's legal mandate, a bank statement against a statement in the sense of an
# assertion, and a cash withdrawal against the withdrawal of a correspondent service.
TWO_SENSES = {'the mandate', 'the statement', 'the withdrawal'}
PRETTY = {'bank': 'Banking Professionals', 'bankst': 'Banking Students'}


def load(pkg, code):
    for m in list(sys.modules):
        if re.match(r'^(u|t)\d\d$', m) or m == 'series':
            del sys.modules[m]
    paths = [HERE, os.path.join(HERE, pkg), os.path.join(HERE, pkg, 'units', code)]
    saved = list(sys.path)
    sys.path[:0] = paths
    try:
        series = importlib.import_module('series')
        units = [importlib.import_module('u%02d' % n).U for n in range(1, 11)]
        teach = [importlib.import_module('t%02d' % n).T for n in range(1, 11)]
        return series, units, teach
    finally:
        sys.path[:] = saved


def rows(units, teach):
    """One row per core term: unit, english, arabic, definition, note."""
    out = []
    for U, T in zip(units, teach):
        ar = {}
        for g in T['glossary']:
            ar[g[0].strip().lower()] = (g[1].strip(), g[2].strip())
        for item in U['set']:
            term = item['term'].strip()
            a, note = ar.get(term.lower(), ('', ''))
            out.append(dict(unit=U['num'], term=term, arabic=a,
                            gloss=(item.get('definition')
                                   or item.get('gloss') or '').strip(), note=note))
    return out


def book_md(pkg, code, series, units, teach):
    meta = series.BOOKS[code]
    r = rows(units, teach)
    L = []
    L.append('# Bilingual glossary — English for %s %s' % (PRETTY[pkg], meta['bandge']))
    L.append('')
    L.append('*%s* · eighty core terms, English and Arabic, in the order the book '
             'teaches them.' % meta['sub'])
    L.append('')
    L.append('Each entry carries the Arabic a Syrian banker or lecturer would actually use, '
             'the definition the unit gives, and the teaching note from the teacher\'s book. '
             'Where Arabic terminology is unsettled — and for newer instruments and for '
             'compliance it is — the entry gives the form in use and says so.')
    L.append('')
    for n in range(1, 11):
        L.append('## Unit %d · %s' % (n, meta['units'][n - 1]))
        L.append('')
        L.append('| English | العربية | What it means |')
        L.append('| --- | --- | --- |')
        for e in [x for x in r if x['unit'] == n]:
            L.append('| **%s** | %s | %s |'
                      % (e['term'], e['arabic'] or '—', e['gloss'].replace('|', '/')))
        L.append('')
        for e in [x for x in r if x['unit'] == n]:
            if e['note']:
                L.append('- **%s** — %s' % (e['term'], e['note'].replace('\n', ' ')))
        L.append('')
    L.append('## Index: the eighty terms, A–Z')
    L.append('')
    L.append('| English | العربية | Unit |')
    L.append('| --- | --- | --- |')
    for e in sorted(r, key=lambda x: re.sub(r'^(the|a|to) ', '', x['term'].lower())):
        L.append('| %s | %s | %d |' % (e['term'], e['arabic'] or '—', e['unit']))
    L.append('')
    L.append('## Recognised, not produced: the receptive items')
    L.append('')
    L.append('These are the terms each unit expects a reader to recognise rather than use. '
             'They carry no Arabic here on purpose: a trainer who wants them glossed should '
             'do it with the class, because the useful Arabic for a receptive item is the one '
             'that institution already says.')
    L.append('')
    for U in units:
        items = U.get('receptive') or []
        names = [i if isinstance(i, str) else i.get('term', '') for i in items]
        names = [n for n in names if n]
        if names:
            L.append('- **Unit %d** — %s' % (U['num'], ', '.join(names)))
    L.append('')
    return '\n'.join(L)


def main():
    want = BOOKS
    if len(sys.argv) >= 3:
        want = [(sys.argv[1], sys.argv[2])]
    line = collections.defaultdict(list)
    for pkg, code in want:
        d = os.path.join(HERE, pkg, 'units', code)
        if not all(os.path.isfile(os.path.join(d, '%s%02d.py' % (k, i)))
                   for k in ('u', 't') for i in range(1, 11)):
            print('skip %s %s: not a complete book yet' % (pkg, code))
            continue
        series, units, teach = load(pkg, code)
        p = os.path.join(HERE, pkg, 'out', 'GLOSSARY_%s.md' % code)
        io.open(p, 'w', encoding='utf-8').write(book_md(pkg, code, series, units, teach))
        n_ar = sum(1 for x in rows(units, teach) if x['arabic'])
        print('%-7s %-4s %s  (%d of 80 with Arabic)' % (pkg, code, p, n_ar))
        for e in rows(units, teach):
            line[e['term'].strip().lower()].append(
                dict(e, pkg=pkg, code=code, band=series.BOOKS[code]['bandge']))
    if len(want) == len(BOOKS) and line:
        L = ['# English for Syrian Banking Professionals — the line glossary', '',
             'Every core term taught in the six books, A–Z, with its Arabic and the book and '
             'unit that teach it. A term taught in more than one book carries **·**: its '
             'Arabic is the same in every book that teaches it. Three terms carry '
             '**· two senses**, because the English word does two jobs in banking and each '
             'book glosses the job it teaches; each of those glosses names its sense in '
             'brackets. Nothing should carry **· check**: that mark means two books gloss one '
             'term differently without saying why, and it is a defect to fix, not a note.', '']
        L.append('| English | العربية | Taught in |')
        L.append('| --- | --- | --- |')
        dup = 0
        for k in sorted(line, key=lambda x: re.sub(r'^(the|a|to) ', '', x)):
            es = line[k]
            ar = sorted({e['arabic'] for e in es if e['arabic']})
            where = ', '.join('%s u%d' % (e['band'], e['unit']) for e in es)
            mark = ''
            if len(es) > 1:
                dup += 1
                if len(ar) < 2:
                    mark = ' **·**'
                elif k in TWO_SENSES:
                    mark = ' **· two senses**'
                else:
                    mark = ' **· check**'
            L.append('| %s%s | %s | %s |'
                     % (es[0]['term'], mark, ' / '.join(ar) or '—', where))
        L.append('')
        L.append('%d terms in all; %d are taught in more than one book.' % (len(line), dup))
        L.append('')
        p = os.path.join(HERE, 'BANKING_GLOSSARY.md')
        io.open(p, 'w', encoding='utf-8').write('\n'.join(L))
        print('line    ---  %s  (%d terms, %d shared)' % (p, len(line), dup))


if __name__ == '__main__':
    main()
