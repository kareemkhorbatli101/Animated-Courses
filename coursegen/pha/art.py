# -*- coding: utf-8 -*-
"""Illustration engine for the EPS design system: SVG primitives, figures, people."""
import io, os, math
import cairosvg

W      = 3000
BAND   = 212
BORDER = '#5A5A5A'
BG     = '#F7FAFD'
STRIP  = '#E9F0F7'
NAVY   = '#1F3864'
TEAL   = '#009688'
BLUE   = '#1A5FB4'
LEVEL_ACCENT = {'A2': '#0B4F6C', 'B1': '#14532D', 'B2': '#7B2D26', 'C1': '#1C3661'}
ACCENT = '#14532D'


def set_accent(level):
    global ACCENT
    ACCENT = LEVEL_ACCENT.get(level, '#14532D')
ORANGE = '#D98324'
RED    = '#B3261E'
GREEN  = '#2E7D32'
INK    = '#26303B'
MUTE   = '#5A6672'
FONT   = 'DejaVu Sans'

SKINS = {'blue': '#E8C49A', 'teal': '#D9A066', 'purple': '#F2D9C0',
         'green': '#7A4A28', 'orange': '#F2D7BC', 'grey': '#C68A5E'}
HAIRS = {'blue': '#4A3420', 'teal': '#2B2B2B', 'purple': '#171013',
         'green': '#171311', 'orange': '#4A3A2A', 'grey': '#3A2A1E'}
SHIRTS = {'blue': '#3C6E9F', 'teal': '#4E8D7C', 'purple': '#6C5B8E',
          'green': '#4F7A4A', 'orange': '#C77C3C', 'grey': '#7A8691'}
# Six shirts gave six faces, and a cast of eight had to share two of them.
# The shirt key is the whole identity -- skin and hair colour are looked up
# from it -- so two more keys are two more people.
SKINS.update({'navy': '#B5703F', 'rust': '#EBD3B6'})
HAIRS.update({'navy': '#20160F', 'rust': '#6B4423'})
SHIRTS.update({'navy': '#2C3E66', 'rust': '#9C4A33'})


def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def _shade(hexcol, f=0.80):
    h = hexcol.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return '#%02X%02X%02X' % (int(r * f), int(g * f), int(b * f))


# ---------------------------------------------------------------- primitives
def rect(x, y, w, h, fill, stroke=None, sw=3, rx=0):
    s = ' stroke="%s" stroke-width="%d"' % (stroke, sw) if stroke else ''
    r = ' rx="%d"' % rx if rx else ''
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"%s%s/>' % (x, y, w, h, fill, s, r)


def circ(cx, cy, r, fill, stroke=None, sw=3):
    s = ' stroke="%s" stroke-width="%d"' % (stroke, sw) if stroke else ''
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"%s/>' % (cx, cy, r, fill, s)


def line(x1, y1, x2, y2, col, sw=4, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%d" '
            'stroke-linecap="round"%s/>' % (x1, y1, x2, y2, col, sw, d))


def path(d, fill='none', stroke=None, sw=4):
    s = ' stroke="%s" stroke-width="%d" stroke-linejoin="round" stroke-linecap="round"' % (stroke, sw) if stroke else ''
    return '<path d="%s" fill="%s"%s/>' % (d, fill, s)


def t(x, y, s, size=56, fill=INK, bold=False, anchor='middle', italic=False, ls=None):
    a = ''
    if bold:   a += ' font-weight="bold"'
    if italic: a += ' font-style="italic"'
    if ls is not None: a += ' letter-spacing="%s"' % ls
    return ('<text x="%.1f" y="%.1f" text-anchor="%s" font-family="%s" font-size="%d" '
            'fill="%s"%s>%s</text>' % (x, y, anchor, FONT, size, fill, a, esc(s)))


# --- text metrics ---------------------------------------------------------
# DejaVu Sans advance widths, as a fraction of the font size. Measured once
# with PIL against the shipped font and kept here so figure code can size a
# box to its text without loading the font on every call.
_NARROW = set(" .,:;'!|il-\u00b7")
_WIDE = set("MWmw@")


_FCACHE = {}


def _font(size, bold):
    key = (int(size), bool(bold))
    if key not in _FCACHE:
        try:
            from PIL import ImageFont
            path = ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold
                    else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
            _FCACHE[key] = ImageFont.truetype(path, int(size))
        except Exception:
            _FCACHE[key] = None
    return _FCACHE[key]


def text_w(s, size, bold=False):
    """Rendered width of s at this font size, in SVG units.

    Uses the real DejaVu metrics when PIL can load the font, so a box sized
    from this value cannot be narrower than the text it must hold; falls back
    to a deliberately generous estimate if the font is unavailable.
    """
    f = _font(size, bold)
    if f is not None:
        return f.getlength(s)
    u = 0.0
    for ch in s:
        if ch in _NARROW:
            u += 0.30
        elif ch in _WIDE:
            u += 0.88
        elif ch.isupper() or ch.isdigit():
            u += 0.67
        else:
            u += 0.58
    if bold:
        u *= 1.045
    return u * size


def wrap(s, n):
    words, out, cur = s.split(), [], ''
    for w in words:
        if len(cur) + len(w) + 1 <= n:
            cur = (cur + ' ' + w).strip()
        else:
            out.append(cur); cur = w
    if cur: out.append(cur)
    return out


# ---------------------------------------------------------------- people
def avatar(cx, cy, scale=1.0, shirt='blue', hair='short', prop=None):
    """A seated/standing figure, head to waist. cy is the chin line."""
    S = scale
    skin = SKINS.get(shirt, '#E8C49A'); skin_d = _shade(skin)
    hr = HAIRS.get(shirt, '#2B2B2B'); sh = SHIRTS.get(shirt, '#3C6E9F')
    o = []
    # body
    o.append(path('M %.1f %.1f a %.1f %.1f 0 0 1 %.1f 0 L %.1f %.1f L %.1f %.1f Z'
                  % (cx - 130 * S, cy + 250 * S, 130 * S, 150 * S, 260 * S,
                     cx + 130 * S, cy + 400 * S, cx - 130 * S, cy + 400 * S), fill=sh))
    o.append(path('M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z'
                  % (cx - 22 * S, cy + 245 * S, cx + 22 * S, cy + 245 * S,
                     cx + 34 * S, cy + 340 * S, cx - 34 * S, cy + 340 * S), fill='#EEF2F5'))
    # head
    o.append(circ(cx, cy + 95 * S, 115 * S, skin))
    o.append(path('M %.1f %.1f a %.1f %.1f 0 0 1 %.1f 0 Z'
                  % (cx - 118 * S, cy + 80 * S, 118 * S, 110 * S, 236 * S), fill=hr))
    if hair == 'long':
        o.append(path('M %.1f %.1f q %.1f %.1f %.1f %.1f L %.1f %.1f q %.1f %.1f %.1f %.1f Z'
                      % (cx - 118 * S, cy + 70 * S, 0, 150 * S, -14 * S, 185 * S,
                         cx - 70 * S, cy + 215 * S, 20 * S, -70 * S, 12 * S, -150 * S), fill=hr))
        o.append(path('M %.1f %.1f q %.1f %.1f %.1f %.1f L %.1f %.1f q %.1f %.1f %.1f %.1f Z'
                      % (cx + 118 * S, cy + 70 * S, 0, 150 * S, 14 * S, 185 * S,
                         cx + 70 * S, cy + 215 * S, -20 * S, -70 * S, -12 * S, -150 * S), fill=hr))
    # face
    for dx in (-42, 42):
        o.append(circ(cx + dx * S, cy + 82 * S, 11 * S, '#1A1A1A'))
        o.append(path('M %.1f %.1f q %.1f %.1f %.1f %.1f' % (cx + (dx - 26) * S, cy + 46 * S,
                      26 * S, -18 * S, 52 * S, 0), stroke='#3A2A1E', sw=int(7 * S) or 1))
    o.append(path('M %.1f %.1f q %.1f %.1f %.1f %.1f' % (cx - 34 * S, cy + 140 * S,
                  34 * S, 30 * S, 68 * S, 0), stroke=skin_d, sw=int(8 * S) or 1))
    return ''.join(o)


def desk(x, y, w, h, top='#C9A227', body='#B8860B'):
    return rect(x, y, w, 26, top) + rect(x, y + 26, w, h - 26, body)


# ---------------------------------------------------------------- frame
def frame(height, title=None, bandcol=None, bg=BG):
    bandcol = bandcol or ACCENT
    o = [rect(0, 0, W, height, bg, stroke=BORDER, sw=4)]
    if title:
        o.append(rect(0, 0, W, BAND, bandcol))
        size = 84
        while text_w(title, size, bold=True) > W - 160 and size > 40:
            size -= 2
        o.append(t(W / 2, BAND * 0.68, title, size, '#FFFFFF', bold=True))
    return ''.join(o)


def svg(height, inner):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
            % (W, height, W, height)) + inner + '</svg>'


def render(inner, height, out_png):
    cairosvg.svg2png(bytestring=svg(height, inner).encode('utf-8'),
                     write_to=out_png, output_width=W, output_height=height)
    return out_png


# ---------------------------------------------------------------- settings
# Furniture for a hero panel. Before this, every hero in every book stood
# behind the same yellow desk slab: a mission gate, a street, a press
# conference and a ward were all furnished as one office. scene() returns the
# pieces of a setting in two layers -- back goes behind the people, front in
# front of them -- so a scene can enclose the cast instead of sitting under it.
SCENE_WALL  = '#E6EEF6'
SCENE_FLOOR = '#D6E2ED'
SCENE_SKY   = '#DCEAF5'
PROP        = '#BCCBDA'
PROP_D      = '#93A7BA'
PROP_L      = '#D5E0EA'
GLASS       = '#CFE4F0'
WOOD        = '#C9A227'
WOOD_D      = '#B8860B'


def _room(floor, height, wall=SCENE_WALL, flr=SCENE_FLOOR):
    """Back wall meeting a floor. Inset by 8 so the panel border survives."""
    return (rect(8, BAND, W - 16, floor - BAND, wall)
            + rect(8, floor, W - 16, height - floor - 8, flr)
            + line(8, floor, W - 8, floor, PROP_D, 5))


def _ell(cx, cy, rx, ry, fill, stroke=None, sw=4):
    s = ' stroke="%s" stroke-width="%d"' % (stroke, sw) if stroke else ''
    return ('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"%s/>'
            % (cx, cy, rx, ry, fill, s))


_BLOCKS = ((150, .55), (110, .85), (180, .40), (130, .70),
           (100, .95), (170, .50), (120, .75), (160, .62))


def _skyline(x, y, w, h):
    """Muted roofline: what is seen through a window or down a street.

    Cycles until the width is filled -- the first version ran out of blocks
    half way across a 2700-wide street and left the rest of it empty sky.
    """
    o, cx, k = [], x, 0
    while cx < x + w:
        bw, bh = _BLOCKS[k % len(_BLOCKS)]
        bw = min(bw, x + w - cx)
        o.append(rect(cx, y + h - h * bh, bw, h * bh, PROP if k % 2 else PROP_D))
        cx += bw + 16; k += 1
    return ''.join(o)


def _pane(cx, cy, w, h, cols=2, rows=2, view=True):
    """A window. The view goes inside the glass, under the bars, not over it."""
    o = [rect(cx - w / 2, cy - h / 2, w, h, GLASS)]
    if view:
        o.append(_skyline(cx - w / 2 + 14, cy - h / 2 + 14, w - 28, h - 28))
    for k in range(1, cols):
        o.append(line(cx - w / 2 + k * w / cols, cy - h / 2,
                      cx - w / 2 + k * w / cols, cy + h / 2, PROP_L, 10))
    for k in range(1, rows):
        o.append(line(cx - w / 2, cy - h / 2 + k * h / rows,
                      cx + w / 2, cy - h / 2 + k * h / rows, PROP_L, 10))
    o.append(rect(cx - w / 2, cy - h / 2, w, h, 'none', stroke=PROP_D, sw=9, rx=4))
    return ''.join(o)


def _table(x, y, w, h, top=WOOD, body=WOOD_D, apron=46):
    """A top, an apron and two legs -- furniture, not a slab.

    The first cut filled the whole floor with one solid colour, so a desk read
    as a wall of gold across the bottom third of the picture.
    """
    o = [rect(x, y, w, 30, top, rx=6), rect(x, y + 30, w, apron, body)]
    for lx in (x + 80, x + w - 140):
        o.append(rect(lx, y + 30 + apron, 60, max(0, h - 30 - apron), body))
    return ''.join(o)


def _cyl(cx, top, bot, r, col=PROP, cap=PROP_L):
    return (rect(cx - r, top, 2 * r, bot - top, col)
            + _ell(cx, bot, r, r * 0.26, _shade(col, 0.9))
            + _ell(cx, top, r, r * 0.26, cap))


def scene(kind, floor=880, height=1180):
    """(back, front) for a named setting. Unknown names give a plain office."""
    b, f = [], []
    base = height - 8          # inside of the bottom border
    sky = SCENE_SKY

    if kind == 'doorway':
        b.append(_room(floor, height))
        dx, dw, dtop = W / 2, 620, 300
        dh = floor - dtop
        # The plaque goes on the door itself. Above the frame or out on the
        # wall it lands behind the caption plate, and the wall to either side
        # is where the cast stands.
        leaf = '#7E93A8'
        b.append(rect(dx - dw / 2 - 28, dtop - 28, dw + 56, dh + 28, PROP_D, rx=8))
        b.append(rect(dx - dw / 2, dtop, dw, dh, PROP_L))
        b.append(rect(dx - dw / 2 + 16, dtop + 16, dw / 2 - 26, dh - 32, leaf, rx=6))
        b.append(rect(dx + 10, dtop + 16, dw / 2 - 26, dh - 32, leaf, rx=6))
        b.append(rect(dx - 150, dtop + 190, 300, 96, ACCENT, rx=8))
        b.append(rect(dx - 114, dtop + 226, 228, 22, _shade(ACCENT, 1.6), rx=6))
        b.append(circ(dx - 46, dtop + dh * 0.55, 17, PROP_L))
        b.append(circ(dx + 46, dtop + dh * 0.55, 17, PROP_L))
        f.append(rect(8, floor, W - 16, 26, PROP))
        f.append(rect(dx - 430, floor + 40, 860, 80, PROP_D, rx=14))

    elif kind == 'counter':
        b.append(_room(floor, height))
        b.append(rect(2140, 300, 760, 320, PROP_L, stroke=PROP_D, sw=6, rx=8))
        for k in range(3):
            b.append(line(2140, 386 + k * 78, 2900, 386 + k * 78, PROP_D, 6))
            for j in range(4):
                b.append(rect(2180 + j * 184, 322 + k * 78, 124, 52, SCENE_WALL, rx=4))
        b.append(_pane(560, 470, 560, 340))
        for x0, x1 in ((200, 1010), (1990, 2800)):
            f.append(rect(x0, 700, x1 - x0, 200, GLASS, stroke=PROP_D, sw=7, rx=6))
        f.append(rect(180, 900, W - 360, 36, PROP_L, rx=6))
        f.append(rect(180, 936, W - 360, 198, PROP))
        for x in range(480, 2700, 300):
            f.append(line(x, 950, x, 1120, PROP_L, 6))
        f.append(rect(220, 1134, W - 440, 34, PROP_D, rx=6))

    elif kind == 'table':
        b.append(_room(floor, height))
        b.append(_pane(2420, 470, 760, 360, cols=3))
        f.append(_ell(W / 2, floor + 200, 1340, 190, WOOD_D))
        f.append(_ell(W / 2, floor + 170, 1340, 190, WOOD))
        for k in (-820, -300, 300, 820):
            f.append(rect(W / 2 + k - 90, floor + 110, 180, 110, '#FFFFFF',
                          stroke='#C9D6E2', sw=4, rx=6))
        for k in (-560, 60, 620):
            f.append(rect(W / 2 + k - 26, floor + 120, 52, 66, '#FFFFFF',
                          stroke=PROP_D, sw=4, rx=6))

    elif kind == 'window':
        b.append(_room(floor, height))
        b.append(_pane(W / 2, 500, 1760, 460, cols=4, rows=2))
        f.append(rect(8, floor, W - 16, 40, PROP, rx=4))

    elif kind == 'screen':
        b.append(_room(floor, height))
        b.append(rect(760, 300, 1480, 470, '#2B3A4A', rx=16))
        b.append(rect(792, 332, 1416, 406, '#F7FAFD', rx=8))
        b.append(rect(850, 370, 620, 34, PROP_D, rx=8))
        for k, hgt in enumerate((90, 160, 120, 210, 140)):
            b.append(rect(880 + k * 250, 700 - hgt, 150, hgt, ACCENT if k % 2 else TEAL))
        b.append(line(850, 700, 2150, 700, PROP_D, 6))
        b.append(rect(1460, 770, 80, 44, PROP_D))
        b.append(rect(1380, 814, 240, 20, PROP_D, rx=6))
        f.append(_table(240, floor + 20, W - 480, base - floor - 20))

    elif kind == 'gate':
        b.append(_room(floor, height, wall=sky))
        b.append(_skyline(1120, 440, 820, 200))
        for x in range(240, 2780, 88):
            if 1270 < x < 1740:
                continue
            b.append(rect(x, floor - 420, 22, 420, PROP_D))
        b.append(rect(230, floor - 460, 1060, 30, PROP_D))
        b.append(rect(1730, floor - 460, 1050, 30, PROP_D))
        for x in (1240, 1760):
            b.append(rect(x - 38, floor - 560, 76, 560, PROP))
            b.append(rect(x - 52, floor - 600, 104, 44, PROP_D, rx=6))
        b.append(rect(2420, floor - 520, 420, 520, PROP_L, stroke=PROP_D, sw=7, rx=8))
        b.append(_pane(2630, floor - 380, 300, 200, cols=2, rows=1, view=False))
        b.append(rect(2400, floor - 560, 460, 46, ACCENT, rx=6))
        f.append(rect(8, floor + 70, W - 16, 28, PROP_D))
        for x in (330, W - 330):
            f.append(rect(x - 28, floor + 10, 56, 170, PROP, rx=24))

    elif kind == 'podium':
        b.append(_room(floor, height))
        b.append(rect(520, 268, 1960, 500, ACCENT, rx=10))
        b.append(rect(560, 308, 1880, 420, _shade(ACCENT, 1.22), rx=8))
        for x, d in ((330, 1), (W - 330, -1)):
            b.append(line(x, 270, x, floor, PROP_D, 14))
            b.append(path('M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z'
                          % (x + 10 * d, 290, x + 330 * d, 340,
                             x + 330 * d, 560, x + 10 * d, 510), fill=TEAL))
        f.append(path('M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z'
                      % (W / 2 - 220, floor - 60, W / 2 + 220, floor - 60,
                         W / 2 + 280, base, W / 2 - 280, base), fill=WOOD_D))
        f.append(rect(W / 2 - 240, floor - 96, 480, 38, WOOD, rx=6))
        f.append(line(W / 2 + 70, floor - 96, W / 2 + 160, floor - 250, PROP_D, 10))
        f.append(circ(W / 2 + 160, floor - 272, 30, '#2B3A4A'))

    elif kind == 'street':
        b.append(_room(floor, height, wall=sky, flr='#CBD7E2'))
        b.append(_skyline(100, 300, 2800, 560))
        b.append(line(2480, floor, 2480, 320, PROP_D, 16))
        b.append(rect(2410, 292, 140, 44, PROP_D, rx=10))
        f.append(rect(8, floor + 80, W - 16, 26, PROP_D))
        f.append(rect(8, floor + 106, W - 16, base - floor - 106, '#C2CEDA'))

    elif kind == 'hall':
        b.append(_room(floor, height, flr='#CFDCE8'))
        for x in (380, 1140, 1900, 2660):
            b.append(rect(x - 85, 262, 170, floor - 262, PROP))
            b.append(rect(x - 50, 262, 36, floor - 262, PROP_L))
            b.append(rect(x - 112, 262, 224, 54, PROP_D, rx=6))
            b.append(rect(x - 112, floor - 54, 224, 54, PROP_D, rx=6))
        b.append(rect(8, BAND, W - 16, 54, PROP_D))
        f.append(line(8, floor + 130, W - 8, floor + 130, '#E7EEF5', 10))
        f.append(line(8, floor + 230, W - 8, floor + 230, '#E7EEF5', 10))

    elif kind == 'bed':
        b.append(_room(floor, height))
        b.append(_pane(2400, 470, 700, 340))
        b.append(line(1880, 290, 2900, 290, PROP_D, 12))
        b.append(path('M 1880 300 l 0 440 q 44 -44 88 0 q 44 44 88 0 l 0 -440 Z', fill=PROP))
        f.append(rect(180, floor - 60, 1240, 44, '#FFFFFF', stroke=PROP_D, sw=5, rx=12))
        f.append(rect(180, floor - 16, 1240, 150, PROP, rx=10))
        f.append(rect(230, floor - 110, 300, 70, '#FFFFFF', stroke=PROP_D, sw=4, rx=22))
        f.append(rect(160, floor - 190, 26, 190, PROP_D, rx=8))
        f.append(rect(1414, floor - 190, 26, 190, PROP_D, rx=8))
        for x in (260, 1340):
            f.append(circ(x, floor + 150, 34, PROP_D))

    elif kind == 'bench':
        b.append(_room(floor, height))
        for k in range(2):
            b.append(rect(300, 280 + k * 180, 2400, 150, PROP_L, stroke=PROP_D, sw=6, rx=6))
            for j in range(8):
                b.append(rect(340 + j * 296, 300 + k * 180, 150, 110, SCENE_WALL, rx=4))
                b.append(rect(360 + j * 296, 390 + k * 180, 110, 14, PROP_D))
        for k, x in enumerate((420, 640, 2280, 2520)):
            f.append(rect(x - 44, floor - 230, 88, 140, GLASS, stroke=PROP_D, sw=5, rx=8))
            f.append(rect(x - 20, floor - 262, 40, 36, PROP_D, rx=6))
        f.append(_table(140, floor - 90, W - 280, base - floor + 90, PROP_L, PROP))

    elif kind == 'classroom':
        b.append(_room(floor, height))
        b.append(rect(600, 268, 1800, 480, '#FFFFFF', stroke=PROP_D, sw=8, rx=8))
        for k, wd in enumerate((1180, 860, 1340, 700)):
            b.append(line(680, 350 + k * 90, 680 + wd, 350 + k * 90, PROP, 14))
        b.append(rect(1120, 748, 760, 26, PROP_D, rx=6))
        f.append(_table(90, floor + 30, 1280, base - floor - 30, PROP_L, PROP))
        f.append(_table(1630, floor + 30, 1280, base - floor - 30, PROP_L, PROP))

    elif kind == 'site':
        b.append(_room(floor, height, wall=sky, flr='#C8D4DF'))
        dx, dtop = 500, 280
        b.append(path('M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z'
                      % (dx - 190, floor, dx - 62, dtop, dx + 62, dtop, dx + 190, floor),
                      fill=PROP))
        for k in range(1, 6):
            yy = dtop + k * (floor - dtop) / 6.0
            wdt = 62 + (190 - 62) * k / 6.0
            b.append(line(dx - wdt, yy, dx + wdt, yy, PROP_D, 8))
        b.append(rect(dx - 86, dtop - 54, 172, 54, PROP_D, rx=6))
        for k, x in enumerate((1180, 1620, 2060)):
            b.append(_cyl(x, 520 + (k % 2) * 60, floor, 150))
        b.append(rect(980, 650, 1560, 30, PROP_D))
        b.append(rect(2420, 540, 440, floor - 540, PROP, stroke=PROP_D, sw=6))
        b.append(rect(2420, 500, 440, 44, PROP_D, rx=6))
        f.append(rect(8, floor + 40, W - 16, 32, ORANGE))
        f.append(line(170, floor + 170, W - 170, floor + 170, PROP_D, 12))
        for x in (170, W / 2, W - 170):
            f.append(rect(x - 12, floor + 110, 24, 130, PROP_D))

    elif kind == 'chart':
        b.append(_room(floor, height))
        b.append(rect(520, 268, 1960, 500, '#FFFFFF', stroke=PROP_D, sw=8, rx=8))
        b.append(rect(1370, 310, 260, 86, PROP_D, rx=6))
        b.append(line(1500, 396, 1500, 440, PROP_D, 7))
        b.append(line(800, 440, 2200, 440, PROP_D, 7))
        for k in range(4):
            x = 800 + k * 466
            b.append(line(x, 440, x, 486, PROP_D, 7))
            b.append(rect(x - 130, 486, 260, 86, PROP, rx=6))
            b.append(line(x, 572, x, 616, PROP_D, 7))
            b.append(rect(x - 130, 616, 260, 86, PROP_L, stroke=PROP_D, sw=5, rx=6))
        f.append(_table(240, floor + 20, W - 480, base - floor - 20))

    else:  # office
        b.append(_room(floor, height))
        b.append(_pane(2440, 470, 720, 360, cols=2))
        # Below y=470: anything higher sits behind the caption card.
        b.append(circ(560, 560, 86, '#FFFFFF', stroke=PROP_D, sw=8))
        b.append(line(560, 560, 560, 506, PROP_D, 8))
        b.append(line(560, 560, 598, 582, PROP_D, 8))
        b.append(rect(900, 470, 420, 280, '#FFFFFF', stroke=PROP_D, sw=6, rx=6))
        b.append(rect(930, 500, 360, 220, PROP, rx=4))
        f.append(_table(240, floor + 20, W - 480, base - floor - 20))

    return ''.join(b), ''.join(f)


# Which setting a hero gets when its unit file does not name one. The unit
# files predate scenes, so the picture is chosen from the words printed beside
# it: the first phrase that matches wins, most specific first.
SCENE_WORDS = [
    ('gate',      ('gate', 'queue at the', 'checkpoint', 'guard', 'barrier', 'perimeter', 'the fence')),
    ('bed',       ('bedside', 'the bed', 'ward', 'patient in', 'trolley', 'chairside', 'the chair')),
    ('bench',     ('dispensar', 'pharmacy', 'laborator', 'the lab', 'bench', 'stock room', 'shelf', 'shelves')),
    ('site',      ('rig', 'plant', 'refinery', 'on site', 'pipeline', 'wellhead', 'platform', 'hard hat')),
    ('counter',   ('counter', 'the window opens', 'consular', 'visa', 'the public', 'reception desk', 'at the desk')),
    ('podium',    ('press', 'podium', 'statement', 'microphone', 'speech', 'speaking for', 'briefing', 'camera')),
    ('table',     ('meeting', 'negotiat', 'round the table', 'committee', 'the board', 'talks', 'minutes', 'agenda')),
    ('screen',    ('screen', 'slide', 'presentation', 'dashboard', 'the system', 'online', 'video call', 'the model')),
    ('chart',     ('organigram', 'organisation chart', 'org chart', 'who reports to',
                   'the structure of the', 'on the wall')),
    ('classroom', ('class', 'lecture', 'seminar', 'lesson', 'students', 'tutor', 'exam')),
    ('hall',      ('ceremony', 'national day', 'reception', 'hall', 'the great', 'anniversar')),
    ('street',    ('street', 'the city', 'outside the', 'in the field', 'the town', 'market', 'visit to')),
    ('doorway',   ('arriv', 'first day', 'door', 'walks in', 'entrance', 'lobby', 'reports for')),
    ('window',    ('view', 'looking out', 'the skyline', 'morning light')),
]


def guess_scene(words):
    low = ' '.join(words).lower()
    for kind, keys in SCENE_WORDS:
        for k in keys:
            if k in low:
                return kind
    return 'office'
