#!/usr/bin/env python3
"""Procedural flower-bouquet generator.

Creates N unique SVG bouquet designs in ./svg plus a manifest.json that the
gallery (index.html) reads.  Every design is a distinct combination of
layout, wrapping, palette, colour mode and flower mix; output is fully
reproducible from the seed.

    python3 generate.py            # 300 designs
    python3 generate.py 500        # 500 designs
"""
import json
import math
import os
import random
import sys

W, H = 400, 500
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "svg")

# --------------------------------------------------------------------------
# colour helpers
# --------------------------------------------------------------------------

def _rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _hex(c):
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(round(v)))) for v in c)


def mix(a, b, t):
    a, b = _rgb(a), _rgb(b)
    return _hex([a[i] + (b[i] - a[i]) * t for i in range(3)])


def shade(c, t):
    """t<0 darkens toward black, t>0 lightens toward white."""
    return mix(c, "#000000", -t) if t < 0 else mix(c, "#ffffff", t)


def f(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


# --------------------------------------------------------------------------
# palettes
# --------------------------------------------------------------------------
PALETTES = {
    "Blush & Sage":       dict(fl=["#f6c9c9", "#eaa4a4", "#fbe3d6", "#d77a8a", "#fff4ef"], acc="#f2c14e", gr=["#8ea888", "#6b8f71", "#b7c9a8"], bg=["#fbf6f1", "#f1e4dc"]),
    "Desert Saffron":     dict(fl=["#f4a259", "#e76f51", "#f6bd60", "#c8553d", "#fae1b5"], acc="#5c3d2e", gr=["#8a9a5b", "#6b705c", "#a5a58d"], bg=["#fdf0d5", "#f3d9b1"]),
    "Midnight Garden":    dict(fl=["#3d348b", "#7678ed", "#c3bef0", "#e0aaff", "#9d4edd"], acc="#f7b801", gr=["#2d6a4f", "#40916c", "#1b4332"], bg=["#14132b", "#24224a"]),
    "Coral Reef":         dict(fl=["#ff6f59", "#ffa69e", "#ffd6a5", "#ff3c38", "#fff1e6"], acc="#2ec4b6", gr=["#5c8d89", "#74a892", "#3d6b65"], bg=["#e8f7f5", "#cdeeea"]),
    "Lavender Fields":    dict(fl=["#b8a1e3", "#8e7cc3", "#d9c8f5", "#6a4c93", "#efe6ff"], acc="#ffd166", gr=["#7d9b76", "#99b18f", "#5e7a5a"], bg=["#f6f2fc", "#e7def7"]),
    "Arabian Nights":     dict(fl=["#9b2226", "#ca6702", "#ee9b00", "#ae2012", "#e9d8a6"], acc="#ffd700", gr=["#0a9396", "#005f73", "#3c6e71"], bg=["#1d1a2f", "#35213f"]),
    "Sunset Dunes":       dict(fl=["#ff7b54", "#ffb26b", "#ffd56f", "#e05d5d", "#ffe9c5"], acc="#6a2c70", gr=["#939b62", "#7d8450", "#b6bd84"], bg=["#ffe8d6", "#ffc8a2"]),
    "Nordic Frost":       dict(fl=["#ffffff", "#dbe7f0", "#a9c6de", "#e8eef3", "#c5d5e4"], acc="#c9a96e", gr=["#7c9a92", "#94b0a8", "#5d7a72"], bg=["#eef3f7", "#d9e3ec"]),
    "Citrus Grove":       dict(fl=["#ffd60a", "#ffc300", "#fb8500", "#fff3b0", "#ff9f1c"], acc="#ffffff", gr=["#55a630", "#2b9348", "#80b918"], bg=["#f7fbe9", "#e5f2c9"]),
    "Berry Jam":          dict(fl=["#7b2cbf", "#c9184a", "#ff4d6d", "#590d22", "#ff8fa3"], acc="#ffe066", gr=["#386641", "#6a994e", "#2d4a33"], bg=["#fff0f3", "#ffd6de"]),
    "Ivory Monochrome":   dict(fl=["#fffdf7", "#f5efe0", "#ede4cf", "#fff8e8", "#e8dcc2"], acc="#d4a373", gr=["#a3b18a", "#588157", "#dad7cd"], bg=["#3a3a3a", "#262626"]),
    "Peacock":            dict(fl=["#0077b6", "#00b4d8", "#90e0ef", "#7209b7", "#48cae4"], acc="#ffd60a", gr=["#2a9d8f", "#264653", "#3a7d44"], bg=["#f0fbff", "#d2f1fa"]),
    "Autumn Ember":       dict(fl=["#bc4749", "#dd6e42", "#e8a33d", "#6f1d1b", "#f2cc8f"], acc="#432818", gr=["#606c38", "#283618", "#99582a"], bg=["#fefae0", "#f3e5c0"]),
    "Cotton Candy":       dict(fl=["#ffc8dd", "#ffafcc", "#bde0fe", "#a2d2ff", "#cdb4db"], acc="#fff3b0", gr=["#95c8a8", "#b5dfc1", "#79b08d"], bg=["#fff9fc", "#f3ebff"]),
    "Tropical Punch":     dict(fl=["#f72585", "#ff9e00", "#ff5400", "#ffbd00", "#ff006e"], acc="#3a0ca3", gr=["#2b9348", "#007f5f", "#55a630"], bg=["#fff5e1", "#ffe0b8"]),
    "Moonlit Blues":      dict(fl=["#1d3557", "#457b9d", "#a8dadc", "#f1faee", "#6d8fc7"], acc="#e9c46a", gr=["#52796f", "#84a98c", "#354f52"], bg=["#0f1a2b", "#1d2c45"]),
    "Vintage Rose":       dict(fl=["#b56576", "#e56b6f", "#eaac8b", "#6d597a", "#f2d0c4"], acc="#ffe8a3", gr=["#7f8c6d", "#5f6f52", "#a3b18a"], bg=["#f8ede3", "#ead7c3"]),
    "Golden Hour":        dict(fl=["#f9c74f", "#f8961e", "#f3722c", "#fdf0c2", "#f94144"], acc="#7a4419", gr=["#90be6d", "#43aa8b", "#6a8d4f"], bg=["#fff4dc", "#ffdca8"]),
    "Emerald & Gold":     dict(fl=["#fefae0", "#e9c46a", "#f4e3b2", "#d4a017", "#ffffff"], acc="#b08900", gr=["#1b4332", "#2d6a4f", "#081c15"], bg=["#0b3d2e", "#06281e"]),
    "Plum Velvet":        dict(fl=["#5a189a", "#9d4edd", "#3c096c", "#c77dff", "#e0aaff"], acc="#ff9e00", gr=["#4f772d", "#31572c", "#90a955"], bg=["#f4ecfb", "#e3d0f5"]),
    "Mint Sorbet":        dict(fl=["#ffffff", "#ffd6e0", "#fff1a8", "#c1fba4", "#ffb4a2"], acc="#ff7b9c", gr=["#57cc99", "#38a3a5", "#80ed99"], bg=["#e9fff4", "#c7f9e0"]),
    "Terracotta":         dict(fl=["#d17a5a", "#e9b49a", "#a44a3f", "#f3d5b5", "#c96a4b"], acc="#3d2b1f", gr=["#8f9779", "#6b705c", "#b7b7a4"], bg=["#f5ebe0", "#e3d5ca"]),
    "Electric Neon":      dict(fl=["#ff00a8", "#00f5d4", "#fee440", "#9b5de5", "#00bbf9"], acc="#ffffff", gr=["#06d6a0", "#118ab2", "#3ddc97"], bg=["#0d0221", "#1b0b3a"]),
    "Wildflower Meadow":  dict(fl=["#ffffff", "#ffd23f", "#ee4266", "#3bceac", "#540d6e"], acc="#ff9f1c", gr=["#6a994e", "#a7c957", "#386641"], bg=["#f2f7e8", "#dfeccb"]),
    "Pearl & Ink":        dict(fl=["#fdfcfa", "#2b2d42", "#8d99ae", "#edf2f4", "#5c677d"], acc="#d90429", gr=["#6b705c", "#3f4238", "#a5a58d"], bg=["#f8f9fa", "#e9ecef"]),
    "Cherry Blossom":     dict(fl=["#ffb7c5", "#ffd1dc", "#ff8fab", "#fff0f3", "#f9a8c0"], acc="#c9184a", gr=["#6b4f3f", "#8a6a55", "#9aab89"], bg=["#fff8f9", "#ffe5ec"]),
}

# --------------------------------------------------------------------------
# primitive helpers
# --------------------------------------------------------------------------

def g(x, y, body, rot=0, sc=1):
    t = "translate(%s %s)" % (f(x), f(y))
    if rot:
        t += " rotate(%s)" % f(rot)
    if sc != 1:
        t += " scale(%s)" % f(sc)
    return _wrap(t, body)


def _wrap(t, body):
    # single self-closing element without its own transform: put the transform on it directly
    if body.count("<") == 1 and body.endswith("/>") and "transform=" not in body:
        return body[:-2] + ' transform="%s"/>' % t
    return '<g transform="%s">%s</g>' % (t, body)


def circ(x, y, r, fill, extra=""):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"%s/>' % (f(x), f(y), f(r), fill, extra)


def ell(x, y, rx, ry, fill, extra=""):
    return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"%s/>' % (f(x), f(y), f(rx), f(ry), fill, extra)


def path(d, fill="none", extra=""):
    return '<path d="%s" fill="%s"%s/>' % (d, fill, extra)


def stroke(c, w, extra=""):
    return ' stroke="%s" stroke-width="%s"%s' % (c, f(w), extra)


def pointed_petal(l, w):
    return "M0,0 C%s,%s %s,%s 0,%s C%s,%s %s,%s 0,0Z" % (
        f(w), f(-l * .3), f(w * .8), f(-l * .8), f(-l), f(-w * .8), f(-l * .8), f(-w), f(-l * .3))


def radial(n, body_fn, off=0):
    return "".join(_wrap("rotate(%s)" % f(off + i * 360.0 / n), body_fn(i)) for i in range(n))


# --------------------------------------------------------------------------
# flowers – each draws at the origin with radius r
# --------------------------------------------------------------------------

def fl_rose(r, c, R, acc):
    s = circ(0, 0, r, shade(c, -.25))
    s += radial(5, lambda i: ell(0, -r * .5, r * .56, r * .5, c, stroke(shade(c, -.3), r * .03)), R.uniform(0, 72))
    s += circ(0, 0, r * .62, shade(c, .06))
    pts, turns = [], R.uniform(4.5, 6)
    for k in range(60):
        th = k / 59.0 * turns * math.pi
        rad = r * .58 * (1 - th / (turns * math.pi * 1.05))
        pts.append("%s,%s" % (f(rad * math.cos(th)), f(rad * math.sin(th))))
    s += path("M" + " L".join(pts), "none", stroke(shade(c, -.35), r * .05, ' stroke-linecap="round"'))
    return s


def fl_peony(r, c, R, acc):
    s = ""
    for L in range(4):
        rl = r * (1 - L * .2)
        n = 9 - L
        col = shade(c, -.12 + L * .1)
        s += radial(n, lambda i, rl=rl, col=col: ell(0, -rl * .52, rl * .42, rl * .5, col, stroke(shade(c, -.25), r * .02)), R.uniform(0, 40))
    for _ in range(7):
        a, d = R.uniform(0, 6.28), R.uniform(0, r * .14)
        s += circ(d * math.cos(a), d * math.sin(a), r * .045, acc)
    return s


def fl_daisy(r, c, R, acc):
    n = R.randint(12, 20)
    s = radial(n, lambda i: ell(0, -r * .55, r * .13, r * .45, c, stroke(shade(c, -.15), r * .02)))
    s += circ(0, 0, r * .3, acc)
    for k in range(14):
        a, d = k * 2.4, r * .2 * math.sqrt(k / 14.0)
        s += circ(d * math.cos(a), d * math.sin(a), r * .03, shade(acc, -.35))
    return s


def fl_sunflower(r, c, R, acc):
    s = radial(16, lambda i: path(pointed_petal(r, r * .18), shade(c, -.15)), 11)
    s += radial(16, lambda i: path(pointed_petal(r * .9, r * .17), c))
    s += circ(0, 0, r * .46, "#4a2c12")
    for k in range(55):
        a, d = k * 2.39996, r * .42 * math.sqrt(k / 55.0)
        s += circ(d * math.cos(a), d * math.sin(a), r * .03, "#8b5a2b")
    return s


def fl_tulip(r, c, R, acc):
    d = ("M%s,%s Q%s,%s 0,%s Q%s,%s %s,%s L%s,%s L%s,%s L0,%s L%s,%s L%s,%s Z" % (
        f(-r * .6), f(-r * .15), f(-r * .72), f(r * .62), f(r * .72), f(r * .72), f(r * .62), f(r * .6), f(-r * .15),
        f(r * .38), f(-r * .7), f(r * .14), f(-r * .2), f(-r * .8), f(-r * .14), f(-r * .2), f(-r * .38), f(-r * .7)))
    s = path(d, c, stroke(shade(c, -.3), r * .04, ' stroke-linejoin="round"'))
    s += path("M0,%s Q%s,%s 0,%s Q%s,%s 0,%s" % (f(r * .7), f(-r * .35), f(r * .1), f(-r * .8), f(r * .35), f(r * .1), f(r * .7)),
              shade(c, .18), ' opacity=".8"')
    return g(0, 0, s, R.uniform(-18, 18))


def fl_lily(r, c, R, acc):
    def petal(i):
        b = path(pointed_petal(r, r * .32), c, stroke(shade(c, -.2), r * .02))
        b += path("M0,%s L0,%s" % (f(-r * .1), f(-r * .8)), "none", stroke(shade(c, .5), r * .04))
        for k in range(4):
            b += circ(R.uniform(-r * .08, r * .08), -r * R.uniform(.2, .5), r * .025, shade(c, -.45))
        return b
    s = radial(6, petal, R.uniform(0, 60))
    for i in range(6):
        a = math.radians(i * 60 + 30)
        x, y = r * .55 * math.cos(a), r * .55 * math.sin(a)
        s += path("M0,0 L%s,%s" % (f(x), f(y)), "none", stroke("#c9b26b", r * .025))
        s += ell(x, y, r * .06, r * .035, "#8b3a1a")
    return s


def fl_poppy(r, c, R, acc):
    s = radial(4, lambda i: ell(0, -r * .48, r * .5, r * .5, shade(c, -.15), stroke(shade(c, -.35), r * .02)), 45)
    s += radial(4, lambda i: ell(0, -r * .42, r * .46, r * .44, c, stroke(shade(c, -.25), r * .02)))
    s += circ(0, 0, r * .24, "#1b1b1b")
    s += radial(10, lambda i: path("M0,0 L0,%s" % f(-r * .32), "none", stroke("#1b1b1b", r * .03)))
    s += circ(0, 0, r * .12, "#556b2f")
    return s


def fl_blossom(r, c, R, acc):
    d = "M0,0 C%s,%s %s,%s %s,%s L0,%s L%s,%s C%s,%s %s,%s 0,0Z" % (
        f(r * .55), f(-r * .2), f(r * .6), f(-r * .9), f(r * .14), f(-r), f(-r * .84), f(-r * .14), f(-r),
        f(-r * .6), f(-r * .9), f(-r * .55), f(-r * .2))
    s = radial(5, lambda i: path(d, c, stroke(shade(c, -.18), r * .025)), R.uniform(0, 72))
    s += circ(0, 0, r * .18, shade(c, -.3))
    s += radial(8, lambda i: path("M0,0 L0,%s" % f(-r * .38), "none", stroke(shade(c, -.4), r * .02)) + circ(0, -r * .38, r * .04, acc))
    return s


def fl_ranunculus(r, c, R, acc):
    s, n = "", 9
    for k in range(n):
        t = k / float(n)
        rr = r * (1 - t * .9)
        col = c if k % 2 == 0 else shade(c, .14)
        s += circ(r * .05 * t, -r * .06 * t, rr, col, stroke(shade(c, -.22), r * .025))
    s += circ(r * .05, -r * .06, r * .08, "#6b8f3a")
    return s


def fl_carnation(r, c, R, acc):
    s = ""
    for L in range(3):
        rl, pts, n = r * (1 - L * .26), [], 30
        for k in range(n):
            a = k / float(n) * 2 * math.pi
            rad = rl * (1 if k % 2 == 0 else R.uniform(.78, .9))
            pts.append("%s,%s" % (f(rad * math.cos(a)), f(rad * math.sin(a))))
        s += '<polygon points="%s" fill="%s"%s/>' % (" ".join(pts), shade(c, -.12 + L * .1), stroke(shade(c, -.3), r * .02, ' stroke-linejoin="round"'))
    return s


def fl_protea(r, c, R, acc):
    s = radial(14, lambda i: path(pointed_petal(r, r * .24), shade(c, -.1), stroke(shade(c, -.35), r * .02)))
    s += radial(10, lambda i: path(pointed_petal(r * .75, r * .2), c), 18)
    s += circ(0, 0, r * .45, shade(c, .55))
    s += radial(28, lambda i: path("M0,%s L0,%s" % (f(-r * .12), f(-r * .42)), "none", stroke(shade(c, .2), r * .025)))
    return s


def fl_hydrangea(r, c, R, acc):
    s = ""
    s = circ(0, 0, r * .9, shade(c, -.2))
    for k in range(15):
        a, d = k * 2.39996, r * .8 * math.sqrt((k + .5) / 15.0)
        x, y, rr = d * math.cos(a), d * math.sin(a), r * .3
        col = shade(c, R.uniform(-.12, .25))
        s += g(x, y, path(radial_path4(rr), col) + circ(0, 0, rr * .12, shade(c, -.4)), R.uniform(0, 90))
    return s


def radial_path4(rr):
    """four rounded petals as a single path (keeps files small)"""
    d = ""
    for k in range(4):
        a = math.radians(k * 90)
        ca, sa = math.cos(a), math.sin(a)
        tip = (rr * sa, -rr * ca)
        l = (rr * .55 * sa - rr * .45 * ca, -rr * .55 * ca - rr * .45 * sa)
        r_ = (rr * .55 * sa + rr * .45 * ca, -rr * .55 * ca + rr * .45 * sa)
        d += "M0,0 Q%s,%s %s,%s Q%s,%s 0,0Z" % (f(l[0]), f(l[1]), f(tip[0]), f(tip[1]), f(r_[0]), f(r_[1]))
    return d


def fl_babysbreath(r, c, R, acc):
    s = ""
    for _ in range(18):
        a, d = R.uniform(0, 6.28), r * math.sqrt(R.random())
        x, y = d * math.cos(a), d * math.sin(a)
        s += path("M0,%s L%s,%s" % (f(r * .9), f(x), f(y)), "none", stroke("#8fa77f", .6))
        s += circ(x, y, r * R.uniform(.06, .1), "#ffffff", stroke("#e6e6e6", .5))
    return s


def fl_lavender(r, c, R, acc):
    s, l = "", r * 2.4
    s += path("M0,0 L0,%s" % f(-l), "none", stroke("#6b8f4e", r * .06))
    for k in range(14):
        t = k / 13.0
        y = -l * (.25 + .75 * t)
        w = r * .18 * (1 - t * .55)
        for side in (-1, 1):
            s += ell(side * w * .6, y, w * .55, w, shade(c, R.uniform(-.2, .15)))
    return g(0, r * .8, s, R.uniform(-12, 12))


def fl_anemone(r, c, R, acc):
    s = radial(6, lambda i: ell(0, -r * .5, r * .42, r * .5, c, stroke(shade(c, -.2), r * .02)), R.uniform(0, 60))
    s += circ(0, 0, r * .3, "#151022")
    s += radial(18, lambda i: circ(0, -r * .4, r * .035, "#151022"))
    s += circ(0, 0, r * .12, "#3a2f55")
    return s


def fl_chrysanthemum(r, c, R, acc):
    s = ""
    for L, n in enumerate((26, 20, 14)):
        rl = r * (1 - L * .25)
        s += radial(n, lambda i, rl=rl, L=L: ell(0, -rl * .55, rl * .08, rl * .45, shade(c, -.15 + L * .14)), L * 7)
    s += circ(0, 0, r * .18, shade(c, -.3))
    return s


def fl_orchid(r, c, R, acc):
    s = ""
    for a in (0, 125, 235):
        s += g(0, 0, path(pointed_petal(r, r * .26), shade(c, .12), stroke(shade(c, -.2), r * .02)), a)
    for a in (-62, 62):
        s += g(0, 0, ell(0, -r * .45, r * .36, r * .46, c, stroke(shade(c, -.2), r * .02)), a)
    s += ell(0, r * .32, r * .26, r * .3, shade(c, -.35))
    s += ell(0, r * .25, r * .1, r * .14, acc)
    s += circ(0, 0, r * .1, "#fff7d6")
    return g(0, 0, s, R.uniform(-20, 20))


def fl_cosmos(r, c, R, acc):
    d = "M0,0 L%s,%s L%s,%s L0,%s L%s,%s L%s,%s Z" % (
        f(r * .3), f(-r * .85), f(r * .16), f(-r), f(-r * .9), f(-r * .16), f(-r), f(-r * .3), f(-r * .85))
    s = radial(8, lambda i: path(d, c, stroke(shade(c, -.2), r * .02, ' stroke-linejoin="round"')), R.uniform(0, 45))
    s += circ(0, 0, r * .22, acc)
    s += radial(12, lambda i: circ(0, -r * .17, r * .035, shade(acc, -.4)))
    return s


def fl_dahlia(r, c, R, acc):
    s = ""
    for L in range(5):
        rl = r * (1 - L * .18)
        s += radial(16 - L * 2, lambda i, rl=rl, L=L: path(pointed_petal(rl, rl * .22), shade(c, -.18 + L * .09), stroke(shade(c, -.35), r * .015)), L * 11)
    s += circ(0, 0, r * .12, shade(c, -.25))
    return s


def fl_cornflower(r, c, R, acc):
    def petal(i):
        return path("M0,%s L%s,%s L%s,%s L%s,%s L%s,%s L%s,%s Z" % (
            f(-r * .15), f(r * .2), f(-r), f(r * .07), f(-r * .85), f(0), f(-r), f(-r * .07), f(-r * .85), f(-r * .2), f(-r)),
            shade(c, R.uniform(-.1, .1)), stroke(shade(c, -.3), r * .02, ' stroke-linejoin="round"'))
    s = radial(11, petal, R.uniform(0, 30))
    s += circ(0, 0, r * .22, shade(c, -.45))
    return s


def fl_craspedia(r, c, R, acc):
    rr = r * .45
    s = path("M0,%s L0,%s" % (f(r * 1.2), f(0)), "none", stroke("#6b8f4e", r * .06))
    s += circ(0, 0, rr, acc)
    for k in range(30):
        a, d = k * 2.39996, rr * .9 * math.sqrt(k / 30.0)
        s += circ(d * math.cos(a), d * math.sin(a), rr * .12, shade(acc, -.2))
    return s


def fl_calla(r, c, R, acc):
    d = "M0,%s C%s,%s %s,%s %s,%s C%s,%s %s,%s 0,%s Z" % (
        f(r * .8), f(-r * .7), f(r * .3), f(-r * .7), f(-r * .6), f(-r * .1), f(-r), f(r * .7), f(-r * .5), f(r * .5), f(r * .2), f(r * .8))
    s = path(d, c, stroke(shade(c, -.25), r * .03))
    s += path("M%s,%s Q0,%s %s,%s" % (f(-r * .1), f(-r * .95), f(-r * .55), f(r * .4), f(-r * .6)), shade(c, -.2), ' opacity=".6"')
    s += ell(-r * .05, -r * .25, r * .07, r * .35, "#f2c14e")
    return g(0, 0, s, R.uniform(-25, 25))


FLOWERS = {
    "rose": fl_rose, "peony": fl_peony, "daisy": fl_daisy, "sunflower": fl_sunflower,
    "tulip": fl_tulip, "lily": fl_lily, "poppy": fl_poppy, "cherry blossom": fl_blossom,
    "ranunculus": fl_ranunculus, "carnation": fl_carnation, "protea": fl_protea,
    "hydrangea": fl_hydrangea, "baby's breath": fl_babysbreath, "lavender": fl_lavender,
    "anemone": fl_anemone, "chrysanthemum": fl_chrysanthemum, "orchid": fl_orchid,
    "cosmos": fl_cosmos, "dahlia": fl_dahlia, "cornflower": fl_cornflower,
    "craspedia": fl_craspedia, "calla lily": fl_calla,
}
FOCAL = ["rose", "peony", "sunflower", "lily", "protea", "dahlia", "chrysanthemum", "ranunculus",
         "poppy", "anemone", "orchid", "carnation", "hydrangea", "tulip", "calla lily"]
SECONDARY = ["daisy", "cherry blossom", "cosmos", "cornflower", "tulip", "anemone", "ranunculus",
             "carnation", "rose", "poppy", "calla lily"]
FILLER = ["baby's breath", "lavender", "craspedia", "hydrangea"]

# --------------------------------------------------------------------------
# foliage
# --------------------------------------------------------------------------

def foliage(kind, x0, y0, x1, y1, greens, R):
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0)) + 90
    L = math.hypot(x1 - x0, y1 - y0)
    gc = R.choice(greens)
    dk = shade(gc, -.25)
    s = path("M0,0 L0,%s" % f(-L), "none", stroke(dk, 1.6))
    if kind == "leaf":
        lw, ll = L * .22, L * .55
        s += g(0, -L * .45, path(pointed_petal(ll, lw), gc, stroke(dk, 1)) + path("M0,0 L0,%s" % f(-ll * .9), "none", stroke(shade(gc, .3), 1)))
    elif kind == "eucalyptus":
        n = max(3, int(L / 16))
        for k in range(n):
            t = .35 + .65 * k / max(1, n - 1)
            rr = 9 * (1.1 - t * .5)
            for side in (-1, 1):
                s += circ(side * rr * .9, -L * t, rr, shade("#8fb3a4", R.uniform(-.1, .1)), stroke("#6f938a", .8))
    elif kind == "fern":
        n = max(5, int(L / 7))
        for k in range(n):
            t = .2 + .8 * k / max(1, n - 1)
            ll = 18 * (1.05 - t * .8)
            for side in (-1, 1):
                s += g(0, -L * t, path(pointed_petal(ll, ll * .22), gc), side * 62)
    elif kind == "olive":
        n = max(3, int(L / 14))
        for k in range(n):
            t = .3 + .7 * k / max(1, n - 1)
            s += g(0, -L * t, path(pointed_petal(20, 3.2), shade("#8a9a73", R.uniform(-.1, .15))), (1 if k % 2 else -1) * 38)
    elif kind == "berries":
        for k in range(4):
            t = .5 + .5 * k / 3.0
            bx = (1 if k % 2 else -1) * 9
            s += path("M0,%s L%s,%s" % (f(-L * t + 6), f(bx), f(-L * t)), "none", stroke(dk, 1))
            for j in range(3):
                s += circ(bx + R.uniform(-4, 4), -L * t + R.uniform(-4, 4), 3.4, R.choice(["#7b1e3a", "#c1121f", "#3c1642", "#f2f2f2"]))
    elif kind == "wheat":
        n = 9
        for k in range(n):
            t = .55 + .45 * k / (n - 1.0)
            for side in (-1, 1):
                s += g(0, -L * t, ell(0, -4, 2.8, 5.5, "#d9b26f", stroke("#b08949", .6)), side * 28)
    elif kind == "grass":
        s = ""
        for k in range(3):
            bend = R.uniform(-18, 18)
            s += path("M0,0 Q%s,%s %s,%s" % (f(bend), f(-L * .6), f(bend * 1.6), f(-L * R.uniform(.9, 1.1))), "none",
                      stroke(shade(gc, R.uniform(-.1, .2)), 2.2, ' stroke-linecap="round"'))
    return g(x0, y0, s, ang)


FOLIAGE = ["leaf", "eucalyptus", "fern", "olive", "berries", "wheat", "grass"]

# --------------------------------------------------------------------------
# layouts: inside(x,y) region, tie point, sizes
# --------------------------------------------------------------------------

def L_ellipse(cx, cy, rx, ry):
    return lambda x, y: ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1


def heart(x, y):
    u, v = (x - 200) / 125.0, -(y - 205) / 125.0 + .25
    return (u * u + v * v - 1) ** 3 - u * u * v ** 3 <= 0


def fan(x, y):
    dx, dy = x - 200, 360 - y
    d = math.hypot(dx, dy)
    return 110 <= d <= 245 and abs(math.degrees(math.atan2(dx, dy))) <= 58


def arch(x, y):
    dx, dy = x - 200, 300 - y
    d = math.hypot(dx, dy)
    return dy >= -10 and 95 <= d <= 170


def pyramid(x, y):
    if y < 45 or y > 275:
        return False
    half = (y - 45) / 230.0 * 135
    return abs(x - 200) <= half


def cloud(x, y):
    return any((x - a) ** 2 + (y - b) ** 2 <= c * c for a, b, c in ((140, 205, 78), (260, 205, 78), (200, 145, 88), (200, 225, 80)))


def crescent(x, y):
    return (x - 200) ** 2 + (y - 210) ** 2 <= 150 ** 2 and (x - 245) ** 2 + (y - 160) ** 2 >= 120 ** 2


def cascade(x, y):
    if ((x - 200) / 128.0) ** 2 + ((y - 165) / 85.0) ** 2 <= 1:
        return True
    return 165 <= y <= 450 and abs(x - 200) <= 100 * (1 - (y - 165) / 285.0) ** .8


def wreath(x, y):
    d = math.hypot(x - 200, y - 225)
    return 92 <= d <= 152


LAYOUTS = {
    #           region                           tie        head(rf, rs, nf, ns, nfill)   wraps
    "Classic Dome":   dict(inside=L_ellipse(200, 195, 132, 98), T=(200, 335), cfg=(42, 28, 4, 9, 6),
                           wraps=["kraft", "sleeve", "newspaper", "double", "vase", "glass", "ribbon", "basket"]),
    "Grand Tower":    dict(inside=L_ellipse(200, 175, 88, 140), T=(200, 345), cfg=(36, 25, 4, 8, 6),
                           wraps=["kraft", "double", "vase", "glass", "ribbon", "newspaper"]),
    "Sweetheart":     dict(inside=heart, T=(200, 345), cfg=(36, 25, 4, 11, 4),
                           wraps=["kraft", "sleeve", "double", "ribbon", "vase"]),
    "Golden Spiral":  dict(inside=None, T=(200, 335), cfg=(0, 0, 0, 0, 0),
                           wraps=["kraft", "vase", "glass", "basket", "ribbon", "newspaper"]),
    "Pyramid":        dict(inside=pyramid, T=(200, 325), cfg=(36, 26, 4, 12, 5),
                           wraps=["kraft", "double", "vase", "sleeve", "glass"]),
    "Wild Meadow":    dict(inside=L_ellipse(200, 190, 150, 110), T=(200, 340), cfg=(36, 25, 4, 10, 10),
                           wraps=["kraft", "newspaper", "ribbon", "glass", "basket", "vase"]),
    "Cloud Nine":     dict(inside=cloud, T=(200, 330), cfg=(40, 27, 5, 12, 6),
                           wraps=["kraft", "double", "sleeve", "vase", "basket"]),
    "Peacock Fan":    dict(inside=fan, T=(200, 360), cfg=(36, 25, 4, 10, 6),
                           wraps=["kraft", "double", "vase", "ribbon", "newspaper"]),
    "Rainbow Arch":   dict(inside=arch, T=(200, 345), cfg=(30, 23, 5, 12, 4),
                           wraps=["kraft", "vase", "ribbon", "double"]),
    "Petite Posy":    dict(inside=L_ellipse(200, 250, 82, 70), T=(200, 345), cfg=(30, 21, 3, 6, 4),
                           wraps=["teacup", "vase", "ribbon", "glass"]),
    "Crescent Moon":  dict(inside=crescent, T=(200, 380), cfg=(32, 22, 3, 10, 5),
                           wraps=["ribbon"]),
    "Bridal Cascade": dict(inside=cascade, T=(200, 250), cfg=(36, 25, 4, 12, 7),
                           wraps=["handle"]),
    "Ikebana Line":   dict(inside=None, T=(200, 400), cfg=(0, 0, 0, 0, 0),
                           wraps=["bowl", "bottle"]),
    "Solitaire":      dict(inside=None, T=(200, 330), cfg=(0, 0, 0, 0, 0),
                           wraps=["bottle", "glass", "vase"]),
    "Garden Wreath":  dict(inside=wreath, T=(200, 225), cfg=(30, 22, 4, 12, 8),
                           wraps=["wreath"]),
}
LAYOUT_NAMES = list(LAYOUTS)
COLOR_MODES = ["mixed", "vertical ombre", "radial ombre", "rainbow sweep", "monochrome"]


def pack(inside, radii, R, spacing=.8, bbox=(20, 20, 380, 470)):
    placed = []
    for r in radii:
        for _ in range(400):
            x, y = R.uniform(bbox[0], bbox[2]), R.uniform(bbox[1], bbox[3])
            if not inside(x, y):
                continue
            if all(math.hypot(x - a, y - b) >= (r + c) * spacing for a, b, c in placed):
                placed.append((x, y, r))
                break
    return placed


# --------------------------------------------------------------------------
# wraps / containers
# --------------------------------------------------------------------------

def bow(x, y, c, s=1):
    dk = shade(c, -.3)
    b = path("M0,0 C-30,-22 -44,4 -8,6 Z", c, stroke(dk, 1.2))
    b += path("M0,0 C30,-22 44,4 8,6 Z", c, stroke(dk, 1.2))
    b += path("M-3,3 L-20,40 L-12,36 L-8,44 Z", c, stroke(dk, 1))
    b += path("M3,3 L18,42 L11,37 L6,45 Z", c, stroke(dk, 1))
    b += ell(0, 2, 6, 5, dk)
    return g(x, y, b, 0, s)


def catmull(pts):
    d = "M%s,%s" % (f(pts[0][0]), f(pts[0][1]))
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6.0, p1[1] + (p2[1] - p0[1]) / 6.0)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6.0, p2[1] - (p3[1] - p1[1]) / 6.0)
        d += " C%s,%s %s,%s %s,%s" % (f(c1[0]), f(c1[1]), f(c2[0]), f(c2[1]), f(p2[0]), f(p2[1]))
    return d


VASE_PROFILES = {
    "cylinder": [(0, 44), (1, 44)],
    "bulb": [(0, 34), (.12, 30), (.55, 78), (1, 50)],
    "amphora": [(0, 48), (.2, 30), (.6, 72), (1, 38)],
    "trumpet": [(0, 70), (.6, 40), (1, 34)],
    "square": [(0, 60), (1, 60)],
    "hourglass": [(0, 60), (.5, 34), (1, 60)],
}


def vase_shape(cx, top, bottom, prof):
    hgt = bottom - top
    right = [(cx + w, top + t * hgt) for t, w in prof]
    left = [(cx - w, top + t * hgt) for t, w in reversed(prof)]
    d = catmull(right) if len(right) > 2 else "M%s,%s L%s,%s" % (f(right[0][0]), f(right[0][1]), f(right[-1][0]), f(right[-1][1]))
    ld = catmull(left) if len(left) > 2 else "M%s,%s L%s,%s" % (f(left[0][0]), f(left[0][1]), f(left[-1][0]), f(left[-1][1]))
    return d + " L" + ld[1:] + " Z"


def pattern_defs(pid, kind, base, ink):
    if kind == "dots":
        body = '<rect width="18" height="18" fill="%s"/><circle cx="9" cy="9" r="3" fill="%s"/>' % (base, ink)
        return '<pattern id="%s" width="18" height="18" patternUnits="userSpaceOnUse">%s</pattern>' % (pid, body)
    if kind == "stripes":
        body = '<rect width="14" height="14" fill="%s"/><rect width="6" height="14" fill="%s"/>' % (base, ink)
        return '<pattern id="%s" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">%s</pattern>' % (pid, body)
    if kind == "news":
        body = '<rect width="40" height="12" fill="%s"/>' % base
        body += '<rect x="2" y="3" width="16" height="1.4" fill="%s"/><rect x="21" y="3" width="17" height="1.4" fill="%s"/>' % (ink, ink)
        body += '<rect x="2" y="8" width="12" height="1.4" fill="%s"/><rect x="21" y="8" width="14" height="1.4" fill="%s"/>' % (ink, ink)
        return '<pattern id="%s" width="40" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(-8)">%s</pattern>' % (pid, body)
    if kind == "weave":
        body = '<rect width="16" height="16" fill="%s"/>' % base
        body += '<rect x="1" y="1" width="6" height="14" rx="3" fill="%s"/><rect x="9" y="1" width="6" height="14" rx="3" fill="%s"/>' % (shade(base, .15), shade(base, -.12))
        return '<pattern id="%s" width="16" height="16" patternUnits="userSpaceOnUse">%s</pattern>' % (pid, body)
    return ""


def cone(T, wd, back, front, defs, R, pat=None):
    tx, ty = T
    s_back = path("M%s,%s Q%s,%s %s,%s L%s,%s L%s,%s Z" % (
        f(tx - wd - 14), f(ty - 150), f(tx), f(ty - 185 - R.uniform(0, 25)), f(tx + wd + 14), f(ty - 160),
        f(tx + 16), f(ty + 125), f(tx - 16), f(ty + 125)), back, stroke(shade(back, -.25), 1.2))
    fill = "url(#%s)" % pat if pat else front
    s_front = path("M%s,%s Q%s,%s %s,%s L%s,%s L%s,%s Z" % (
        f(tx - wd - 6), f(ty - 35), f(tx - 20), f(ty + 5), f(tx + wd * .85), f(ty - 60),
        f(tx + 16), f(ty + 125), f(tx - 16), f(ty + 125)), fill, stroke(shade(front, -.3), 1.2))
    s_front += path("M%s,%s L%s,%s" % (f(tx - wd * .3), f(ty - 8), f(tx - 4), f(ty + 118)), "none", stroke(shade(front, -.2), 1, ' opacity=".5"'))
    return s_back, s_front


# --------------------------------------------------------------------------
# design composer
# --------------------------------------------------------------------------

SHORT = {"Classic Dome": "Dome", "Grand Tower": "Tower", "Sweetheart": "Heart", "Golden Spiral": "Spiral",
         "Pyramid": "Pyramid", "Wild Meadow": "Meadow", "Cloud Nine": "Cloud", "Peacock Fan": "Fan",
         "Rainbow Arch": "Arch", "Petite Posy": "Posy", "Crescent Moon": "Crescent", "Bridal Cascade": "Cascade",
         "Ikebana Line": "Ikebana", "Solitaire": "Solitaire", "Garden Wreath": "Wreath"}
ADJ = ["Velvet", "Whispering", "Gilded", "Secret", "Moonlit", "Radiant", "Enchanted", "Silken", "Dreamy", "Wild",
       "Royal", "Tender", "Electric", "Hidden", "Painted", "Starlit", "Dusky", "Opal", "Amber", "Crystal",
       "Rustic", "Lush", "Serene", "Fiery", "Sugared", "Midnight", "Morning", "Desert", "Ocean", "Garden"]


def make_design(idx, R):
    lname = R.choice(LAYOUT_NAMES)
    L = LAYOUTS[lname]
    pname = R.choice(list(PALETTES))
    P = PALETTES[pname]
    wrap = R.choice(L["wraps"])
    cmode = R.choice(COLOR_MODES)
    focal = R.choice(FOCAL)
    secs = R.sample([s for s in SECONDARY if s != focal], R.randint(1, 2))
    filler = R.choice(FILLER)
    fol_kinds = R.sample(FOLIAGE, R.randint(1, 3))
    tx, ty = L["T"]
    dark_bg = sum(_rgb(P["bg"][0])) < 200
    flcols = list(P["fl"])
    mono_hue = R.choice(flcols)
    if cmode == "monochrome":
        flcols = [shade(mono_hue, t) for t in (-.25, -.12, 0, .2, .4)]
    acc = P["acc"]

    # ---- positions ------------------------------------------------------
    items = []   # (x, y, r, kind)
    if lname == "Golden Spiral":
        n = R.randint(26, 34)
        for k in range(n):
            a, d = k * 2.39996, 21 * math.sqrt(k + .6)
            r = 40 - 18 * k / n
            kind = focal if k < 4 else (R.choice(secs) if k % 5 else filler)
            items.append((200 + d * math.cos(a), 190 + d * math.sin(a) * .8, r, kind))
    elif lname == "Ikebana Line":
        n = R.randint(3, 6)
        p0, p1, p2 = (R.uniform(90, 140), R.uniform(300, 340)), (R.uniform(140, 260), R.uniform(150, 260)), (R.uniform(260, 320), R.uniform(60, 120))
        if R.random() < .5:
            p0, p2 = (400 - p0[0], p0[1]), (400 - p2[0], p2[1])
        for k in range(n):
            t = k / max(1.0, n - 1.0)
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
            items.append((x, y, 40 - 16 * t + R.uniform(-4, 4), focal if k == 0 else R.choice(secs + [focal])))
    elif lname == "Solitaire":
        items.append((200, 150, R.uniform(62, 74), focal))
    else:
        rf, rs, nf, ns, nfill = L["cfg"]
        radii = [rf * R.uniform(.88, 1.12) for _ in range(nf)]
        radii += [rs * R.uniform(.85, 1.15) for _ in range(ns)]
        kinds = [focal] * nf + [R.choice(secs) for _ in range(ns)]
        spacing = .95 if lname == "Wild Meadow" else .78
        placed = pack(L["inside"], radii, R, spacing)
        for (x, y, r), kd in zip(placed, kinds):
            items.append((x, y, r, kd))
        # gap filling with smaller secondaries
        more = pack(lambda x, y: L["inside"](x, y) and all(math.hypot(x - a, y - b) > c * .85 for a, b, c, _ in items),
                    [rs * .7] * 10, R, .9)
        items += [(x, y, r, R.choice(secs)) for x, y, r in more]
        fills = pack(L["inside"], [22] * nfill, R, .3)
        items = [(x, y, 22, filler) for x, y, r in fills] + items

    # ---- colours ---------------------------------------------------------
    def colour_for(x, y, k):
        if cmode == "vertical ombre":
            t = max(0, min(1, (y - 60) / 360.0))
            return flcols[min(4, int(t * 5))]
        if cmode == "radial ombre":
            t = min(1, math.hypot(x - 200, y - 200) / 170.0)
            return flcols[min(4, int(t * 5))]
        if cmode == "rainbow sweep":
            t = (math.atan2(y - ty, x - tx) + math.pi) / (2 * math.pi)
            return flcols[int(t * 5 * 2) % 5]
        return flcols[k % 5] if cmode == "monochrome" else R.choice(flcols)

    # ---- svg assembly ----------------------------------------------------
    defs, back, mid, front, top = [], [], [], [], []
    bg0, bg1 = P["bg"]
    defs.append('<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (bg0, bg1))
    deco = R.choice(["none", "sun", "arch", "dots", "rays", "frame", "confetti", "stripes"])
    ink = shade(bg1, .2 if dark_bg else -.07)
    back.append('<rect width="400" height="500" fill="url(#bg)"/>')
    if deco == "sun":
        back.append(circ(200, 200, R.uniform(130, 165), mix(acc, bg0, .7), ' opacity=".7"'))
    elif deco == "arch":
        back.append(path("M70,470 L70,190 A130,130 0 0 1 330,190 L330,470 Z", ink))
    elif deco == "dots":
        defs.append('<pattern id="bgd" width="34" height="34" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r="2.2" fill="%s"/><circle cx="25" cy="25" r="2.2" fill="%s"/></pattern>' % (ink, ink))
        back.append('<rect width="400" height="500" fill="url(#bgd)"/>')
    elif deco == "rays":
        for k in range(18):
            a = math.radians(k * 20)
            back.append(path("M200,200 L%s,%s L%s,%s Z" % (f(200 + 600 * math.cos(a)), f(200 + 600 * math.sin(a)),
                                                         f(200 + 600 * math.cos(a + .17)), f(200 + 600 * math.sin(a + .17))), ink, ' opacity=".6"'))
    elif deco == "frame":
        back.append('<rect x="16" y="16" width="368" height="468" rx="10" fill="none"%s/>' % stroke(shade(acc, .2 if dark_bg else 0), 2))
        back.append('<rect x="24" y="24" width="352" height="452" rx="6" fill="none"%s/>' % stroke(shade(acc, .2 if dark_bg else 0), .8))
    elif deco == "confetti":
        for _ in range(40):
            back.append(g(R.uniform(0, 400), R.uniform(0, 500), ell(0, 0, 4, 2.2, R.choice(flcols), ' opacity=".55"'), R.uniform(0, 180)))
    elif deco == "stripes":
        for xx in range(0, 400, 40):
            back.append('<rect x="%d" y="0" width="20" height="500" fill="%s" opacity=".5"/>' % (xx, ink))

    greens = P["gr"]
    stem_col = shade(greens[0], -.15)
    paper_choices = ["#c8a27a", "#f4efe6", "#2b2b2b", shade(acc, .6), shade(flcols[0], .55), "#e9e2d0", "#1f3b2d"]
    paper = R.choice(paper_choices)
    ribbon = R.choice([acc, flcols[0], shade(flcols[3], -.1), "#ffffff", "#b08d57"])

    # ---- special layouts: wreath ----------------------------------------
    if lname == "Garden Wreath":
        mid.append(circ(200, 225, 122, "none", stroke(shade(greens[0], -.35), 7)))
        mid.append(circ(200, 225, 122, "none", stroke(greens[1], 2, ' stroke-dasharray="6 9"')))
        for k in range(36):
            a = k * 10 + R.uniform(-4, 4)
            rr = 122 + R.uniform(-14, 14)
            x, y = 200 + rr * math.cos(math.radians(a)), 225 + rr * math.sin(math.radians(a))
            kd = R.choice(fol_kinds if "grass" not in fol_kinds else ["leaf"])
            ox = math.radians(a + R.choice([-70, 70]))
            mid.append(foliage(kd, x, y, x + 40 * math.cos(ox), y + 40 * math.sin(ox), greens, R))
        top_bow = bow(200, 350 if R.random() < .6 else 100, ribbon, 1.3)
    else:
        top_bow = ""

    # ---- foliage around the head ----------------------------------------
    if lname not in ("Garden Wreath", "Solitaire"):
        inside = L["inside"]
        hx = sum(i[0] for i in items) / max(1, len(items))
        hy = sum(i[1] for i in items) / max(1, len(items))
        nfol = R.randint(7, 14) if lname != "Ikebana Line" else R.randint(2, 4)
        for k in range(nfol):
            if lname == "Ikebana Line":
                ix, iy, _, _ = R.choice(items)
                a = math.atan2(iy - ty, ix - tx) + R.uniform(-.5, .5)
                L2 = math.hypot(ix - tx, iy - ty) * R.uniform(.6, 1.1)
                mid.append(foliage(R.choice(fol_kinds), tx, ty - 5, tx + L2 * math.cos(a), ty - 5 + L2 * math.sin(a), greens, R))
                continue
            a = math.radians(R.uniform(-170, -10)) if lname != "Bridal Cascade" else math.radians(R.uniform(-200, 20))
            sx, sy = hx, hy
            d = 10
            while d < 330:
                px, py = sx + d * math.cos(a), sy + d * math.sin(a)
                if not (inside(px, py) if inside else math.hypot(px - hx, py - hy) < 120):
                    break
                d += 6
            d += R.uniform(15, 45)
            mid.append(foliage(R.choice(fol_kinds), sx, sy, sx + d * math.cos(a), sy + d * math.sin(a), greens, R))
        if lname == "Wild Meadow":
            for _ in range(6):
                a = math.radians(R.uniform(-130, -50))
                d = R.uniform(170, 250)
                mid.append(foliage("grass", tx, ty - 60, tx + d * math.cos(a), ty - 60 + d * math.sin(a), greens, R))

    # ---- stems ------------------------------------------------------------
    stems = []
    if lname not in ("Garden Wreath", "Bridal Cascade"):
        n = len(items)
        for k, (x, y, r, kd) in enumerate(items):
            cx_, cy_ = x * .25 + tx * .75, y * .55 + ty * .45
            stems.append(path("M%s,%s Q%s,%s %s,%s" % (f(x), f(y), f(cx_), f(cy_), f(tx + (k - n / 2.0) * .4), f(ty)), "none", stroke(stem_col, 2.4)))
        bottom = 455 if lname != "Ikebana Line" else ty
        for k in range(min(n, 12)):
            off = (k - min(n, 12) / 2.0) * 3.2
            stems.append(path("M%s,%s L%s,%s" % (f(tx + off * .3), f(ty), f(tx + off), f(bottom + R.uniform(-6, 6))), "none", stroke(shade(stem_col, R.uniform(-.1, .1)), 2.8, ' stroke-linecap="round"')))
        if lname == "Solitaire":
            for side in (-1, 1):
                yy = R.uniform(210, 290)
                stems.append(foliage("leaf", tx, yy, tx + side * 85, yy - 40, greens, R))

    # ---- wraps ------------------------------------------------------------
    wd = 125 if lname not in ("Grand Tower",) else 95
    shadow = ell(tx, 482, 95, 9, "#000000", ' opacity="%s"' % (".25" if dark_bg else ".1"))
    w_back, w_front = [], []
    if wrap in ("kraft", "sleeve", "newspaper", "double"):
        pat = None
        front_col = shade(paper, .1)
        if wrap == "sleeve":
            defs.append(pattern_defs("wp", "dots", shade(flcols[1], .5), shade(acc, -.05)))
            pat, front_col = "wp", shade(flcols[1], .5)
        elif wrap == "newspaper":
            defs.append(pattern_defs("wp", "news", "#f1ece1", "#9a958a"))
            pat, front_col, paper = "wp", "#f1ece1", "#e3dccd"
        b, fr = cone((tx, ty), wd, paper, front_col, defs, R, pat)
        if wrap == "double":
            p2 = R.choice([c for c in paper_choices if c != paper])
            b2, _ = cone((tx, ty), wd + 18, p2, p2, defs, R)
            w_back.append(g(tx, ty + 120, g(-tx, -ty - 120, b2), -9))
        w_back.append(b)
        w_front.append(fr)
        w_front.append('<rect x="%s" y="%s" width="44" height="12" rx="3" fill="%s"%s/>' % (f(tx - 22), f(ty + 32), ribbon, stroke(shade(ribbon, -.3), 1)))
        w_front.append(bow(tx, ty + 36, ribbon))
    elif wrap in ("vase", "glass", "bottle"):
        if wrap == "bottle":
            prof = [(0, 13), (.25, 13), (.4, 50), (1, 52)]
        else:
            prof = VASE_PROFILES[R.choice(list(VASE_PROFILES))]
        top_y = ty - 6
        d = vase_shape(tx, top_y, 478, prof)
        w_front.append(shadow)
        if wrap == "glass":
            w_front.append(path(d, "#dff3f7", ' opacity=".35"' + stroke("#9fc6cf", 2)))
            w_front.append(path(d, "#bfe3ea", ' opacity=".25" transform="translate(0 0)"'.replace(' transform="translate(0 0)"', '')))
            w_front.append('<rect x="%s" y="%s" width="%s" height="2" fill="#8ec5d0" opacity=".7"/>' % (f(tx - 60), f(top_y + 40), f(120)))
            w_front.append(path("M%s,%s L%s,%s" % (f(tx - prof[0][1] * .6), f(top_y + 15), f(tx - prof[0][1] * .5), f(460)), "none", stroke("#ffffff", 4, ' opacity=".5" stroke-linecap="round"')))
        else:
            vc = R.choice([acc, flcols[2], "#f4efe6", "#2b2b2b", "#c96a4b", "#3d5a80", shade(greens[1], -.1)])
            vp = R.choice(["plain", "dots", "stripes", "band"])
            fill = vc
            if vp in ("dots", "stripes"):
                defs.append(pattern_defs("vp", vp, vc, shade(vc, .35 if sum(_rgb(vc)) < 380 else -.2)))
                fill = "url(#vp)"
            w_front.append(path(d, fill, stroke(shade(vc, -.35), 1.5)))
            if vp == "band":
                w_front.append('<clipPath id="vc"><path d="%s"/></clipPath>' % d)
                w_front.append('<rect x="0" y="%s" width="400" height="22" fill="%s" clip-path="url(#vc)"/>' % (f(top_y + (478 - top_y) * .55), shade(vc, .4 if sum(_rgb(vc)) < 380 else -.25)))
            w_front.append(path("M%s,%s Q%s,%s %s,%s" % (f(tx + prof[0][1] * .45), f(top_y + 14), f(tx + prof[0][1] * .75), f(top_y + 80), f(tx + prof[-1][1] * .55), f(465)), "none", stroke("#ffffff", 5, ' opacity=".22" stroke-linecap="round"')))
            w_front.append(ell(tx, top_y, prof[0][1], 5, shade(vc, -.4)))
    elif wrap == "basket":
        bc = "#b88654"
        defs.append(pattern_defs("bw", "weave", bc, ""))
        w_back.append(path("M%s,%s C%s,%s %s,%s %s,%s" % (f(tx - 120), f(ty + 10), f(tx - 140), f(-60), f(tx + 140), f(-60), f(tx + 120), f(ty + 10)), "none", stroke(shade(bc, -.25), 9, ' stroke-linecap="round"')))
        d = "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s Q%s,%s %s,%s Z" % (
            f(tx - 135), f(ty - 5), f(tx + 135), f(ty - 5), f(tx + 130), f(ty + 110), f(tx + 70), f(470),
            f(tx - 70), f(470), f(tx - 130), f(ty + 110), f(tx - 135), f(ty - 5))
        w_front.append(shadow)
        w_front.append(path(d, "url(#bw)", stroke(shade(bc, -.35), 2)))
        w_front.append('<rect x="%s" y="%s" width="280" height="14" rx="7" fill="%s"%s/>' % (f(tx - 140), f(ty - 12), shade(bc, -.15), stroke(shade(bc, -.4), 1.5)))
        if R.random() < .6:
            w_front.append(bow(tx - 105, ty - 5, ribbon, .9))
    elif wrap == "ribbon":
        w_front.append('<rect x="%s" y="%s" width="30" height="34" rx="4" fill="%s"%s/>' % (f(tx - 15), f(ty + 8), ribbon, stroke(shade(ribbon, -.3), 1)))
        w_front.append(bow(tx, ty + 12, ribbon, 1.15))
    elif wrap == "teacup":
        cc = R.choice(["#ffffff", shade(flcols[0], .5), shade(acc, .4), "#bcd4e6"])
        w_front.append(ell(tx, 470, 120, 14, shade(cc, -.1), stroke(shade(cc, -.35), 1.5)))
        w_front.append(circ(tx + 98, ty + 50, 26, "none", stroke(shade(cc, -.2), 11)))
        w_front.append(path("M%s,%s L%s,%s Q%s,%s %s,%s Q%s,%s %s,%s Z" % (
            f(tx - 105), f(ty), f(tx + 105), f(ty), f(tx + 100), f(ty + 100), f(tx), f(ty + 118),
            f(tx - 100), f(ty + 100), f(tx - 105), f(ty)), cc, stroke(shade(cc, -.35), 1.5)))
        w_front.append('<rect x="%s" y="%s" width="210" height="8" fill="%s" opacity=".9"/>' % (f(tx - 105), f(ty + 18), acc))
        w_front.append(ell(tx, ty, 105, 8, shade(cc, -.25)))
    elif wrap == "bowl":
        bc = R.choice(["#2b2b2b", "#e9e2d0", "#3d5a80", "#a44a3f", "#6b705c"])
        w_front.append(shadow)
        w_front.append(path("M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s Q%s,%s %s,%s Z" % (
            f(tx - 130), f(ty), f(tx + 130), f(ty), f(tx + 120), f(470), f(tx + 60), f(474),
            f(tx - 60), f(474), f(tx - 120), f(470), f(tx - 130), f(ty)), bc, stroke(shade(bc, -.3), 1.5)))
        w_front.append(ell(tx, ty, 130, 9, shade(bc, .25)))
    elif wrap == "handle":
        w_back.append('<rect x="%s" y="%s" width="30" height="190" rx="8" fill="%s"%s/>' % (f(tx - 15), f(ty), ribbon, stroke(shade(ribbon, -.3), 1.2)))
        for k in range(8):
            w_back.append(circ(tx, ty + 15 + k * 22, 3, "#fffaf0", stroke("#cfc6b0", .6)))
        w_back.append(bow(tx, ty + 175, ribbon, 1.1))

    # ---- flowers -----------------------------------------------------------
    order = [i for i in items if i[3] in FILLER] + sorted([i for i in items if i[3] not in FILLER], key=lambda i: (i[1], -i[2]))
    flower_svg = []
    for k, (x, y, r, kd) in enumerate(order):
        col = colour_for(x, y, k)
        if kd == "daisy" and cmode == "mixed" and R.random() < .5:
            col = "#ffffff"
        flower_svg.append(g(x, y, FLOWERS[kd](r, col, R, acc)))

    parts = back + w_back + mid + stems + w_front + flower_svg + ([top_bow] if top_bow else [])
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 500" width="400" height="500">'
           '<defs>%s</defs>%s</svg>' % ("".join(defs), "".join(parts)))

    used = sorted({i[3] for i in items})
    name = "%s %s %s" % (R.choice(ADJ), pname.split(" ")[0], SHORT[lname])
    meta = dict(id=idx, file="svg/bouquet-%03d.svg" % idx, name=name, layout=lname, wrap=wrap,
                palette=pname, color_mode=cmode, focal=focal, flowers=used, foliage=fol_kinds, background=deco)
    sig = (lname, wrap, pname, cmode, focal, tuple(sorted(secs)))
    return svg, meta, sig


WRAP_LABELS = {"kraft": "Kraft paper cone", "sleeve": "Polka-dot sleeve", "newspaper": "Newspaper wrap",
               "double": "Double-layer paper", "vase": "Ceramic vase", "glass": "Glass vase", "ribbon": "Ribbon tie",
               "basket": "Woven basket", "teacup": "Teacup", "bowl": "Ikebana bowl", "bottle": "Bud bottle",
               "handle": "Bridal handle", "wreath": "Wreath ring"}


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith(".svg"):
            os.remove(os.path.join(OUT, old))
    seen, names, manifest = set(), set(), []
    seed = 2026
    # round-robin the layouts so every style is well represented
    while len(manifest) < n:
        seed += 1
        R = random.Random(seed)
        svg, meta, sig = make_design(len(manifest) + 1, R)
        want = LAYOUT_NAMES[len(manifest) % len(LAYOUT_NAMES)]
        if meta["layout"] != want or sig in seen:
            continue
        base, k = meta["name"], 2
        while meta["name"] in names:
            meta["name"] = "%s %s" % (base, ["II", "III", "IV", "V", "VI", "VII"][min(k - 2, 5)])
            k += 1
        seen.add(sig)
        names.add(meta["name"])
        meta["seed"] = seed
        meta["wrap_label"] = WRAP_LABELS[meta["wrap"]]
        with open(os.path.join(HERE, meta["file"]), "w") as fh:
            fh.write(svg)
        manifest.append(meta)
    with open(os.path.join(HERE, "manifest.json"), "w") as fh:
        json.dump(manifest, fh, indent=1)
    # script version so index.html also works when opened straight from disk (file://)
    with open(os.path.join(HERE, "manifest.js"), "w") as fh:
        fh.write("window.BOUQUETS = %s;\n" % json.dumps(manifest))
    print("wrote %d designs" % len(manifest))


if __name__ == "__main__":
    main()
