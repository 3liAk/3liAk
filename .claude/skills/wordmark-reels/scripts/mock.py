"""Arabic wordmark mockups. Run: python3 mock.py [sheet.html]
Writes one SVG per concept into ../mockups/ and, optionally, a review sheet (big + small size side by side).

How to add a concept:
  1. python3 -c "from glyphs import shape; ..." or debug view to find glyph/contour indexes (see SKILL.md).
  2. word_svg(word, drop={(glyph_i, contour_j)}, extra=<svg in font units, y-up, word x-coords>).
  Glyph order is VISUAL left->right (so in Arabic the last letter is glyph 0).
"""
import math, os, sys
from compose import word_svg

BROWN = '#6B4226'; GOLD = '#D9A21B'; INK = '#111'

def bean(cx, cy, rx=72, ry=98, rot=-25, col=BROWN):
    slit = f'M{cx} {cy-ry*0.78} C{cx-rx*0.55} {cy-ry*0.25} {cx+rx*0.55} {cy+ry*0.25} {cx} {cy+ry*0.78}'
    return (f'<g transform="rotate({rot} {cx} {cy})"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}"/>'
            f'<path d="{slit}" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round"/></g>')

def cat_eye(cx, cy, w=168, h=104, col=INK):
    x0, x1 = cx - w/2, cx + w/2
    d = f'M{x0} {cy} Q{cx} {cy+h} {x1} {cy} Q{cx} {cy-h} {x0} {cy}Z'
    pupil = f'M{cx} {cy-h*0.42} Q{cx+16} {cy} {cx} {cy+h*0.42} Q{cx-16} {cy} {cx} {cy-h*0.42}Z'
    return f'<path d="{d}" fill="{col}"/><path d="{pupil}" fill="#fff"/>'

def cat_tail():
    # replaces the upright of ط (x 90..243): rises, curls over to the left, tapers to a point
    return f'<path fill="{INK}" d="M243 131 V540 C243 730 40 760 -30 640 C-38 626 -22 612 -8 622 C50 660 90 610 90 540 V131 Z"/>'

def hilal_loop(col, x=1452):
    # replaces the inner loop of initial ه (x 97..474, y 131..352). KEEP a loop here: removing it turns ه into ح (هلال -> حلال).
    return (f'<path fill="{col}" transform="translate({x},0)" d="M97 131 C97 300 205 356 285 356 C365 356 474 300 474 131 '
            'C452 205 378 236 285 236 C192 236 118 205 97 131 Z"/>')

M = {
  'qahwa_beans': ('قهوة: the dots of ة become coffee beans',
      word_svg('قهوة', drop={(0, 2), (0, 3)}, extra=bean(223, 660) + bean(420, 660))),
  'qitt_eyes':   ('قط: the dots of ق become cat eyes',
      word_svg('قط', drop={(1, 2), (1, 3)}, extra=cat_eye(1115, 657) + cat_eye(1312, 657))),
  'qitt_tail':   ('قط: eyes, plus the upright of ط becomes a tail (2 edits)',
      word_svg('قط', drop={(1, 2), (1, 3), (0, 2)}, extra=cat_eye(1115, 657) + cat_eye(1312, 657) + cat_tail())),
  'hilal_ink':   ('هلال: the loop of ه becomes a crescent (one colour)',
      word_svg('هلال', drop={(2, 1)}, extra=hilal_loop(INK))),
  'hilal_gold':  ('هلال: the same crescent in gold',
      word_svg('هلال', drop={(2, 1)}, extra=hilal_loop(GOLD))),
  'hilal_FAIL':  ('Failed: loop removed, so it reads حلال ("halal")',
      word_svg('هلال', drop={(2, 1)})),
}

if __name__ == '__main__':
    od = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'mockups')
    os.makedirs(od, exist_ok=True)
    for k, (t, s) in M.items():
        open(os.path.join(od, k + '.svg'), 'w').write(s)
    if len(sys.argv) > 1:
        cards = ''
        for k, (t, s) in M.items():
            big = s.replace('<svg ', '<svg style="width:100%;height:auto;display:block" ', 1)
            small = s.replace('<svg ', '<svg style="width:90px;height:auto;flex:none" ', 1)
            cards += (f'<figure style="margin:0;width:560px"><div style="border:1px solid #e5e5e5;border-radius:8px;overflow:hidden">{big}</div>'
                      f'<div style="display:flex;gap:14px;align-items:center;margin-top:8px">{small}'
                      f'<figcaption style="font:15px/1.35 sans-serif;color:#222">{t}</figcaption></div></figure>')
        open(sys.argv[1], 'w').write('<div style="display:flex;flex-wrap:wrap;gap:28px;padding:24px;background:#fff">' + cards + '</div>')
