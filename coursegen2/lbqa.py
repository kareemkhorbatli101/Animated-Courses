# -*- coding: utf-8 -*-
"""Series-level QA for the coursegen2 lines.

The per-unit suite (gates2, taudit, iconsurvey) checks one unit at a time
and cannot see across a book or across the books of a line. This checks
what only shows up when a whole line is read at once: a title or a core
term taught twice, a grammar point repeated as if it were new, a person
who speaks in a book but is not in its cast, a brand that slipped in, a
part whose size jumps about from unit to unit, a recycles/prepares chain
that does not join up, and a unit missing a structural part.

    python3 lbqa.py                 every line
    python3 lbqa.py life            one line   (life | dentist | pharmacy)
    python3 lbqa.py evl             one package

What is a defect depends on the line, so the policy sits in PACKS rather
than in the gates:

  * Everyday Life x Business Life was commissioned global and
    money-free: a currency or a real place name there is a defect,
    because it dates and localises the book.
  * The dentist and pharmacy lines were written Syria-context on
    purpose, with costs and places in them. Running the placeless rule
    over them would report ordinary, intended content as failures, so
    those gates are off for those lines.
  * No line may carry a brand, maker or product name. All six commit to
    that, so that gate runs everywhere.

Part sizes are NOT fixed by the engine (its one count rule is receptive
<= 14); each book settled its own shape. So the anatomy gate checks that
every part is PRESENT, and then that a book is internally consistent:
the size a part takes in nine units and not in the tenth is a defect a
reader notices, and is reported against the book's own modal shape
rather than against a number carried over from another line.
"""
import os, re, sys, importlib, collections

HERE = os.path.dirname(os.path.abspath(__file__))

# placeless: currency and real-place names are defects in this line.
PACKS = {
    'evl':   dict(line='life',     title='English for Everyday Life',
                  codes=['A21', 'A22', 'B11'], placeless=True),
    'biz':   dict(line='life',     title='English for Business Life',
                  codes=['A22', 'B11', 'B12'], placeless=True),
    'den2':  dict(line='dentist',  title='English for Dentists',
                  codes=['A21', 'A22'], placeless=False),
    'dens':  dict(line='dentist',  title='English for Dental Students',
                  codes=['A22', 'B11'], placeless=False),
    'phar2': dict(line='pharmacy', title='English for Pharmacists',
                  codes=['A21', 'A22'], placeless=False),
    'phars': dict(line='pharmacy', title='English for Pharmacy Students',
                  codes=['A22', 'B11'], placeless=False),
    # The banking line is Syria-context: money, places and figures ARE the
    # subject, so the placeless rule is off. It carries four rules of its own
    # instead, gated in gate_banking below.
    'bank':  dict(line='banking', title='English for Banking Professionals',
                  codes=['A22', 'B12', 'B22'], placeless=False),
    'bankst': dict(line='banking', title='English for Banking Students',
                   codes=['B11', 'B21', 'C11'], placeless=False),
}
LINES = ['life', 'dentist', 'pharmacy', 'banking']

ARG = sys.argv[1] if len(sys.argv) > 1 else None
if ARG is None:
    WANT = list(PACKS)
elif ARG in LINES:
    WANT = [p for p, c in PACKS.items() if c['line'] == ARG]
elif ARG in PACKS:
    WANT = [ARG]
else:
    sys.exit('unknown line or package %r (lines: %s; packages: %s)'
             % (ARG, ', '.join(LINES), ', '.join(sorted(PACKS))))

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
    """No brand anywhere; no currency or real place where the line is placeless."""
    placeless = PACKS[pkg]['placeless']
    for U in units:
        blob = '\n'.join(strings(U))
        for b in BRANDS:
            if re.search(r'\b%s\b' % re.escape(b), blob):
                fail('%s %s u%02d: brand name "%s"' % (pkg, code, U['num'], b))
        if not placeless:
            continue
        for s in CURRENCY_SYM:
            if s in blob:
                fail('%s %s u%02d: currency symbol %r' % (pkg, code, U['num'], s))
        m = CURRENCY_WORD.search(blob)
        if m:
            fail('%s %s u%02d: currency word "%s"' % (pkg, code, U['num'], m.group(0)))
        for p in PLACES:
            if re.search(r'(?<![\w-])%s(?![\w-])' % re.escape(p), blob):
                fail('%s %s u%02d: real place "%s"' % (pkg, code, U['num'], p))


# ---------------------------------------------------------------- gate 2
# Parts every unit must carry. The engine fixes no size but one ceiling,
# so presence is the hard rule and the size rule is consistency.
PARTS = ['set', 'receptive', 'listening', 'reading', 'speaking', 'writing',
         'cases', 'review', 'phrases', 'can_do', 'warm']
TEACHER_PARTS = ['sample_answers', 'pronunciation', 'case_notes', 'procedure']
RECEPTIVE_MAX = 14          # gates2's own ceiling


def consistency(pkg, code, label, sizes):
    """Report a part against the book's OWN modal shape.

    No part size is fixed by the engine; each book settled its own, so a
    number carried over from another line is not evidence of anything.
    What a reader notices is a part that is one size in nine units and
    another in the tenth, and that is what this reports.
    """
    counts = collections.Counter(s for _, s in sizes)
    mode = counts.most_common(1)[0][0]
    odd = [(n, s) for n, s in sizes if s != mode]
    if not odd:
        return
    if len(odd) <= 3:
        warn('%s %s: %s is %d in %d of 10 units but %s'
             % (pkg, code, label, mode, 10 - len(odd),
                ', '.join('%d in u%02d' % (s, n) for n, s in odd)))
    else:
        note('%s %s: %s varies across the book (%s)'
             % (pkg, code, label,
                ', '.join('%d unit%s at %d' % (c, '' if c == 1 else 's', v)
                          for v, c in sorted(counts.items()))))


def gate_shape(pkg, code, units, teach):
    """Every unit carries the full anatomy; every teacher file the full apparatus."""
    for U in units:
        for key in PARTS:
            if not U.get(key):
                fail('%s %s u%02d: no %s at all' % (pkg, code, U['num'], key))
        for key in ('fluency', 'end_fig_steps', 'g_mnemonic', 'preview_task'):
            if not U.get(key):
                fail('%s %s u%02d: no %s' % (pkg, code, U['num'], key))
        if len(U.get('receptive', [])) > RECEPTIVE_MAX:
            fail('%s %s u%02d: receptive is %d items, engine ceiling is %d'
                 % (pkg, code, U['num'], len(U['receptive']), RECEPTIVE_MAX))
        for i, R in enumerate(U['review'], 1):
            if not R.get('fig') or not R.get('fig_cap'):
                fail('%s %s u%02d: review %d has no fig/fig_cap' % (pkg, code, U['num'], i))
    for T, U in zip(teach, units):
        for key in TEACHER_PARTS:
            if not T.get(key):
                fail('%s %s t%02d: no %s at all' % (pkg, code, U['num'], key))
        # The lesson plan must actually schedule Part 9. 71 of the 140 units
        # printed "8 . Writing" then "10 . Review": the cases and their
        # teacher notes were all present, so taudit and the count-based
        # anatomy check both passed, while the stage that runs the cases was
        # missing and the numbering jump was visible on the page. Counting
        # stages could never catch it -- the broken files had 9 stages, which
        # is exactly what the correct Life/Business files have.
        titles = [st for st, _ in T['procedure']]
        if not any(re.search(r'case', st, re.I) for st in titles):
            fail('%s %s t%02d: the procedure has no stage for Part 9\'s cases'
                 % (pkg, code, U['num']))
        nums = [int(m.group(1)) for st in titles
                for m in [re.match(r'\s*(\d+)', st)] if m]
        if nums and nums != list(range(1, len(nums) + 1)):
            fail('%s %s t%02d: procedure stages are numbered %s, not 1..%d'
                 % (pkg, code, U['num'], nums, len(nums)))
    for key in PARTS:
        consistency(pkg, code, key, [(U['num'], len(U.get(key, []))) for U in units])
    for key in TEACHER_PARTS:
        consistency(pkg, code, 'teacher ' + key.replace('_', ' '),
                    [(U['num'], len(T.get(key, []))) for T, U in zip(teach, units)])


# ---------------------------------------------------------------- gate 3
TITLES = ('Mr', 'Mrs', 'Ms', 'Miss', 'Dr', 'Prof')
# A speaker label that names a job rather than a person. Normal in the
# clinical lines, where the patient in the chair or the voice on the
# telephone is deliberately not a cast member.
ROLES = set('patient caller visitor locum customer prescriber receptionist student nurse parent mother father daughter son technician assistant driver doctor pharmacist dentist hygienist supervisor lecturer manager voice speaker narrator colleague neighbour stranger clerk porter courier'.split())
# An organisation that speaks: a wholesaler or a surgery on the telephone.
ORG_SUFFIX = ('Wholesale', 'Wholesalers', 'Surgery', 'Practice', 'Pharmacy',
              'Clinic', 'Laboratory', 'Lab', 'Ltd', 'Trading', 'Supplies',
              'Hospital', 'Centre', 'Store', 'Depot', 'Works')


def variants(names):
    """Every way a cast member is addressed in a script.

    Their full name, first name and surname, and -- only for a cast
    member who carries a title -- that title with either name. The title
    is NOT attached to an untitled cast member: den2's cast has "Nadia
    Haddad" the dentist, while "Mrs Haddad" in A22 is a patient
    telephoning to cancel. Generating "Mrs Haddad" from "Nadia Haddad"
    would silently merge two different people.
    """
    out = set()
    for a in names:
        out.add(a)
        ws = a.split()
        titled = bool(ws) and ws[0] in TITLES
        for w in ws:
            if w not in TITLES:
                out.add(w)
        if titled and len(ws) > 2:
            out.add('%s %s' % (ws[0], ws[-1]))
            out.add('%s %s' % (ws[0], ws[1]))
    return out


def strip_title(name):
    ws = name.split()
    return ' '.join(ws[1:]) if ws and ws[0] in TITLES else name


def is_role(label):
    """A job label, not a person: "Patient", "a visitor", "the patient's son"."""
    low = label.lower()
    if label[:1].islower() or low.startswith(('a ', 'an ', 'the ')):
        return True
    return all(w.strip(".,'" + u"\u2019" + "s") in ROLES or w in ('the', 'of', 'a')
               for w in low.split())


def gate_cast(pkg, code, series, units, line_casts):
    """Anybody who speaks must be placeable: cast member, guest, role or firm."""
    allowed = set(getattr(series, 'CAST_LOOK', {}))
    bybook = getattr(series, 'CAST_BY_CODE', {}).get(code)
    onpage = set(n for n, _ in (bybook if bybook else series.CAST))
    used, span = collections.Counter(), collections.defaultdict(set)
    for U in units:
        def add(w, _n=U['num']):
            used[w] += 1
            span[w].add(_n)
        for L in U['listening']:
            for n in L.get('speakers', []):
                add(n)
            for who, _ in L.get('script', []):
                add(who)
        for S in U['speaking']:
            for n in S.get('conv', []):
                add(n)
        for C in U['cases']:
            for n in C.get('who', []):
                add(n)
    # One person often appears under several labels: "Osei" and "Mrs Osei",
    # "Tarek" and "Tarek Aziz". Counted separately they each look like a
    # one-off, and a recurring character is missed. Fold the labels of one
    # person together before judging how far they reach.
    canon = {}
    for w in used:
        canon[w] = strip_title(w)
    multi = set(v for v in canon.values() if ' ' in v)
    for w, c in list(canon.items()):
        if ' ' in c or w != c:
            # Only an UNTITLED bare name folds into a full name. "Tarek" is
            # Tarek Aziz; "Mrs Haddad" is NOT Nadia Haddad -- she is a patient
            # telephoning to cancel, and merging on the surname across a title
            # would silently make them one person. A titled label that really
            # is a cast member ("Dr Nilsen" for Dr Petra Nilsen) still
            # resolves, through variants(), without being merged here.
            continue
        hits = [m for m in multi
                if m.split()[0] == c or m.split()[-1] == c]
        if len(hits) == 1:
            canon[w] = hits[0]
    people = collections.defaultdict(lambda: [0, set(), set()])
    for w, c in canon.items():
        p = people[c]
        p[0] += used[w]
        p[1] |= span[w]
        p[2].add(w)

    known = variants(allowed)
    fullnames = set(allowed)
    # Organisations: anything carrying a firm's suffix, plus the bare first
    # word of one ("Castlegate" for "Castlegate Wholesale").
    orgs = set(w for w in used if w.split()[-1] in ORG_SUFFIX)
    orgs |= set(w for w in used
                if any(o != w and o.startswith(w + ' ') for o in orgs))
    # A cast member of ANOTHER package in the same line. This is the defect
    # that peopled Business Life B1.2 with the Everyday Life cast.
    elsewhere = {}
    for opkg, onames in line_casts.items():
        if opkg == pkg:
            continue
        for nm in variants(onames):
            elsewhere.setdefault(nm, opkg)
    for n in sorted(people):
        lines_, units_, labels = people[n]
        where = 'u' + ', u'.join('%02d' % u for u in sorted(units_))
        shown = n if len(labels) == 1 else '%s (as %s)' % (
            n, ', '.join(sorted(labels)))
        if any(l in known or strip_title(l) in fullnames for l in labels):
            if n in allowed and n not in onpage:
                note('%s %s: "%s" has a defined look and speaks %d times but '
                     'is not on this book\'s cast page (recurring guest)'
                     % (pkg, code, n, lines_))
        elif any(l in orgs for l in labels):
            note('%s %s: "%s" speaks %d times as an organisation (%s)'
                 % (pkg, code, shown, lines_, where))
        elif is_role(n):
            note('%s %s: "%s" speaks %d times as a role, not a named person (%s)'
                 % (pkg, code, shown, lines_, where))
        elif any(l in elsewhere for l in labels):
            # A character crossing between the two books of a pair is good
            # design -- the student on placement in the pharmacy, the
            # pharmacist visiting the teaching dispensary -- so this is not
            # the wholesale wrong-cast defect. What it costs is consistency:
            # with no CAST_LOOK entry in the RECEIVING package, _who falls
            # back to an empty look, so the same person is drawn one way in
            # their own book and as a default figure in their sibling's. One
            # copied look entry fixes it; no content changes.
            src = next(elsewhere[l] for l in sorted(labels) if l in elsewhere)
            warn('%s %s: "%s" crosses over from %s (%d lines, %s) with no '
                 'CAST_LOOK entry here, so is drawn with the default '
                 'appearance instead of their own'
                 % (pkg, code, shown, src, lines_, where))
        elif len(units_) >= 3:
            warn('%s %s: "%s" is a named person across %d units (%s) with no '
                 'CAST_LOOK entry, so is drawn with the default appearance'
                 % (pkg, code, shown, len(units_), where))
        else:
            note('%s %s: one-off guest "%s", %d lines in %s, drawn with the '
                 'default appearance' % (pkg, code, shown, lines_, where))
    for n in sorted(onpage):
        if n not in used:
            note('%s %s: "%s" is on the cast page and never speaks' % (pkg, code, n))


# ---------------------------------------------------------------- gates 4-6
def norm(s):
    return re.sub(r'[^a-z ]', '', s.lower()).strip()


SECOND_SENSE = re.compile(r'\bin unit \d+\b', re.I)


def gate_across(books):
    """Titles, core terms and grammar points across a line."""
    titles, terms, points, firstdef = {}, {}, {}, {}
    for (pkg, code), (series, units, teach) in books.items():
        line = PACKS[pkg]['line']
        for U in units:
            # A title is compared within a line: the two books of a pair are
            # read side by side, so a shared title there is a collision. Two
            # different lines sharing one is not.
            t = (line, norm(U['title']))
            if t in titles:
                fail('duplicate unit title "%s" in the %s line: %s %s u%02d and %s %s u%02d'
                     % (U['title'], line, titles[t][0], titles[t][1], titles[t][2],
                        pkg, code, U['num']))
            else:
                titles[t] = (pkg, code, U['num'])
            for it in U['set']:
                k = (pkg, norm(it['term']))
                if k in terms:
                    p, c, n = terms[k]
                    if (c, n) == (code, U['num']):
                        pass
                    elif c == code and SECOND_SENSE.search(
                            it['example'] + ' ' + it['definition']):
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
                    elif SECOND_SENSE.search(
                            it['example'] + ' ' + it['definition']):
                        note('core term "%s" re-met across books and marked: %s %s u%02d '
                             '(first in %s u%02d)' % (it['term'], pkg, code, U['num'], c, n))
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
        # A unit points forward to whichever later units pick the thread up
        # ("Unit 6 ... and Unit 8", "Book 2"), not strictly to n+1. Any later
        # unit, or a hand-forward to the next book, joins the chain.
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
    # Every code the three lines use, not only the first four: the banking
    # line runs to C1.2 and this map stopped at B1.2, so the line QA died
    # on a KeyError the moment a B2.1 book existed.
    want = {'A11': 'A1.1', 'A12': 'A1.2', 'A21': 'A2.1', 'A22': 'A2.2',
            'B11': 'B1.1', 'B12': 'B1.2', 'B21': 'B2.1', 'B22': 'B2.2',
            'C11': 'C1.1', 'C12': 'C1.2'}[code]
    for U in units:
        if U['level'] != want:
            fail('%s %s u%02d: level "%s", book is %s'
                 % (pkg, code, U['num'], U['level'], want))
    kind = getattr(series, 'KIND', '?')
    seat = 'production' if kind in ('P', 'E') else 'reception'
    band = (gates2.BANDS_P if kind in ('P', 'E') else gates2.BANDS_S).get(want)
    note('%s %s: %s seat, mean sentence band %s' % (pkg, code, seat, band))


# ---------------------------------------------------------------- gate 9
# The banking line's own four rules. These are content rules from its plan,
# and a convention worth holding is a convention worth gating.

# Real institutions and schemes. A teaching book that names one dates
# itself and borrows somebody's trademark.
BANK_NAMES = [
    'Commercial Bank of Syria', 'Banque Bemo', 'Bemo', 'Byblos', 'QNB',
    'Qatar National Bank', 'Fransabank', 'Arab Bank', 'Cham Bank',
    'Al Baraka', 'Baraka', 'Syria International Islamic',
    'Bank of Syria and Overseas', 'Syriatel', 'MTN Cash', 'Sham Cash',
    'Paymera', 'Visa', 'Mastercard', 'MoneyGram', 'Western Union',
    'SWIFT', 'Oliver Wyman',
]
# A rate dates a book within days: an interest rate, an inflation figure, a
# commission priced per annum. A bare percentage does not — a shareholding
# ("an 80% shareholder") and the trend language a whole unit is built on
# ("turnover increased by 11%") are facts about a case, not prices, and
# banning them would cost the book its arithmetic. So the rule names the
# money-rate words rather than the per-cent sign.
# What dates a book is a priced rate: a rate word with a figure beside it.
# The word alone teaches a concept ("the lending rate", "the smaller of the
# two interest rates") and ages no faster than banking itself.
RATE_WORD = re.compile(
    r'\b(?:interest|inflation|commission|yield|coupon|lending|deposit'
    r'|discount|exchange|tax|base|policy)\s+rates?\b'
    r'|\bper\s+annum\b|\bAPR\b', re.I)
PCT_FIG = re.compile(r'\d+(?:[.,]\d+)?\s*(?:%|per\s*cent)', re.I)


def rate_hit(blob):
    """A rate word with a figure within sixty characters of it, or None."""
    for m in RATE_WORD.finditer(blob):
        window = blob[max(0, m.start() - 60):m.end() + 60]
        fig = PCT_FIG.search(window)
        if fig:
            return '%s / %s' % (m.group(0), fig.group(0))
    return None
# An identifier in a live format invites somebody to try it.
IBAN_RE = re.compile(r'\b[A-Z]{2}\d{2}[A-Z0-9]{10,}\b')
BIC_RE = re.compile(r'\b[A-Z]{6}[A-Z0-9]{2}([A-Z0-9]{3})?\b')
# An account or card number is written on one line, as twelve or more
# digits in groups separated by at most one space or hyphen. A run that
# crosses a newline, or that is spaced out like a column of figures, is
# a table of its own and not an identifier.
LONGNUM_RE = re.compile(r'\b\d(?:[ \t-]?\d){11,}\b')
# Language that would make a case resolve by getting round a control rather
# than by escalating it. Where it appears decides how hard the finding is:
# in prescriptive content (a case, a model answer, a checklist, a phrase
# bank) the book is telling a learner what to do, and that is a failure. In
# a reading or a listening the book may have to describe the behaviour in
# order to argue against it — B1.2 readings do exactly that — so there it is
# a warning for a human to read.
PRESCRIPTIVE = ('can_do', 'cases', 'speaking', 'writing', 'review',
                'fluency', 'phrases', 'end_fig_steps', 'g_rule',
                'g_mnemonic', 'g_tasks', 'vocab_tasks', 'set')
EVASION = [
    'avoid the check', 'avoid the control', 'split the transfer',
    'split the payment', 'under the limit', 'below the limit so',
    'without reporting', 'do not report it', 'not report it',
    'work around', 'get around the', 'bypass', 'go round the rule',
    'keep it off the', 'leave it off the record', 'do not write it down',
]
ESCALATION = ['escalate', 'compliance', 'the officer', 'supervisor',
              'report it', 'pass it on', 'refer', 'written down', 'record']


def gate_banking(pkg, code, units, teach):
    """The banking line's own rules: institutions, rates, identifiers, evasion."""
    for U in units:
        n = U['num']
        blob = '\n'.join(strings(U))
        for b in BANK_NAMES:
            if re.search(r'\b%s\b' % re.escape(b), blob, re.I):
                fail('%s %s u%02d: names the real institution or scheme "%s"'
                     % (pkg, code, n, b))
        m = rate_hit(blob)
        if m:
            fail('%s %s u%02d: carries a priced rate ("%s"), which dates the '
                 'book'
                 % (pkg, code, n, m.group(0).strip()))
        for rx, what in ((IBAN_RE, 'an IBAN-shaped identifier'),
                         (LONGNUM_RE, 'a long digit run that reads as an account or card number')):
            m = rx.search(blob)
            if m:
                fail('%s %s u%02d: %s (%r)' % (pkg, code, n, what, m.group(0)[:24]))
        told = '\n'.join(strings({k: U[k] for k in PRESCRIPTIVE
                                  if k in U})).lower()
        rest = blob.lower()
        for phrase in EVASION:
            if phrase in told:
                fail('%s %s u%02d: evasion language "%s" in what the book '
                     'tells a learner to do - a case must resolve by '
                     'escalating, never by getting round a control'
                     % (pkg, code, n, phrase))
            elif phrase in rest:
                warn('%s %s u%02d: evasion language "%s" in a reading or '
                     'listening - check the passage argues against it'
                     % (pkg, code, n, phrase))
        # A case that raises a doubt should visibly route it. Reported as a
        # note, not a failure: the words vary, and a human reads it.
        for i, C in enumerate(U['cases'], 1):
            ctext = ' '.join(strings(C)).lower()
            raises = any(w in ctext for w in ('suspicious', 'suspicion', 'doubt',
                                              'unclear', 'will not say',
                                              'refuses to say', 'concern'))
            if raises and not any(w in ctext for w in ESCALATION):
                note('%s %s u%02d case %d raises a doubt without naming where '
                     'it goes - check it routes' % (pkg, code, n, i))


# ---------------------------------------------------------------- run
def main():
    books, line_casts = {}, collections.defaultdict(dict)
    for pkg in [p for p in PACKS if p in WANT]:
        for code in PACKS[pkg]['codes']:
            d = os.path.join(HERE, pkg, 'units', code)
            if not all(os.path.isfile(os.path.join(d, '%s%02d.py' % (k, i)))
                       for k in ('u', 't') for i in range(1, 11)):
                continue      # a book still being written: not yet a series.
                              # Teacher files count: a series QA that reads
                              # half an apparatus reports noise.
            books[(pkg, code)] = load(pkg, code)
    # Cast names per package, grouped by line, so a speaker can be traced to
    # the sibling book they actually belong to.
    for (pkg, code), (series, _, _) in books.items():
        line_casts[PACKS[pkg]['line']][pkg] = set(getattr(series, 'CAST_LOOK', {}))
    for (pkg, code), (series, units, teach) in books.items():
        gate_content(pkg, code, units)
        gate_shape(pkg, code, units, teach)
        gate_cast(pkg, code, series, units, line_casts[PACKS[pkg]['line']])
        gate_chain(pkg, code, units)
        gate_bands(pkg, code, series, units)
        if PACKS[pkg]['line'] == 'banking':
            gate_banking(pkg, code, units, teach)
    gate_across(books)

    lines = sorted(set(PACKS[p]['line'] for p, _ in books))
    print('=' * 72)
    print('SERIES QA — %d books, %d units, %s line%s: %s'
          % (len(books), 10 * len(books), len(lines), '' if len(lines) == 1 else 's',
             ', '.join(lines)))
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
