"""Etiqueta v2 (BORRADOR en votación; uso: python tools/etiquetas_v2_borrador.py <carpeta_salida>): logo y producto más grandes; conservación en columnas verticales;
'Bajo fórmula médica' pasa al pie; referencia vertical junto al código de barras."""
import os, re, sys
sys.path.insert(0, "tools")
import etiquetas as e
from etiquetas import W, H, XR, LOTW, BANDA_TOP, BANDA_W, BANDA_DY, FOIL, FOIL_FILETE, NEGRO, ACERO, fuente, svg_barras

NIEBLA = "#8FA9BC"
TOP, FONDO = 2.6, 24.6          # zona de contenido (lienzo, mm): del filete a la banda
LOGO_W = 28.0
LOGO_H = LOGO_W * 2158.64 / 5153.75
BAR_X, BAR_W = 54.0, 3.9
REF_X = 58.2
INFO_DER = 53.2                 # borde derecho del bloque vertical de conservación


def logo_color(c_long, c_res, c_inst):
    s = re.sub(r"<title>.*?</title>", "", open(os.path.join(e.LOGOS, "LRI_logo_acero.svg"), encoding="utf-8").read())
    s = s.replace('<g fill="#3E5F7A">', "<g>")
    ps = list(re.finditer(r"<path ", s))
    for m, c in reversed(list(zip(ps, (c_long, c_res, c_inst)))):
        s = s[:m.start()] + '<path fill="%s" ' % c + s[m.end():]
    s = s.replace("<rect ", '<rect fill="%s" ' % c_inst)
    return re.sub(r'width="[^"]+" height="[^"]+"', 'width="100%" height="100%" overflow="visible" style="overflow:visible;display:block"', s, count=1)


HIELO = "#D8E4EC"
PALETA = dict(fondo="#fff", nombre=ACERO, caja=ACERO, lote_bg="#EAF0F5", lote_tx=ACERO, lote_lb="#4A6378")
PALETA_2 = dict(fondo=HIELO, nombre=NIEBLA, caja=NIEBLA, lote_bg=NIEBLA, lote_tx="#fff", lote_lb="#fff")


def html(p, modo, logo_svg, c=PALETA):
    mascara = modo == "foil"
    via = '<div class="sb">%s</div>' % p["via"][0] + "".join("<div>%s</div>" % v for v in p["via"][1:])
    info = '<div>%s</div><div class="sb">Conservar entre %s</div>' % (p["aviso"], p["temp"])
    vert = "writing-mode:vertical-rl;transform:rotate(180deg)"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Poppins;font-weight:400;src:url({fuente('Poppins-Regular.ttf')})}}
@font-face{{font-family:Poppins;font-weight:600;src:url({fuente('Poppins-SemiBold.ttf')})}}
@font-face{{font-family:Mono;font-weight:500;src:url({fuente('IBMPlexMono-Medium.ttf')})}}
@page{{size:{W:.3f}mm {H:.3f}mm;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W:.3f}mm;height:{H:.3f}mm}}
body{{position:relative;overflow:hidden;background:{c["fondo"]};font-family:Poppins;color:{NEGRO};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.a{{position:absolute;white-space:nowrap}}
.foil{{background:{FOIL}}}
.filete{{background:{FOIL_FILETE}}}
.b{{color:#fff;font-weight:600;text-shadow:0 0 .3mm rgba(20,24,28,.4)}}
.mono{{font-family:Mono;font-weight:500;letter-spacing:.06em}}
.sb{{font-weight:600}}
body.mascara .a{{color:transparent!important;text-shadow:none!important}}
body.mascara .foil,body.mascara .filete{{background:#000!important}}
body.mascara .tinta,body.mascara .lote{{visibility:hidden}}
body.mascara .foil.b{{color:#fff!important}}
</style></head><body class="{'mascara' if mascara else ''}">
<div class="a filete" style="left:0;top:0;width:{XR:.3f}mm;height:1.2mm"></div>

<div class="a" id="logo" style="left:2.8mm;top:{TOP}mm;width:{LOGO_W}mm;height:{LOGO_H:.3f}mm">{e.logo('negro') if mascara else logo_svg}</div>
<div class="a" id="pep" style="left:2.8mm;width:{LOGO_W}mm;bottom:{H - FONDO:.3f}mm;display:flex;flex-direction:column;align-items:center;gap:.6mm">
  <div class="sb" style="font-size:15pt;line-height:.78;letter-spacing:-.01em;color:{c['nombre']};text-align:center">{p['nombre']}</div>
  <div class="b tinta" style="height:5.2mm;padding:0 2.2mm;border-radius:.6mm;background:{c['caja']};text-shadow:none;font-size:10pt;line-height:5.2mm">{p['caja']}</div></div>
<div class="a" id="via" style="left:34mm;top:1.2mm;height:{BANDA_TOP - 1.2:.3f}mm;{vert};text-align:center;font-size:6pt;line-height:1.22">{via}</div>
<div class="a tinta" id="filo" style="left:40mm;top:{TOP}mm;width:.15mm;height:{FONDO - TOP:.3f}mm;background:{c.get("filo", NIEBLA)}"></div>

<!-- conservación: columnas verticales que se leen de abajo hacia arriba, arrancando en la base del recuadro -->
<div class="a" id="info" style="left:44mm;top:{TOP}mm;height:{FONDO - TOP:.3f}mm;{vert};font-size:5pt;line-height:1.2">{info}</div>

<div class="a" id="barras" style="left:{BAR_X}mm;top:{TOP}mm">{svg_barras(p['ref'], round(FONDO - TOP, 3), BAR_W)}</div>
<div class="a mono" id="refcol" style="left:{REF_X}mm;top:{TOP}mm;height:{FONDO - TOP:.3f}mm;{vert};line-height:1.45mm">
  <div style="font-size:4.2pt">Ref. {p['ref']}</div><div style="font-size:3.8pt;color:{ACERO}">{p['arte']}</div></div>

<div class="a foil b" style="left:2.8mm;top:{BANDA_TOP:.3f}mm;width:{BANDA_W:.3f}mm;height:2.8mm;border-radius:.4mm;font-size:5.2pt;line-height:2.8mm;text-align:center"><span id="bandatx" style="position:relative;top:{BANDA_DY}mm">{p['banda']}</span></div>
<div class="a" id="pie" style="left:2.8mm;top:{H - 2.3:.3f}mm;font-size:3.7pt;line-height:1">
  <span class="sb">Uso exclusivo en investigación clínica, bajo fórmula médica</span> · Longevity Research Institute</div>

<div class="a lote" style="left:{XR:.3f}mm;top:0;width:{LOTW}mm;height:{H:.3f}mm;background:{c['lote_bg']};border-left:.25mm solid #B9C0C7"></div>
<div class="a mono lote" style="left:{XR + 1.9:.3f}mm;top:1.8mm;height:{H - 3.6:.3f}mm;{vert};font-size:4.4pt;color:{c['lote_lb']};line-height:3.3mm">
  <div>LOT:</div><div>EXP:</div></div>
<div class="a mono lote" style="left:{XR + 1.9:.3f}mm;top:1.8mm;height:{H - 3.6:.3f}mm;{vert};font-size:7.2pt;color:{c['lote_tx']};line-height:3.3mm;text-align:right;letter-spacing:.16em">
  <div>XXXXXX</div><div>AAAA-MM</div></div>
<script>document.fonts.ready.then(() => {{
const mm = 96 / 25.4, pt = 96 / 72;
const R = el => {{ const rg = document.createRange(); rg.selectNodeContents(el); return rg.getBoundingClientRect(); }};
const base = el => {{ const m = document.createElement("span"); m.style.cssText = "display:inline-block;width:0;height:0"; el.appendChild(m);
  const y = m.getBoundingClientRect().top; m.remove(); return y; }};
/* conservación: todas las columnas a la misma escala, la más larga cabe en el alto disponible */
const info = document.getElementById("info"); let ifs = 5 * pt;
const larga = () => Math.max(...[...info.children].map(c => R(c).height));
while (larga() > ({FONDO - TOP:.3f} - .2) * mm) {{ ifs *= 0.98; info.style.fontSize = ifs + "px"; }}
info.style.left = ({INFO_DER} * mm - info.getBoundingClientRect().width) + "px";
/* vía: también vertical, a la izquierda de la conservación, separada por un filete fino niebla */
const via = document.getElementById("via"), filo = document.getElementById("filo"); let vfs = 6 * pt;
const larga_v = () => Math.max(...[...via.children].map(c => R(c).height));
while (larga_v() > ({FONDO - TOP:.3f} - .2) * mm) {{ vfs *= 0.98; via.style.fontSize = vfs + "px"; }}
const xi = info.getBoundingClientRect().left;
filo.style.left = (xi - 1.3 * mm) + "px";
via.style.left = (xi - 2.6 * mm - via.getBoundingClientRect().width) + "px";
/* todo el bloque derecho se corre para que la última línea (código de arte) termine en el borde de la banda plateada */
const refcol = document.getElementById("refcol");
const dx = document.querySelector(".foil.b").getBoundingClientRect().right - R(refcol.lastElementChild).right;
[via, filo, info, document.getElementById("barras"), refcol].forEach(el => {{ el.style.left = (el.getBoundingClientRect().left + dx) + "px"; }});
const limite = via.getBoundingClientRect().left - 2 * mm;
/* recuadro y nombre: centrados bajo el logo, sin pasar del logo ni de la vía, sin tocar el logo por arriba */
const ancho = Math.min({LOGO_W} * mm, limite - 2.8 * mm);
const caja = document.querySelector("#pep > :last-child"); let cfs = 10 * pt;
while (caja.getBoundingClientRect().width > ancho) {{ cfs *= 0.98; caja.style.fontSize = cfs + "px"; }}
const nom = document.querySelector("#pep > :first-child"), lineas = nom.innerHTML.split(/<br\\s*\\/?>/i);
if (lineas.length > 1) nom.style.lineHeight = "1.08";
const techo = document.getElementById("logo").getBoundingClientRect().bottom + .8 * mm;
let nfs = 15 * pt;
const descend = () => {{ nom.style.marginBottom = /[gjpqy]/.test(lineas[lineas.length - 1]) ? (0.17 * nfs) + "px" : "0"; }};
descend();
while (R(nom).width > ancho || R(nom).top < techo) {{ nfs *= 0.98; nom.style.fontSize = nfs + "px"; descend(); }}
/* banda y pie al ancho de la banda */
const btx = document.getElementById("bandatx"); let bfs = 5.2 * pt;
while (btx.getBoundingClientRect().width > ({BANDA_W:.3f} - 3) * mm) {{ bfs *= 0.99; btx.style.fontSize = bfs + "px"; }}
const pie = document.getElementById("pie"), meta = {BANDA_W:.3f} * mm;
let fs = 3.7 * pt; pie.style.fontSize = fs + "px";
for (let k = 0; k < 4; k++) {{ fs *= meta / pie.getBoundingClientRect().width; pie.style.fontSize = fs + "px"; }}
while (pie.getBoundingClientRect().width > meta) {{ fs *= 0.999; pie.style.fontSize = fs + "px"; }}
document.body.dataset.listo = 1; }});
</script></body></html>"""


if __name__ == "__main__":
    import pymupdf as fitz
    from playwright.sync_api import sync_playwright
    S = sys.argv[1]
    svg = logo_color(ACERO, ACERO, ACERO)
    out = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=e.CHROME); pg = b.new_page()
        for ref in ("LRI-1002-010", "LRI-0601-010", "LRI-0701-005", "LRI-0900-003", "LRI-1001-010"):
            p = e.POR_REF[ref]
            pg.set_content(html(p, "arte", svg, PALETA_2)); pg.wait_for_selector("body[data-listo]", state="attached")
            tmp = os.path.join(S, "_v2.pdf"); fin = os.path.join(S, "v2_%s.pdf" % ref)
            pg.pdf(path=tmp, width="%.3fmm" % W, height="%.3fmm" % H, print_background=True)
            e.a_final(tmp, fin, p.get("formato", "vial"))
            fitz.open(fin)[0].get_pixmap(dpi=500).save(os.path.join(S, "v2_%s.png" % ref)); out.append(fin)
        b.close()
    print("ok")
