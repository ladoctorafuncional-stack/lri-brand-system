"""Construye el vector EXACTO del logo LRI a partir de fit.json (medidas del original).
Cada letra se coloca en la posición medida de su centroide; nada se reinterpreta."""
import os, json, statistics
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.statisticsPen import StatisticsPen
from fontTools.misc.transform import Transform

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "LRI_Logos")
S = 10.0   # el vector se escribe a 10× las coordenadas del original (557×253 → 5570×2530)

COLORS = {"petroleo": "#014655", "navy-profundo": "#1A2730", "perla": "#DCE0E3", "plata": "#D3DADF", "blanco": "#FFFFFF", "negro": "#000000"}


def fmt(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def build():
    fit = json.load(open(os.path.join(HERE, "fit.json")))
    paths, bb = [], [1e9, 1e9, -1e9, -1e9]
    log = {}
    for text, L in fit["lines"].items():
        t = TTFont(os.path.join(HERE, "fonts", f"Poppins-{L['weight']}.ttf"))
        gs, cmap, k = t.getGlyphSet(), t.getBestCmap(), L["k"]
        stats = []
        for ch in text:
            p = StatisticsPen(glyphset=gs); gs[cmap[ord(ch)]].draw(p); stats.append(p)
        # línea base: mediana de las estimaciones por letra (y_img = base − meanY·k)
        bases = [g["my"] + s.meanY * k for g, s in zip(L["glyphs"], stats)]
        base = statistics.median(bases)
        pen = SVGPathPen(gs, ntos=fmt); bp = BoundsPen(gs)
        xs = []
        for ch, g, s in zip(text, L["glyphs"], stats):
            ox = g["mx"] - s.meanX * k            # origen del glifo, en px del original
            xs.append(ox)
            T = Transform().scale(S).translate(ox, base).scale(k, -k)
            gs[cmap[ord(ch)]].draw(TransformPen(pen, T)); gs[cmap[ord(ch)]].draw(TransformPen(bp, T))
        paths.append(pen.getCommands())
        b = bp.bounds
        bb = [min(bb[0], b[0]), min(bb[1], b[1]), max(bb[2], b[2]), max(bb[3], b[3])]
        log[text] = {"peso": f"Poppins {L['weight']}", "cuerpo_px": round(1000 * k, 2),
                     "altura_mayuscula_px": round(t['OS/2'].sCapHeight * k, 2),
                     "dispersion_linea_base_px": round(max(bases) - min(bases), 2)}
    rects = []
    for r in fit["rules"]:
        x, y, w, h = r["x0"] * S, (r["cy"] - r["t"] / 2) * S, (r["x1"] - r["x0"]) * S, r["t"] * S
        rects.append((x, y, w, h))
        bb = [min(bb[0], x), min(bb[1], y), max(bb[2], x + w), max(bb[3], y + h)]
    return paths, rects, bb, log


def svg(paths, rects, bb, color, title, viewbox=None):
    x0, y0, x1, y1 = viewbox or bb
    w, h = x1 - x0, y1 - y0
    body = "".join(f'<path d="{d}"/>' for d in paths) + "".join(
        f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(rw)}" height="{fmt(rh)}"/>' for x, y, rw, rh in rects)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{fmt(x0)} {fmt(y0)} {fmt(w)} {fmt(h)}" '
            f'width="{fmt(w / S)}" height="{fmt(h / S)}"><title>{title}</title><g fill="{color}">{body}</g></svg>')


if __name__ == "__main__":
    paths, rects, bb, log = build()
    print(json.dumps(log, indent=1, ensure_ascii=False))
    # 1) Versión de verificación: mismo lienzo que el original (557×253) para superponer
    fit = json.load(open(os.path.join(HERE, "fit.json")))
    open(os.path.join(HERE, "check_same_canvas.svg"), "w", encoding="utf-8").write(
        svg(paths, rects, bb, "#000000", "check", (0, 0, fit["W"] * S, fit["H"] * S)))
    # 2) Entregables: recorte a la tinta, una por color
    d = os.path.join(OUT, "SVG"); os.makedirs(d, exist_ok=True)
    for name, col in COLORS.items():
        open(os.path.join(d, f"LRI_logo_{name}.svg"), "w", encoding="utf-8").write(
            svg(paths, rects, bb, col, f"Longevity Research Institute — logo ({name})"))
    print("bbox (px originales):", [round(v / S, 2) for v in bb])
