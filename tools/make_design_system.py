# -*- coding: utf-8 -*-
"""HISTÓRICO (paleta retirada). Genera el Design System anterior de LRI en ../design-system/project.

Sistema LCI (Mencken Std + Poppins, reglas medidas de Paola: interlineado, tracking, diagramación,
jerarquía, fondos, contraste, motivos) con la paleta Perla Petróleo + recursos de Platino Glacial.
"""
import os, json, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
P = os.path.join(ROOT, "design-system", "project")
LOGOS = os.path.join(ROOT, "LRI_Logos")

# ── Paleta (muestreada de la propuesta aprobada + tonos derivados) ──
PETROLEO, NAVY, PSOFT = "#014655", "#1A2730", "#28505C"
TEAL, TEALTX = "#6A9099", "#4E6E76"
PERLA, PLATA, GLACIAR = "#DCE0E3", "#D3DADF", "#F7F8FC"
AGUA, AGUAP = "#4CC3C9", "#0A6E78"
GRAD_DARK = f"radial-gradient(120% 85% at 80% 8%, {PSOFT} 0%, {PETROLEO} 44%, {NAVY} 100%)"
GRAD_LIGHT = f"linear-gradient(160deg, {GLACIAR} 0%, {PERLA} 120%)"

BLOB = {  # assets subidos al sistema (logos en la paleta definitiva)
 "svg": {"petroleo": "c8efc9ea05ab997444fef54829deb08a", "navy-profundo": "564858f74bf249756ba0d8d041f81eba", "perla": "df96b3b2b980117a40d83ad13857c316",
         "plata": "4c589a797b17892cdacc81533bc49bfb", "blanco": "5293c3823de3361b3af32c293352b0c5", "negro": "ae104d587bd399f117d93b08654c9524"},
 "png": {"petroleo": "04ce34ee31579bd9f41ae92d9cea970d", "navy-profundo": "71d0ff4a54d20d786870e122ad0f9f9d", "perla": "6c8382c0a23cc2223a6c2808ffd83ea3",
         "plata": "ccd98d1719c2bc176fae1bc87ca8596c", "blanco": "9f9899ade4b1006d9cf81b8bd465a831", "negro": "7c1cf831927e03737f56def83b0eb5cf"},
 "pdf": {"petroleo": "83bc8336f3b9b4e8b73d043873fdcec6", "navy-profundo": "7fe1ec03c44bddba76ee0260bbdc3655", "perla": "9d447fec2cfb70adfded9ebcddfbb996",
         "plata": "c7e1aee6d5d990138d44d73c377c907a", "blanco": "27ceca7bf3bb5465f4f9e815b02b95ab", "negro": "610c50c8ca546950139c0b4d0717258c"},
}
INKS = ["petroleo", "navy-profundo", "perla", "plata", "blanco", "negro"]
LOGO = lambda c: f"/_blob/{BLOB['svg'][c]}"
RATIO, XF = 515.37 / 215.87, 0.1271


def w(path, text):
    full = os.path.abspath(os.path.join(P, path))
    if os.name == "nt" and not full.startswith("\\\\?\\"):
        full = "\\\\?\\" + full.replace("/", "\\")   # rutas largas en Windows
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8", newline="\n").write(text)


# ═══════════════════════════ tokens.json ═══════════════════════════
def T(name, val, usage): return {"name": name, "value": {"lri": val}, "usage": usage}
tokens = {
 "name": "LRI", "version": 2,
 "color": {"themes": [{"id": "lri", "name": "LRI · Perla Petróleo"}], "tokens": [
  T("petroleo", PETROLEO, "Color principal (rol del navy de LCI). Logo, titulares, texto por defecto sobre claro (10,5:1 en blanco; 9,9:1 en glaciar), banda de etiqueta, botones."),
  T("petroleo-deep", "#04363D", "Petróleo oscurecido del titular del logo en la propuesta; titulares grandes sobre glaciar."),
  T("petroleo-soft", PSOFT, "Petróleo intermedio (rol del navy-soft de LCI): brillo superior de los degradados oscuros y tarjetas oscuras secundarias."),
  T("navy-profundo", NAVY, "Fondo oscuro casi negro (rol del navy-deep de LCI): base de los degradados y del velo sobre fotografía. Logo perla o plata encima."),
  T("teal-gris", TEAL, "Color estructural (rol del azul medio de LCI): barra de resaltado, nodos y líneas del conector, filetes, bordes de recuadro, iconos lineales. Solo trazos y texto de 24px+ sobre claro (3,5:1); sobre navy-profundo 4,4:1."),
  T("teal-texto", TEALTX, "Teal oscurecido para texto pequeño sobre claro: eyebrows, kickers, captions, datos (5,5:1 en blanco; 5,2:1 en glaciar)."),
  T("perla", PERLA, "Rol del light-blue de LCI: texto y acentos sobre fondo oscuro (11,5:1 en navy-profundo; 7,9:1 en petróleo) y fondo claro alterno."),
  T("plata", PLATA, "Rol del oro de LCI: acento de lujo metálico (foil plata, filete fino, sello, ✦). Máximo 1–2 elementos por pieza, siempre junto a teal-gris. Solo sobre oscuro (10,8:1 en navy-profundo); sobre claro desaparece (1,4:1)."),
  T("agua-marina", AGUA, "Acento de luz y ciencia (nuevo): palabra estrella itálica, nodo activo de biomarcador, dato clave. Máximo 1–2 por pieza. Solo sobre oscuro (7,2:1 en navy-profundo; 5,0:1 en petróleo); nunca sobre claro (2,1:1)."),
  T("agua-profunda", AGUAP, "Agua marina oscurecida para acentos sobre claro: palabra itálica de acento, enlaces (5,6:1 en glaciar; 4,5:1 en perla)."),
  T("glaciar", GLACIAR, "Rol del cream/paper de LCI: fondo claro institucional, papelería, web."),
  T("white", "#ffffff", "Blanco: sustrato de etiquetas, texto sobre petróleo (10,5:1), tinta del logo blanco sobre foto o teal-gris."),
 ]},
 "type": {
  "fonts": [{"family": "Mencken Std", "file": "fonts/MenckenStd-400-normal.otf", "weight": "400", "style": "normal"},
            {"family": "Mencken Std", "file": "fonts/MenckenStd-700-normal.otf", "weight": "700", "style": "normal"},
            {"family": "Mencken Std", "file": "fonts/MenckenStd-800-normal.otf", "weight": "800", "style": "normal"},
            {"family": "Mencken Std Head", "file": "fonts/MenckenStdHead-400-italic.otf", "weight": "400", "style": "italic"},
            {"family": "Mencken Std Head", "file": "fonts/MenckenStdHead-800-italic.otf", "weight": "800", "style": "italic"}] +
           [{"family": "Poppins", "file": f"fonts/Poppins-{wt}-{st}.ttf", "weight": wt, "style": st}
            for wt, st in [("200", "normal"), ("300", "normal"), ("300", "italic"), ("400", "normal"), ("400", "italic"),
                           ("500", "normal"), ("600", "normal"), ("700", "normal")]],
  "families": {"display": "'Mencken Std', Georgia, serif",
               "display-italic": "'Mencken Std Head', 'Mencken Std', Georgia, serif",
               "sans": "'Poppins', system-ui, sans-serif"},
  "groups": [
   {"name": "Titular (recto) — igual que LCI", "family": "display", "styles": [
     {"name": "h1-display", "fontSize": "92px", "lineHeight": "95px", "fontWeight": 700, "usage": "Línea recta del titular, Mencken bold. Blanco sobre oscuro, petróleo sobre claro."},
     {"name": "h1-poster", "fontSize": "104px", "lineHeight": "100px", "fontWeight": 700, "usage": "Titular de afiche."},
     {"name": "sello-nombre", "fontSize": "46px", "lineHeight": "48px", "fontWeight": 800, "usage": "Nombre en sellos."}]},
   {"name": "Itálico Mencken — regla de master por rol (igual que LCI)", "family": "display-italic", "styles": [
     {"name": "it-hero-oscuro", "fontSize": "96px", "lineHeight": "96px", "fontWeight": 800, "fontStyle": "italic", "usage": "Palabra estrella clara sobre oscuro: master 800 puro, en perla o agua-marina."},
     {"name": "it-hero-claro", "fontSize": "96px", "lineHeight": "96px", "fontWeight": 400, "fontStyle": "italic", "usage": "Palabra estrella sobre claro: master 400 + trazo 2,2 %, en petróleo o agua-profunda."},
     {"name": "it-acento", "fontSize": "40px", "lineHeight": "44px", "fontWeight": 400, "fontStyle": "italic", "usage": "Acento en caja: master 400 + trazo 2,5 %."},
     {"name": "it-elegante", "fontSize": "34px", "lineHeight": "38px", "fontWeight": 400, "fontStyle": "italic", "usage": "Sub-barra o línea secundaria: master 400 + trazo 1 %."}]},
   {"name": "Texto — igual que LCI", "family": "sans", "styles": [
     {"name": "eyebrow", "fontSize": "18px", "lineHeight": "22px", "fontWeight": 500, "letterSpacing": "0.10em", "usage": "Versales con tracking .10em: perla sobre oscuro, teal-texto sobre claro."},
     {"name": "kicker", "fontSize": "15px", "lineHeight": "19px", "fontWeight": 400, "letterSpacing": "0.10em"},
     {"name": "subhead", "fontSize": "30px", "lineHeight": "44px", "fontWeight": 300},
     {"name": "body", "fontSize": "25px", "lineHeight": "40px", "fontWeight": 300, "usage": "Cuerpo Poppins 300: perla sobre oscuro, petróleo sobre claro."},
     {"name": "caption", "fontSize": "15px", "lineHeight": "20px", "fontWeight": 400}]},
   {"name": "Logotipo (referencia medida, no recomponer)", "family": "sans", "styles": [
     {"name": "logo-longevity", "fontSize": "93.45px", "lineHeight": 1, "fontWeight": 600, "sample": "LONGEVITY", "usage": "Línea 1 del logo (escala del original de 557 px). Altura de mayúscula = X."},
     {"name": "logo-research", "fontSize": "105.76px", "lineHeight": 1, "fontWeight": 200, "sample": "RESEARCH", "usage": "Línea 2: 1,13 X."},
     {"name": "logo-institute", "fontSize": "32.72px", "lineHeight": 1, "fontWeight": 400, "letterSpacing": "0.62em", "sample": "INSTITUTE", "usage": "Línea 3: 0,35 X, tracking 0,62 em, entre filetes."}]},
   {"name": "Empaque", "family": "sans", "styles": [
     {"name": "product-name", "fontSize": "44px", "lineHeight": "44px", "fontWeight": 600, "sample": "NAD+", "usage": "Nombre de producto en MAYÚSCULAS, peso de LONGEVITY, petróleo. Impreso 24–32 pt."},
     {"name": "product-descriptor", "family": "display-italic", "fontSize": "18px", "lineHeight": "22px", "fontWeight": 400, "fontStyle": "italic", "sample": "Suplemento dietario", "usage": "Descriptor, itálica Mencken Std Head 400. Impreso 9–11 pt."},
     {"name": "dose", "fontSize": "15px", "lineHeight": "20px", "fontWeight": 400, "sample": "250 MG × 60 CÁPSULAS", "usage": "Presentación en DoseBox. Impreso 8–9 pt."},
     {"name": "spec-label", "fontSize": "9px", "lineHeight": "12px", "fontWeight": 500, "letterSpacing": "0.10em", "sample": "PUREZA", "usage": "Etiqueta de dato. Impreso 5,5–6 pt."},
     {"name": "spec-value", "fontSize": "13px", "lineHeight": "16px", "fontWeight": 400, "sample": "99 % HPLC", "usage": "Valor del dato. Impreso 7–8 pt."}]},
  ]},
 "spacing": {"tokens": [
  {"name": "space-1", "value": "4px", "usage": "Micro-ajuste, nudge de centrado óptico en cajas con itálica."},
  {"name": "space-2", "value": "8px", "usage": "Interlínea apretada dentro de un mismo bloque de texto."},
  {"name": "space-3", "value": "16px", "usage": "Padding vertical de barra de resaltado y píldora."},
  {"name": "space-4", "value": "24px", "usage": "Padding de caja; separación entre líneas relacionadas."},
  {"name": "space-6", "value": "48px", "usage": "Aire amplio entre bloques distintos (nunca pegado ni disperso)."},
  {"name": "space-8", "value": "64px", "usage": "Separación entre titular y siguiente sección."},
  {"name": "space-12", "value": "104px", "usage": "Margen lateral estándar de la cápsula de contacto en afiches."}]},
 "radius": {"tokens": [
  {"name": "radius-none", "value": "0px", "usage": "Recuadros técnicos de empaque (DoseBox, SpecTag)."},
  {"name": "radius-xs", "value": "3px", "usage": "Caja inline de acento."},
  {"name": "radius-sm", "value": "6px", "usage": "Framebox sutil."},
  {"name": "radius-md", "value": "16px", "usage": "Cápsula de contacto rectangular (stories) y caja de acento grande."},
  {"name": "radius-pill", "value": "60px", "usage": "Cápsula de contacto en píldora (afiches) y botones web."}]},
 "logo": {"note": "Reglas del logotipo LRI, medidas sobre el original.", "tokens": [
  {"name": "logo-x", "value": "12.7%", "usage": "X = altura de la L de LONGEVITY, fracción del ancho del logo."},
  {"name": "logo-clearspace-min", "value": "6.35%", "usage": "Protección mínima ½ X por lado (recomendado 1 X)."},
  {"name": "logo-min-print", "value": "35mm", "usage": "Ancho mínimo impreso (filetes ≥ 0,25 pt)."},
  {"name": "logo-min-screen", "value": "240px", "usage": "Ancho mínimo en pantalla."},
  {"name": "logo-rule-weight", "value": "0.225%", "usage": "Grosor de los filetes de INSTITUTE, fracción del ancho."}]},
}
w("tokens.json", json.dumps(tokens, ensure_ascii=False, indent=1))

# ═══════════════════════════ README.md ═══════════════════════════
README = f"""> **HISTÓRICO, NO USAR.** Este sistema usa la paleta retirada Perla Petróleo. La marca vigente de LRI es **Platino Glacial**: ver `manual/LRI_Manual_de_Marca_v2.pdf` y `LRI_Logos/Platino_Glacial/`.

Longevity Research Institute (LRI) es la línea de investigación y suplementos de la Dra. Carolina Rodríguez Morales, marca hermana de Longevity Clinical Institute. **Usa el sistema de diseño de LCI sin cambios** (tipografías, interlineado, tracking, diagramación, jerarquía, fondos, manejo de contraste, motivos y comunicación de marca, medidos sobre las piezas maestras de Diana Paola Londoño) **con su propia paleta: Perla Petróleo**, enriquecida con los recursos científicos de Platino Glacial (moléculas de vidrio, biomarcadores, iconografía lineal). El estándar es el mismo de LCI: "como si Paola lo hiciera"; si una pieza difiere de la regla medida, gana la regla.

## Personalidad de marca

Premium y cálida, pero científica, moderna y de investigación. El petróleo aporta elegancia y confianza; el agua marina y la plata, luz y tecnología. Igual que en LCI: editorial, clínica, nunca decorativa por decorar. Cada elemento (barra, caja, conector, cápsula) es funcional y se repite igual en toda pieza.

## Paleta

Cada color de LCI cede su rol a su equivalente LRI; los roles no son intercambiables.

| Rol (igual que en LCI) | Token LRI | HEX | Equivale en LCI a |
|---|---|---|---|
| Principal: logo, titulares, texto sobre claro, banda | `petroleo` | `{PETROLEO}` | navy |
| Fondo oscuro, base de degradados y velos | `navy-profundo` | `{NAVY}` | navy-deep |
| Brillo de degradado, tarjeta oscura | `petroleo-soft` | `{PSOFT}` | navy-soft |
| Estructural: resaltado, conector, filetes, bordes, iconos | `teal-gris` | `{TEAL}` | azul medio |
| Texto pequeño en teal sobre claro | `teal-texto` | `{TEALTX}` | (variante tonal) |
| Texto y acentos sobre oscuro; fondo claro alterno | `perla` | `{PERLA}` | light-blue |
| Acento de lujo metálico (máx. 1–2) | `plata` | `{PLATA}` | gold |
| Acento de luz y ciencia (máx. 1–2) | `agua-marina` | `{AGUA}` | (nuevo) |
| Acento itálico sobre claro | `agua-profunda` | `{AGUAP}` | gold-deep |
| Fondo claro institucional | `glaciar` | `{GLACIAR}` | cream / paper |

**Acentos mínimos (regla del oro de LCI):** `plata` y `agua-marina` juntos suman como máximo 1–2 elementos por pieza, siempre acompañados de `teal-gris`. El rol estructural (subrayados, filetes, conectores, marcos) va en `teal-gris`; títulos y texto en `petroleo` sobre claro y en blanco o `perla` sobre oscuro.

**Contrastes verificados (WCAG):** `petroleo` sobre blanco 10,5:1 y sobre `glaciar` 9,9:1 · `perla` sobre `navy-profundo` 11,5:1 · `plata` sobre `navy-profundo` 10,8:1 · `agua-marina` sobre `navy-profundo` 7,2:1 y sobre `petroleo` 5,0:1 · `agua-profunda` sobre `glaciar` 5,6:1 · `teal-texto` sobre blanco 5,5:1. **Prohibidos como texto:** `teal-gris` en tamaño pequeño sobre claro (3,5:1: solo trazos o texto de 24 px+), `agua-marina` sobre claro (2,1:1) y `plata` sobre claro (1,4:1).

**Regla de contraste de colocación (igual que LCI):** el logo y todo elemento claro van donde el fondo esté limpio u oscuro, nunca sobre la zona cargada de luz o moléculas de una foto. Se decide mirando el fondo real, pieza por pieza.

### Fondos

Equivalencias de los fondos de LCI (`marca.py`):

- `GRAD_NAVY` → **GRAD_LRI**: `{GRAD_DARK}` (institucional oscuro).
- `GRAD_CREAM` / `GRAD_BLUE` → **GRAD_GLACIAR**: `{GRAD_LIGHT}` (temas claros, texto en `petroleo`).
- Velo bajo texto sobre foto: el mismo de LCI con `navy-profundo` (`rgba(26,39,48,.94)` → `.55` → `.12`). Nunca texto sobre foto sin velo.
- Nunca fondos planos vacíos: la marca es fotográfica o de textura a sangre completa (lección de LCI).

## Tipografía

Idéntica a LCI: **Mencken Std** (titulares rectos en bold 700 u 800, textos largos, botones), **Mencken Std Head itálica** (el acento firma) y **Poppins** (eyebrows, kickers, subheads, cuerpo 300, labels 400–500, énfasis puntual 700). Poppins SemiBold y ExtraLight se usan además porque son las tipografías del logo.

### La regla del master itálico (de LCI, medida en 11+ piezas de Paola)

Mencken Std Head itálica trae solo dos masters, **400** y **800**; nunca pedir 700 (el navegador salta al 800, que es otro dibujo). El master se elige por rol:

| Rol | Master | Cuándo | Color en LRI |
|---|---|---|---|
| `hero_oscuro` | 800 puro | Palabra protagonista clara sobre fondo oscuro | `perla`, o `agua-marina` si es la estrella de la pieza |
| `hero_claro` | 400 + trazo 2,2 % | Palabra protagonista sobre fondo claro | `petroleo` o `agua-profunda` |
| `acento` | 400 + trazo 2,5 % | Acento dentro de una caja con borde | `perla` sobre oscuro · `petroleo` sobre claro |
| `elegante` | 400 + trazo 1 % | Sub-barra o línea secundaria, voz de apoyo | `perla` sobre oscuro · `petroleo` sobre claro |

El trazo es `-webkit-text-stroke` sobre el master 400, en porcentaje del tamaño de fuente. Jerarquía de titular: línea recta en Mencken bold + acento en cursiva, misma tipografía y mismo tamaño; la jerarquía la da recto/cursiva, nunca peso ni tamaño distintos.

## Convenciones de marca 2026 (heredadas de LCI)

1. **Tipografía mixta en documentos:** en un mismo renglón, regular en Mencken Std 400 sin negrita y la cursiva en Mencken Std Head 800. En piezas gráficas manda la regla del master por rol.
2. **Versales:** tracking discreto de ~.10em, nunca .40em.
3. **Acentos mínimos:** `plata` / `agua-marina` máximo 1–2 elementos por página o pieza.
4. **Fotografía según tipo:** ciencia, laboratorio y retratos, fría con color real; nunca cálida ni duotono fuerte salvo el duotono petróleo de microscopía.
5. **Respiración:** interlínea apretada dentro de un bloque, aire amplio entre bloques; sin palabras huérfanas.
6. **Series consistentes:** mismo tamaño de texto, interlínea, logos, márgenes y recuadros en toda una serie.
7. **Variación en redes:** solo se repite la marca; receta de composición, tratamiento de foto, escala del titular y variante y posición del logo cambian pieza a pieza (sistema de variación R1–R7 de LCI).

## Logo

LRI tiene **un solo logotipo**, vectorización fiel del original (LONGEVITY Poppins SemiBold · RESEARCH Poppins ExtraLight a 1,13 X · INSTITUTE Poppins Regular a 0,35 X con tracking 0,62 em entre filetes). No se redibuja, no se recompone y no se le crean versiones nuevas sin aprobación de la Dra. Archivos en el grupo **Logos** (SVG, PDF, PNG).

| Archivo | Tinta | Fondo |
|---|---|---|
| `LRI_logo_petroleo` | `petroleo` | Blanco, `glaciar`, `perla`. **Versión principal.** |
| `LRI_logo_navy-profundo` | `navy-profundo` | Fondos claros cuando se quiere máximo contraste |
| `LRI_logo_perla` | `perla` | `navy-profundo`, `petroleo`, foto con velo |
| `LRI_logo_plata` | `plata` | Foil plateado sobre `petroleo` o `navy-profundo` |
| `LRI_logo_blanco` | blanco | Foto con velo, `teal-gris` |
| `LRI_logo_negro` | negro | Una tinta, grabado |

**Protección:** X = altura de la L de LONGEVITY (12,7 % del ancho); mínimo ½ X libre por lado, recomendado 1 X. **Tamaño mínimo:** 35 mm impreso, 240 px en pantalla (por los filetes de INSTITUTE). **Usos incorrectos:** estirar, rotar, recomponer, cambiar tipografías, recolorear fuera de estas seis tintas, efectos, o colocarlo sobre fondo cargado sin velo.

## Recursos de Platino Glacial

- **Moléculas y esferas de vidrio:** render 3D glossy, frío y luminoso, sobre `glaciar`/`perla` o `navy-profundo` (categoría "Vidrio / 3D render glossy" de LCI). Es la imagen firma de LRI.
- **Biomarcadores:** el motivo conector de LCI (línea fina `teal-gris` con nodos) se lee como red de biomarcadores; un solo nodo activo puede ir en `agua-marina`.
- **Iconografía lineal:** trazo fino uniforme, esquinas redondeadas, monocromo `teal-gris` sobre claro o `perla` sobre oscuro, con rótulo en versales Poppins. Temas: ciencia, longevidad, biomarcadores, tecnología, bienestar. El set definitivo de íconos está pendiente; los de la propuesta son de referencia.

## Fotografía

Las categorías y reglas de LCI aplican igual (velo bajo el texto, expresiones neutras en piezas de concepto, recortes de detalle, nunca texto sin velo). Para LRI se privilegian: vidrio y moléculas 3D glaciales; microscopía y ADN en duotono petróleo; perfiles humanos neutros en monocromo frío teal; laboratorio high-key en `glaciar`. Evitar: comida cálida, ámbar dominante, stock de "doctor con estetoscopio", ADN 3D azul de catálogo.

## Ritmo, espaciado y motivos firma (iguales a LCI)

Interlínea apretada dentro de un bloque; aire amplio entre bloques. Nunca se adivina un tamaño: se mide y se codifica como ratio del lienzo. Motivos, ahora en la paleta LRI:

- **Barra de resaltado** (`hl`): banda translúcida `teal-gris` (o `perla` sobre oscuro) detrás de 2–6 palabras.
- **Caja de acento:** borde fino `perla` sobre oscuro / `teal-gris` sobre claro, radio 3 px; la caja de oferta usa `plata` (radio 16 px).
- **Conector con nodos:** línea `teal-gris` con nodos circulares para 2–4 ítems en cascada (biomarcadores).
- **Viñetas ✦:** en `plata`.
- **Cápsula de contacto:** cierre obligatorio de toda pieza; rectángulo radio 16 px en stories, píldora radio 60 px en afiches. Los datos de contacto de LRI (WhatsApp, usuario, web) están por definir.

## Redes y formatos

El estándar de feed de LCI aplica a LRI: formato 4:5 (1080×1350) nativo, medidas de Paola (logo 25 % W a 13 % del borde, texto desde ~43 % H, cápsula 7,5–92,5 % W), lo prohibido (eyebrows "WHO WE ARE", glassmorphism, botones dentro de la pieza, más de 2 líneas de cuerpo) y el sistema de variación R1–R7. Formatos de lienzo idénticos a LCI (story 1080×1920, post 1080×1080, post_v/carrusel 1080×1350, poster_v 1080×1620, banner 1200×630, flyer A4). El idioma de las piezas de LRI está por confirmar (la propuesta aprobada está en español).

## Empaque

Lenguaje de etiqueta clínico: fondo blanco del sustrato, **banda `petroleo`** de lado a lado con el logo `perla` (o `plata` en foil), nombre del producto en Poppins SemiBold `petroleo`, descriptor en itálica Mencken Std Head, recuadro de presentación con borde `petroleo` y etiquetas de dato con borde `teal-gris` (un solo dato, el de calidad, puede ir en `plata` sobre fondo oscuro). La información regulatoria la definen la Dra. y su asesor; este sistema fija solo su jerarquía visual.
"""
w("README.md", README)

# ═══════════════════════════ componentes ═══════════════════════════
BASE = ("html,body{margin:0;padding:0;}"
        ".root{font-family:'Poppins',system-ui,sans-serif;box-sizing:border-box;}"
        ".cap{font-size:10px;font-weight:500;letter-spacing:.10em;text-transform:uppercase;}")
it = lambda rol, fs, col: {"hero_oscuro": f"font-family:'Mencken Std Head',serif;font-style:italic;font-weight:800;font-size:{fs}px;color:{col};",
                           "hero_claro": f"font-family:'Mencken Std Head',serif;font-style:italic;font-weight:400;font-size:{fs}px;color:{col};-webkit-text-stroke:{fs*.022:.2f}px {col};",
                           "acento": f"font-family:'Mencken Std Head',serif;font-style:italic;font-weight:400;font-size:{fs}px;color:{col};-webkit-text-stroke:{fs*.025:.2f}px {col};",
                           "elegante": f"font-family:'Mencken Std Head',serif;font-style:italic;font-weight:400;font-size:{fs}px;color:{col};-webkit-text-stroke:{fs*.01:.2f}px {col};"}[rol]

# Logo en sus tintas
cells = [("petroleo", "#ffffff", "Petróleo · principal", TEALTX, True), ("navy-profundo", PERLA, "Navy profundo · claro", TEALTX, False),
         ("perla", NAVY, "Perla · sobre oscuro", PERLA, False), ("plata", PETROLEO, "Plata · foil", PERLA, False),
         ("blanco", TEAL, "Blanco · foto o teal", "#ffffff", False), ("negro", "#ffffff", "Negro · una tinta", TEALTX, True)]
w("components/LogoLockup/preview.html", f"""<!-- @dsCard group="Marca" height=250 subtitle="Un solo logotipo, seis tintas" -->
<style>{BASE}.g{{display:grid;grid-template-columns:repeat(6,1fr);height:250px;}}.c{{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;padding:12px;}}.c img{{width:78%;display:block;}}.ln{{box-shadow:inset 0 0 0 1px {PERLA};}}</style>
<div class="root g">{''.join(f'<div class="c{" ln" if ln else ""}" style="background:{bg}"><img src="{LOGO(c)}" alt="Logo LRI {c}"><div class="cap" style="color:{cc}">{cap}</div></div>' for c, bg, cap, cc, ln in cells)}</div>
""")
w("components/LogoLockup/README.md", f"""El logotipo LRI en sus seis tintas aprobadas, cada una sobre su fondo.

**Qué aporta quien lo usa:** el fondo. El logo sale siempre de los archivos del grupo **Logos** (`LRI_logo_<tinta>.svg|.pdf|.png`), nunca recompuesto con texto.

- `petroleo`: versión principal sobre blanco, `glaciar` o `perla`.
- `perla` sobre `navy-profundo` / `petroleo`; `plata` como foil sobre oscuro.
- `blanco` sobre foto con velo o `teal-gris`; `negro` para una tinta; `navy-profundo` para máximo contraste sobre claro.

**Nunca:** `plata` o `perla` sobre fondo claro, ni tintas fuera de estas seis.
""")

LW = 300; LH = LW / RATIO; X = LW * XF; pad = X
w("components/LogoClearSpace/preview.html", f"""<!-- @dsCard group="Marca" height=330 subtitle="Zona de protección y tamaño mínimo" -->
<style>{BASE}.w{{background:{GLACIAR};display:flex;gap:40px;align-items:center;padding:28px 36px;height:330px;color:{PETROLEO};}}
.s{{position:relative;width:{LW+2*pad:.1f}px;height:{LH+2*pad:.1f}px;flex:none;}}.r{{position:absolute;inset:0;border:1px dashed {TEAL};}}
.m{{position:absolute;inset:{X/2:.1f}px;border:1px solid {PERLA};}}.l{{position:absolute;left:{pad:.1f}px;top:{pad:.1f}px;width:{LW}px;}}
.x{{position:absolute;left:0;top:{pad:.1f}px;width:{X:.1f}px;height:{X:.1f}px;background:{PERLA};display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:600;}}
.i{{display:flex;flex-direction:column;gap:14px;font-size:13px;line-height:1.5;max-width:260px;}}.k{{display:flex;gap:10px;align-items:center;}}</style>
<div class="root w"><div class="s"><div class="r"></div><div class="m"></div><div class="x">X</div><img class="l" src="{LOGO('petroleo')}" alt="Logo LRI con protección"></div>
<div class="i"><div><b>X</b> = altura de la L de LONGEVITY (12,7 % del ancho del logo).</div>
<div class="k"><span style="width:22px;border-top:1px solid {PERLA}"></span>Mínimo: ½ X libre por lado.</div>
<div class="k"><span style="width:22px;border-top:1px dashed {TEAL}"></span>Recomendado: 1 X.</div>
<div><b>Tamaño mínimo:</b> 35 mm impreso · 240 px en pantalla.</div></div></div>
""")
w("components/LogoClearSpace/README.md", """Zona de protección y tamaño mínimo del logotipo, derivados de sus proporciones medidas.

X es la altura de la L de LONGEVITY (`logo-x`, 12,7 % del ancho). Deja libre al menos ½ X (`logo-clearspace-min`) por lado y 1 X cuando sea posible. Tamaño mínimo `logo-min-print` (35 mm) y `logo-min-screen` (240 px): por debajo, los filetes de INSTITUTE (`logo-rule-weight`) bajan de 0,25 pt. Si no cabe, escribe el nombre en Poppins 500 versales en lugar de reducir el logo.
""")

mis = [("Estirar o comprimir", "#fff", f'<img src="{LOGO("petroleo")}" style="width:62%;transform:scaleX(1.35)">'),
       ("Rotar o inclinar", "#fff", f'<img src="{LOGO("petroleo")}" style="width:62%;transform:rotate(-12deg)">'),
       ("Tinta fuera de paleta", "#fff", f'<img src="{LOGO("petroleo")}" style="width:62%;filter:invert(35%) sepia(90%) saturate(1800%) hue-rotate(300deg)">'),
       ("Sombras o efectos", "#fff", f'<img src="{LOGO("petroleo")}" style="width:62%;filter:drop-shadow(5px 6px 4px rgba(0,0,0,.45))">'),
       ("Plata sobre fondo claro", GLACIAR, f'<img src="{LOGO("plata")}" style="width:62%">'),
       ("Sobre fondo cargado sin velo", f"repeating-linear-gradient(135deg,{TEAL} 0 14px,{PERLA} 14px 28px,{AGUA} 28px 34px)", f'<img src="{LOGO("petroleo")}" style="width:62%">')]
w("components/LogoMisuse/preview.html", f"""<!-- @dsCard group="Marca" height=400 subtitle="Usos incorrectos" -->
<style>{BASE}.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:18px;background:{GLACIAR};}}.t{{display:flex;flex-direction:column;gap:8px;}}
.f{{height:140px;display:flex;align-items:center;justify-content:center;overflow:hidden;box-shadow:inset 0 0 0 1px {PERLA};position:relative;}}
.f::after{{content:"";position:absolute;left:10px;right:10px;top:50%;border-top:1.5px solid {PETROLEO};transform:rotate(-24deg);opacity:.55;}}</style>
<div class="root g">{''.join(f'<div class="t"><div class="f" style="background:{bg}">{img}</div><div class="cap" style="color:{PETROLEO}"><span style="color:{TEALTX};font-weight:600">No</span> · {cap}</div></div>' for cap, bg, img in mis)}</div>
""")
w("components/LogoMisuse/README.md", "Seis errores que nunca se cometen con el logotipo LRI (cada muestra está tachada): deformarlo, rotarlo, recolorearlo fuera de las seis tintas, darle efectos, poner `plata` o `perla` sobre claro, o colocarlo sobre fondo cargado sin velo `navy-profundo`. Tampoco se recomponen sus líneas, se cambian sus tipografías ni se le añaden ® / ™ sin validación legal.\n")

# Italic master
w("components/ItalicMaster/preview.html", f"""<!-- @dsCard group="Tipografía" height=340 -->
<style>{BASE}.w{{background:{GLACIAR};padding:20px 24px;display:flex;flex-direction:column;gap:14px;}}.r{{display:flex;align-items:center;gap:18px;}}
.lb{{width:150px;flex:none;}}.ro{{font-weight:600;font-size:13px;color:{PETROLEO};}}.ma{{font-size:11px;color:{TEALTX};}}
.s{{flex:1;border-radius:8px;padding:18px 26px;display:flex;align-items:center;min-height:64px;box-sizing:border-box;}}</style>
<div class="root w">
<div class="r"><div class="lb"><div class="ro">hero_oscuro</div><div class="ma">master 800 puro</div></div><div class="s" style="background:{NAVY}"><span style="{it('hero_oscuro',40,AGUA)}line-height:1">Extender la vida</span></div></div>
<div class="r"><div class="lb"><div class="ro">hero_claro</div><div class="ma">master 400 + trazo 2,2 %</div></div><div class="s" style="background:{PERLA}"><span style="{it('hero_claro',40,PETROLEO)}line-height:1">Biomarcadores</span></div></div>
<div class="r"><div class="lb"><div class="ro">acento</div><div class="ma">master 400 + trazo 2,5 %</div></div><div class="s" style="background:{NAVY}"><span style="border:1.6px solid {PERLA};border-radius:3px;padding:.15em .6em;{it('acento',26,PERLA)}line-height:1">Medir para extender</span></div></div>
<div class="r"><div class="lb"><div class="ro">elegante</div><div class="ma">master 400 + trazo 1 %</div></div><div class="s" style="background:{PERLA}"><span style="background:rgba(106,144,153,.30);padding:6px 14px;{it('elegante',22,PETROLEO)}line-height:1">la ciencia de vivir más y mejor</span></div></div>
</div>
""")
w("components/ItalicMaster/README.md", "La regla más importante del sistema, heredada de LCI: Mencken Std Head itálica solo tiene masters 400 y 800 (nunca 700), y el master se elige por rol. `hero_oscuro` (800 puro, `perla` o `agua-marina`), `hero_claro` (400 + trazo 2,2 %, `petroleo` o `agua-profunda`), `acento` (400 + trazo 2,5 %, en caja) y `elegante` (400 + trazo 1 %, voz de apoyo). El trazo (`-webkit-text-stroke`) sintetiza peso sin cambiar el dibujo de la letra.\n")

# Highlight
w("components/HighlightBar/preview.html", f"""<!-- @dsCard group="Motivos" height=180 -->
<style>{BASE}.w{{background:{NAVY};padding:26px 28px;color:#fff;font-weight:300;font-size:22px;line-height:1.6;}}.hl{{box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:.06em .34em;}}</style>
<div class="root w">Medimos <span class="hl" style="background:rgba(220,224,227,.28)">lo que importa</span>, con <span class="hl" style="background:rgba(106,144,153,.50)">precisión científica</span> y <span class="hl" style="background:rgba(76,195,201,.28)">biomarcadores</span>.</div>
""")
w("components/HighlightBar/README.md", "Banda translúcida detrás de 2–6 palabras dentro de un párrafo. Tonos: `perla` (por defecto sobre oscuro), `teal-gris` (estructural) y `agua-marina` (solo una vez por pieza, cuenta como acento). Padding `.06em .34em` proporcional; `box-decoration-break: clone` para saltos de línea limpios.\n")

# AccentBox
w("components/AccentBox/preview.html", f"""<!-- @dsCard group="Motivos" height=230 -->
<style>{BASE}.w{{background:{GLACIAR};padding:26px 28px;display:flex;flex-direction:column;gap:22px;color:{PETROLEO};}}
.hb{{display:inline-block;border:1.6px solid {TEAL};border-radius:3px;padding:.05em .5em;font-family:'Mencken Std',serif;font-weight:700;font-size:26px;}}
.gb{{border:1.5px solid {PLATA};border-radius:16px;padding:20px 26px;display:inline-block;background:{NAVY};color:{PERLA};font-size:15px;font-weight:300;max-width:440px;}}</style>
<div class="root w"><div><div class="cap" style="color:{TEALTX};margin-bottom:8px">Caja simple · acento inline (radio 3px)</div>La investigación en <span class="hb">longevidad</span> empieza aquí.</div>
<div><div class="cap" style="color:{TEALTX};margin-bottom:8px">Caja plata · oferta o CTA (radio 16px)</div><div class="gb">Conoce la línea <b style="font-family:'Mencken Std',serif;color:#fff">Longevity Research</b> con estándar clínico.</div></div></div>
""")
w("components/AccentBox/README.md", "Marco para una frase corta. Caja simple: borde `teal-gris` (sobre claro) o `perla` (sobre oscuro) de 1,6 px, radio 3 px. Caja de oferta: borde `plata` 1,5 px, radio 16 px, sobre fondo oscuro (cuenta como uno de los 1–2 acentos). Dentro de una caja, la itálica usa el rol `acento`.\n")

# Connector / biomarcadores
w("components/Connector/preview.html", f"""<!-- @dsCard group="Motivos" height=220 -->
<style>{BASE}.w{{background:{NAVY};padding:30px 34px;}}.cx{{position:relative;margin-left:8px;padding-left:26px;}}.sp{{position:absolute;left:0;top:8px;bottom:8px;width:1.4px;background:{TEAL};}}
.ln{{position:relative;padding:14px 0;font-style:italic;font-size:17px;color:#fff;}}.ln::before{{content:"";position:absolute;left:-30px;top:50%;transform:translateY(-50%);width:9px;height:9px;border-radius:50%;background:{TEAL};}}.ln.on::before{{background:{AGUA};}}</style>
<div class="root w"><div class="cx"><div class="sp"></div><div class="ln">Edad biológica medida.</div><div class="ln on">Biomarcadores en seguimiento.</div><div class="ln">Protocolos basados en evidencia.</div></div></div>
""")
w("components/Connector/README.md", "El motivo conector de LCI, que en LRI se lee como red de biomarcadores: línea fina `teal-gris` con nodos circulares para 2–4 ítems en cascada. Un solo nodo puede ir en `agua-marina` para marcar el dato activo. Más de 4 ítems pierde el efecto.\n")

# Contact pill
w("components/ContactPill/preview.html", f"""<!-- @dsCard group="Motivos" height=200 -->
<style>{BASE}.w{{background:{NAVY};padding:28px;display:flex;flex-direction:column;gap:20px;}}.p{{display:inline-flex;align-items:center;gap:10px;border:1px solid rgba(220,224,227,.40);color:{PERLA};font-size:13px;padding:10px 20px;width:fit-content;white-space:nowrap;}}
.sp{{width:1px;height:12px;background:rgba(220,224,227,.35);}}</style>
<div class="root w"><div><div class="cap" style="color:{PERLA};margin-bottom:6px">Píldora · afiches (radio 60px)</div><div class="p" style="border-radius:60px">WhatsApp LRI<span class="sp"></span>@usuario_lri<span class="sp"></span>web LRI</div></div>
<div><div class="cap" style="color:{PERLA};margin-bottom:6px">Rectángulo · stories (radio 16px)</div><div class="p" style="border-radius:16px">WhatsApp LRI<span class="sp"></span>@usuario_lri</div></div></div>
""")
w("components/ContactPill/README.md", "Cierre obligatorio de toda pieza, igual que en LCI: WhatsApp + usuario + web en una sola línea, filete fino `perla` translúcido. Píldora radio 60 px en afiches, rectángulo radio 16 px en stories. **Los datos de contacto de LRI están por definir**: la muestra usa marcadores de posición.\n")

# Empaque
BW = 190; BH = BW / RATIO; BX = BW * XF
w("components/ProductBand/preview.html", f"""<!-- @dsCard group="Empaque" height=230 subtitle="Banda de marca de la etiqueta" -->
<style>{BASE}.w{{background:{PERLA};padding:26px 40px;height:230px;box-sizing:border-box;display:flex;align-items:center;}}.lb{{background:#fff;width:100%;padding:{0.9*BX:.1f}px 0;}}
.b{{background:{PETROLEO};height:{BH+1.6*BX:.1f}px;display:flex;align-items:center;justify-content:center;}}.b img{{width:{BW}px;display:block;}}.n{{display:flex;justify-content:space-between;padding:10px 18px 0;}}</style>
<div class="root w"><div class="lb"><div class="b"><img src="{LOGO('perla')}" alt="Logo LRI perla sobre banda petróleo"></div><div class="n"><span class="cap" style="color:{TEALTX}">Banda petróleo de lado a lado</span><span class="cap" style="color:{TEALTX}">Logo perla · protección ≥ ½ X</span></div></div></div>
""")
w("components/ProductBand/README.md", "Franja `petroleo` de lado a lado con el logo `perla` centrado (en cajas premium, `plata` en foil): el ancla de toda la línea. Alto = logo + ½ X arriba y abajo como mínimo; misma altura en todos los productos para formar franja continua en el estante. Nada más dentro de la banda.\n")
w("components/DoseBox/preview.html", f"""<!-- @dsCard group="Empaque" height=220 subtitle="Nombre, descriptor y presentación" -->
<style>{BASE}.w{{background:#fff;padding:28px 40px;display:flex;flex-direction:column;gap:14px;box-shadow:inset 0 0 0 1px {PERLA};color:{PETROLEO};}}</style>
<div class="root w"><div class="cap" style="color:{TEALTX}">Ejemplo</div>
<div><div style="font-weight:600;font-size:44px;line-height:1">NAD+</div><div style="font-family:'Mencken Std Head',serif;font-style:italic;font-size:18px;line-height:22px">Suplemento dietario</div></div>
<div style="align-self:flex-start;border:1px solid {PETROLEO};padding:8px 16px;font-size:15px;letter-spacing:.02em">250 MG × 60 CÁPSULAS</div></div>
""")
w("components/DoseBox/README.md", "Bloque central de la etiqueta: nombre en `product-name` (Poppins 600, `petroleo`), descriptor en `product-descriptor` (itálica Mencken Std Head 400) y presentación en `dose` dentro de un recuadro de borde `petroleo` de 1 px, esquina recta. Unidades técnicas con espacio (`250 MG × 60 CÁPSULAS`).\n")
w("components/SpecTag/preview.html", f"""<!-- @dsCard group="Empaque" height=170 subtitle="Etiquetas de dato técnico" -->
<style>{BASE}.w{{background:#fff;padding:28px 40px;display:flex;flex-direction:column;gap:16px;box-shadow:inset 0 0 0 1px {PERLA};}}.t{{display:inline-flex;align-items:center;gap:8px;margin-right:16px;}}
.k{{font-size:9px;font-weight:500;letter-spacing:.10em;color:{PETROLEO};border:1px solid {TEAL};padding:3px 7px;}}.v{{font-size:13px;color:{PETROLEO};}}</style>
<div class="root w"><div class="cap" style="color:{TEALTX}">Ejemplo · valores de muestra</div><div>
<span class="t"><span class="k">PUREZA</span><span class="v">99 % HPLC</span></span><span class="t"><span class="k">LOTE</span><span class="v">L-0000</span></span><span class="t"><span class="k">VENCE</span><span class="v">MM/AAAA</span></span></div></div>
""")
w("components/SpecTag/README.md", "Par etiqueta/valor para datos técnicos: etiqueta en `spec-label` dentro de un recuadro de borde `teal-gris` de 1 px, valor en `spec-value` `petroleo`. Sobre etiqueta blanca no se usa `plata` (no se ve); en cajas oscuras, el dato de calidad puede llevar borde `plata`. Sin íconos en lugar de etiquetas.\n")

# Cover
w("components/Cover/preview.html", f"""<!-- @dsCard height=300 -->
<style>
  html,body{{margin:0;padding:0;}}
  .cover{{width:960px;height:300px;position:relative;overflow:hidden;background:var(--glaciar,{GLACIAR});font-family:'Poppins',system-ui,sans-serif;}}
  .k1{{fill:var(--navy-profundo,{NAVY});}} .k2{{fill:var(--petroleo,{PETROLEO});}} .k3{{fill:var(--perla,{PERLA});}} .k4{{fill:var(--agua-marina,{AGUA});}}
  .rl{{stroke:var(--teal-gris,{TEAL});}} .nd{{fill:var(--teal-gris,{TEAL});}} .tile{{rx:var(--radius-sm,6px);}}
  .name{{position:absolute;left:48px;bottom:62px;font-weight:600;font-size:120px;line-height:.92;color:var(--petroleo,{PETROLEO});}}
  .tag{{position:absolute;left:50px;bottom:26px;max-width:420px;font-size:14px;line-height:1.35;color:var(--teal-texto,{TEALTX});}}
</style>
<div class="cover">
  <svg width="960" height="300" viewBox="0 0 960 300" xmlns="http://www.w3.org/2000/svg">
    <!-- blocks: navy-profundo slab (256×300), petroleo (176×184), perla (176×100), agua-marina disc (r 24) as the single luminous accent; rx radius-sm -->
    <!-- arrangement: tall dark slab at x=480, petroleo block stacked over perla to its right, bleeding off top, right and bottom edges -->
    <!-- pattern: the biomarker connector (LCI motif, read as biomarkers in LRI) — a teal-gris hairline with three nodes crossing the blocks, one node lit in agua-marina -->
    <!-- scales: gap space-3 (16px), node r 8 (space-2), hairline 1.4px, rx radius-sm (6px) -->
    <rect class="k1 tile" x="480" y="0" width="256" height="300"/>
    <rect class="k2 tile" x="752" y="0" width="208" height="184"/>
    <rect class="k3 tile" x="752" y="200" width="208" height="100"/>
    <line class="rl" x1="500" y1="150" x2="940" y2="150" stroke-width="1.4"/>
    <circle class="nd" cx="560" cy="150" r="8"/>
    <circle class="nd" cx="700" cy="150" r="8"/>
    <circle class="k4" cx="856" cy="150" r="12"/>
  </svg>
  <div class="name">LRI</div>
  <div class="tag">Longevity Research Institute: el sistema de LCI con la paleta Perla Petróleo y los recursos científicos de Platino Glacial.</div>
</div>
""")

# Grupo Logos
w("assets/Logos/README.md", "Logotipo LRI vectorizado fielmente del original, en seis tintas de la paleta Perla Petróleo y tres formatos: `.svg` (vector maestro, texto a trazos), `.pdf` (vector para imprenta), `.png` (transparente, ~3100 px). Tintas: `petroleo` #014655 (principal), `navy-profundo` #1A2730, `perla` #DCE0E3, `plata` #D3DADF, `blanco`, `negro`. Cada archivo es de una sola tinta; elige el archivo por su tinta.\n")

# Índice
files, order = {}, []
for fmt, folder, mime in (("svg", "SVG", "image/svg+xml"), ("pdf", "PDF", "application/pdf"), ("png", "PNG", "image/png")):
    for c in INKS:
        n = f"LRI_logo_{c}.{fmt}"
        files[n] = {"name": n, "blob": BLOB[fmt][c], "size": os.path.getsize(os.path.join(LOGOS, folder, n)), "type": mime}
        order.append(n)
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
index = {"v": 3, "layout": "files", "createdOnFiles": {"v": 1, "at": now}, "title": "LRI", "namespace": "LRI", "libraries": [],
         "sections": {}, "groups": ["Logos"], "assetGroups": {"Logos": {"name": "Logos", "tile": "m", "order": order, "files": files}},
         "blobs": {}, "docs": {"readme": "project/README.md", "sections": []},
         "lastChange": {"by": "Dra. Carolina", "at": now, "via": "Claude Code",
                        "note": "HISTÓRICO, NO USAR (vigente: Platino Glacial). Sistema anterior LRI: reglas de LCI (Mencken + Poppins, master itálico, ritmo, motivos, feed) con paleta Perla Petróleo + agua marina y recursos de Platino Glacial."}}
w("design-system.json", json.dumps(index, ensure_ascii=False, indent=1))

for r, _, fs in os.walk(P):
    for f in fs:
        print(os.path.relpath(os.path.join(r, f), ROOT).replace("\\", "/"))
