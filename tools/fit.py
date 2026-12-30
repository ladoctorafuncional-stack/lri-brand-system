"""Mide el logo original (raster) y ajusta Poppins letra por letra.

Para cada glifo del original: área de tinta, centroide y desviación estándar (momentos de
cobertura, precisión subpíxel). Para cada peso de Poppins: los mismos momentos calculados
analíticamente sobre el contorno vectorial (StatisticsPen). El tamaño sale de la altura
(sd vertical), el peso del área y la posición del centroide.
"""
import os, json, math
from collections import deque
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.pens.statisticsPen import StatisticsPen

HERE = os.path.dirname(os.path.abspath(__file__))
WEIGHTS = ["Thin", "ExtraLight", "Light", "Regular", "Medium", "SemiBold", "Bold", "ExtraBold", "Black"]
LINES = [("LONGEVITY", (13, 85)), ("RESEARCH", (101, 181)), ("INSTITUTE", (205, 237))]


def coverage_map(path):
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    bg.alpha_composite(im)
    g = bg.convert("L")
    W, H = g.size
    px = g.load()
    cov = [[0.0] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            c = 1 - px[x, y] / 255.0
            cov[y][x] = c if c > 0.03 else 0.0
    return cov, W, H


def components(cov, W, H, y0, y1):
    seen = set(); comps = []
    for y in range(y0, y1):
        for x in range(W):
            if cov[y][x] > 0 and (x, y) not in seen:
                q = deque([(x, y)]); seen.add((x, y)); pts = []
                while q:
                    cx, cy = q.popleft(); pts.append((cx, cy))
                    for dx in (-1, 0, 1):
                        for dy in (-1, 0, 1):
                            nx, ny = cx + dx, cy + dy
                            if 0 <= nx < W and y0 - 3 <= ny < min(H, y1 + 3) and (nx, ny) not in seen and cov[ny][nx] > 0:
                                seen.add((nx, ny)); q.append((nx, ny))
                comps.append(pts)
    return comps


def moments(cov, pts):
    A = sum(cov[y][x] for x, y in pts)
    mx = sum(cov[y][x] * (x + 0.5) for x, y in pts) / A
    my = sum(cov[y][x] * (y + 0.5) for x, y in pts) / A
    vx = sum(cov[y][x] * (x + 0.5 - mx) ** 2 for x, y in pts) / A
    vy = sum(cov[y][x] * (y + 0.5 - my) ** 2 for x, y in pts) / A
    xs = [x for x, _ in pts]
    return {"A": A, "mx": mx, "my": my, "sx": math.sqrt(vx), "sy": math.sqrt(vy), "x0": min(xs), "x1": max(xs) + 1}


_font_cache = {}
def glyph_stats(weight, ch):
    if weight not in _font_cache:
        t = TTFont(os.path.join(HERE, "fonts", f"Poppins-{weight}.ttf"))
        _font_cache[weight] = (t, t.getGlyphSet(), t.getBestCmap())
    t, gs, cmap = _font_cache[weight]
    p = StatisticsPen(glyphset=gs)
    gs[cmap[ord(ch)]].draw(p)
    # unidades de fuente (UPM 1000), eje y hacia arriba
    return {"A": abs(p.area), "mx": p.meanX, "my": p.meanY, "sx": p.stddevX, "sy": p.stddevY}


def fit_line(text, glyphs):
    """Para cada peso: escala por sd vertical (mediana) y error de área / sd horizontal."""
    res = []
    for w in WEIGHTS:
        st = [glyph_stats(w, ch) for ch in text]
        k = sorted(g["sy"] / s["sy"] for g, s in zip(glyphs, st))[len(st) // 2]   # px por unidad
        errA = sum(abs(g["A"] - s["A"] * k * k) / g["A"] for g, s in zip(glyphs, st)) / len(st)
        errX = sum(abs(g["sx"] - s["sx"] * k) / g["sx"] for g, s in zip(glyphs, st)) / len(st)
        res.append((errA + errX, errA, errX, w, k))
    res.sort()
    return res


if __name__ == "__main__":
    cov, W, H = coverage_map(os.path.join(HERE, "original_LRI.png"))
    report = {"W": W, "H": H, "lines": {}, "rules": []}
    for text, (y0, y1) in LINES:
        comps = components(cov, W, H, y0, y1)
        ms = sorted((moments(cov, c) for c in comps if sum(cov[y][x] for x, y in c) > 2), key=lambda m: m["mx"])
        rules = [m for m in ms if (m["x1"] - m["x0"]) > 40 and m["sy"] < 2]
        glyphs = [m for m in ms if m not in rules]
        print(f"\n{text}: {len(glyphs)} glifos detectados (esperados {len(text)}), {len(rules)} filetes")
        if len(glyphs) != len(text):
            for m in glyphs: print("  ", {k: round(v, 2) for k, v in m.items()})
            continue
        ranking = fit_line(text, glyphs)
        for r in ranking[:3]:
            print(f"  {r[3]:<10} err={r[0]:.3f} (área {r[1]:.3f}, ancho {r[2]:.3f})  escala={r[4]:.5f} px/u")
        best = ranking[0]
        report["lines"][text] = {"weight": best[3], "k": best[4], "glyphs": glyphs}
        for m in rules:
            ys = [(y, sum(cov[y][x] for x in range(int(m["x0"]), int(m["x1"])))) for y in range(y0 - 3, y1 + 3)]
            thick = sum(v for _, v in ys) / (m["x1"] - m["x0"])
            # extremos subpíxel: cobertura total de la columna / grosor
            def colsum(x): return sum(cov[y][x] for y in range(y0 - 3, y1 + 3))
            xl = m["x0"] + (1 - colsum(m["x0"]) / thick)
            xr = m["x1"] - (1 - colsum(m["x1"] - 1) / thick)
            report["rules"].append({"x0": xl, "x1": xr, "cy": m["my"], "t": thick})
            print(f"  filete x {xl:.2f}→{xr:.2f}  y centro {m['my']:.2f}  grosor {thick:.2f}px")
    json.dump(report, open(os.path.join(HERE, "fit.json"), "w"), indent=1)
