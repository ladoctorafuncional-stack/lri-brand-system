# -*- coding: utf-8 -*-
"""Manual de marca LRI v2.0 · Platino Glacial (definitivo) → manual/LRI_Manual_de_Marca_v2.html + .pdf

Sistema aprobado en la propuesta de identidad (septiembre 2026): paleta 1a Platino Glacial, elementos 2a,
tipografía 3a (Poppins + Instrument Serif + IBM Plex Mono) y piezas de muestra 4a; más lo que se consolidó en la web.
Requisitos: Chrome, Pillow. Antes: python tools/manual_recortes.py (recortes de la propuesta en manual/assets).
Uso: python tools/make_manual_v2.py
"""
import os, io, re, base64, subprocess
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "manual")
ASSETS = os.path.join(OUT, "assets")
IMG = os.path.join(ROOT, "web", "src", "img")
FONTS_DIR = os.path.join(HERE, "fonts")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

C = dict(noche="#0B141D", abisal="#13202D", acero="#3E5F7A", niebla="#8FA9BC", hielo="#D8E4EC", plata="#B9C0C7",
         hielo2="#EAF0F5", papel="#F6F8FA", muted="#4A6378", white="#FFFFFF")
METAL = "linear-gradient(115deg,#8E979F 0%,#E9EDF0 20%,#B9C0C7 38%,#F8FAFB 56%,#A3ACB4 78%,#DDE2E6 100%)"


# ---------- utilidades ----------
def face(fam, file, w, st="normal"):
    b = base64.b64encode(open(os.path.join(FONTS_DIR, file), "rb").read()).decode()
    return "@font-face{font-family:'%s';src:url(data:font/ttf;base64,%s) format('truetype');font-weight:%s;font-style:%s;font-display:block}" % (fam, b, w, st)


def img(path, w=1400, fmt="JPEG"):
    im = Image.open(path)
    if fmt == "JPEG":
        im = im.convert("RGB")
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, fmt, **({"quality": 86} if fmt == "JPEG" else {}))
    return "data:image/%s;base64,%s" % ("jpeg" if fmt == "JPEG" else "png", base64.b64encode(b.getvalue()).decode())


A = lambda name, w=1400: img(os.path.join(ASSETS, name + ".jpg"), w)
P = lambda name, w=1000: img(os.path.join(IMG, name), w)
PNG = lambda name, w=900: img(os.path.join(IMG, name), w, "PNG")

LOGO_INNER = re.search(r"<g[^>]*>(.*)</g>", open(os.path.join(ROOT, "LRI_Logos", "SVG", "LRI_logo_perla.svg"), encoding="utf-8").read(), re.S).group(1)
VB = "217.27 151.94 5153.75 2158.64"
_gid = [0]


def logo(fill, width="100%"):
    return '<svg viewBox="%s" style="display:block;width:%s;height:auto" aria-label="Longevity Research Institute"><g fill="%s">%s</g></svg>' % (VB, width, fill, LOGO_INNER)


def logo_metal(width="100%"):
    _gid[0] += 1; g = "gm%d" % _gid[0]
    return ('<svg viewBox="%s" style="display:block;width:%s;height:auto" aria-label="Longevity Research Institute"><defs><linearGradient id="%s" x1="0" y1="0" x2="1" y2=".35">'
            '<stop offset="0" stop-color="#9AA3AB"/><stop offset=".22" stop-color="#F2F5F7"/><stop offset=".4" stop-color="#B9C0C7"/><stop offset=".58" stop-color="#FFFFFF"/>'
            '<stop offset=".8" stop-color="#A7B0B8"/><stop offset="1" stop-color="#E3E8EC"/></linearGradient></defs><g fill="url(#%s)">%s</g></svg>') % (VB, width, g, g, LOGO_INNER)


def rgb(h): return " · ".join(str(int(h[i:i + 2], 16)) for i in (1, 3, 5))


def cmyk(h):
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    k = 1 - max(r, g, b)
    return " · ".join(str(round(v * 100)) for v in ((1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k))


def lum(h):
    def ch(c):
        c = int(h[c:c + 2], 16) / 255
        return c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    return .2126 * ch(1) + .7152 * ch(3) + .0722 * ch(5)


def cr(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + .05) / (lb + .05)


def fmt(x): return ("%.1f" % x).replace(".", ",")


# ---------- estilos ----------
FONTS = "".join([
    face("Poppins", "Poppins-ExtraLight.ttf", 200), face("Poppins", "Poppins-Light.ttf", 300), face("Poppins", "Poppins-Regular.ttf", 400),
    face("Poppins", "Poppins-Medium.ttf", 500), face("Poppins", "Poppins-SemiBold.ttf", 600),
    face("Instrument Serif", "InstrumentSerif-Regular.ttf", 400), face("Instrument Serif", "InstrumentSerif-Italic.ttf", 400, "italic"),
    face("IBM Plex Mono", "IBMPlexMono-Light.ttf", 300), face("IBM Plex Mono", "IBMPlexMono-Regular.ttf", 400), face("IBM Plex Mono", "IBMPlexMono-Medium.ttf", 500),
])

CSS = FONTS + """
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{background:#fff}
body{font-family:'Poppins',sans-serif;font-weight:300;color:#13202D;-webkit-font-smoothing:antialiased}
.pg{width:297mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;background:#F6F8FA;padding:16mm 18mm 15mm}
.pg.dark{background:radial-gradient(130% 90% at 50% 118%,#6E8DA6 0%,#3E5F7A 24%,#1A2B3B 52%,#13202D 70%,#0B141D 100%);color:#D8E4EC}
.pg.white{background:#fff}
.run{position:absolute;left:18mm;right:18mm;bottom:8mm;display:flex;justify-content:space-between;font:500 6.3pt/1 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;color:#8FA9BC}
.dark .run{color:rgba(216,228,236,.55)}
.eb{font:500 7.2pt/1.3 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;color:#4A6378}
.dark .eb{color:#8FA9BC}
h1{font:300 29pt/1.15 'Poppins';letter-spacing:-.022em;margin-top:4mm;color:#13202D;text-wrap:balance}
h1 em,.it{font-family:'Instrument Serif',serif;font-style:italic;font-weight:400;letter-spacing:-.005em}
h1 em{font-size:1.1em;line-height:.9;color:#3E5F7A}
.dark h1{color:#fff} .dark h1 em{color:#D8E4EC}
h3{font:400 11pt/1.3 'Poppins';color:#13202D}
.dark h3{color:#fff}
.lead{font-size:11pt;line-height:1.6;max-width:128mm;margin-top:5mm}
p{font-size:9pt;line-height:1.62}
.small{font-size:7.6pt;line-height:1.55;color:#4A6378}
.dark .small,.dark p{color:rgba(216,228,236,.86)}
.mono{font:500 6.6pt/1.35 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;color:#4A6378}
.dark .mono{color:#8FA9BC}
.card{background:#fff;border-radius:4mm;box-shadow:0 0 0 .5px rgba(143,169,188,.45),0 4mm 9mm rgba(19,32,45,.05)}
.glass{background:linear-gradient(180deg,rgba(255,255,255,.14),rgba(216,228,236,.05));border:.5px solid rgba(216,228,236,.35);border-radius:4mm}
.cols{display:grid;gap:8mm}
table{border-collapse:collapse;width:100%;font-size:8.4pt}
td,th{text-align:left;padding:2.6mm 2mm;border-bottom:.5px solid rgba(143,169,188,.55);vertical-align:top;line-height:1.45}
th{font:500 6.4pt/1.3 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:#4A6378}
.ok{color:#3E5F7A;font-weight:500} .no{color:#8a3b3b;font-weight:500}
.ph{border-radius:3.5mm;background-size:cover;background-position:center}
.tag{display:inline-flex;align-items:center;height:6mm;padding:0 3mm;border-radius:10mm;font:500 6pt/1 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase}
.num{font:500 8pt/1 'IBM Plex Mono';color:#8FA9BC;letter-spacing:.08em}
"""

pages, N = [], [0]


def page(body, cls="", section=""):
    N[0] += 1
    pages.append('<section class="pg %s">%s<div class="run"><span>Longevity Research Institute · Manual de marca v2.0</span><span>%s%02d</span></div></section>'
                 % (cls, body, (section + "  ·  ") if section else "", N[0]))


def head(n, eb, title):
    return '<div class="eb">%s · %s</div><h1>%s</h1>' % (n, eb, title)


HORIZON = ('<div style="position:absolute;left:50%%;bottom:-%smm;width:%smm;height:%smm;transform:translateX(-50%%);border-radius:50%%;'
           'background:radial-gradient(60%% 55%% at 50%% 40%%,#3E5F7A 0%%,#1A2B3B 55%%,#0B141D 100%%);'
           'box-shadow:0 -1.2mm 0 rgba(234,240,245,.85),0 -6mm 18mm rgba(216,228,236,.55),0 -22mm 50mm rgba(143,169,188,.45)"></div>')

# ======================= 1 · Portada =======================
page("""
%s
<div style="position:absolute;left:0;right:0;top:30mm;display:flex;flex-direction:column;align-items:center;text-align:center">
  <div style="width:150mm">%s</div>
  <div class="eb" style="margin-top:11mm;color:#D8E4EC">Manual de marca · Versión 2.0 definitiva</div>
  <h1 style="font-size:30pt;margin-top:5mm;color:#fff">Platino Glacial, <em>innovación en ciencia.</em></h1>
  <p style="margin-top:4mm;max-width:150mm;color:rgba(216,228,236,.82)">Logotipo, paleta, tipografía, elementos gráficos, fotografía, movimiento y aplicaciones del Longevity Research Institute.</p>
</div>""" % (HORIZON % (205, 330, 260), logo_metal("100%")), "dark")

# ======================= 2 · Contenido =======================
idx = ["La marca", "Esencia y personalidad", "Voz y tono", "Logotipo", "Versiones de color", "Protección y tamaño mínimo",
       "Usos incorrectos", "Paleta Platino Glacial", "Degradados, metal y uso del color", "Tipografía", "Jerarquía e interlineado",
       "Elementos gráficos", "Liquid Glass Kit", "Fotografía de producto", "Piezas para redes", "Web y página de acceso",
       "La marca en movimiento", "Ecosistema y co-branding"]
page(head("00", "Contenido", "Un sistema, <em>dieciocho capítulos.</em>") + """
<div style="display:grid;grid-template-columns:1fr 1fr;gap:0 16mm;margin-top:9mm;max-width:236mm">%s</div>""" % "".join(
    '<div style="display:flex;align-items:baseline;gap:6mm;padding:2.55mm 0;border-bottom:.5px solid rgba(143,169,188,.55)"><span class="num" style="width:9mm">%02d</span><span style="font-size:10pt">%s</span></div>' % (i + 1, t)
    for i, t in enumerate(idx)), "", "")

# ======================= 3 · La marca =======================
page(head("01", "La marca", "Un instituto que <em>investiga la longevidad.</em>") + """
<div class="cols" style="grid-template-columns:1.15fr 1fr;margin-top:7mm">
<div>
 <p class="lead" style="margin-top:0">Longevity Research Institute (LRI) es el instituto de investigación clínica del ecosistema de longevidad de la Dra. Carolina Rodríguez Morales. No es una tienda ni un catálogo: investiga moléculas en ensayos clínicos para generar evidencia y solicitar su aprobación ante el INVIMA.</p>
 <p style="margin-top:4mm">Las moléculas se producen en Colombia con ZacPharma, desde el momento cero y mediante biotecnología; BioReferencia toma las muestras a los pacientes y verifica cada lote como tercero independiente. Los resultados preliminares y finales se publican en The Longevity Journal, en conjunto con los partners de cada protocolo.</p>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-top:7mm">
  %s
 </div>
</div>
<div class="ph" style="background-image:url('%s');min-height:120mm"></div>
</div>""" % ("".join('<div class="card" style="padding:4.5mm"><div class="mono">%s</div><p style="margin-top:2mm;font-size:8.4pt">%s</p></div>' % (a, b) for a, b in [
    ("Investigación", "Ensayos clínicos multicéntricos con médicos e instituciones aliadas."),
    ("Moléculas", "BPC-157, timosinas, KPV, MOTS-c y más, en sus presentaciones farmacéuticas."),
    ("Evidencia", "Del estudio al INVIMA, con trazabilidad por lote.")]), A("paleta_hero")), "", "La marca")

# ======================= 4 · Esencia =======================
page(head("02", "Esencia y personalidad", "Laboratorio frío, <em>vidrio y acero.</em>") + """
<div class="cols" style="grid-template-columns:1fr 1.25fr;margin-top:7mm">
<div style="display:grid;gap:3.5mm">
 %s
</div>
<div>
 <div class="mono">Personalidad</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:3.5mm;margin-top:3mm">%s</div>
 <p class="small" style="margin-top:4mm">Platino Glacial traduce esa personalidad en materia: la luz fría de un laboratorio, el vidrio de los viales y el acero del instrumental. Nada cálido, nada recargado; todo con precisión.</p>
</div></div>""" % (
    "".join('<div class="card" style="padding:4.5mm 5mm"><div class="mono">%s</div><div style="font:300 %spt/1.3 Poppins;margin-top:1.8mm">%s</div></div>' % (a, s, b) for a, b, s in [
        ("Lema", "Innovación <span class='it' style='font-size:1.1em'>en ciencia.</span>", 15),
        ("Promesa", "La ciencia de vivir <span class='it' style='font-size:1.1em'>más y mejor.</span>", 15),
        ("Objetivo", "Llevar la ciencia de la longevidad del laboratorio a la consulta, con evidencia que los médicos puedan usar con confianza.", 9.2),
        ("Misión", "Liderar la investigación clínica en longevidad en Centroamérica y Suramérica, con ensayos multicéntricos que generen evidencia de alto nivel.", 9.2)]),
    "".join('<div class="card" style="padding:5mm;min-height:29mm"><div style="font:300 15pt/1.2 Poppins">%s <span class="it" style="color:#3E5F7A;font-size:1.1em">%s</span></div><p class="small" style="margin-top:2mm">%s</p></div>' % (a, b, c) for a, b, c in [
        ("Científica,", "rigurosa.", "Evidencia antes que tendencia: cada afirmación se respalda."),
        ("Precisa,", "medida.", "Cada elemento tiene una regla y se repite igual en toda pieza."),
        ("Transparente,", "trazable.", "Se muestra de dónde viene cada lote y quién lo verifica."),
        ("Futurista,", "serena.", "Innovación sin estridencia: luz, vidrio y movimiento suave.")])), "", "La marca")

# ======================= 5 · Voz y tono =======================
voz = [("Moléculas en investigación clínica", "Productos, catálogo, venta"),
       ("Conviértete en investigador de nuestros ensayos", "Prescribe nuestros productos"),
       ("Acceso exclusivo a profesionales e instituciones de la salud con participación activa en estudios clínicos", "Venta exclusiva a profesionales de la salud"),
       ("Producción en Colombia con altos estándares de calidad y certificación LEED", "La única planta del país con certificación LEED"),
       ("No importamos péptidos de China ni de India", "Péptidos importados de primera calidad"),
       ("Resultados publicados con los partners del protocolo", "Resultados garantizados"),
       ("Cifra ilustrativa para muestra de diseño (cuando aplique)", "Datos sin fuente o inventados como reales")]
page(head("03", "Voz y tono", "Hablamos como <em>investigadores.</em>") + """
<div class="cols" style="grid-template-columns:1fr 1.7fr;margin-top:7mm">
<div>
 <p class="lead" style="margin-top:0">Clara, sobria y verificable. LRI explica la ciencia sin exagerarla y nunca promete lo que un estudio todavía no ha demostrado.</p>
 <div style="display:grid;gap:3mm;margin-top:6mm">%s</div>
</div>
<table><tr><th>Decimos</th><th>No decimos</th></tr>%s</table>
</div>""" % (
    "".join('<div style="display:flex;gap:3mm;align-items:baseline"><span class="num">%02d</span><p style="font-size:8.6pt"><b style="font-weight:500">%s</b> %s</p></div>' % (i + 1, a, b) for i, (a, b) in enumerate([
        ("Evidencia primero.", "Cada afirmación se apoya en estudios o se presenta como hipótesis."),
        ("Sin superlativos.", "Nada de «el mejor» o «el único» si no es verificable."),
        ("Español claro.", "Términos técnicos explicados en una línea."),
        ("Respeto clínico.", "El médico investiga y decide; LRI aporta la evidencia.")])),
    "".join('<tr><td class="ok">%s</td><td class="no">%s</td></tr>' % (a, b) for a, b in voz)), "", "La marca")

# ======================= 6 · Logotipo =======================
page(head("04", "Logotipo", "Un solo logotipo, <em>tal como es.</em>") + """
<div class="cols" style="grid-template-columns:1.25fr 1fr;margin-top:8mm;align-items:center">
<div class="card" style="padding:24mm 18mm">%s</div>
<div><p>El logotipo es la vectorización fiel del original, medida letra por letra y verificada por superposición píxel a píxel. <b style="font-weight:500">No se modifica:</b> no se redibuja, no se recompone y no se le crean versiones nuevas (horizontal, monograma o sello) sin aprobación de la Dra. Carolina.</p>
<table style="margin-top:5mm"><tr><th>Línea</th><th>Tipografía</th><th>Proporción</th></tr>
<tr><td>LONGEVITY</td><td>Poppins SemiBold</td><td>Altura de mayúscula = X</td></tr>
<tr><td>RESEARCH</td><td>Poppins ExtraLight</td><td>1,13 X</td></tr>
<tr><td>INSTITUTE</td><td>Poppins Regular</td><td>0,35 X · tracking 0,62 em · entre filetes</td></tr></table>
<p class="small" style="margin-top:4mm">Archivos en LRI_Logos/Platino_Glacial, en seis tintas (abisal, platino, acero, hielo, blanco y negro): SVG (vector maestro), PDF (imprenta) y PNG transparente de 3100 px. Todo el texto está convertido a trazos.</p></div></div>""" % logo(C["abisal"]), "", "Logotipo")

# ======================= 7 · Versiones de color =======================
vers = [(logo(C["abisal"]), "#FFFFFF", "Abisal", "Versión principal sobre blanco, papel o hielo.", True),
        (logo_metal(), C["abisal"], "Platino metálico", "Firma de marca sobre abisal o noche.", False),
        (logo(C["hielo"]), "linear-gradient(160deg,#3E5F7A,#13202D)", "Hielo", "Sobre acero, degradados o foto con velo.", False),
        (logo(C["acero"]), METAL, "Acero sobre plata", "Piezas metálicas, foil y empaques.", False),
        (logo("#FFFFFF"), "linear-gradient(0deg,rgba(19,32,45,.85),rgba(19,32,45,.25)),url('%s') center/cover" % A("pieza_post_foto_vidrio", 700), "Blanco", "Sobre fotografía, siempre con velo abisal.", False),
        (logo("#000000"), "#FFFFFF", "Negro", "Una sola tinta: sellos, grabado, fax.", True)]
page(head("05", "Versiones de color", "Seis tintas, <em>cada una en su fondo.</em>") + """
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4.5mm;margin-top:7mm">%s</div>""" % "".join(
    '<div><div style="background:%s;height:41mm;border-radius:3.5mm;display:flex;align-items:center;justify-content:center;%s"><div style="width:58%%">%s</div></div>'
    '<div style="margin-top:2.2mm;font-size:8.8pt;font-weight:500">%s</div><div class="small">%s</div></div>' % (bg, "box-shadow:inset 0 0 0 .5px #C9D5DF" if ln else "", svg, n, d)
    for svg, bg, n, d, ln in vers), "", "Logotipo")

# ======================= 8 · Protección =======================
LW = 118; X = LW * 0.1271; LH = LW / (5153.75 / 2158.64)
page(head("06", "Protección y tamaño mínimo", "Aire alrededor, <em>siempre.</em>") + """
<div class="cols" style="grid-template-columns:auto 1fr;margin-top:9mm;align-items:center;gap:14mm">
<div style="position:relative;width:%(W).1fmm;height:%(H).1fmm;background:#fff">
 <div style="position:absolute;inset:0;border:.7px dashed #8FA9BC"></div>
 <div style="position:absolute;inset:%(h).1fmm;border:.7px solid #D8E4EC"></div>
 <div style="position:absolute;left:0;top:%(X).1fmm;width:%(X).1fmm;height:%(X).1fmm;background:#D8E4EC;display:flex;align-items:center;justify-content:center;font:500 8pt 'IBM Plex Mono'">X</div>
 <div style="position:absolute;left:%(X).1fmm;top:%(X).1fmm;width:%(LW)smm">%(logo)s</div></div>
<div><p><b style="font-weight:500">X</b> = altura de la L de LONGEVITY, el 12,7 %% del ancho del logo.</p>
<p style="margin-top:3mm">Zona de protección mínima: <b style="font-weight:500">½ X</b> libre en los cuatro lados (línea continua). Recomendada: <b style="font-weight:500">1 X</b> (línea punteada). Ningún texto, filete, borde de etiqueta ni corte de troquel entra en esa zona. En la web, el logo del menú respeta el margen de página (56 px en escritorio, 16 px en celular).</p>
<div style="display:flex;gap:12mm;margin-top:7mm;align-items:flex-end">
 <div><div style="width:35mm">%(l35)s</div><div class="mono" style="margin-top:2.5mm">Impreso · 35 mm</div></div>
 <div><div style="width:24mm">%(l24)s</div><div class="mono" style="margin-top:2.5mm">Pantalla · 148 px</div></div></div>
<p class="small" style="margin-top:5mm">Por debajo de estos tamaños los filetes de INSTITUTE se pierden. Si no hay espacio, se escribe el nombre en Poppins 500 versales en lugar de reducir el logo.</p></div></div>""" % dict(
    W=LW + 2 * X, H=LH + 2 * X, h=X / 2, X=X, LW=LW, logo=logo(C["abisal"]), l35=logo(C["abisal"]), l24=logo(C["abisal"])), "", "Logotipo")

# ======================= 9 · Usos incorrectos =======================
lg = logo(C["abisal"])
mis = [("Estirar o comprimir", "#fff", "transform:scaleX(1.35)", lg),
       ("Rotar o inclinar", "#fff", "transform:rotate(-12deg)", lg),
       ("Colores fuera de la paleta", "#fff", "", logo("#C2563A")),
       ("Sombras, brillos o biseles", "#fff", "filter:drop-shadow(1.2mm 1.4mm 1mm rgba(0,0,0,.5))", lg),
       ("Metal o hielo sobre fondo claro", C["hielo2"], "", logo_metal()),
       ("Sobre foto sin velo", "url('%s') center/cover" % A("pieza_post_foto_vidrio", 600), "", logo(C["niebla"])),
       ("Teñir logo, etiqueta o tapa con filtros", "#fff", "filter:sepia(1) hue-rotate(160deg) saturate(3)", lg),
       ("Recomponer o cambiar la letra", "#fff", "", '<div style="font:600 13pt/1 Georgia;color:#13202D;text-align:center">LONGEVITY<br><span style="font-weight:300">Research Institute</span></div>')]
page(head("07", "Usos incorrectos", "Lo que nunca <em>se hace.</em>") + """
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:4.5mm;margin-top:7mm">%s</div>
<p class="small" style="margin-top:4mm">Tampoco: quitar o alargar los filetes de INSTITUTE, cortar el logo en el borde, animarlo deformándolo, ni usarlo dentro de una frase.</p>""" % "".join(
    '<div><div style="background:%s;height:36mm;border-radius:3.5mm;display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative;box-shadow:inset 0 0 0 .5px #C9D5DF"><div style="width:60%%;%s">%s</div>'
    '<div style="position:absolute;left:5mm;right:5mm;top:50%%;border-top:.8px solid #8a3b3b;transform:rotate(-18deg);opacity:.75"></div></div><div style="margin-top:2.2mm;font-size:8pt"><span class="no">No</span> · %s</div></div>' % (bg, fx, svg, t)
    for t, bg, fx, svg in mis), "", "Logotipo")

# ======================= 10 · Paleta =======================
pal = [("Tinta abisal", C["abisal"], "Principal · texto y fondos oscuros", "#fff"), ("Azul acero", C["acero"], "Estructura · acentos · botones", "#fff"),
       ("Niebla", C["niebla"], "Apoyo · líneas · etiquetas", C["abisal"]), ("Hielo", C["hielo"], "Fondos claros · texto sobre oscuro", C["abisal"]),
       ("Plata platino", C["plata"], "Metal · logo · llamadas a la acción", C["abisal"])]
page(head("08", "Paleta Platino Glacial", "Cinco tonos <em>de luz fría.</em>") + """
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:4mm;margin-top:7mm">%s</div>
<div class="cols" style="grid-template-columns:1.25fr 1fr;margin-top:6mm;gap:6mm;align-items:start">
 <div><div class="mono">Tonos de apoyo (web e impresos)</div>
 <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:3mm;margin-top:2.5mm">%s</div></div>
 <p class="small">CMYK aproximado por conversión directa: validar siempre con prueba de color de la imprenta. La plata platino en impresos se resuelve con tinta metálica o foil; en pantalla con el degradado metal del capítulo 09.</p>
</div>""" % (
    "".join('<div><div style="background:%s;height:52mm;border-radius:3.5mm;padding:4mm;display:flex;flex-direction:column;justify-content:flex-end;color:%s;box-shadow:inset 0 0 0 .5px rgba(143,169,188,.4)">'
            '<div style="font-weight:500;font-size:9pt">%s</div><div style="font:400 7pt \'IBM Plex Mono\';margin-top:1mm">%s</div></div>'
            '<div style="font-size:7.2pt;margin-top:2.2mm;line-height:1.65">%s<br>RGB %s<br>CMYK %s</div></div>' % (h if n != "Plata platino" else METAL, tc, n, h, r, rgb(h), cmyk(h))
            for n, h, r, tc in pal),
    "".join('<div><div style="background:%s;height:13mm;border-radius:2.5mm;box-shadow:inset 0 0 0 .5px rgba(143,169,188,.45)"></div><div style="font-size:6.8pt;margin-top:1.5mm;line-height:1.45"><b style="font-weight:500">%s</b><br>%s</div></div>' % (h, n, h)
            for n, h in [("Noche", C["noche"]), ("Texto suave", C["muted"]), ("Hielo 2", C["hielo2"]), ("Papel", C["papel"]), ("Fondo foto", "#C7D5E1")])), "", "Color")

# ======================= 11 · Degradados y uso =======================
pairs = [("Abisal sobre blanco", C["abisal"], "#FFFFFF"), ("Abisal sobre hielo", C["abisal"], C["hielo"]), ("Hielo sobre abisal", C["hielo"], C["abisal"]),
         ("Blanco sobre acero", "#FFFFFF", C["acero"]), ("Texto suave sobre papel", C["muted"], C["papel"]), ("Niebla sobre abisal", C["niebla"], C["abisal"]),
         ("Acero sobre hielo", C["acero"], C["hielo"]), ("Niebla sobre blanco", C["niebla"], "#FFFFFF")]
page(head("09", "Degradados, metal y uso del color", "La luz se construye <em>con degradados.</em>") + """
<div class="cols" style="grid-template-columns:1fr 1fr;margin-top:6mm;gap:8mm">
<div>
 <div class="ph" style="height:15mm;background-image:url('%s');background-size:100%% 100%%"></div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin-top:2mm"><div class="mono">Abisal → hielo</div><div class="mono">Resplandor hielo</div><div class="mono">Acero → plata</div></div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-top:5mm">
  <div style="height:24mm;border-radius:3.5mm;background:radial-gradient(130%% 90%% at 50%% 118%%,#6E8DA6 0%%,#3E5F7A 24%%,#1A2B3B 52%%,#13202D 70%%,#0B141D 100%%)"></div>
  <div style="height:24mm;border-radius:3.5mm;background:%s;box-shadow:inset 0 .4mm 0 rgba(255,255,255,.8)"></div></div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-top:2mm"><div class="mono">Fondo de marca oscuro</div><div class="mono">Metal platino</div></div>
 <p class="small" style="margin-top:4mm">Metal platino: degradado a 115° #8E979F · #E9EDF0 · #B9C0C7 · #F8FAFB · #A3ACB4 · #DDE2E6. Se usa en el logo sobre oscuro, en el botón principal y en pequeños acentos; nunca como fondo de página ni en texto corrido.</p>
</div>
<div>
 <div class="mono">Proporción en cada pieza</div>
 <div style="display:flex;height:10mm;border-radius:2.5mm;overflow:hidden;margin-top:2.5mm"><div style="flex:60;background:#13202D"></div><div style="flex:25;background:#D8E4EC"></div><div style="flex:10;background:#3E5F7A"></div><div style="flex:5;background:%s"></div></div>
 <div style="display:grid;grid-template-columns:60fr 25fr 10fr 5fr;margin-top:1.5mm;font:400 6.4pt 'IBM Plex Mono'"><span>60 abisal o hielo</span><span>25 contraste</span><span>10 acero</span><span>5</span></div>
 <p class="small" style="margin-top:1.5mm">El 5 %% es metal o un solo acento por pieza: la llamada a la acción, la palabra clave o el dato.</p>
 <table style="margin-top:4mm"><tr><th>Par de color</th><th>Contraste</th><th>Uso</th></tr>%s</table>
</div></div>""" % (A("paleta_degradados", 1800), METAL, METAL, "".join(
    '<tr><td>%s</td><td class="%s">%s : 1</td><td>%s</td></tr>' % (n, "ok" if cr(a, b) >= 4.5 else "no", fmt(cr(a, b)),
                                                              "Texto" if cr(a, b) >= 4.5 else ("Titulares y trazos" if cr(a, b) >= 3 else "Solo decorativo"))
    for n, a, b in pairs)), "", "Color")

# ======================= 12 · Tipografía =======================
page(head("10", "Tipografía", "Tres voces, <em>un mismo sistema.</em>") + """
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4.5mm;margin-top:6mm">
 <div class="card" style="padding:6mm"><div class="mono">Titulares y texto</div>
  <div style="font:300 34pt/1.1 Poppins;margin-top:4mm;letter-spacing:-.02em">Poppins</div>
  <div style="display:flex;flex-wrap:wrap;gap:1mm 3.5mm;margin-top:2.5mm;font-size:9pt"><span style="font-weight:200">ExtraLight</span><span style="font-weight:300">Light</span><span style="font-weight:400">Regular</span><span style="font-weight:500">Medium</span><span style="font-weight:600">SemiBold</span></div>
  <div style="font-size:8.6pt;line-height:1.5;margin-top:3mm">ABCDEFGHIJKLMNÑOPQRSTUVWXYZ<br>abcdefghijklmnñopqrstuvwxyz<br>0123456789</div>
  <p class="small" style="margin-top:3mm">Titulares en Light 300 con tracking −2 %%; cuerpo en Light 300; énfasis puntual en Medium 500. ExtraLight y SemiBold son además las letras del logotipo.</p></div>
 <div class="card" style="padding:6mm"><div class="mono">Palabra clave · cifras</div>
  <div class="it" style="font-size:38pt;line-height:1.05;margin-top:3mm">Instrument Serif</div>
  <div class="it" style="font-size:11pt;line-height:1.5;margin-top:2mm">abcdefghijklmnñopqrstuvwxyz<br>0123456789 · −4,2 años</div>
  <p class="small" style="margin-top:3mm">Siempre en cursiva y a 1,1 veces el tamaño del titular. Marca la palabra estrella de una frase (<span class="it" style="font-size:1.1em;color:#3E5F7A">extender, decisión, más y mejor</span>) y las unidades de los datos. Una por frase.</p></div>
 <div class="card" style="padding:6mm"><div class="mono">Etiquetas · datos · botones</div>
  <div style="font:400 23pt/1.15 'IBM Plex Mono';margin-top:4.5mm;letter-spacing:-.01em">IBM Plex Mono</div>
  <div style="font:500 7.4pt/1.9 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;margin-top:3mm;color:#4A6378">Estudio 03 · Epigenética<br>Biomarcador · Edad biológica<br>LRI / 2026</div>
  <p class="small" style="margin-top:3mm">Medium 500, versales con tracking de 0,16 em (0,2–0,24 em en botones). Para eyebrows, rótulos, cifras técnicas, fechas y llamadas a la acción.</p></div>
</div>
<div style="margin-top:5mm;height:36mm;border-radius:3.5mm;position:relative;overflow:hidden;padding:6mm 8mm;background:radial-gradient(130%% 120%% at 50%% 140%%,#6E8DA6 0%%,#3E5F7A 26%%,#1A2B3B 55%%,#0B141D 100%%);display:grid;grid-template-columns:1.3fr 1fr;gap:8mm;align-items:center">
 <div><div style="display:flex;justify-content:space-between;font:500 6.2pt/1 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;color:#8FA9BC"><span>Estudio 03 · Epigenética</span><span>LRI / 2026</span></div>
 <div style="font:300 21pt/1.12 Poppins;letter-spacing:-.025em;color:#fff;margin-top:3mm">La ciencia de vivir <span class="it" style="font-size:1.1em;line-height:.9;color:#D8E4EC">más y mejor.</span></div></div>
 <p style="color:rgba(216,228,236,.86);font-size:8.6pt">Investigación clínica aplicada para medir, entender y extender los años de vida saludable.</p>
</div>""" % (), "", "Tipografía")

# ======================= 13 · Jerarquía e interlineado =======================
page(head("11", "Jerarquía e interlineado", "Letras que respiran, <em>nunca se tocan.</em>") + """
<div class="cols" style="grid-template-columns:1.25fr 1fr;margin-top:6mm;gap:7mm">
<div>
 <table><tr><th>Estilo</th><th>Fuente</th><th>Web (escritorio)</th><th>Interlínea</th></tr>
 <tr><td>Display</td><td>Poppins 300 · −2,5 %%</td><td>64–104 px</td><td>1,12</td></tr>
 <tr><td>Titular de sección</td><td>Poppins 300 · −2,5 %%</td><td>40–64 px</td><td>1,12–1,15</td></tr>
 <tr><td>Palabra clave</td><td>Instrument Serif itálica</td><td>1,1 × titular</td><td>0,9 (dentro del titular)</td></tr>
 <tr><td>Eyebrow / etiqueta</td><td>IBM Plex Mono 500 · 0,16 em</td><td>12 px</td><td>1,3</td></tr>
 <tr><td>Cuerpo</td><td>Poppins 300</td><td>15–18 px</td><td>1,6</td></tr>
 <tr><td>Botón</td><td>IBM Plex Mono 500 · 0,2 em</td><td>12 px · alto 54 px</td><td>1</td></tr>
 <tr><td>Cifra</td><td>Poppins 200 + unidad en serif itálica</td><td>52–84 px</td><td>1</td></tr></table>
 <div class="card" style="padding:4.5mm 5mm;margin-top:4mm"><div class="mono">Regla de oro del interlineado</div>
 <p style="margin-top:1.8mm">El espacio entre líneas de un mismo titular es <b style="font-weight:500">igual y simétrico</b>, aunque mezcle Poppins y Instrument Serif. Ninguna letra toca la de la línea siguiente ni a una línea o borde. Los titulares de más de una línea se cortan por sentido, no por ancho: <span class="it" style="font-size:1.1em">Evidencia / antes que / tendencia.</span></p></div>
</div>
<div style="display:grid;gap:4mm;align-content:start">
 <img src="%s" style="display:block;width:100%%;border-radius:3.5mm">
 <div style="background:#13202D;border-radius:3.5mm;padding:6mm 7mm;color:#fff">
  <div class="mono" style="color:#8FA9BC">Pilar · Evidencia</div>
  <div style="font:300 20pt/1.15 Poppins;letter-spacing:-.02em;margin-top:2.5mm">Evidencia<br>antes que<br><span class="it" style="font-size:1.1em;line-height:.9;color:#D8E4EC">tendencia</span></div></div>
</div></div>""" % A("tipo_dato", 1200), "", "Tipografía")

# ======================= 14 · Elementos gráficos =======================
els = [("el_anillo", "Anillo de energía", "Halo de luz incompleto. Portadas y lanzamientos."),
       ("el_horizonte", "Horizonte", "Curva planetaria con luz de borde. Cierre inferior de portadas, hero y piezas oscuras."),
       ("el_eclipse", "Eclipse", "Disco abisal con corona de luz. Anuncios y expectativa."),
       ("el_fondo_fluido", "Fondo fluido", "Niebla acero difusa. Fondo neutro para texto."),
       ("el_orbitas", "Órbitas", "Elipses finas y esfera plata. Ecosistema, procesos y relaciones."),
       ("el_esfera", "Esfera de vidrio", "Objeto 3D sobre claro. Marcadores y espacios por anunciar.")]
page(head("12", "Elementos gráficos", "Luz, órbitas <em>y vidrio.</em>") + """
<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:3.5mm;margin-top:6mm">%s</div>
<div class="cols" style="grid-template-columns:1fr 1fr;margin-top:5mm;gap:6mm;align-items:center">
 <div class="ph" style="height:27mm;background-image:url('%s');background-size:100%% 100%%"></div>
 <p class="small">Reglas: un recurso protagonista por pieza; las líneas de órbita van en 0,5–1 pt en hielo o niebla al 40–60 %%; la luz siempre es fría (hielo, niebla, blanco), nunca de color. En la web los mismos recursos se vuelven planetas que derivan, nubes de puntos y estrellas fugaces (capítulo 17).</p>
</div>""" % ("".join('<div><div class="ph" style="aspect-ratio:1.12;background-image:url(\'%s\')"></div><div style="font-size:8pt;font-weight:500;margin-top:2mm">%s</div><div class="small" style="font-size:7pt">%s</div></div>' % (A(f, 700), t, d) for f, t, d in els), A("paleta_recursos", 1800)), "", "Recursos")

# ======================= 15 · Liquid Glass Kit =======================
page(head("13", "Liquid Glass Kit", "Interfaces de <em>vidrio líquido.</em>") + """
<div class="cols" style="grid-template-columns:1.45fr 1fr;margin-top:6mm;gap:7mm">
 <img src="%s" style="display:block;width:100%%;border-radius:3.5mm">
 <div>
  <table><tr><th>Componente</th><th>Especificación</th></tr>
  <tr><td>Botón principal</td><td>Píldora, degradado acero → abisal, texto hielo. Alto 54 px.</td></tr>
  <tr><td>Botón metal</td><td>Degradado platino con brillo interior; texto abisal en Plex Mono.</td></tr>
  <tr><td>Botón vidrio</td><td>Blanco al 14 → 4 %%, borde hielo al 42 %%, desenfoque 14 px.</td></tr>
  <tr><td>Tarjeta</td><td>Radio 28 px, borde blanco 1 px, degradado blanco 90 %% → hielo 50 %%.</td></tr>
  <tr><td>Chips</td><td>Alto 38–42 px; activo en abisal, inactivo en vidrio.</td></tr>
  <tr><td>Interruptor y deslizador</td><td>Riel de vidrio, perilla metal o blanca con sombra suave.</td></tr></table>
  <div style="display:flex;gap:3mm;flex-wrap:wrap;margin-top:5mm;align-items:center">
   <span style="display:inline-flex;align-items:center;height:10mm;padding:0 6mm;border-radius:10mm;background:linear-gradient(180deg,#3E5F7A,#13202D);color:#EAF0F5;font:500 6.6pt 'IBM Plex Mono';letter-spacing:.2em;text-transform:uppercase">Ver moléculas</span>
   <span style="display:inline-flex;align-items:center;height:10mm;padding:0 6mm;border-radius:10mm;background:%s;color:#13202D;font:500 6.6pt 'IBM Plex Mono';letter-spacing:.2em;text-transform:uppercase;box-shadow:inset 0 .4mm 0 rgba(255,255,255,.85),0 2mm 4mm rgba(19,32,45,.18)">Entrar</span>
   <span style="display:inline-flex;align-items:center;height:8mm;padding:0 4mm;border-radius:10mm;background:linear-gradient(180deg,rgba(255,255,255,.95),rgba(216,228,236,.55));border:.5px solid #fff;box-shadow:inset 0 -.3mm 0 rgba(143,169,188,.5),0 1.5mm 3mm rgba(19,32,45,.08);font-size:7.4pt">Biomarcadores</span></div>
 </div></div>""" % (A("kit_liquid_glass", 1800), METAL), "", "Recursos")

# ======================= 16 · Fotografía de producto =======================
fotos = [("f_viales.jpg", "Viales liofilizados"), ("f_spray.jpg", "Spray y cápsulas"), ("f_bac.jpg", "Agua bacteriostática"), ("ampolla_azul.jpg", "Ampolla")]
page(head("14", "Fotografía de producto", "Vidrio, luz fría <em>y fondo hielo.</em>") + """
<div class="cols" style="grid-template-columns:1.55fr 1fr;margin-top:6mm;gap:7mm">
<div>
 <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:3mm">%s</div>
 <div style="display:grid;grid-template-columns:2fr 1fr 1fr;gap:3mm;margin-top:3mm">
  <div class="ph" style="height:38mm;background-image:url('%s')"></div>
  <div style="height:38mm;border-radius:3.5mm;background:#fff;box-shadow:inset 0 0 0 .5px #C9D5DF;display:flex;align-items:center;justify-content:center"><img src="%s" style="height:86%%"></div>
  <div style="height:38mm;border-radius:3.5mm;background:radial-gradient(120%% 90%% at 50%% 18%%,#7593AB 0%%,#4E708C 45%%,#3E5F7A 75%%,#33536C 100%%);overflow:hidden;display:flex;align-items:flex-end;justify-content:center"><img src="%s" style="height:94%%;filter:grayscale(1) contrast(1.05)"></div>
 </div>
 <div style="display:grid;grid-template-columns:2fr 1fr 1fr;gap:3mm;margin-top:1.8mm"><div class="mono">Escena · banda web</div><div class="mono">Fila de presentaciones</div><div class="mono">Retrato del equipo</div></div>
</div>
<div style="display:grid;gap:3mm;align-content:start">
 %s
</div></div>""" % (
    "".join('<div><div class="ph" style="aspect-ratio:.8;background-image:url(\'%s\')"></div><div class="mono" style="margin-top:1.8mm">%s</div></div>' % (P(f, 700), t) for f, t in fotos),
    P("f_presentaciones.jpg", 1100), P("ps_vial.jpg", 500), PNG("foto_carolina.png", 500),
    "".join('<div style="display:flex;gap:3mm;align-items:baseline"><span class="num">%02d</span><p style="font-size:8.3pt"><b style="font-weight:500">%s</b> %s</p></div>' % (i + 1, a, b) for i, (a, b) in enumerate([
        ("Fondo hielo.", "Degradado azul hielo de estudio (#B0C1D1 → #D6E2EB) con luz suave arriba a la izquierda."),
        ("Logo bien puesto.", "Solo mockups con el logo LRI completo y alineado en la etiqueta."),
        ("Solo el fondo.", "Al cambiar el fondo, nunca se tiñen etiqueta, tapa ni vidrio."),
        ("Aire alrededor.", "El producto ocupa cerca de la mitad del encuadre; nunca toca los bordes."),
        ("Excepciones.", "La fila de presentaciones va en blanco puro; los retratos, en escala de grises sobre acero.")]))), "white", "Imagen")

# ======================= 17 · Piezas para redes =======================
page(head("15", "Piezas para redes", "La marca <em>en publicaciones.</em>") + """
<div style="display:grid;grid-template-columns:repeat(3,auto) 1fr;gap:6mm;margin-top:6mm;align-items:start">
 <div><img src="%s" style="display:block;width:64mm;border-radius:3mm"><div class="mono" style="margin-top:2mm">Post 4:5 · lanzamiento</div></div>
 <div><img src="%s" style="display:block;width:64mm;border-radius:3mm"><div class="mono" style="margin-top:2mm">Post 4:5 · foto + vidrio</div></div>
 <div><img src="%s" style="display:block;width:45mm;border-radius:3mm"><div class="mono" style="margin-top:2mm">Story 9:16 · dato</div></div>
 <div style="display:grid;gap:3mm">
  <div class="mono">Sistema aplicado</div>
  <p style="font-size:8.4pt">Poppins en titulares, Instrument Serif cursiva en la palabra clave e IBM Plex Mono en datos y etiquetas. Plata para el logo y los acentos; eclipse, horizonte y vidrio como recursos de marca.</p>
  <table><tr><th>Formato</th><th>Medida</th></tr><tr><td>Post</td><td>1080 × 1350</td></tr><tr><td>Story / reel</td><td>1080 × 1920</td></tr><tr><td>Banner web</td><td>1920 × 720</td></tr></table>
  <p class="small">Logo arriba (centrado o a la derecha), titular de máximo tres líneas y un único acento. Las cifras de muestra se marcan como ilustrativas.</p>
 </div></div>""" % (A("pieza_post_lanzamiento", 900), A("pieza_post_foto_vidrio", 900), A("pieza_story_dato", 650)), "", "Aplicaciones")

# ======================= 18 · Web y acceso =======================
page(head("16", "Web y página de acceso", "La marca <em>en pantalla.</em>") + """
<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:5mm;margin-top:6mm">
 <div><div class="ph" style="height:56mm;background-image:url('%s')"></div><div class="mono" style="margin-top:1.8mm">Banner web 16:6 · propuesta aprobada</div></div>
 <div><div class="ph" style="height:56mm;background-image:url('%s')"></div><div class="mono" style="margin-top:1.8mm">Hero de longevityresearchinstitute.com</div></div>
 <div><div class="ph" style="height:52mm;background-image:url('%s')"></div><div class="mono" style="margin-top:1.8mm">Presentaciones farmacéuticas</div></div>
 <div><div class="ph" style="height:52mm;background-image:url('%s')"></div><div class="mono" style="margin-top:1.8mm">Página de acceso privado · vidrio líquido</div></div>
</div>""" % (A("pieza_banner_web", 1400), A("web_hero", 1400), A("web_presentaciones", 1400), A("web_acceso", 1200)), "", "Aplicaciones")

# ======================= 19 · Movimiento =======================
mov = [("web_hero_inicio", "Malla de puntos y planetas", "Nube de puntos plateada que ondula; dos planetas derivan sin parar y cruzan estrellas fugaces."),
       ("web_adn", "Hélice de ADN de puntos", "Doble hélice tridimensional de partículas, con movimiento fluido como el de la malla."),
       ("web_ondas", "Superficie de ondas", "Campo de puntos en 3D que se ondula con el scroll, con anillos de órbita."),
       ("web_sabemos", "Escenas ancladas", "Las escenas se fijan y avanzan con el scroll: el frasco entra, la cápsula orbita y el texto cambia.")]
page(head("17", "La marca en movimiento", "Todo se mueve <em>con calma.</em>") + """
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:4mm;margin-top:6mm">%s</div>
<div class="cols" style="grid-template-columns:repeat(3,1fr);margin-top:5mm;gap:5mm">
 <div class="card" style="padding:4.5mm"><div class="mono">Ritmo</div><p style="font-size:8.2pt;margin-top:1.5mm">Curvas suaves de salida (expo / power3), duraciones de 0,8 a 1,5 s y desplazamiento con inercia. Nada rebota ni parpadea.</p></div>
 <div class="card" style="padding:4.5mm"><div class="mono">Pregunta que se encoge</div><p style="font-size:8.2pt;margin-top:1.5mm">Los títulos clave (¿Qué es LRI?, Innovación en ciencia) aparecen grandes y se reducen con el scroll hasta su tamaño final.</p></div>
 <div class="card" style="padding:4.5mm"><div class="mono">Accesibilidad</div><p style="font-size:8.2pt;margin-top:1.5mm">Con «reducir movimiento» activo se muestran estados finales sin animación. En celular las escenas se simplifican.</p></div>
</div>""" % "".join('<div><div class="ph" style="aspect-ratio:1.55;background-image:url(\'%s\')"></div><div style="font-size:8.2pt;font-weight:500;margin-top:2mm">%s</div><div class="small" style="font-size:7pt">%s</div></div>' % (A(f, 900), t, d) for f, t, d in mov), "", "Movimiento")

# ======================= 20 · Ecosistema =======================
tile = '<div style="background:#fff;border-radius:3.5mm;height:%smm;display:flex;align-items:center;justify-content:center;padding:%smm">%s</div>'
page(head("18", "Ecosistema y co-branding", "Tres institutos, <em>una misma ciencia.</em>") + """
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4.5mm;margin-top:6mm">
 %s
</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4.5mm;margin-top:1.8mm"><div class="mono">Clínica · protocolos y rotación</div><div class="mono">Academia · formación e investigación</div><div class="mono">Investigación · moléculas y ensayos</div></div>
<div class="cols" style="grid-template-columns:1.4fr 1fr;margin-top:6mm;gap:7mm;align-items:start">
 <div><div class="mono">Partners · logos originales sobre blanco</div>
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin-top:2.5mm">%s</div>
  <p class="small" style="margin-top:3mm">Los logos de aliados se usan en sus colores originales, sobre fichas blancas de igual alto visual, nunca recoloreados ni deformados. LRI encabeza; los aliados se ordenan por rol (producción, laboratorio, patrocinio, tecnología).</p></div>
 <div style="display:grid;grid-template-columns:1fr 1.1fr;gap:4mm;align-items:center">
  <div style="background:#13202D;border-radius:3.5mm;padding:6mm"><img src="%s" style="width:100%%;display:block"></div>
  <p class="small" style="color:#D8E4EC">The Longevity Journal: revista gratuita de divulgación. Logo blanco con el lema «Actualidad en Medicina de Longevidad Funcional» al ancho exacto de la línea.</p></div>
</div>""" % (
    "".join(tile % (30, 7, x) for x in ('<img src="%s" style="max-width:82%%;max-height:100%%">' % PNG("logo_lci_navy.png", 700),
                                        '<img src="%s" style="max-width:82%%;max-height:100%%">' % PNG("logo_lai_v2_wordmark_navy.png", 700),
                                        '<div style="width:62%%">%s</div>' % logo(C["abisal"]))),
    "".join(tile % (17, 3.5, '<img src="%s" style="max-width:100%%;max-height:100%%">' % PNG(f, 500)) for f in ("logo_zacpharma.png", "logo_acb.png", "logo_bioreferencia.png", "logo_sensifyaware.png")),
    "data:image/svg+xml;base64," + base64.b64encode(open(os.path.join(IMG, "logo_tlj_tagline.svg"), "rb").read()).decode()), "dark", "Ecosistema")

# ======================= 21 · Contraportada =======================
page("""%s
<div style="position:absolute;inset:0 0 40mm;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:9mm">
 <div style="width:110mm">%s</div>
 <div class="eb" style="color:#D8E4EC">Innovación en ciencia</div></div>
<div style="position:absolute;left:0;right:0;bottom:16mm;text-align:center;font:400 6.6pt 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:rgba(216,228,236,.7)">Manual de marca v2.0 · Platino Glacial · Noviembre 2026 · longevityresearchinstitute.com</div>""" % (HORIZON % (230, 360, 280), logo_metal()), "dark")

html = "<!DOCTYPE html><html lang='es'><head><meta charset='utf-8'><title>LRI · Manual de marca v2.0</title><style>%s</style></head><body>%s</body></html>" % (CSS, "".join(pages))
os.makedirs(OUT, exist_ok=True)
hp = os.path.join(OUT, "LRI_Manual_de_Marca_v2.html"); open(hp, "w", encoding="utf-8").write(html)
pdf = os.path.join(OUT, "LRI_Manual_de_Marca_v2.pdf")
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--print-to-pdf=" + pdf, "--no-pdf-header-footer", "--virtual-time-budget=8000",
                "file:///" + hp.replace("\\", "/")], capture_output=True, timeout=300)
print("páginas:", N[0], "· HTML:", round(os.path.getsize(hp) / 1e6, 1), "MB · PDF:", round(os.path.getsize(pdf) / 1e6, 2), "MB")
