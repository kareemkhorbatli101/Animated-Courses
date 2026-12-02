# -*- coding: utf-8 -*-
"""Series-level QA for the Everyday Life x Business Life line.

The per-unit suite (gates2, taudit, iconsurvey) checks one unit at a time
and cannot see across a book or across the three books of a package. This
checks what only shows up when the whole line is read at once: a title or
a core term taught twice, a grammar point repeated as if it were new, a
person who speaks in a book but is not in its cast, a currency or a brand
that slipped in, a recycles/prepares chain that does not join up, and a
unit missing a structural part.

    python3 lbqa.py              both packages, all six books
    python3 lbqa.py evl          one package
"""
import os, re, sys, importlib, collections, io

HERE = os.path.dirname(os.path.abspath(__file__))
PACKS = {'evl': ('English for Everyday Life', ['A21', 'A22', 'B11']),
         'biz': ('English for Business Life', ['A22', 'B11', 'B12'])}
ONLY = sys.argv[1] if len(sys.argv) > 1 else None

FAILS, WARNS, NOTES = [], [], []


def fail(m):
    FAILS.append(m)


def warn(m):
    WARNS.append(m)


def note(m):
    NOTES.append(m)


# ---------------------------------------------------------------- loading
def load(pkg, code):
    """Import a book's ten units and ten teacher files in a clean namespace."""
    for m in list(sys.modules):
        if re.match(r'^(u|t)\d\d$', m) or m == 'series':
            del sys.modules[m]
    paths = [HERE, os.path.join(HERE, pkg), os.path.join(HERE, pkg, 'units', code)]
    saved = list(sys.path)
    sys.path[:0] = paths
    try:
        series = importlib.import_module('series')
        units, teach = [], []
        for n in range(1, 11):
            units.append(importlib.import_module('u%02d' % n).U)
            teach.append(importlib.import_module('t%02d' % n).T)
        return series, units, teach
    finally:
        sys.path[:] = saved


# ---------------------------------------------------------------- text walk
def strings(obj, out=None):
    """Every string anywhere in a unit, for content scanning."""
    if out is None:
        out = []
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, dict):
        for v in obj.values():
            strings(v, out)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            strings(v, out)
    return out


# ---------------------------------------------------------------- gate 1
CURRENCY_SYM = ['£', '$', '€', '¥', '₹', '₽']
# "per cent" is not money, so cent/cents is only a currency when "per" is
# not in front of it.
CURRENCY_WORD = re.compile(
    r'\b(dollars?|euros?|pounds? sterling|yen|rupees?|roubles?|'
    r'pence|USD|EUR|GBP|SYP|AED)\b|(?<!per )\bcents?\b', re.I)
# Only names that cannot be ordinary English. Word, Teams, Slack, Windows,
# Apple, Amazon and Zoom all collide with words these books use in their
# plain sense ("Word", "What it does"; slack in a schedule; teams of people),
# so including them produced nothing but false positives.
BRANDS = ['Microsoft', 'Facebook', 'WhatsApp', 'Gmail', 'iPhone', 'LinkedIn',
          'FedEx', 'PowerPoint', 'Photoshop', 'Dropbox', 'Salesforce']
PLACES = ['London', 'Paris', 'Berlin', 'Madrid', 'Rome', 'Cairo', 'Damascus',
          'Dubai', 'Tokyo', 'Beijing', 'Moscow', 'Istanbul', 'Delhi', 'Lagos',
          'Syria', 'Britain', 'England', 'France', 'Germany', 'America',
          'China', 'Japan', 'India', 'Egypt', 'Lebanon', 'Jordan', 'Turkey',
          'Europe', 'the UK', 'the US']


def gate_content(pkg, code, units):
    """No currency, no brand, no real place: these are what localise a book."""
    for U in units:
        blob = '\n'.join(strings(U))
        for s in CURRENCY_SYM:
            if s in blob:
                fail('%s %s u%02d: currency symbol %r' % (pkg, code, U['num'], s))
        m = CURRENCY_WORD.search(blob)
        if m:
            fail('%s %s u%02d: currency word "%s"' % (pkg, code, U['num'], m.group(0)))
        for b in BRANDS:
            if re.search(r'\b%s\b' % re.escape(b), blob):
                fail('%s %s u%02d: brand name "%s"' % (pkg, code, U['num'], b))
        for p in PLACES:
            if re.search(r'(?<![\w-])%s(?![\w-])' % re.escape(p), blob):
                fail('%s %s u%02d: real place "%s"' % (pkg, code, U['num'], p))


# ---------------------------------------------------------------- gate 2
def gate_shape(pkg, code, units, teach):
    """Every unit carries the full anatomy; every teacher file the full apparatus."""
    want = [('set', 8, 8), ('receptive', 10, 10), ('listening', 3, 3),
            ('reading', 3, 3), ('speaking', 3, 3), ('writing', 3, 3),
            ('cases', 3, 3), ('review', 5, 5), ('phrases', 4, 4),
            ('can_do', 5, 5), ('warm', 3, 3)]
    for U in units:
        for key, lo, hi in want:
            got = len(U.get(key, []))
            if not lo <= got <= hi:
                fail('%s %s u%02d: %s has %d, wants %d' % (pkg, code, U['num'], key, got, lo))
        for key in ('fluency', 'end_fig_steps', 'g_mnemonic', 'preview_task'):
            if not U.get(key):
                fail('%s %s u%02d: no %s' % (pkg, code, U['num'], key))
        for i, R in enumerate(U['review'], 1):
            if not R.get('fig') or not R.get('fig_cap'):
                fail('%s %s u%02d: review %d has no fig/fig_cap' % (pkg, code, U['num'], i))
    for T, U in zip(teach, units):
        n = U['num']
        if len(T['sample_answers']) < 16:
            fail('%s %s t%02d: %d sample answers, wants 16'
                 % (pkg, code, n, len(T['sample_answers'])))
        if len(T['pronunciation']) != 8:
            fail('%s %s t%02d: %d pronunciation notes, wants 8'
                 % (pkg, code, n, len(T['pronunciation'])))
        if len(T['case_notes']) != 3:
            fail('%s %s t%02d: %d case notes, wants 3' % (pkg, code, n, len(T['case_notes'])))
        if len(T['procedure']) != 9:
            fail('%s %s t%02d: %d procedure stages, wants 9'
                 % (pkg, code, n, len(T['procedure'])))


# ---------------------------------------------------------------- gate 3
def gate_cast(pkg, code, series, units):
    """Anybody who speaks in a book must be on that book's cast page."""
    allowed = set(getattr(series, 'CAST_LOOK', {}))
    bybook = getattr(series, 'CAST_BY_CODE', {}).get(code)
    onpage = set(n for n, _ in (bybook if bybook else series.CAST))
    used = collections.Counter()
    for U in units:
        for L in U['listening']:
            for n in L.get('speakers', []):
                used[n] += 1
            for who, _ in L.get('script', []):
                used[who] += 1
        for S in U['speaking']:
            for n in S.get('conv', []):
                used[n] += 1
        for C in U['cases']:
            for n in C.get('who', []):
                used[n] += 1
    # Scripts address people by first name ("Amal"), and somebody with a title
    # by surname ("Tanaka" for Ms Tanaka). Both are normal; only a name that
    # matches no cast member at all is a defect.
    parts = set()
    for a in allowed:
        parts.add(a)
        for w in a.split():
            if w not in ('Mr', 'Mrs', 'Ms', 'Dr'):
                parts.add(w)
    for n in sorted(used):
        if n not in parts:
            fail('%s %s: "%s" speaks %d times and is in no cast list'
                 % (pkg, code, n, used[n]))
        elif n in allowed and n not in onpage:
            warn('%s %s: "%s" speaks %d times but is not on this book\'s cast page'
                 % (pkg, code, n, used[n]))
    for n in sorted(onpage):
        if n not in used:
            note('%s %s: "%s" is on the cast page and never speaks' % (pkg, code, n))


# ---------------------------------------------------------------- gates 4-6
def norm(s):
    return re.sub(r'[^a-z ]', '', s.lower()).strip()


def gate_across(books):
    """Titles, core terms and grammar points across a whole package."""
    titles, terms, points, firstdef = {}, {}, {}, {}
    for (pkg, code), (series, units, teach) in books.items():
        for U in units:
            t = norm(U['title'])
            if t in titles:
                fail('duplicate unit title "%s": %s %s u%02d and %s %s u%02d'
                     % (U['title'], titles[t][0], titles[t][1], titles[t][2],
                        pkg, code, U['num']))
            else:
                titles[t] = (pkg, code, U['num'])
            for it in U['set']:
                k = (pkg, norm(it['term']))
                if k in terms:
                    p, c, n = terms[k]
                    if (c, n) == (code, U['num']):
                        pass
                    elif c == code and re.search(
                            r'\bin unit \d+\b', it['example'], re.I):
                        # A second sense of a word taught earlier in the same
                        # book is good practice, but only if the page says so.
                        # The convention is one clause in the example naming
                        # the earlier unit and the other meaning:
                        #   "In Unit 1 you met somebody; here you meet them
                        #    somewhere."
                        note('core term "%s" is a marked second sense: %s %s u%02d '
                             'after u%02d' % (it['term'], pkg, code, U['num'], n))
                    elif c == code:
                        # Twice as a core term in ONE book: one of the eighty
                        # term slots is spent twice and the glossary doubles.
                        # Both definitions are printed, because the two cases
                        # need different fixes: the same sense restated is a
                        # duplicate to replace, while a genuine second sense
                        # ("to meet" a person / "to meet" at a place) only
                        # needs marking as a second sense.
                        fail('core term "%s" taught twice in one book: %s %s u%02d and u%02d'
                             % (it['term'], pkg, code, n, U['num']))
                        fail('      u%02d: %s' % (n, firstdef[k]))
                        fail('      u%02d: %s' % (U['num'], it['definition']))
                    elif not it.get('recycle'):
                        # Across books this is ordinary re-meeting at a higher
                        # level; the defect is only that it is not marked.
                        warn('core term "%s" re-taught in %s %s u%02d (first in %s u%02d) '
                             'with an empty recycle field'
                             % (it['term'], pkg, code, U['num'], c, n))
                else:
                    terms[k] = (pkg, code, U['num'])
                    firstdef[k] = it['definition']
            g = (pkg, norm(U['g_point']))
            if g in points:
                p, c, n = points[g]
                warn('grammar point "%s" repeats in %s: %s u%02d and %s u%02d'
                     % (U['g_point'], pkg, c, n, code, U['num']))
            else:
                points[g] = (pkg, code, U['num'])


# ---------------------------------------------------------------- gate 7
def gate_chain(pkg, code, units):
    """recycles/prepares must join unit to unit and point out of unit 10."""
    for U in units:
        n = U['num']
        if not U.get('recycles'):
            fail('%s %s u%02d: no recycles' % (pkg, code, n))
        if not U.get('prepares'):
            fail('%s %s u%02d: no prepares' % (pkg, code, n))
            continue
        # Pairs 1 and 2 point forward to whichever later units pick the thread
        # up ("Unit 6 ... and Unit 8", "Book 2"), not strictly to n+1. Any
        # later unit, or a hand-forward to the next book, joins the chain.
        p = U['prepares'].lower()
        later = [m for m in re.findall(r'unit (\d+)', p) if int(m) > n]
        forward = 'book' in p or 'the next' in p
        if not later and not forward:
            fail('%s %s u%02d: prepares points at no later unit and no next book'
                 % (pkg, code, n))


# ---------------------------------------------------------------- gate 8
def gate_bands(pkg, code, series, units):
    """The level each unit declares must be the one the book is built at."""
    import gates2
    want = {'A21': 'A2.1', 'A22': 'A2.2', 'B11': 'B1.1', 'B12': 'B1.2'}[code]
    for U in units:
        if U['level'] != want:
            fail('%s %s u%02d: level "%s", book is %s'
                 % (pkg, code, U['num'], U['level'], want))
    kind = getattr(series, 'KIND', '?')
    seat = 'production' if kind in ('P', 'E') else 'reception'
    band = (gates2.BANDS_P if kind in ('P', 'E') else gates2.BANDS_S).get(want)
    note('%s %s: %s seat, mean sentence band %s' % (pkg, code, seat, band))


# ---------------------------------------------------------------- run
def main():
    books = {}
    for pkg, (title, codes) in PACKS.items():
        if ONLY and pkg != ONLY:
            continue
        for code in codes:
            if not os.path.isdir(os.path.join(HERE, pkg, 'units', code)):
                continue
            series, units, teach = load(pkg, code)
            books[(pkg, code)] = (series, units, teach)
            gate_content(pkg, code, units)
            gate_shape(pkg, code, units, teach)
            gate_cast(pkg, code, series, units)
            gate_chain(pkg, code, units)
            gate_bands(pkg, code, series, units)
    gate_across(books)

    print('=' * 72)
    print('SERIES QA — %d books, %d units' % (len(books), 10 * len(books)))
    print('=' * 72)
    for m in NOTES:
        print('  note  ' + m)
    for m in WARNS:
        print('  warn  ' + m)
    for m in FAILS:
        print('  FAIL  ' + m)
    print('-' * 72)
    print('  RESULT: %s   (%d failures, %d warnings)'
          % ('ALL SERIES CHECKS PASS' if not FAILS else 'FAILURES',
             len(FAILS), len(WARNS)))


main()
