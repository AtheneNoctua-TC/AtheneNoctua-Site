"""Chouettes du logo (drachme). Usage : python logo/build.py  (pip install fonttools)
Repère : unités de la police, haut des capitales y=0, ligne de base y=722.
Chouette : x=0 = point d'ancrage près du bord gauche du A ; ce qui passe derrière le A est masqué."""
import math, random, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

OUT = Path(__file__).parent
FONTS = Path("E:/Dropbox/Documents/JV/AtheneNoctua/Londrina_Solid")
INK, W, BASE, GAP = "#3e4837", 34, 722, 34


def glyphs(weight, text, x):
    f = TTFont(FONTS / f"LondrinaSolid-{weight}.ttf")
    gs, cmap, out = f.getGlyphSet(), f.getBestCmap(), ""
    for c in text:
        g = gs[cmap[ord(c)]]
        pen = SVGPathPen(gs)
        g.draw(pen)
        out += f'<path transform="translate({x} {BASE}) scale(1 -1)" d="{pen.getCommands()}"/>'
        x += g.width
    return out, x


# --- trait à la main ---------------------------------------------------------
def ink(pts, closed=False, w=W, wob=6):
    """Courbe lissée (Catmull-Rom) passant par pts, avec un léger tremblé reproductible."""
    rnd = random.Random(str(pts))
    j = lambda p: (p[0] + rnd.uniform(-wob, wob), p[1] + rnd.uniform(-wob, wob))
    p = [j(q) for q in pts]
    n = len(p)
    at = lambda i: p[i % n] if closed else p[min(max(i, 0), n - 1)]
    d = "M%.0f %.0f" % p[0]
    for i in range(n if closed else n - 1):
        a, b, c, e = at(i - 1), at(i), at(i + 1), at(i + 2)
        c1 = (b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6)
        c2 = (c[0] - (e[0] - b[0]) / 6, c[1] - (e[1] - b[1]) / 6)
        d += "C%.0f %.0f %.0f %.0f %.0f %.0f" % (*c1, *c2, *c)
    return f'<path d="{d}{"Z" if closed else ""}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def line(*pts, **k):
    """Segments droits (angles vifs) : une courbe par segment, avec un point milieu."""
    return "".join(ink([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], **k) for a, b in zip(pts, pts[1:]))


def ring(cx, cy, rx, ry=None, n=9, **k):
    ry = ry or rx
    return ink([(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)], closed=True, **k)


def dot(cx, cy, r):
    rnd = random.Random(f"{cx},{cy}")
    pts = [(cx + r * math.cos(i * math.pi / 4) * rnd.uniform(.9, 1.1), cy + r * math.sin(i * math.pi / 4) * rnd.uniform(.9, 1.1)) for i in range(8)]
    return ink(pts, closed=True, w=12, wob=0).replace('fill="none"', f'fill="{INK}"')


# --- la chouette du drachme ---------------------------------------------------
# x=0 : ancre près du A ; le bord de masquage va de x=50 (y=18) à x=-92 (ligne de base).
def drachme():
    s = ink([(55, 70), (-30, 34), (-130, 27), (-222, 48), (-284, 105), (-306, 185), (-296, 262),
             (-264, 318), (-242, 365), (-252, 420), (-236, 480), (-192, 535), (-125, 580), (-52, 600)])   # crâne + poitrail
    s += ink([(-284, 106), (-236, 82), (-188, 79), (-146, 98), (-122, 128), (-98, 98), (-54, 82), (-8, 92), (32, 128)])  # sourcils
    s += ring(-196, 200, 62) + dot(-196, 200, 25) + ring(-48, 200, 62) + dot(-48, 200, 25)
    s += line((-146, 270), (-122, 322), (-98, 270))                                                # bec
    s += ink([(30, 305), (-62, 345), (-142, 395), (-158, 458), (-112, 520), (-30, 580)])           # aile
    s += ink([(-108, 412), (-72, 468), (10, 530)]) + ink([(-66, 390), (-30, 440), (30, 485)])       # rémiges
    for x, y in [(-208, 376), (-210, 430), (-192, 480)]:
        s += dot(x, y, 15)                                                                         # perles
    s += line((-196, 538), (-170, 628), (-134, 576), w=26)                                        # touffe de la cuisse
    s += ink([(-166, 612), (-174, 655), (-166, 694)], w=38)                                        # tarse
    for orteil in ([(-166, 694), (-208, 694), (-246, 704), (-258, 722)],                           # doigts et griffes
                   [(-166, 694), (-190, 710), (-206, 716), (-210, 730)],
                   [(-166, 694), (-142, 704), (-122, 708), (-116, 724)]):
        s += ink(orteil, w=26, wob=2)
    return "drachme", s


def build(nom, trait, words, path):
    ax = 560                                  # abscisse du A
    thick, x = glyphs("Black", words[0], ax)
    thin, end = glyphs("Thin", words[1], x)
    ox = ax + 50
    # bord gauche du A (contour de la police), décalé de GAP
    bord = [(133, 704), (95, 576), (71.5, 461), (48, 346), (22, 191), (0, 65), (-8, 0), (-8, -200)]
    pts = [(-900, -300), (ax + 133 - GAP, -300)] + [(ax + fx - GAP, BASE - fy) for fx, fy in bord] + [(-900, 922)]
    clip = " ".join(f"{a:.0f},{b:.0f}" for a, b in pts)
    vb, tw = f"272 0 {end - 268} 752", end - 268
    path.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{tw}" height="752" fill="{INK}">'
        f'<clipPath id="c-{path.stem}"><polygon points="{clip}"/></clipPath>'
        f'<g clip-path="url(#c-{path.stem})"><g transform="translate({ox} 0)">{trait}</g></g>'
        f"{thick}{thin}</svg>", encoding="utf-8")


html = ('<meta charset="utf-8"><body style="margin:24px;background:#f4f1e8;font:20px sans-serif;color:#3e4837">')
for make in (drachme,):
    nom, trait = make()
    build(nom, trait, ("ATHENE", "NOCTUA"), OUT / f"{nom}.svg")
    build(nom, trait, ("A", "N"), OUT / f"{nom}-icone.svg")
    html += (f'<p style="margin:30px 0 6px"><b>{nom}</b></p><div style="display:flex;gap:36px;align-items:center">'
             f'<img src="{nom}.svg" height="130"><img src="{nom}-icone.svg" height="220">'
             f'<img src="{nom}-icone.svg" height="48"></div>')
(OUT / "planche.html").write_text(html, encoding="utf-8")
assert all((OUT / f"{n}{v}.svg").exists() for n in ("drachme",) for v in ("", "-icone"))
