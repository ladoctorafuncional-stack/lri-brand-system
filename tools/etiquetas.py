"""Etiquetas de vial LRI (Platino Glacial) con la estructura de una etiqueta farmacéutica real.

Foil plateado protagonista: logo, filete superior y banda. Concentración en recuadro azul acero.
El nombre del producto va en azul acero y los demás datos en negro.
Tamaños finales (FORMATOS): vial de 3 mL 50 × 22 mm; spray nasal de 10 mL (Ø 25 mm) 62 × 27,3 mm,
que es el mismo diseño ampliado 1,24 veces. El diseño se compone en un lienzo de trabajo
proporcional (ESCALA) y se reduce en vector al tamaño final, así las proporciones aprobadas se conservan.
Genera en etiquetas/:
  <ref>_arte.pdf     arte vectorial a tamaño real con el foil simulado
  <ref>_foil.pdf     capa de foil plateado para la imprenta (negro = foil)
  <ref>_vista.png    vista previa a 1200 ppp
  LRI_etiquetas_muestrario.pdf        muestrario de todas las referencias (6 de cada una)
  LRI_etiquetas_muestrario_foil.pdf   capa de foil del muestrario
  LRI_etiquetas_pedido.pdf            hojas carta del pedido (PEDIDO): viales en columnas de 10, sprays en filas de 3
  LRI_etiquetas_pedido_foil.pdf       capa de foil del pedido
Requisitos: Playwright + Chrome, python-barcode, pymupdf.
Uso: python tools/etiquetas.py
"""
import base64, os, re
import barcode
import pymupdf as fitz
from playwright.sync_api import sync_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "etiquetas")
FONTS = os.path.join(REPO, "tools", "fonts")
LOGOS = os.path.join(REPO, "LRI_Logos", "Platino_Glacial", "SVG")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

FW, FH = 50, 22                  # tamaño final de la etiqueta de vial, mm
FORMATOS = {"vial": (FW, FH, "vial 3 mL", "50 × 22 mm"),
            "spray": (62, 62 * FH / FW, "spray nasal 10 mL", "62 × 27,3 mm")}
ESCALA = 0.70                    # lienzo de trabajo → final
W, H = FW / ESCALA, FH / ESCALA  # lienzo de trabajo, mm (71,43 × 31,43)
LOTW = 9.8                       # franja de lote y vencimiento (lienzo)
XR = W - LOTW                    # inicio de la franja
BANDA_W = XR - 5.0               # banda plateada: de 2,8 mm hasta 2,2 mm antes de la franja
BANDA_TOP = H - 5.8
BARRAS_H = BANDA_TOP - 2.2 - 2.8
PASO = 2.2 * BARRAS_H / 19.2     # interlineado único (baseline a baseline) de la columna de datos
BANDA_DY = .08                   # ajuste óptico vertical del texto de la banda

PEPTIDO = dict(
    via=["Vía subcutánea", "Liofilizado estéril", "Vial de un solo uso"],
    temp="2 °C y 8 °C", temp_f="(36 °F a 46 °F)", avisos=["No congelar", "Proteger de la luz"], aviso="No congelar ni exponer a la luz",
    banda="Dosis y reconstitución según el protocolo de investigación.")
# Concentraciones: BPC-157 viene del certificado de autenticidad; las demás de los mockups aprobados (por confirmar).
PRODUCTOS = [
    dict(PEPTIDO, ref="LRI-0157-005", arte="LRI-ET-157/1", nombre="BPC-157", caja="5 mg/vial"),
    dict(PEPTIDO, ref="LRI-0301-001", arte="LRI-ET-301/1", nombre="GHK-Cu", caja="1 mg/vial"),
    dict(PEPTIDO, ref="LRI-0302-001", arte="LRI-ET-302/1", nombre="AHK-Cu", caja="1 mg/vial"),
    dict(PEPTIDO, ref="LRI-0401-001", arte="LRI-ET-401/1", nombre="Zn-Thymulin", caja="1 mg/vial"),
    # Diluyente: agua estéril con alcohol bencílico 0,9 %; se conserva a temperatura ambiente (USP) y se desecha 28 días después de abierta.
    dict(ref="LRI-0900-030", arte="LRI-ET-900/1", nombre="BAC Water", caja="30 mL",
         via=["Diluyente estéril", "Vial multidosis", "Alcohol bencílico 0,9 %"],
         temp="20 °C y 25 °C", temp_f="(68 °F a 77 °F)", avisos=["No usar en neonatos", "No congelar"], aviso="No congelar · No usar en neonatos",
         banda="Para reconstitución · Desechar 28 días después de abierto."),
    # Pedido de noviembre 2026 (referencias provisionales)
    dict(PEPTIDO, ref="LRI-0501-010", arte="LRI-ET-501/1", nombre="KPV", caja="10 mg/vial"),
    dict(PEPTIDO, ref="LRI-0601-010", arte="LRI-ET-601/1", nombre="Epithalon", caja="10 mg/vial"),
    dict(PEPTIDO, ref="LRI-0402-010", arte="LRI-ET-402/1", nombre="Thymalin", caja="10 mg/vial"),
    dict(PEPTIDO, ref="LRI-0701-005", arte="LRI-ET-701/1", nombre="SLU-PP-332", caja="5 mg/vial"),
    dict(PEPTIDO, ref="LRI-0801-010", arte="LRI-ET-801/1", nombre="ARA-290", caja="10 mg/vial"),
    dict(PEPTIDO, ref="LRI-0602-010", arte="LRI-ET-602/1", nombre="Pinealon", caja="10 mg/vial"),
    dict(ref="LRI-0900-003", arte="LRI-ET-900/2", nombre="BAC Water", caja="3 mL",
         via=["Diluyente estéril", "Vial multidosis", "Alcohol bencílico 0,9 %"],
         temp="20 °C y 25 °C", temp_f="(68 °F a 77 °F)", avisos=["No usar en neonatos", "No congelar"], aviso="No congelar · No usar en neonatos",
         banda="Para reconstitución · Desechar 28 días después de abierto."),
    # Sprays nasales de 10 mL
    dict(PEPTIDO, formato="spray", ref="LRI-1001-010", arte="LRI-ET-1001/1", nombre="Selank", caja="10 mg/10 mL",
         via=["Vía intranasal", "Solución estéril", "Frasco multidosis"],
         banda="Dosis según el protocolo · Desechar 28 días después de abierto."),
    dict(PEPTIDO, formato="spray", ref="LRI-1002-010", arte="LRI-ET-1002/1", nombre="Semax", caja="10 mg/10 mL",
         via=["Vía intranasal", "Solución estéril", "Frasco multidosis"],
         banda="Dosis según el protocolo · Desechar 28 días después de abierto."),
]
# Hoja de pedido, en orden de hojas: referencia → número de etiquetas
PEDIDO = [("LRI-0501-010", 10), ("LRI-0601-010", 10), ("LRI-0402-010", 10), ("LRI-0701-005", 10), ("LRI-0602-010", 10),
          ("LRI-0801-010", 10), ("LRI-1001-010", 10), ("LRI-1002-010", 10), ("LRI-0900-003", 10)]
POR_REF = {p["ref"]: p for p in PRODUCTOS}


def fmt(ref):
    return POR_REF[ref].get("formato", "vial")

NEGRO, ACERO = "#14181C", "#3E5F7A"
# foil plateado: más contrastado donde lleva texto blanco encima
FOIL = "linear-gradient(105deg,#7C868F 0%,#B4BCC3 18%,#8B959E 34%,#C9D0D6 52%,#8E98A1 70%,#B7BFC6 86%,#7F8992 100%)"
FOIL_FILETE = "linear-gradient(90deg,#8E979F 0%,#E9EDF0 20%,#B9C0C7 38%,#F8FAFB 56%,#A3ACB4 78%,#DDE2E6 100%)"
PT = 72 / 25.4


def fuente(nombre):
    """Fuente incrustada (set_content no puede leer archivos locales)."""
    return "data:font/ttf;base64," + base64.b64encode(open(os.path.join(FONTS, nombre), "rb").read()).decode()


def logo(tinta):
    s = re.sub(r"<title>.*?</title>", "", open(os.path.join(LOGOS, "LRI_logo_%s.svg" % tinta), encoding="utf-8").read())
    if tinta == "platino":   # simulación de foil sobre papel blanco: el mismo metal, un tono más profundo para que se lea
        for a, b in (("#9AA3AB", "#5F6972"), ("#F2F5F7", "#A2ABB3"), ("#B9C0C7", "#717B84"), ("#FFFFFF", "#B0B8BF"),
                     ("#A7B0B8", "#68727B"), ("#E3E8EC", "#969FA7")):
            s = s.replace('stop-color="%s"' % a, 'stop-color="%s"' % b)
    # overflow visible: el navegador redondea el alto a píxeles enteros y recortaba la base de INSTITUTE
    return re.sub(r'width="[^"]+" height="[^"]+"', 'width="100%" height="100%" overflow="visible" style="overflow:visible;display:block"', s, count=1)


def svg_barras(texto, alto_mm, ancho_mm):
    """Code 128 vertical (como en la etiqueta de referencia) dibujado en vector."""
    mods = barcode.get("code128", texto).build()[0]
    n, rects, i = len(mods), [], 0
    while i < n:
        if mods[i] == "1":
            j = i
            while j < n and mods[j] == "1":
                j += 1
            rects.append('<rect x="0" y="%d" width="1" height="%d"/>' % (i, j - i))
            i = j
        else:
            i += 1
    return ('<svg class="tinta" viewBox="0 0 1 %d" preserveAspectRatio="none" style="width:%smm;height:%smm;display:block">'
            '<g fill="%s">%s</g></svg>' % (n, ancho_mm, alto_mm, NEGRO, "".join(rects)))


def html(p, modo):
    mascara = modo == "foil"
    digitos = re.sub(r"\D", "", p["ref"])
    via = '<div class="sb">%s</div>' % p["via"][0] + "".join("<div>%s</div>" % v for v in p["via"][1:])
    avisos = "".join("<div>%s</div>" % v for v in p["avisos"])
    D = 63.6 - XR   # la columna derecha se corre lo mismo que la franja de lote
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Poppins;font-weight:400;src:url({fuente('Poppins-Regular.ttf')})}}
@font-face{{font-family:Poppins;font-weight:600;src:url({fuente('Poppins-SemiBold.ttf')})}}
@font-face{{font-family:Mono;font-weight:500;src:url({fuente('IBMPlexMono-Medium.ttf')})}}
@page{{size:{W:.3f}mm {H:.3f}mm;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W:.3f}mm;height:{H:.3f}mm}}
body{{position:relative;overflow:hidden;background:#fff;font-family:Poppins;color:{NEGRO};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.a{{position:absolute;white-space:nowrap}}
.foil{{background:{FOIL}}}
.filete{{background:{FOIL_FILETE}}}
.b{{color:#fff;font-weight:600;text-shadow:0 0 .3mm rgba(20,24,28,.4)}}
.mono{{font-family:Mono;font-weight:500;letter-spacing:.06em}}
.sb{{font-weight:600}}
/* capa de foil para la imprenta: negro donde va el foil, todo lo demás desaparece */
body.mascara .a{{color:transparent!important;text-shadow:none!important}}
body.mascara .foil,body.mascara .filete{{background:#000!important}}
body.mascara .tinta,body.mascara .lote{{visibility:hidden}}
body.mascara .foil.b{{color:#fff!important}}   /* el texto blanco de la banda queda calado en el foil */
</style></head><body class="{'mascara' if mascara else ''}">

<!-- filete plateado superior (foil) -->
<div class="a filete" style="left:0;top:0;width:{XR:.3f}mm;height:1.2mm"></div>

<!-- columna izquierda: institución (foil), producto, concentración -->
<div class="a" style="left:2.8mm;top:2.8mm;width:22mm;height:9.2mm">{logo('negro' if mascara else 'platino')}</div>
<!-- nombre y concentración: bloque centrado sobre un mismo eje, el nombre pegado al recuadro -->
<div class="a" id="pep" style="left:2.8mm;bottom:8.2mm;display:flex;flex-direction:column;align-items:center;gap:.55mm">
  <div class="sb" style="font-size:10.5pt;line-height:.78;letter-spacing:-.01em;color:{ACERO};text-align:center">{p['nombre']}</div>
  <div class="b tinta" style="height:4.2mm;padding:0 2.1mm;border-radius:.5mm;background:{ACERO};text-shadow:none;font-size:8pt;line-height:4.2mm">{p['caja']}</div></div>
<div class="a" id="via" style="left:21.4mm;top:17.2mm;font-size:4.6pt;line-height:1.3">{via}</div>

<!-- columna central: datos regulatorios -->
<div class="a" id="datos" style="right:{W - 54.6 + D:.3f}mm;top:2.4mm;text-align:right;font-size:4.6pt;line-height:{PASO:.3f}mm">
  <div class="mono" style="font-size:4.2pt;color:{ACERO}">{p['arte']}</div>
  <div class="mono" style="font-size:4.4pt">Ref. {p['ref']}</div>
  <div>Bajo fórmula médica</div>
  <div class="sb" style="letter-spacing:.14em">ESTÉRIL</div>
  <div class="sb" style="font-size:5.1pt">Conservar entre</div>
  <div class="sb" style="font-size:5.1pt">{p['temp']}</div>
  <div>{p['temp_f']}</div>
  {avisos}
</div>
<div class="a" style="left:{55.6 - D:.3f}mm;top:2.8mm">{svg_barras(p['ref'], round(BARRAS_H, 3), 3.9)}</div>
<div class="a mono" style="left:{59.8 - D:.3f}mm;top:2.8mm;height:{BARRAS_H:.3f}mm;writing-mode:vertical-rl;font-size:3.7pt;letter-spacing:.16em;text-align:center">{digitos}</div>

<!-- banda (foil) y responsable -->
<div class="a foil b" style="left:2.8mm;top:{BANDA_TOP:.3f}mm;width:{BANDA_W:.3f}mm;height:2.8mm;border-radius:.4mm;font-size:5.2pt;line-height:2.8mm;text-align:center"><span id="bandatx" style="position:relative;top:{BANDA_DY}mm">{p['banda']}</span></div>
<div class="a" id="pie" style="left:2.8mm;top:{H - 2.3:.3f}mm;font-size:3.7pt;line-height:1">
  <span class="sb">Uso exclusivo en investigación clínica</span> · Farmacia magistral para Longevity Research Institute</div>

<!-- franja de lote y vencimiento (sin barniz, para la codificadora); rótulo y dato en la misma línea -->
<div class="a lote" style="left:{XR:.3f}mm;top:0;width:{LOTW}mm;height:{H:.3f}mm;background:#EAF0F5;border-left:.25mm solid #B9C0C7"></div>
<div class="a mono lote" style="left:{XR + 1.9:.3f}mm;top:1.8mm;height:{H - 3.6:.3f}mm;writing-mode:vertical-rl;transform:rotate(180deg);font-size:4.4pt;color:#4A6378;line-height:3.3mm">
  <div>LOT:</div><div>EXP:</div></div>
<div class="a mono lote" style="left:{XR + 1.9:.3f}mm;top:1.8mm;height:{H - 3.6:.3f}mm;writing-mode:vertical-rl;transform:rotate(180deg);font-size:7.2pt;color:{ACERO};line-height:3.3mm;text-align:right;letter-spacing:.16em">
  <div>XXXXXX</div><div>AAAA-MM</div></div>
<script>document.fonts.ready.then(() => {{
const mm = 96 / 25.4;
const base = el => {{ const m = document.createElement("span"); m.style.cssText = "display:inline-block;width:0;height:0"; el.appendChild(m);
  const y = m.getBoundingClientRect().top; m.remove(); return y; }};
/* nombre: se reduce la letra hasta un ancho máximo; en dos líneas se abre el interlineado;
   con descendentes (g, j, p, q, y) en la última línea se deja aire sobre el recuadro */
const nom = document.querySelector("#pep > :first-child"), lineas = nom.innerHTML.split(/<br\\s*\\/?>/i);
if (lineas.length > 1) nom.style.lineHeight = "1.1";
let nfs = 10.5 * 96 / 72;
while (nom.getBoundingClientRect().width > 17.5 * mm) {{ nfs *= 0.98; nom.style.fontSize = nfs + "px"; }}
if (/[gjpqy]/.test(lineas[lineas.length - 1])) nom.style.marginBottom = (0.17 * nfs) + "px";
/* la vía nunca toca el bloque del producto */
document.getElementById("via").style.left = Math.max(21.4, document.getElementById("pep").getBoundingClientRect().right / mm + 1.3) + "mm";
/* columna de datos: cada línea base exactamente a {PASO:.3f} mm de la anterior, sin importar el tamaño de letra */
const filas = [...document.getElementById("datos").children];
const b0 = base(filas[0]);
filas.forEach((f, i) => {{ f.style.position = "relative"; f.style.top = (b0 + i * {PASO:.4f} * mm - base(f)) + "px"; }});
/* vía: la línea base de su última línea cae exactamente en el borde inferior del recuadro acero */
const via = document.getElementById("via"), caja = document.querySelector("#pep > :last-child").getBoundingClientRect().bottom;
via.style.top = (via.getBoundingClientRect().top + caja - base(via.lastElementChild)) + "px";
/* aire mínimo de 1,6 mm entre la vía y la columna de datos: si no cabe, la vía reduce un poco su letra */
const caja_txt = el => {{ const rg = document.createRange(); rg.selectNodeContents(el); return rg.getBoundingClientRect(); }};
const choca = () => [...via.children].some(l => {{ const v = caja_txt(l);
  return filas.some(f => {{ const r = caja_txt(f); return r.bottom > v.top && r.top < v.bottom && v.right + 1.6 * mm > r.left; }}); }});
let vfs = 4.6 * 96 / 72;
while (choca() && vfs > 3.6 * 96 / 72) {{ vfs *= 0.98; via.style.fontSize = vfs + "px";
  via.style.top = (via.getBoundingClientRect().top + caja - base(via.lastElementChild)) + "px"; }}
/* banda: si el texto es más largo, se reduce hasta caber con 1,5 mm de aire a cada lado */
const btx = document.getElementById("bandatx"); let bfs = 5.2 * 96 / 72;
while (btx.getBoundingClientRect().width > ({BANDA_W:.3f} - 3) * mm) {{ bfs *= 0.99; btx.style.fontSize = bfs + "px"; }}
/* línea inferior: exactamente del ancho de la banda plateada, nunca más */
const pie = document.getElementById("pie"), meta = {BANDA_W:.3f} * mm;
let fs = 3.7 * 96 / 72; pie.style.fontSize = fs + "px";
for (let k = 0; k < 4; k++) {{ fs *= meta / pie.getBoundingClientRect().width; pie.style.fontSize = fs + "px"; }}
while (pie.getBoundingClientRect().width > meta) {{ fs *= 0.999; pie.style.fontSize = fs + "px"; }}
document.body.dataset.listo = 1; }});
</script>
</body></html>"""


def a_final(src_pdf, dst_pdf, formato="vial"):
    """Reduce en vector el lienzo de trabajo al tamaño final del formato."""
    fw, fh = FORMATOS[formato][:2]
    src = fitz.open(src_pdf)
    out = fitz.open()
    pg = out.new_page(width=fw * PT, height=fh * PT)
    pg.show_pdf_page(pg.rect, src, 0)
    out.save(dst_pdf, garbage=3, deflate=True)
    out.close(); src.close()


CW, CH = 215.9, 279.4   # hoja carta, mm
COLS, GX, GY = 3, 6, 3  # 3 etiquetas por fila; aire entre etiquetas
FILAS = {"vial": 10, "spray": 8}   # filas que caben en la hoja: 30 viales o 24 sprays


def hojas_carta(paginas, modo, nombre):
    """Hojas carta para imprimir al 100 %. paginas: lista de (formato, [(ref, columna, fila), ...]).
    Punteado fino de corte en el borde de cada etiqueta (solo en el arte)."""
    azul = (0.24, 0.37, 0.48)
    fuentes = {p["ref"]: fitz.open(os.path.join(OUT, "%s_%s.pdf" % (p["ref"], modo))) for p in PRODUCTOS}
    doc = fitz.open()
    for n, (formato, items) in enumerate(paginas, 1):
        fw, fh, desc, medida = FORMATOS[formato]
        nf = FILAS[formato]
        x0 = (CW - (COLS * fw + (COLS - 1) * GX)) / 2
        y0 = (CH - (nf * fh + (nf - 1) * GY)) / 2 + 2
        pg = doc.new_page(width=CW * PT, height=CH * PT)
        pg.insert_text((x0 * PT, (y0 - 7) * PT), "LRI · Etiquetas de %s · %s · Imprimir al 100 %% (tamaño real, sin ajustar a la página)"
                       % (desc, medida) + ("  · CAPA DE FOIL" if modo == "foil" else ""), fontsize=6.5, color=azul)
        if len(paginas) > 1:
            pg.insert_text((x0 * PT, (y0 - 3.4) * PT), "Hoja %d de %d" % (n, len(paginas)), fontsize=6.5, color=azul)
        # control de escala: esta línea debe medir 50 mm impresa
        ya = y0 - 4.2
        pg.draw_line(((CW - x0 - 50) * PT, ya * PT), ((CW - x0) * PT, ya * PT), color=azul, width=0.5)
        for xx in (CW - x0 - 50, CW - x0):
            pg.draw_line((xx * PT, (ya - 1) * PT), (xx * PT, (ya + 1) * PT), color=azul, width=0.5)
        pg.insert_text(((CW - x0 - 50) * PT, (ya - 1.6) * PT), "control de escala: 50 mm", fontsize=5, color=azul)
        for ref, c, f in items:
            x, y = x0 + c * (fw + GX), y0 + f * (fh + GY)
            r = fitz.Rect(x * PT, y * PT, (x + fw) * PT, (y + fh) * PT)
            pg.show_pdf_page(r, fuentes[ref], 0)
            if modo == "arte":
                # guía de corte: punteado fino y discreto justo sobre el borde de la etiqueta
                sh = pg.new_shape(); sh.draw_rect(r)
                sh.finish(color=(0.55, 0.60, 0.65), width=0.3, dashes="[0 1.3] 0", lineCap=1); sh.commit()
    doc.save(os.path.join(OUT, "%s%s.pdf" % (nombre, "_foil" if modo == "foil" else "")), garbage=3, deflate=True)
    for d in fuentes.values():
        d.close()


def por_filas(lista):
    """Cada producto empieza fila nueva y la llena de 3 en 3; hoja nueva al cambiar de formato o al llenarse."""
    paginas, actual, fila = [], None, 0
    for ref, cant in lista:
        filas = -(-cant // COLS)
        if actual is None or actual[0] != fmt(ref) or fila + filas > FILAS[fmt(ref)]:
            actual, fila = (fmt(ref), []), 0
            paginas.append(actual)
        for k in range(cant):
            actual[1].append((ref, k % COLS, fila + k // COLS))
        fila += filas
    return paginas


def por_columnas(lista):
    """Viales: cada producto en columnas propias de 10, 3 columnas por hoja."""
    paginas, col = [], COLS
    for ref, cant in lista:
        for i in range(0, cant, FILAS["vial"]):
            if col == COLS:
                paginas.append(("vial", []))
                col = 0
            paginas[-1][1].extend((ref, col, k) for k in range(min(FILAS["vial"], cant - i)))
            col += 1
    return paginas


def hoja_carta(modo):
    """Muestrario (no es para imprimir el pedido): todas las referencias, hojas separadas por formato."""
    paginas = []
    for formato, cant in (("vial", 6), ("spray", 3)):
        paginas += por_filas([(p["ref"], cant) for p in PRODUCTOS if p.get("formato", "vial") == formato])
    hojas_carta(paginas, modo, "LRI_etiquetas_muestrario")


def hoja_pedido(modo, pedido=PEDIDO, nombre="LRI_etiquetas_pedido"):
    """Pedido en el orden dado: tramos de viales en columnas de 10, tramos de sprays en filas de 3."""
    paginas, tramo = [], []
    for item in pedido + [None]:
        if tramo and (item is None or fmt(item[0]) != fmt(tramo[0][0])):
            paginas += (por_columnas if fmt(tramo[0][0]) == "vial" else por_filas)(tramo)
            tramo = []
        if item:
            tramo.append(item)
    hojas_carta(paginas, modo, nombre)


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME)
        pg = b.new_page()
        for p in PRODUCTOS:
            base = os.path.join(OUT, p["ref"])
            for modo in ("arte", "foil"):
                pg.set_content(html(p, modo)); pg.wait_for_selector("body[data-listo]", state="attached")
                tmp = os.path.join(OUT, "_lienzo_%s_%s.pdf" % (p["ref"], modo))
                pg.pdf(path=tmp, width="%.3fmm" % W, height="%.3fmm" % H, print_background=True)
                a_final(tmp, "%s_%s.pdf" % (base, modo), p.get("formato", "vial")); os.remove(tmp)
            with fitz.open(base + "_arte.pdf") as d:
                d[0].get_pixmap(dpi=1200).save(base + "_vista.png")
            print("ok", p["ref"])
        b.close()
    for modo in ("arte", "foil"):
        hoja_carta(modo); hoja_pedido(modo)
    print("ok hojas carta")


if __name__ == "__main__":
    main()
