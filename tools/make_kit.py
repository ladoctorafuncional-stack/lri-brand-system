"""Kit de marca LRI · Platino Glacial → ../_build/LRI_Kit_de_Marca_Platino_Glacial.zip (fuera del repo; se arma en %TEMP%/lri_kit).

Reúne manual, logos, tipografías, paleta (CSS, JSON, ASE), degradados y elementos gráficos en alta
resolución (renderizados con Chrome), fotografía de producto, piezas de muestra aprobadas y capturas de la web.
Requisitos: Playwright + Chrome, Pillow, numpy, scipy. Antes: make_manual_v2.py y export_platino.py.
Uso: python tools/make_kit.py
"""
import os, io, json, shutil, struct, zipfile, pathlib, runpy, tempfile
from playwright.sync_api import sync_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WS = os.path.dirname(REPO)
KIT = os.path.join(tempfile.gettempdir(), "lri_kit")   # ruta corta: Windows limita a 260 caracteres
ZIP = os.path.join(WS, "_build", "LRI_Kit_de_Marca_Platino_Glacial.zip")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
RAW = os.path.join(REPO, "web", "src", "raw")
IMG = os.path.join(REPO, "web", "src", "img")
ASSETS = os.path.join(REPO, "manual", "assets")

PAL = [("Tinta abisal", "abisal", "#13202D", "Principal: texto, logo sobre claro, fondos oscuros"),
       ("Azul acero", "acero", "#3E5F7A", "Estructura, acentos, botones, palabra clave sobre claro"),
       ("Niebla", "niebla", "#8FA9BC", "Apoyo: líneas y etiquetas sobre oscuro"),
       ("Hielo", "hielo", "#D8E4EC", "Fondos claros; texto sobre oscuro"),
       ("Plata platino", "plata", "#B9C0C7", "Metal: logo sobre oscuro y llamadas a la acción")]
APOYO = [("Noche", "noche", "#0B141D"), ("Texto suave", "muted", "#4A6378"), ("Hielo 2", "hielo2", "#EAF0F5"),
         ("Papel", "papel", "#F6F8FA"), ("Fondo foto", "fondo-foto", "#C7D5E1")]
METAL = "linear-gradient(115deg,#8E979F 0%,#E9EDF0 20%,#B9C0C7 38%,#F8FAFB 56%,#A3ACB4 78%,#DDE2E6 100%)"
OSCURO = "radial-gradient(130% 90% at 50% 118%,#6E8DA6 0%,#3E5F7A 24%,#1A2B3B 52%,#13202D 70%,#0B141D 100%)"

DEGRADADOS = {
    "abisal_a_hielo": "linear-gradient(90deg,#13202D 0%,#3E5F7A 45%,#8FA9BC 75%,#D8E4EC 100%)",
    "resplandor_hielo": "radial-gradient(70% 90% at 30% 25%,#FFFFFF 0%,#EAF0F5 35%,#D8E4EC 65%,#B7C8D6 100%)",
    "acero_a_plata": "linear-gradient(90deg,#3E5F7A 0%,#8FA9BC 40%,#B9C0C7 70%,#F2F5F7 100%)",
    "fondo_marca_oscuro": OSCURO,
    "metal_platino": METAL,
    "fondo_foto_hielo": "linear-gradient(180deg,#B0C1D1 0%,#D6E2EB 100%)",
}

# Planeta y eclipse: el mismo degradado interno y resplandor de la web (medidos sobre la pieza 1a)
PLANETA = ("radial-gradient(closest-side,#0B141D 0%,#101B26 50%,#172736 70%,#1F3042 76%,#2F4960 82%,#4A6A83 88%,#5D7B95 90.5%,"
           "#718DA3 92.5%,#839EB3 94.5%,#9CB3C3 96.5%,#BBCBD8 98.4%,#EDF2F6 100%)")
ECLIPSE = ("radial-gradient(closest-side,#0B141D 0%,#0B141D 62%,#101B26 74%,#1A2B3B 84%,#2F4960 90%,#4A6A83 94%,#718DA3 96.6%,"
           "#9CB3C3 98.2%,#EDF2F6 100%)")
RESPLANDOR = ("radial-gradient(closest-side,rgba(240,245,248,0) 65.4%,rgba(240,245,248,.96) 65.8%,rgba(228,233,237,.92) 68.4%,"
              "rgba(214,221,228,.86) 73%,rgba(206,213,221,.8) 76.3%,rgba(181,194,203,.7) 78.9%,rgba(144,160,175,.56) 81.6%,"
              "rgba(105,124,141,.42) 85.5%,rgba(72,91,108,.28) 89.5%,rgba(54,72,92,.15) 94.7%,rgba(35,52,68,0) 100%)")


def astro(fondo, pos):
    """Círculo con degradado interno + resplandor blanco externo (inset -26 %, como .planet::before)."""
    return ('<div style="position:absolute;%s;aspect-ratio:1;border-radius:50%%;background:%s;box-shadow:0 0 0 1.5px rgba(244,248,250,.9)">'
            '<div style="position:absolute;inset:-26%%;border-radius:50%%;background:%s"></div></div>' % (pos, fondo, RESPLANDOR))


# Elementos gráficos limpios (sin rótulos), recreados con la misma luz de la propuesta
ELEMENTOS = {
    "planeta": '<div style="position:absolute;inset:0;background:radial-gradient(70% 70% at 50% 50%,#1A2B3B 0%,#13202D 55%,#0B141D 100%)"></div>'
               + astro(PLANETA, "left:50%;top:50%;width:52%;transform:translate(-50%,-50%)"),
    "horizonte": '<div style="position:absolute;inset:0;background:radial-gradient(90% 70% at 50% 100%,#2F4960 0%,#13202D 55%,#0B141D 100%)"></div>'
                 + astro(PLANETA, "left:50%;top:60%;width:150%;transform:translateX(-50%)"),
    "eclipse": '<div style="position:absolute;inset:0;background:radial-gradient(60% 60% at 50% 50%,#1A2B3B 0%,#13202D 60%,#0B141D 100%)"></div>'
               + astro(ECLIPSE, "left:50%;top:50%;width:46%;transform:translate(-50%,-50%)"),
    "anillo_de_energia": """<div style="position:absolute;inset:0;background:radial-gradient(60% 60% at 50% 50%,#1A2B3B 0%,#0B141D 100%)"></div>
      <div style="position:absolute;left:50%;top:50%;width:62%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;
      border:3px solid rgba(216,228,236,.35);box-shadow:inset 0 0 120px rgba(143,169,188,.25),0 0 80px rgba(143,169,188,.2)"></div>
      <div style="position:absolute;left:50%;top:50%;width:62%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;
      background:conic-gradient(from 20deg,rgba(255,255,255,0) 0deg,rgba(255,255,255,.95) 60deg,rgba(255,255,255,0) 140deg,rgba(255,255,255,0) 360deg);
      -webkit-mask:radial-gradient(circle,transparent 66%,#000 67%,#000 70%,transparent 71%);filter:blur(2px)"></div>""",
    "orbitas": f"""<div style="position:absolute;inset:0;background:linear-gradient(180deg,#0B141D 0%,#13202D 55%,#3E5F7A 100%)"></div>
      <div style="position:absolute;left:50%;top:50%;width:70%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;border:2px solid rgba(216,228,236,.45)"></div>
      <div style="position:absolute;left:50%;top:50%;width:94%;height:44%;transform:translate(-50%,-50%) rotate(-14deg);border-radius:50%;border:2px solid rgba(216,228,236,.45)"></div>
      <div style="position:absolute;left:50%;top:50%;width:24%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:{METAL};box-shadow:0 20px 60px rgba(0,0,0,.4)"></div>
      <div style="position:absolute;left:7.5%;top:42%;width:2.4%;aspect-ratio:1;border-radius:50%;background:#fff;box-shadow:0 0 20px #fff"></div>""",
    "esfera_de_vidrio": """<div style="position:absolute;inset:0;background:linear-gradient(180deg,#EAF0F5 0%,#D8E4EC 100%)"></div>
      <div style="position:absolute;left:50%;top:76%;width:46%;height:7%;transform:translateX(-50%);border-radius:50%;background:rgba(62,95,122,.35);filter:blur(28px)"></div>
      <div style="position:absolute;left:50%;top:46%;width:50%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;
      background:radial-gradient(65% 65% at 35% 28%,#FFFFFF 0%,#F2F6F9 30%,#D8E4EC 62%,#A9BCCB 100%);
      box-shadow:inset 0 -20px 60px rgba(62,95,122,.25),inset 0 10px 30px rgba(255,255,255,.9),0 0 0 2px rgba(255,255,255,.8)"></div>""",
    "fondo_fluido": """<div style="position:absolute;inset:0;background:#13202D"></div>
      <div style="position:absolute;left:10%;top:15%;width:80%;height:75%;border-radius:50%;background:radial-gradient(closest-side,#8FA9BC,rgba(62,95,122,.6),rgba(19,32,45,0));filter:blur(80px)"></div>
      <div style="position:absolute;left:-10%;top:-20%;width:60%;height:60%;border-radius:50%;background:radial-gradient(closest-side,#3E5F7A,rgba(19,32,45,0));filter:blur(60px)"></div>""",
}


def cp(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)


def ase(colors):
    """Archivo de muestras Adobe (.ase) en RGB."""
    blocks = b""
    for name, hexc in colors:
        r, g, b = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        nm = (name + "\0").encode("utf-16-be")
        body = struct.pack(">H", len(nm) // 2) + nm + b"RGB " + struct.pack(">fff", r, g, b) + struct.pack(">H", 2)
        blocks += struct.pack(">HI", 1, len(body)) + body
    return b"ASEF" + struct.pack(">HHI", 1, 0, len(colors)) + blocks


def render(pg, html, path, w, h):
    pg.set_viewport_size({"width": w, "height": h})
    pg.set_content('<html><body style="margin:0;width:%dpx;height:%dpx;position:relative;overflow:hidden">%s</body></html>' % (w, h, html))
    pg.wait_for_timeout(150)
    pg.screenshot(path=path)


def main():
    if os.path.isdir(KIT):
        shutil.rmtree(KIT)
    J = lambda *p: os.path.join(KIT, *p)

    # 00 · Manual
    cp(os.path.join(REPO, "manual", "LRI_Manual_de_Marca_v2.pdf"), J("00_Manual", "LRI_Manual_de_Marca_v2_Platino_Glacial.pdf"))
    # 01 · Logos
    shutil.copytree(os.path.join(REPO, "LRI_Logos", "Platino_Glacial"), J("01_Logos"))
    # 02 · Tipografías
    fonts = os.path.join(REPO, "tools", "fonts")
    for f in os.listdir(fonts):
        fam = "Poppins" if f.startswith("Poppins") else "Instrument_Serif" if f.startswith("Instrument") else "IBM_Plex_Mono" if f.startswith("IBMPlex") else None
        if fam:
            cp(os.path.join(fonts, f), J("02_Tipografias", fam, f))
    open(J("02_Tipografias", "LEEME.txt"), "w", encoding="utf-8").write(
        "Tipografías del sistema Platino Glacial (todas con licencia SIL Open Font License 1.1: uso libre, también comercial).\n\n"
        "Poppins          Titulares (Light 300, tracking -2 %) y texto. SemiBold y ExtraLight son las letras del logo.\n"
        "Instrument Serif Itálica: la palabra clave de cada titular (1,1 veces su tamaño) y las unidades de los datos.\n"
        "IBM Plex Mono    Medium 500 en versales, tracking 0,16 em: etiquetas, datos, fechas y botones.\n\n"
        "Instalación: doble clic en cada archivo .ttf → Instalar. También están en Google Fonts.\n")
    # 03 · Paleta
    todos = [(n, h) for n, _, h, _ in PAL] + [(n, h) for n, _, h in APOYO]
    os.makedirs(J("03_Paleta"))
    open(J("03_Paleta", "LRI_Platino_Glacial.ase"), "wb").write(ase(todos))
    json.dump({"principal": {k: {"nombre": n, "hex": h, "rol": r} for n, k, h, r in PAL},
               "apoyo": {k: {"nombre": n, "hex": h} for n, k, h in APOYO},
               "metal_platino": METAL}, open(J("03_Paleta", "LRI_Platino_Glacial.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    open(J("03_Paleta", "LRI_Platino_Glacial.css"), "w", encoding="utf-8").write(
        ":root{\n" + "".join("  --%s:%s; /* %s */\n" % (k, h, n) for n, k, h, _ in PAL) + "".join("  --%s:%s;\n" % (k, h) for n, k, h in APOYO)
        + "  --metal:%s;\n  --fondo-oscuro:%s;\n}\n" % (METAL, OSCURO))

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        pg = b.new_page()
        sw = "".join('<div style="flex:1;background:%s;display:flex;flex-direction:column;justify-content:flex-end;padding:40px;font:500 26px Arial;color:%s">%s<br><span style="font-weight:400;font-size:22px">%s</span></div>'
                     % (METAL if k == "plata" else h, "#fff" if k in ("abisal", "acero") else "#13202D", n, h) for n, k, h, _ in PAL)
        render(pg, '<div style="display:flex;width:100%;height:100%">' + sw + "</div>", J("03_Paleta", "LRI_paleta_Platino_Glacial.png"), 2400, 900)
        # 04 · Degradados (horizontal 3000×2000, post 1080×1350, story 1080×1920)
        os.makedirs(J("04_Degradados"))
        for name, css in DEGRADADOS.items():
            for suf, w, h in (("3000x2000", 3000, 2000), ("post_1080x1350", 1080, 1350), ("story_1080x1920", 1080, 1920)):
                render(pg, '<div style="position:absolute;inset:0;background:%s"></div>' % css, J("04_Degradados", "%s_%s.png" % (name, suf)), w, h)
        # 05 · Elementos gráficos limpios
        os.makedirs(J("05_Elementos_graficos", "referencia_propuesta"))
        for name, html in ELEMENTOS.items():
            render(pg, html, J("05_Elementos_graficos", "%s_2160.png" % name), 2160, 2160)
        b.close()
    for f in ("el_anillo", "el_horizonte", "el_eclipse", "el_fondo_fluido", "el_orbitas", "el_esfera", "kit_liquid_glass", "paleta_recursos"):
        cp(os.path.join(ASSETS, f + ".jpg"), J("05_Elementos_graficos", "referencia_propuesta", f + ".jpg"))

    # 06 · Fotografía
    F = lambda *p: J("06_Fotografia", *p)
    for f in ("tres_viales", "spray_frasco", "bac_jeringa", "escena_presentaciones", "vial_claro", "vial_oscuro", "capsula_hd"):
        cp(os.path.join(RAW, f + ".jpg"), F("01_productos_fondo_hielo", f + ".jpg"))
    cp(os.path.join(RAW, "capsula.png"), F("01_productos_fondo_hielo", "capsula_sin_fondo.png"))
    # versiones en alta de "solo el fondo" (ampolla y frasco de cápsulas)
    alta = F("02_fondo_azul_solo_fondo")
    os.makedirs(alta)
    src = open(os.path.join(REPO, "tools", "prep_fondo_azul.py"), encoding="utf-8").read()
    src = src.replace('OUT = os.path.join(REPO, "web", "src", "img")', 'OUT = %r' % alta)
    src = src.replace('cambiar_fondo("ampolla.jpg", "ampolla_azul.jpg")', 'cambiar_fondo("ampolla.jpg", "ampolla_fondo_hielo.jpg", w=1500)')
    src = src.replace('"know_frasco.jpg", w=900', '"frasco_capsulas_fondo_hielo.jpg", w=1800')
    tmp = os.path.join(tempfile.gettempdir(), "_kit_fondo.py"); open(tmp, "w", encoding="utf-8").write(src.replace("__file__", repr(os.path.join(REPO, "tools", "x.py"))))
    runpy.run_path(tmp); os.remove(tmp)
    for f in ("ampolla", "ps_vial", "ps_spray", "ps_spray_nasal", "ps_frasco", "ps_tonico", "ps_crema", "ps_gotas_oftalmicas", "ps_gotas_sublinguales"):
        cp(os.path.join(RAW, f + ".jpg"), F("03_presentaciones_fondo_blanco", f.replace("ps_", "") + ".jpg"))
    for f in ("zoom1_burbujas", "zoom2_medio", "zoom3_vial"):
        cp(os.path.join(RAW, f + ".jpg"), F("04_escenas_vial", f + ".jpg"))
    cp(os.path.join(RAW, "vial_zoom_veo.mp4"), F("04_escenas_vial", "video_vial_burbujas.mp4"))
    cp(os.path.join(RAW, "carolina_sin_fondo.png"), F("05_equipo", "dra_carolina_rodriguez_sin_fondo.png"))
    for f in ("p_brain", "p_caps", "p_caps2"):
        cp(os.path.join(IMG, f + ".jpg"), F("06_editorial_duotono", f + ".jpg"))
    open(F("LEEME.txt"), "w", encoding="utf-8").write(
        "Fotografía de producto LRI (generada con IA a partir de los mockups con el logo bien alineado).\n\n"
        "01  Productos sobre fondo azul hielo: el estándar de la marca.\n"
        "02  Fotos de fondo blanco pasadas a azul hielo cambiando SOLO el fondo (etiqueta, tapa y vidrio intactos).\n"
        "03  Presentaciones sobre blanco puro: para la fila de presentaciones y fichas técnicas.\n"
        "04  Escenas y video del vial (Veo) usados en «Dentro de cada vial».\n"
        "05  Retrato de la Dra. Carolina sin fondo: en piezas va en escala de grises sobre azul acero.\n"
        "06  Imágenes editoriales en duotono para el Journal.\n\n"
        "Reglas: producto con aire (≈ la mitad del encuadre), luz fría, nunca teñir etiquetas con filtros.\n")

    # 07 · Piezas aprobadas y 08 · Web
    for f in sorted(os.listdir(ASSETS)):
        if f.startswith(("pieza_", "tipo_", "paleta_hero", "paleta_logos", "paleta_degradados", "portada_")):
            cp(os.path.join(ASSETS, f), J("07_Piezas_de_muestra", f))
        if f.startswith("web_"):
            cp(os.path.join(ASSETS, f), J("08_Web_capturas", f))

    open(J("LEEME.txt"), "w", encoding="utf-8").write(
        "LONGEVITY RESEARCH INSTITUTE · KIT DE MARCA PLATINO GLACIAL (definitivo, noviembre 2026)\n" + "=" * 86 + "\n\n"
        "00_Manual              Manual de marca v2.0 (PDF): todas las reglas.\n"
        "01_Logos               Logo en 6 tintas (abisal, platino, acero, hielo, blanco, negro): SVG, PNG y PDF.\n"
        "02_Tipografias         Poppins, Instrument Serif e IBM Plex Mono (.ttf, licencia OFL).\n"
        "03_Paleta              Muestras .ase (Illustrator, Photoshop, InDesign), .css, .json y lámina PNG.\n"
        "04_Degradados          Seis degradados de marca en 3000×2000, post 1080×1350 y story 1080×1920.\n"
        "05_Elementos_graficos  Planeta, horizonte, eclipse, anillo, órbitas, esfera de vidrio y fondo fluido (2160 px, sin rótulos) + referencia de la propuesta.\n"
        "06_Fotografia          Productos, fondos hielo, presentaciones, escenas y video del vial, equipo y editorial.\n"
        "07_Piezas_de_muestra   Piezas Platino Glacial aprobadas en la propuesta (post, story, banner, tipografía).\n"
        "08_Web_capturas        Capturas de longevityresearchinstitute.com.\n\n"
        "Paleta: abisal #13202D · acero #3E5F7A · niebla #8FA9BC · hielo #D8E4EC · plata platino #B9C0C7.\n"
        "El logo no se modifica: solo se usan las tintas incluidas.\n")

    if os.path.exists(ZIP):
        os.remove(ZIP)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(KIT):
            for f in files:
                full = os.path.join(root, f)
                z.write(full, os.path.join("LRI_Kit_de_Marca", os.path.relpath(full, KIT)))
    n = sum(len(fs) for _, _, fs in os.walk(KIT))
    print("ok", ZIP, n, "archivos,", round(os.path.getsize(ZIP) / 1e6, 1), "MB")


if __name__ == "__main__":
    main()
