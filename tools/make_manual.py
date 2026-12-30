# -*- coding: utf-8 -*-
"""Manual de marca LRI (A4 horizontal) → ../manual/LRI_Manual_de_Marca.html + .pdf

Sistema LCI (Mencken Std + Poppins, reglas medidas de Paola) con la paleta Perla Petróleo + agua marina.
Uso: python make_manual.py   (requiere Chrome; las fuentes Mencken se leen de FONT_DIRS)
"""
import os, io, base64, subprocess, re
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "manual")
WS = os.path.dirname(ROOT)  # carpeta de trabajo (fuentes comerciales fuera del repo)
FONT_DIRS = [os.path.join(HERE, "fonts"), os.path.join(WS, "_build", "fonts"), os.path.join(WS, "_build", "lcif", "project", "fonts")]
REF_IMG = os.path.join(os.path.expanduser("~"), ".claude", "uploads", "8f39f46a-e405-44bd-ac9e-33bfd2ec8023", "d129bd3e-image.jpg")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

C = dict(petroleo="#014655", navy="#1A2730", psoft="#28505C", teal="#6A9099", tealtx="#4E6E76",
         perla="#DCE0E3", plata="#D3DADF", agua="#4CC3C9", aguap="#0A6E78", glaciar="#F7F8FC")


def find(name):
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(name)


def face(fam, file, w, st="normal"):
    p = find(file); fmt = "opentype" if p.endswith("otf") else "truetype"
    b = base64.b64encode(open(p, "rb").read()).decode()
    return f"@font-face{{font-family:'{fam}';src:url(data:font/{fmt[:3] if fmt=='opentype' else 'ttf'};base64,{b}) format('{fmt}');font-weight:{w};font-style:{st};font-display:block}}"


FONTS = "".join([
    face("Poppins", "Poppins-ExtraLight.ttf", 200), face("Poppins", "Poppins-Light.ttf", 300), face("Poppins", "Poppins-Regular.ttf", 400),
    face("Poppins", "Poppins-Medium.ttf", 500), face("Poppins", "Poppins-SemiBold.ttf", 600),
    face("Poppins", "Poppins-300-italic.ttf", 300, "italic"), face("Poppins", "Poppins_400_italic.ttf", 400, "italic"),
    face("Mencken Std", "MenckenStd_400_normal.otf", 400), face("Mencken Std", "MenckenStd_700_normal.otf", 700),
    face("Mencken Std", "MenckenStd-800-normal.otf", 800),
    face("Mencken Std Head", "MenckenStdHead_400_normal.otf", 400, "italic"), face("Mencken Std Head", "MenckenStdHead-800-italic.otf", 800, "italic"),
])


def logo(ink, width):
    s = open(os.path.join(ROOT, "LRI_Logos", "SVG", f"LRI_logo_{ink}.svg"), encoding="utf-8").read()
    s = re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{width}" style="display:block;height:auto"', s, count=1)
    return re.sub(r"<title>.*?</title>", "", s)


def ref(box, w=900):
    """Recorte de la propuesta aprobada (imagen generada con IA) como referencia de estilo."""
    im = Image.open(REF_IMG).convert("RGB").crop(box)
    im.thumbnail((w, w)); b = io.BytesIO(); im.save(b, "JPEG", quality=88)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def cmyk(h):
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    k = 1 - max(r, g, b)
    if k >= 1: return "0 · 0 · 0 · 100"
    return " · ".join(str(round(v * 100)) for v in ((1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k))


def rgb(h): return " · ".join(str(int(h[i:i + 2], 16)) for i in (1, 3, 5))


CSS = FONTS + f"""
@page{{size:297mm 210mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
html,body{{background:#fff}}
body{{font-family:'Poppins',sans-serif;font-weight:300;color:{C['petroleo']};}}
.pg{{width:297mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;background:{C['glaciar']};padding:18mm 20mm 16mm}}
.pg.dark{{background:radial-gradient(120% 85% at 80% 8%, {C['psoft']} 0%, {C['petroleo']} 44%, {C['navy']} 100%);color:{C['perla']}}}
.pg.white{{background:#fff}}
.run{{position:absolute;left:20mm;right:20mm;bottom:9mm;display:flex;justify-content:space-between;font-size:7.5pt;font-weight:500;letter-spacing:.10em;text-transform:uppercase;color:{C['tealtx']}}}
.dark .run{{color:{C['perla']}}}
.eb{{font-size:8pt;font-weight:500;letter-spacing:.10em;text-transform:uppercase;color:{C['tealtx']}}}
.dark .eb{{color:{C['perla']}}}
h1{{font-family:'Mencken Std',serif;font-weight:700;font-size:36pt;line-height:1.02;margin-top:4mm;text-wrap:balance}}
h1 .it{{font-family:'Mencken Std Head',serif;font-style:italic;font-weight:400;-webkit-text-stroke:.75px currentColor;color:{C['aguap']}}}
.dark h1{{color:#fff}} .dark h1 .it{{font-weight:800;-webkit-text-stroke:0;color:{C['agua']}}}
.lead{{font-size:12pt;line-height:1.55;max-width:130mm;margin-top:6mm}}
.dark .lead{{color:{C['perla']}}}
p{{font-size:10pt;line-height:1.6}}
.small{{font-size:8.3pt;line-height:1.5;color:{C['tealtx']}}}
.dark .small{{color:{C['perla']}}}
.cols{{display:grid;gap:8mm}}
.rule{{height:1px;background:{C['teal']};opacity:.55}}
.cap{{font-size:7pt;font-weight:500;letter-spacing:.10em;text-transform:uppercase}}
table{{border-collapse:collapse;width:100%;font-size:9.2pt}}
td,th{{text-align:left;padding:3.4mm 2mm;border-bottom:.6px solid rgba(106,144,153,.45);vertical-align:top}}
th{{font-weight:500;font-size:7pt;letter-spacing:.10em;text-transform:uppercase;color:{C['tealtx']}}}
.ok{{color:{C['aguap']};font-weight:500}} .no{{color:#8a3b3b;font-weight:500}}
"""

pages = []
N = [0]


def page(body, cls="", section=""):
    N[0] += 1
    pages.append(f'<section class="pg {cls}">{body}<div class="run"><span>Longevity Research Institute · Manual de marca</span>'
                 f'<span>{section}{"  ·  " if section else ""}{N[0]:02d}</span></div></section>')


# 1 · Portada
page(f"""
<div style="position:absolute;right:-30mm;top:-30mm;width:150mm;height:150mm;border-radius:50%;border:.8px solid rgba(220,224,227,.25)"></div>
<div style="position:absolute;right:-5mm;top:-5mm;width:100mm;height:100mm;border-radius:50%;border:.8px solid rgba(76,195,201,.35)"></div>
<div style="position:absolute;left:20mm;top:20mm" class="eb">Manual de marca · Versión 1.0 · 2026</div>
<div style="position:absolute;left:20mm;top:62mm">{logo('perla', '150mm')}</div>
<div style="position:absolute;left:20mm;bottom:30mm;max-width:150mm">
  <h1 style="font-size:26pt;color:#fff">Ciencia para una vida <span class="it">más larga y mejor.</span></h1>
  <p style="color:{C['perla']};margin-top:4mm;font-size:9.5pt">Sistema de identidad visual: logotipo, paleta Perla Petróleo, tipografía, reglas de uso y aplicaciones.</p>
</div>""", "dark")

# 2 · Índice
idx = ["La marca", "Logotipo", "Versiones de color", "Zona de protección y tamaño mínimo", "Usos incorrectos", "Paleta de color",
       "Uso del color y contraste", "Tipografía", "La regla del master itálico", "Fondos y fotografía", "Recursos gráficos",
       "Aplicaciones"]
page(f"""<div class="eb">Contenido</div><h1>Un sistema, <span class="it">doce capítulos.</span></h1>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:0 16mm;margin-top:12mm;max-width:230mm">
{''.join(f'<div style="display:flex;align-items:baseline;gap:6mm;padding:3.2mm 0;border-bottom:.6px solid rgba(106,144,153,.45)"><span style="font-family:Mencken Std;font-weight:700;font-size:13pt;color:{C["teal"]};width:10mm">{i+1:02d}</span><span style="font-size:10.5pt">{t}</span></div>' for i, t in enumerate(idx))}
</div>""", "", "")

# 3 · La marca
page(f"""<div class="eb">01 · La marca</div><h1>Premium y cálida, <span class="it">científica y moderna.</span></h1>
<div class="cols" style="grid-template-columns:1.1fr 1fr;margin-top:9mm">
<div><p class="lead" style="margin-top:0">Longevity Research Institute (LRI) es la línea de investigación y suplementos de la Dra. Carolina Rodríguez Morales, marca hermana de Longevity Clinical Institute (LCI).</p>
<p style="margin-top:4mm">LRI usa el mismo sistema de diseño de LCI: las tipografías Mencken Std y Poppins, el interlineado, el tracking, la diagramación, la jerarquía, el manejo de fondos y contrastes y los motivos gráficos, todos medidos sobre las piezas maestras de Diana Paola Londoño. Lo que la distingue es su paleta propia, <b style="font-weight:500">Perla Petróleo</b>, y los recursos científicos de Platino Glacial: moléculas de vidrio, biomarcadores e iconografía lineal.</p>
<p style="margin-top:4mm">El estándar es el mismo de LCI: <i>"como si Paola lo hiciera"</i>. Si una pieza difiere de la regla medida, gana la regla.</p></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:5mm;grid-auto-rows:44mm">
{''.join(f'<div style="background:#fff;padding:7mm;border-radius:3mm;display:flex;flex-direction:column;justify-content:flex-end"><div style="font-family:Mencken Std;font-weight:700;font-size:19pt">{a}</div><p class="small" style="margin-top:2mm">{b}</p></div>' for a, b in [("Elegante", "El petróleo aporta sofisticación y confianza."), ("Científica", "Moléculas, biomarcadores y datos como lenguaje visual."), ("Cálida", "Cercanía médica, nunca fría ni impersonal."), ("Precisa", "Cada elemento es funcional y se repite igual en toda pieza.")])}
</div></div>""", "", "La marca")

# 4 · Logotipo
page(f"""<div class="eb">02 · Logotipo</div><h1>Un solo logotipo, <span class="it">sin versiones.</span></h1>
<div class="cols" style="grid-template-columns:1.25fr 1fr;margin-top:10mm;align-items:center">
<div style="background:#fff;padding:26mm 18mm;border-radius:3mm">{logo('petroleo', '100%')}</div>
<div><p>El logotipo es la vectorización fiel del original, medida letra por letra y verificada por superposición píxel a píxel. No se redibuja, no se recompone y no se le crean versiones nuevas (horizontal, monograma, sello) sin aprobación de la Dra. Carolina.</p>
<table style="margin-top:6mm"><tr><th>Línea</th><th>Tipografía</th><th>Proporción</th></tr>
<tr><td>LONGEVITY</td><td>Poppins SemiBold</td><td>Altura de mayúscula = X</td></tr>
<tr><td>RESEARCH</td><td>Poppins ExtraLight</td><td>1,13 X</td></tr>
<tr><td>INSTITUTE</td><td>Poppins Regular</td><td>0,35 X · tracking 0,62 em · entre filetes</td></tr></table>
<p class="small" style="margin-top:4mm">Archivos: SVG (vector maestro), PDF (imprenta) y PNG transparente, en la carpeta LRI_Logos.</p></div></div>""", "", "Logotipo")

# 5 · Versiones de color
vers = [("petroleo", "#FFFFFF", "Petróleo", "Versión principal. Blanco, glaciar, perla.", True), ("navy-profundo", C["perla"], "Navy profundo", "Máximo contraste sobre claro.", False),
        ("perla", C["navy"], "Perla", "Sobre navy profundo o petróleo.", False), ("plata", C["petroleo"], "Plata", "Foil plateado sobre oscuro.", False),
        ("blanco", C["teal"], "Blanco", "Sobre foto con velo o teal.", False), ("negro", "#FFFFFF", "Negro", "Una sola tinta, grabado.", True)]
page(f"""<div class="eb">03 · Versiones de color</div><h1>Seis tintas, <span class="it">cada una en su fondo.</span></h1>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:5mm;margin-top:9mm">
{''.join(f'<div><div style="background:{bg};height:44mm;border-radius:3mm;display:flex;align-items:center;justify-content:center;{"box-shadow:inset 0 0 0 .6px " + C["perla"] if ln else ""}">{logo(ink, "62%")}</div><div style="margin-top:2.5mm;font-size:9pt;font-weight:500">{n}</div><div class="small">{d}</div></div>' for ink, bg, n, d, ln in vers)}
</div>""", "", "Logotipo")

# 6 · Protección y tamaño mínimo
LW = 120; X = LW * 0.1271; LH = LW / (515.37 / 215.87)
page(f"""<div class="eb">04 · Zona de protección y tamaño mínimo</div><h1>Aire alrededor, <span class="it">siempre.</span></h1>
<div class="cols" style="grid-template-columns:auto 1fr;margin-top:10mm;align-items:center;gap:14mm">
<div style="position:relative;width:{LW+2*X:.1f}mm;height:{LH+2*X:.1f}mm;background:#fff">
 <div style="position:absolute;inset:0;border:.8px dashed {C['teal']}"></div>
 <div style="position:absolute;inset:{X/2:.1f}mm;border:.8px solid {C['perla']}"></div>
 <div style="position:absolute;left:0;top:{X:.1f}mm;width:{X:.1f}mm;height:{X:.1f}mm;background:{C['perla']};display:flex;align-items:center;justify-content:center;font-weight:600;font-size:9pt">X</div>
 <div style="position:absolute;left:{X:.1f}mm;top:{X:.1f}mm;width:{LW}mm">{logo('petroleo', '100%')}</div></div>
<div><p><b style="font-weight:500">X</b> = altura de la L de LONGEVITY, el 12,7 % del ancho del logo.</p>
<p style="margin-top:3mm">Zona de protección mínima: <b style="font-weight:500">½ X</b> libre en los cuatro lados (línea continua). Recomendada: <b style="font-weight:500">1 X</b> (línea punteada). Ningún texto, filete, borde de etiqueta ni corte de troquel entra en esa zona.</p>
<div style="display:flex;gap:12mm;margin-top:8mm;align-items:flex-end">
 <div><div style="width:35mm">{logo('petroleo', '35mm')}</div><div class="cap" style="margin-top:2.5mm;color:{C['tealtx']}">Impreso · 35 mm</div></div>
 <div><div style="width:24mm">{logo('petroleo', '24mm')}</div><div class="cap" style="margin-top:2.5mm;color:{C['tealtx']}">Pantalla · 240 px</div></div></div>
<p class="small" style="margin-top:5mm">Por debajo de estos tamaños los filetes de INSTITUTE (0,225 % del ancho) bajan de 0,25 pt y se pierden. Si no hay espacio, se escribe el nombre en Poppins 500 versales en lugar de reducir el logo.</p></div></div>""", "", "Logotipo")

# 7 · Usos incorrectos
mis = [("Estirar o comprimir", "#fff", "transform:scaleX(1.35)", "petroleo"), ("Rotar o inclinar", "#fff", "transform:rotate(-12deg)", "petroleo"),
       ("Tinta fuera de paleta", "#fff", "filter:invert(35%) sepia(90%) saturate(1800%) hue-rotate(300deg)", "petroleo"),
       ("Sombras o efectos", "#fff", "filter:drop-shadow(1.2mm 1.4mm 1mm rgba(0,0,0,.45))", "petroleo"),
       ("Plata o perla sobre claro", C["glaciar"], "", "plata"),
       ("Fondo cargado sin velo", f"repeating-linear-gradient(135deg,{C['teal']} 0 3.5mm,{C['perla']} 3.5mm 7mm,{C['agua']} 7mm 8.5mm)", "", "petroleo")]
page(f"""<div class="eb">05 · Usos incorrectos</div><h1>Lo que nunca <span class="it">se hace.</span></h1>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:5mm;margin-top:9mm">
{''.join(f'<div><div style="background:{bg};height:42mm;border-radius:3mm;display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative;box-shadow:inset 0 0 0 .6px {C["perla"]}"><div style="width:58%;{fx}">{logo(ink, "100%")}</div><div style="position:absolute;left:4mm;right:4mm;top:50%;border-top:1px solid #8a3b3b;transform:rotate(-20deg);opacity:.7"></div></div><div style="margin-top:2.5mm;font-size:8.5pt"><span class="no">No</span> · {t}</div></div>' for t, bg, fx, ink in mis)}
</div><p class="small" style="margin-top:5mm">Tampoco: cambiar tipografías o espaciado, recomponer las líneas, quitar o alargar los filetes, ni añadir ® / ™ sin validación legal.</p>""", "", "Logotipo")

# 8 · Paleta
pal = [("Petróleo", C["petroleo"], "Principal", "#fff"), ("Navy profundo", C["navy"], "Fondo oscuro", "#fff"), ("Teal grisáceo", C["teal"], "Estructural", "#fff"),
       ("Perla", C["perla"], "Claro / texto sobre oscuro", C["petroleo"]), ("Plata", C["plata"], "Acento metálico", C["petroleo"]),
       ("Agua marina", C["agua"], "Acento de luz (nuevo)", C["navy"]), ("Agua profunda", C["aguap"], "Acento sobre claro (nuevo)", "#fff"), ("Glaciar", C["glaciar"], "Fondo claro", C["petroleo"])]
page(f"""<div class="eb">06 · Paleta de color</div><h1>Perla Petróleo, <span class="it">con agua marina.</span></h1>
<div style="display:grid;grid-template-columns:repeat(8,1fr);gap:3mm;margin-top:9mm">
{''.join(f'<div><div style="background:{h};height:62mm;border-radius:3mm;padding:3.5mm;display:flex;flex-direction:column;justify-content:flex-end;color:{tc};box-shadow:inset 0 0 0 .6px rgba(106,144,153,.35)"><div style="font-weight:500;font-size:8.5pt;line-height:1.2">{n}</div><div style="font-size:6.5pt;margin-top:1mm;opacity:.9">{r}</div></div><div style="font-size:7pt;margin-top:2.5mm;line-height:1.6"><b style="font-weight:500">{h}</b><br>RGB {rgb(h)}<br>CMYK {cmyk(h)}</div></div>' for n, h, r, tc in pal)}
</div>
<p class="small" style="margin-top:5mm">CMYK aproximado por conversión directa: validar con prueba de color de la imprenta antes de producir. Tonos derivados para texto: teal texto <b style="font-weight:500">#4E6E76</b> (texto pequeño en teal sobre claro) y petróleo profundo <b style="font-weight:500">#04363D</b>.</p>""", "", "Color")

# 9 · Uso del color
page(f"""<div class="eb">07 · Uso del color y contraste</div><h1>Cada color <span class="it">tiene un rol.</span></h1>
<div class="cols" style="grid-template-columns:1.2fr 1fr;margin-top:7mm">
<table><tr><th>Rol (igual que en LCI)</th><th>LRI</th><th>En LCI era</th></tr>
<tr><td>Principal: logo, titulares, texto sobre claro, banda</td><td>Petróleo</td><td>Navy</td></tr>
<tr><td>Fondo oscuro, degradados, velo sobre foto</td><td>Navy profundo</td><td>Navy deep</td></tr>
<tr><td>Estructural: resaltado, conector, filetes, bordes, iconos</td><td>Teal grisáceo</td><td>Azul medio</td></tr>
<tr><td>Texto y acentos sobre oscuro; fondo claro alterno</td><td>Perla</td><td>Light blue</td></tr>
<tr><td>Acento de lujo metálico</td><td>Plata</td><td>Oro</td></tr>
<tr><td>Acento de luz y ciencia (sobre oscuro)</td><td>Agua marina</td><td>(nuevo)</td></tr>
<tr><td>Acento itálico sobre claro</td><td>Agua profunda</td><td>Oro profundo</td></tr>
<tr><td>Fondo claro institucional</td><td>Glaciar</td><td>Cream / paper</td></tr></table>
<div><div style="background:#fff;border-radius:3mm;padding:5mm"><div class="cap" style="color:{C['tealtx']}">Acentos mínimos</div>
<p style="margin-top:2mm">Plata y agua marina juntas suman como máximo <b style="font-weight:500">1–2 elementos por pieza</b>, siempre acompañadas de teal grisáceo. Es la regla del oro de LCI.</p></div>
<table style="margin-top:4mm"><tr><th>Par</th><th>Contraste</th></tr>
<tr><td>Petróleo sobre blanco / glaciar</td><td class="ok">10,5 · 9,9 : 1</td></tr>
<tr><td>Perla sobre navy profundo</td><td class="ok">11,5 : 1</td></tr>
<tr><td>Agua marina sobre navy / petróleo</td><td class="ok">7,2 · 5,0 : 1</td></tr>
<tr><td>Agua profunda sobre glaciar</td><td class="ok">5,6 : 1</td></tr>
<tr><td>Teal grisáceo sobre blanco</td><td class="no">3,5 : 1 · solo trazos o 24 px+</td></tr>
<tr><td>Agua marina / plata sobre claro</td><td class="no">2,1 · 1,4 : 1 · prohibido</td></tr></table></div></div>""", "", "Color")

# 10 · Tipografía
page(f"""<div class="eb">08 · Tipografía</div><h1>Las tipografías <span class="it">de LCI.</span></h1>
<div class="cols" style="grid-template-columns:1fr 1fr;margin-top:8mm">
<div style="background:#fff;border-radius:3mm;padding:7mm">
 <div class="cap" style="color:{C['tealtx']}">Display · titulares</div>
 <div style="font-family:Mencken Std;font-weight:700;font-size:48pt;line-height:1;margin-top:4mm">Mencken Std</div>
 <div style="font-family:'Mencken Std Head';font-style:italic;font-size:28pt;line-height:1.1;color:{C['aguap']};-webkit-text-stroke:.6px {C['aguap']}">Mencken Std Head itálica</div>
 <div style="font-family:Mencken Std;font-size:11pt;margin-top:4mm;letter-spacing:.02em">ABCDEFGHIJKLMNÑOPQRSTUVWXYZ<br>abcdefghijklmnñopqrstuvwxyz 0123456789</div>
 <p class="small" style="margin-top:4mm">Titulares rectos en 700 u 800, textos largos y botones. La itálica es el acento firma (ver regla del master).</p></div>
<div style="background:#fff;border-radius:3mm;padding:7mm">
 <div class="cap" style="color:{C['tealtx']}">Texto · sistema · logotipo</div>
 <div style="font-weight:600;font-size:48pt;line-height:1;margin-top:4mm">Poppins</div>
 <div style="display:flex;gap:5mm;margin-top:2mm;font-size:13pt"><span style="font-weight:200">ExtraLight</span><span style="font-weight:300">Light</span><span style="font-weight:400">Regular</span><span style="font-weight:500">Medium</span><span style="font-weight:600">SemiBold</span></div>
 <div style="font-size:11pt;margin-top:4mm;font-weight:400">ABCDEFGHIJKLMNÑOPQRSTUVWXYZ<br>abcdefghijklmnñopqrstuvwxyz 0123456789</div>
 <p class="small" style="margin-top:4mm">Cuerpo en 300, etiquetas en 400–500, énfasis puntual en 600–700. Versales con tracking discreto de .10 em, nunca .40 em. ExtraLight y SemiBold son además las tipografías del logo.</p></div></div>
<table style="margin-top:6mm"><tr><th>Estilo</th><th>Fuente</th><th>Tamaño / interlínea (lienzo 1080 px)</th><th>Uso</th></tr>
<tr><td>Titular</td><td>Mencken Std 700</td><td>92 / 95 px</td><td>Línea recta del titular</td></tr>
<tr><td>Acento itálico</td><td>Mencken Std Head 400 · 800</td><td>96 / 96 px</td><td>Palabra estrella, según el rol</td></tr>
<tr><td>Eyebrow</td><td>Poppins 500 · .10 em</td><td>18 / 22 px</td><td>Versales sobre el titular</td></tr>
<tr><td>Cuerpo</td><td>Poppins 300</td><td>25 / 40 px</td><td>Texto de apoyo (máx. 2 líneas en redes)</td></tr></table>""", "", "Tipografía")

# 11 · Master itálico
page(f"""<div class="eb">09 · La regla del master itálico</div><h1>Dos dibujos, <span class="it">cuatro roles.</span></h1>
<p class="lead">Mencken Std Head itálica solo tiene dos masters: 400 y 800. Nunca se pide 700 (el navegador salta al 800, que es otro dibujo). El master se elige por rol, no por gusto. La jerarquía la da recto/cursiva, nunca peso ni tamaño distintos.</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:7mm">
<div style="background:{C['navy']};border-radius:3mm;padding:9mm 8mm;min-height:52mm"><div class="cap" style="color:{C['perla']}">hero_oscuro · 800 puro</div><div style="font-family:'Mencken Std Head';font-style:italic;font-weight:800;font-size:40pt;color:{C['agua']};margin-top:5mm">Extender la vida</div></div>
<div style="background:{C['perla']};border-radius:3mm;padding:9mm 8mm;min-height:52mm"><div class="cap" style="color:{C['tealtx']}">hero_claro · 400 + trazo 2,2 %</div><div style="font-family:'Mencken Std Head';font-style:italic;font-size:40pt;color:{C['petroleo']};-webkit-text-stroke:1.1px {C['petroleo']};margin-top:5mm">Biomarcadores</div></div>
<div style="background:{C['navy']};border-radius:3mm;padding:9mm 8mm;min-height:44mm"><div class="cap" style="color:{C['perla']}">acento · 400 + trazo 2,5 % · en caja</div><div style="margin-top:3mm"><span style="font-family:'Mencken Std Head';font-style:italic;font-size:20pt;color:{C['perla']};-webkit-text-stroke:.6px {C['perla']};border:1.2px solid {C['perla']};border-radius:1mm;padding:.5mm 3mm">Medir para extender</span></div></div>
<div style="background:{C['perla']};border-radius:3mm;padding:9mm 8mm;min-height:44mm"><div class="cap" style="color:{C['tealtx']}">elegante · 400 + trazo 1 %</div><div style="margin-top:3mm"><span style="font-family:'Mencken Std Head';font-style:italic;font-size:17pt;color:{C['petroleo']};-webkit-text-stroke:.2px {C['petroleo']};background:rgba(106,144,153,.30);padding:1mm 3mm">la ciencia de vivir más y mejor</span></div></div>
</div>""", "", "Tipografía")

# 12 · Fondos y fotografía
page(f"""<div class="eb">10 · Fondos y fotografía</div><h1>Luz fría, <span class="it">vidrio y precisión.</span></h1>
<div class="cols" style="grid-template-columns:1fr 1.35fr;margin-top:7mm">
<div><div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm">
 <div><div style="height:30mm;border-radius:3mm;background:radial-gradient(120% 85% at 80% 8%, {C['psoft']} 0%, {C['petroleo']} 44%, {C['navy']} 100%)"></div><div class="cap" style="margin-top:2mm;color:{C['tealtx']}">Degradado LRI · oscuro</div></div>
 <div><div style="height:30mm;border-radius:3mm;background:linear-gradient(160deg,{C['glaciar']} 0%,{C['perla']} 120%);box-shadow:inset 0 0 0 .6px {C['perla']}"></div><div class="cap" style="margin-top:2mm;color:{C['tealtx']}">Degradado glaciar · claro</div></div></div>
<p style="margin-top:5mm">Igual que en LCI: la marca es fotográfica o de textura a sangre completa, nunca de fondo plano vacío. Todo texto sobre foto lleva el velo degradado navy profundo; el logo va donde el fondo esté limpio.</p>
<p style="margin-top:3mm">Se privilegian: vidrio y moléculas 3D glaciales; microscopía y ADN en duotono petróleo; perfiles humanos neutros en monocromo frío; laboratorio high-key. Evitar: comida cálida, ámbar dominante, el "doctor con estetoscopio" y el ADN azul de catálogo.</p></div>
<div><div style="display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:3mm;height:92mm">
 <div style="border-radius:3mm;background:url('{ref((830, 650, 1072, 950))}') center/cover"></div>
 <div style="display:grid;grid-template-rows:1fr 1fr;gap:3mm"><div style="border-radius:3mm;background:url('{ref((1106, 574, 1388, 722))}') center/cover"></div><div style="border-radius:3mm;background:url('{ref((1106, 733, 1246, 953))}') center/cover"></div></div>
 <div style="border-radius:3mm;background:url('{ref((1253, 733, 1388, 953))}') center/cover"></div></div>
<p class="small" style="margin-top:2.5mm">Referencia de estilo tomada de la propuesta aprobada (imagen generada con IA). Para piezas finales, usar fotografía licenciada o propia.</p></div></div>""", "white", "Imagen")

# 13 · Recursos gráficos
page(f"""<div class="eb">11 · Recursos gráficos</div><h1>Los motivos de LCI, <span class="it">en clave científica.</span></h1>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:5mm;margin-top:8mm">
<div style="background:{C['navy']};border-radius:3mm;padding:6mm;color:#fff;font-size:11pt;line-height:1.7">
 <div class="cap" style="color:{C['perla']};margin-bottom:3mm">Barra de resaltado</div>Medimos <span style="background:rgba(220,224,227,.28);padding:.3mm 1.5mm">lo que importa</span>, con <span style="background:rgba(106,144,153,.5);padding:.3mm 1.5mm">precisión científica</span>.</div>
<div style="background:{C['navy']};border-radius:3mm;padding:6mm;color:#fff">
 <div class="cap" style="color:{C['perla']};margin-bottom:3mm">Conector · biomarcadores</div>
 <div style="position:relative;padding-left:7mm;font-style:italic;font-size:10pt;line-height:2.1"><div style="position:absolute;left:1.2mm;top:2.5mm;bottom:2.5mm;width:.6px;background:{C['teal']}"></div>
 {''.join(f'<div style="position:relative"><span style="position:absolute;left:-7.4mm;top:1.6mm;width:2.4mm;height:2.4mm;border-radius:50%;background:{col}"></span>{t}</div>' for t, col in [("Edad biológica medida.", C["teal"]), ("Biomarcadores en seguimiento.", C["agua"]), ("Protocolos basados en evidencia.", C["teal"])])}</div></div>
<div style="background:#fff;border-radius:3mm;padding:6mm">
 <div class="cap" style="color:{C['tealtx']};margin-bottom:3mm">Caja de acento</div>
 <p style="font-size:10pt">La investigación en <span style="font-family:Mencken Std;font-weight:700;font-size:13pt;border:1.2px solid {C['teal']};border-radius:1mm;padding:0 2mm">longevidad</span> empieza aquí.</p>
 <div style="margin-top:4mm;background:{C['navy']};color:{C['perla']};border:1px solid {C['plata']};border-radius:4mm;padding:3.5mm 4.5mm;font-size:8.5pt">Caja de oferta con borde plata, sobre oscuro.</div></div>
<div style="background:{C['navy']};border-radius:3mm;padding:6mm">
 <div class="cap" style="color:{C['perla']};margin-bottom:4mm">Cápsula de contacto</div>
 <div style="display:inline-flex;gap:3mm;align-items:center;border:.8px solid rgba(220,224,227,.4);border-radius:20mm;padding:2.2mm 5mm;color:{C['perla']};font-size:8pt">WhatsApp LRI <span style="width:.6px;height:3mm;background:rgba(220,224,227,.4)"></span> @usuario <span style="width:.6px;height:3mm;background:rgba(220,224,227,.4)"></span> web</div>
 <p class="small" style="margin-top:3mm;color:{C['perla']}">Cierre obligatorio de toda pieza. Datos de contacto de LRI por definir.</p></div>
<div style="background:#fff;border-radius:3mm;padding:6mm">
 <div class="cap" style="color:{C['tealtx']};margin-bottom:3mm">Iconografía lineal</div>
 <div style="height:46mm;border-radius:2mm;background:url('{ref((1400, 585, 1508, 960), 900)}') center/contain no-repeat"></div>
 <p class="small" style="margin-top:2mm">Trazo fino, monocromo teal grisáceo, con rótulo en versales. Set definitivo pendiente; esta es la referencia de la propuesta.</p></div>
<div style="background:#fff;border-radius:3mm;padding:6mm">
 <div class="cap" style="color:{C['tealtx']};margin-bottom:3mm">Viñetas y acentos</div>
 <div style="font-size:10pt;line-height:2"><span style="color:{C['teal']}">✦</span> Medicina de precisión<br><span style="color:{C['teal']}">✦</span> Estudios y biomarcadores<br><span style="color:{C['aguap']}">✦</span> Un solo acento por pieza</div>
 <p class="small" style="margin-top:2mm">Sobre oscuro las viñetas van en plata.</p></div>
</div>""", "", "Recursos")

# 14 · Aplicaciones
page(f"""<div class="eb">12 · Aplicaciones</div><h1>La marca <span class="it">en uso.</span></h1>
<div style="display:grid;grid-template-columns:70mm 1fr;gap:6mm;margin-top:7mm;align-items:start">
<div><div style="width:70mm;height:87.5mm;border-radius:2mm;overflow:hidden;position:relative;background:linear-gradient(0deg, rgba(26,39,48,.94) 0%, rgba(26,39,48,.55) 45%, rgba(26,39,48,.10) 80%), url('{ref((830, 650, 1072, 950))}') center/cover">
 <div style="position:absolute;left:9mm;top:6.5mm;width:17.5mm">{logo('perla', '100%')}</div>
 <div style="position:absolute;left:8.5mm;right:6mm;top:44mm;font-family:Mencken Std;font-weight:700;font-size:15pt;line-height:1.02;color:#fff">La ciencia de vivir <span style="font-family:'Mencken Std Head';font-style:italic;font-weight:800;color:{C['agua']}">más y mejor.</span></div>
 <div style="position:absolute;left:5.2mm;right:5.2mm;bottom:3.5mm;border:.5px solid rgba(220,224,227,.45);border-radius:5mm;padding:1mm;text-align:center;font-size:4.5pt;color:{C['perla']}">WhatsApp · @usuario · web</div></div>
 <div class="cap" style="margin-top:2.5mm;color:{C['tealtx']}">Post 4:5 · 1080 × 1350</div></div>
<div style="display:grid;gap:6mm">
 <div style="background:#fff;border-radius:3mm;padding:7mm 9mm;display:grid;grid-template-columns:1.1fr 1fr;gap:6mm;align-items:center;box-shadow:inset 0 0 0 .6px {C['perla']}">
  <div><div style="width:30mm">{logo('petroleo', '100%')}</div>
  <div style="font-family:Mencken Std;font-weight:700;font-size:20pt;line-height:1.05;margin-top:6mm">Medir para <span style="font-family:'Mencken Std Head';font-style:italic;font-weight:400;-webkit-text-stroke:.6px {C['aguap']};color:{C['aguap']}">extender</span> la vida saludable.</div>
  <p class="small" style="margin-top:3mm">Investigación, biomarcadores y protocolos clínicos.</p>
  <span style="display:inline-block;margin-top:4mm;background:{C['petroleo']};color:#fff;font-size:6.5pt;font-weight:500;letter-spacing:.10em;text-transform:uppercase;padding:2mm 5mm;border-radius:10mm">Nuestros estudios</span></div>
  <div style="height:52mm;border-radius:3mm;background:url('{ref((1253, 733, 1388, 953))}') center 30%/cover"></div></div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:6mm">
  <div style="background:#fff;border-radius:3mm;overflow:hidden;box-shadow:inset 0 0 0 .6px {C['perla']}">
   <div style="background:{C['petroleo']};height:20mm;display:flex;align-items:center;justify-content:center"><div style="width:30mm">{logo('perla', '100%')}</div></div>
   <div style="padding:4mm 6mm"><div style="font-weight:600;font-size:16pt;line-height:1">NAD+</div><div style="font-family:'Mencken Std Head';font-style:italic;font-size:8.5pt">Suplemento dietario</div>
   <div style="display:inline-block;margin-top:2.5mm;border:.6px solid {C['petroleo']};padding:1mm 3mm;font-size:6.5pt">250 MG × 60 CÁPSULAS</div></div></div>
  <div style="display:flex;flex-direction:column;justify-content:center"><div class="cap" style="color:{C['tealtx']}">Etiqueta y web</div>
   <p class="small" style="margin-top:2mm">Etiqueta: banda petróleo de lado a lado con el logo perla, nombre en Poppins SemiBold, descriptor en itálica Mencken y recuadro de presentación. La información regulatoria la definen la Dra. y su asesor.</p>
   <p class="small" style="margin-top:2mm">Ejemplos con datos de muestra.</p></div></div></div></div>""", "", "Aplicaciones")

# 15 · Contraportada
page(f"""<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:9mm">
<div style="width:110mm">{logo('perla', '100%')}</div>
<div class="eb" style="letter-spacing:.10em">Ciencia para una vida más larga y mejor</div></div>
<div style="position:absolute;left:0;right:0;bottom:22mm;text-align:center" class="small">Manual de marca v1.0 · Octubre 2026 · Sistema de diseño LCI con paleta Perla Petróleo</div>""", "dark")

html = f"<!DOCTYPE html><html lang='es'><head><meta charset='utf-8'><title>LRI · Manual de marca</title><style>{CSS}</style></head><body>{''.join(pages)}</body></html>"
os.makedirs(OUT, exist_ok=True)
hp = os.path.join(OUT, "LRI_Manual_de_Marca.html"); open(hp, "w", encoding="utf-8").write(html)
pdf = os.path.join(OUT, "LRI_Manual_de_Marca.pdf")
subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--print-to-pdf={pdf}", "--no-pdf-header-footer",
                "file:///" + hp.replace("\\", "/")], capture_output=True, timeout=180)
print("páginas:", N[0], "· PDF:", round(os.path.getsize(pdf) / 1e6, 2), "MB")
