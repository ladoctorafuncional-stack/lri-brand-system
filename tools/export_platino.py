"""Exporta el logo LRI en las tintas de Platino Glacial → LRI_Logos/Platino_Glacial/{SVG,PNG,PDF}.

El dibujo es el vector maestro (LRI_Logos/SVG); solo cambia la tinta. La versión platino usa el mismo
degradado metálico de la web y del manual.
Uso: python tools/export_platino.py   (requiere Playwright + Chrome)
"""
import os, re, pathlib
from playwright.sync_api import sync_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, "LRI_Logos", "SVG", "LRI_logo_perla.svg")
OUT = os.path.join(REPO, "LRI_Logos", "Platino_Glacial")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
VB = "217.27 151.94 5153.75 2158.64"
W, H = 5153.75, 2158.64
PX = 3100

METAL = ('<defs><linearGradient id="platino" x1="0" y1="0" x2="1" y2=".35">'
         '<stop offset="0" stop-color="#9AA3AB"/><stop offset=".22" stop-color="#F2F5F7"/><stop offset=".4" stop-color="#B9C0C7"/>'
         '<stop offset=".58" stop-color="#FFFFFF"/><stop offset=".8" stop-color="#A7B0B8"/><stop offset="1" stop-color="#E3E8EC"/></linearGradient></defs>')
INKS = [("abisal", "#13202D", "principal, sobre blanco, papel o hielo"),
        ("platino", "url(#platino)", "metálico, sobre abisal o noche"),
        ("acero", "#3E5F7A", "sobre plata o hielo"),
        ("hielo", "#D8E4EC", "sobre acero, degradados o foto con velo"),
        ("blanco", "#FFFFFF", "sobre fotografía con velo"),
        ("negro", "#000000", "una sola tinta")]


def main():
    inner = re.search(r"<g[^>]*>(.*)</g>", open(SRC, encoding="utf-8").read(), re.S).group(1)
    for d in ("SVG", "PNG", "PDF"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        for name, fill, use in INKS:
            svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" width="%.2f" height="%.2f"><title>Longevity Research Institute — logo (%s)</title>%s<g fill="%s">%s</g></svg>'
                   % (VB, W / 10, H / 10, name, METAL if name == "platino" else "", fill, inner))
            sp = os.path.join(OUT, "SVG", "LRI_logo_%s.svg" % name)
            open(sp, "w", encoding="utf-8").write(svg)
            h = round(PX * H / W)
            pg = b.new_page(viewport={"width": PX, "height": h})
            pg.set_content('<html><body style="margin:0;background:transparent">%s</body></html>' % svg.replace('width="%.2f" height="%.2f"' % (W / 10, H / 10), 'width="%d" height="%d"' % (PX, h)))
            pg.screenshot(path=os.path.join(OUT, "PNG", "LRI_logo_%s.png" % name), omit_background=True)
            mm_w, mm_h = 200, 200 * H / W
            pg.set_content('<html><head><style>@page{size:%.2fmm %.2fmm;margin:0}body{margin:0}</style></head><body>%s</body></html>'
                           % (mm_w, mm_h, svg.replace('width="%.2f" height="%.2f"' % (W / 10, H / 10), 'width="%.2fmm" height="%.2fmm"' % (mm_w, mm_h))))
            pg.pdf(path=os.path.join(OUT, "PDF", "LRI_logo_%s.pdf" % name), width="%.2fmm" % mm_w, height="%.2fmm" % (mm_h + .5), print_background=False)
            pg.close()
            print(name, use)
        b.close()
    open(os.path.join(OUT, "LEEME.txt"), "w", encoding="utf-8").write(
        "LONGEVITY RESEARCH INSTITUTE — LOGO EN TINTAS PLATINO GLACIAL (paleta definitiva)\n"
        + "=" * 78 + "\n\nMismo vector maestro de LRI_Logos/SVG: el dibujo no cambia, solo la tinta.\n\n"
        + "".join("  %-8s %-16s %s\n" % (n, f if f.startswith("#") else "degradado platino", u) for n, f, u in INKS)
        + "\nSVG/  vector maestro · PNG/  fondo transparente, %d px de ancho · PDF/  vector para imprenta (200 mm)\n" % PX
        + "La versión platino en impresos se resuelve con foil o tinta metálica; el PDF usa el degradado de pantalla.\n")


if __name__ == "__main__":
    main()
