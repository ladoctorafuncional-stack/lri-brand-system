"""Reescribe el lema del logo The Longevity Journal (Lato Bold, trazado) al ancho exacto de la línea divisoria.

Uso: python tools/tlj_lema.py "Actualidad en Medicina de Longevidad Funcional"
Parte de web/src/raw/tlj/logo_tlj_tagline_orig.svg y escribe web/src/img/logo_tlj_tagline.svg.
"""
import os, re, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, "web", "src", "raw", "tlj", "logo_tlj_tagline_orig.svg")
OUT = os.path.join(REPO, "web", "src", "img", "logo_tlj_tagline.svg")
FONT = os.path.join(REPO, "web", "src", "raw", "tlj", "lato-700.ttf")

LINE_X0, LINE_X1 = 0.0, 898.0      # rect x=0 width=898 en el SVG original
TOP = 487.36                       # borde superior del lema original (mantiene la separación con la línea)


def text_path(text, font):
    gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    # trazado en unidades de fuente, con el eje y invertido (SVG)
    pen = SVGPathPen(gs)
    bounds = BoundsPen(gs)
    x = 0
    for ch in text:
        g = cmap[ord(ch)]
        for p in (pen, bounds):
            gs[g].draw(TransformPen(p, (1, 0, 0, -1, x, 0)))
        x += hmtx[g][0]
    return pen.getCommands(), bounds.bounds


def main():
    text = sys.argv[1] if len(sys.argv) > 1 else "Actualidad en Medicina de Longevidad Funcional"
    font = TTFont(FONT)
    d, (xmin, ymin, xmax, ymax) = text_path(text, font)
    k = (LINE_X1 - LINE_X0) / (xmax - xmin)
    tx, ty = LINE_X0 - xmin * k, TOP - ymin * k
    s = open(SRC, encoding="utf-8").read()
    i = s.index('<path', s.index('<rect'))
    j = s.index('/>', i) + 2
    fill = re.search(r'fill="([^"]+)"', s[i:j])
    fill = fill.group(1) if fill else "#FFFFFF"
    g = '<path transform="matrix(%.6f 0 0 %.6f %.3f %.3f)" fill="%s" d="%s"/>' % (k, k, tx, ty, fill, d)
    s = s[:i] + g + s[j:]
    bottom = TOP + (ymax - ymin) * k + 4
    s = re.sub(r'viewBox="-4\.00 14\.51 963\.93 [\d.]+" width="964" height="\d+"',
               'viewBox="-4.00 14.51 963.93 %.2f" width="964" height="%d"' % (bottom - 14.51, round(bottom - 14.51)), s)
    s = s.replace("<title>The Longevity Journal</title>", "<title>The Longevity Journal, %s</title>" % text)
    open(OUT, "w", encoding="utf-8").write(s)
    print("ok", text, "escala %.4f" % k, "alto lema %.1f" % ((ymax - ymin) * k))


if __name__ == "__main__":
    main()
