"""Exporta LRI_Logos/SVG/*.svg → PNG transparente (3000 px) y PDF vectorial. Genera hoja de colores."""
import os, re, subprocess, threading
from concurrent.futures import ThreadPoolExecutor
from proof import CHROME, shot

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(os.path.dirname(HERE), "LRI_Logos")
SVG, PNG, PDF, TMP = (os.path.join(ROOT, "SVG"), os.path.join(ROOT, "PNG"), os.path.join(ROOT, "PDF"), os.path.join(HERE, "tmp2"))
for d in (PNG, PDF, TMP):
    os.makedirs(d, exist_ok=True)
LONG = 3000


def chrome(args):
    prof = os.path.join(TMP, f"prof_{threading.get_ident()}")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={prof}",
                    "--no-first-run", *args], capture_output=True, timeout=90)


def url(p):
    return "file:///" + p.replace("\\", "/")


def export_one(fname):
    base = fname[:-4]
    svg = open(os.path.join(SVG, fname), encoding="utf-8").read()
    w, h = map(float, re.search(r'width="([\d.]+)" height="([\d.]+)"', svg).groups())
    inner = re.sub(r'width="[\d.]+" height="[\d.]+"', 'width="100%" height="100%"', svg, count=1)
    # PNG: tinta a 3000 px de ancho + 2 % de aire transparente para no recortar el antialias
    k = 1000 / w; pad = 20
    cw, ch = round(w * k + 2 * pad), round(h * k + 2 * pad)
    hp = os.path.join(TMP, base + "_png.html")
    open(hp, "w", encoding="utf-8").write(
        f"<html><head><style>html,body{{margin:0;background:transparent}}div{{position:absolute;left:{pad}px;top:{pad}px;"
        f"width:{w*k}px;height:{h*k}px}}</style></head><body><div>{inner}</div></body></html>")
    chrome([f"--screenshot={os.path.join(PNG, base + '.png')}", f"--window-size={cw},{ch}",
            f"--force-device-scale-factor={LONG / 1000}", "--default-background-color=00000000", url(hp)])
    # PDF vectorial (página = tamaño del logo)
    hp = os.path.join(TMP, base + "_pdf.html")
    open(hp, "w", encoding="utf-8").write(
        f"<html><head><style>@page{{size:{w}px {h}px;margin:0}}html,body{{margin:0}}svg{{display:block;width:{w}px;"
        f"height:{h}px}}</style></head><body>{svg}</body></html>")
    chrome([f"--print-to-pdf={os.path.join(PDF, base + '.pdf')}", "--no-pdf-header-footer", url(hp)])
    return base


def color_sheet():
    tiles = [("petroleo", "#FFFFFF", "Petróleo · principal"), ("petroleo", "#F7F8FC", "Petróleo sobre glaciar"),
             ("navy-profundo", "#DCE0E3", "Navy profundo sobre perla"), ("perla", "#1A2730", "Perla sobre navy profundo"),
             ("plata", "#014655", "Plata · foil sobre petróleo"), ("blanco", "#6A9099", "Blanco sobre teal / foto")]
    cells = "".join(
        f"<div style='background:{bg};height:300px;border-radius:14px;position:relative;display:flex;align-items:center;"
        f"justify-content:center;{'border:1px solid #DCE0E3;' if bg == '#FFFFFF' else ''}'>"
        f"<div style='width:62%'>{re.sub(r'width=\"[\\d.]+\" height=\"[\\d.]+\"', 'width=\"100%\"', open(os.path.join(SVG, f'LRI_logo_{v}.svg'), encoding='utf-8').read(), count=1)}</div>"
        f"<span style='position:absolute;left:16px;bottom:12px;font:500 12px sans-serif;letter-spacing:.1em;"
        f"text-transform:uppercase;color:{'#4E6E76' if bg in ('#FFFFFF', '#F7F8FC', '#DCE0E3') else '#DCE0E3'}'>{cap}</span></div>"
        for v, bg, cap in tiles)
    p = os.path.join(ROOT, "LRI_logo_colores.html")
    open(p, "w", encoding="utf-8").write(
        f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>LRI · Logo en colores</title></head>"
        f"<body style='margin:0;padding:30px;background:#fff'><style>svg{{width:100%;height:auto;display:block}}</style><div style='display:grid;grid-template-columns:repeat(3,1fr);"
        f"gap:20px'>{cells}</div></body></html>")
    shot(p, os.path.join(ROOT, "LRI_logo_colores.png"), 1500, 700)


if __name__ == "__main__":
    files = sorted(f for f in os.listdir(SVG) if f.endswith(".svg"))
    with ThreadPoolExecutor(5) as ex:
        print(list(ex.map(export_one, files)))
    color_sheet()
