"""Pasa los documentos LRI (certificado, consentimiento, almacenamiento) al sistema Platino Glacial.

Protagonistas: azul acero, azul claro (niebla), azul polar (hielo), blanco y plata. El azul oscuro
(abisal) queda solo como acento en títulos. Cambia únicamente el diseño gráfico dentro del mismo PDF
(colores de texto, fondos y líneas, degradados y gráficas): los textos, la diagramación y la
distribución quedan idénticos y el texto sigue siendo seleccionable.
Uso: python tools/docs_platino.py   → Descargas/<nombre>_Platino_Glacial.pdf
"""
import io, os, re
import numpy as np
import pymupdf as fitz
from PIL import Image, ImageFilter

DL = os.path.join(os.path.expanduser("~"), "Downloads")
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOLECULAS = os.path.join(REPO, "web", "src", "zoom_frames", "f048.jpg")   # moléculas de vidrio de la web
LOGO_ACERO = os.path.join(REPO, "LRI_Logos", "Platino_Glacial", "PNG", "LRI_logo_acero.png")
DOCS = ["Certificado-Autenticidad-Peptidos-LRI.pdf", "Consentimiento-Informado-LRI.pdf",
        "Información de Almacenamiento y Manejo LRI.pdf"]

H = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))

# color original → Platino Glacial, según dónde se usa
TEXTO = {
    "#1b1464": "#13202D",  # títulos índigo → abisal (acento)
    "#09052c": "#13202D",
    "#3640d7": "#3E5F7A",  # etiquetas azules → acero
    "#4af1d2": "#D8E4EC",  # aguamarina sobre fondo de color → hielo
    "#d2d2fc": "#D8E4EC",  # lavanda sobre fondo de color → hielo
    "#f0f0fe": "#EEF3F7",  # subtítulo en itálica → hielo claro
    "#262626": "#13202D",
    "#4d4d4d": "#4A6378",
    "#8a8d95": "#7D8E9C",
}
RELLENO = {                # fondos, líneas, viñetas y marcos
    "#1b1464": "#3E5F7A",  # pie y barras índigo → acero
    "#09052c": "#3E5F7A",
    "#3640d7": "#5D7B95",  # viñetas y casillas → acero claro
    "#4af1d2": "#B9C0C7",  # filetes y acentos aguamarina → plata
    "#eaeaff": "#EAF0F5",  # barras de sección claras → hielo 2
    "#dbdce5": "#D3DDE5",
    "#f7f7fa": "#F3F6F9",
    "#141413": "#8FA9BC",  # punteado → niebla
    "#ff3131": "#B4535B",  # alerta: se conserva el rojo, apagado
    "#d2d2fc": "#D8E4EC",
}
DEGRADADO = {              # encabezados y barras: acero → azul claro
    "#09052c": "#3E5F7A",
    "#1b1464": "#4E708C",
    "#3640d7": "#7F9CB3",
    "#262da3": "#7F9CB3",
}
# rampa de luminosidad para imágenes: lo oscuro pasa a acero, lo claro a hielo
RAMPA = [(0.0, "#2F4960"), (0.235, "#3E5F7A"), (0.53, "#7F9CB3"), (0.75, "#A9BDCC"), (0.906, "#D8E4EC"),
         (0.96, "#EAF0F5"), (1.0, "#FFFFFF")]


def cercano(tabla, rgb):
    for k, v in tabla.items():
        if sum((a - b) ** 2 for a, b in zip(H(k), rgb)) < 0.0009:
            return H(v)
    return None


def fmt(c):
    return " ".join(("%.4f" % v).rstrip("0").rstrip(".") or "0" for v in c)


COLOR = r"(-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (rg|RG|scn|SCN|sc|SC)\b"
PINTA = re.compile(r"(?<![\w/])(TJ|Tj|'|\"|f\*|f|F|B\*|B|b\*|b|S|s|sh|Do)(?![\w*])")


def recolor_stream(s):
    """Cambia cada color según lo que pinta después: texto o relleno/línea."""
    out, last = [], 0
    for m in re.finditer(COLOR, s):
        rgb = tuple(float(m.group(i)) for i in (1, 2, 3))
        op = m.group(4)
        if op.isupper():                          # trazos: líneas y bordes
            n = cercano(RELLENO, rgb)
        else:
            p = PINTA.search(s, m.end())
            es_texto = p is not None and p.group(1) in ("TJ", "Tj", "'", '"')
            n = cercano(TEXTO if es_texto else RELLENO, rgb)
        out.append(s[last:m.start()])
        out.append(m.group(0) if n is None else "%s %s" % (fmt(n), op))
        last = m.end()
    out.append(s[last:])
    return "".join(out)


def recolor_degradado(o):
    def rep(m):
        rgb = tuple(float(m.group(i)) for i in (2, 3, 4))
        return "/%s [ %s ]" % (m.group(1), fmt(cercano(DEGRADADO, rgb) or rgb))
    return re.sub(r"/(C0|C1) \[ ?([\d.]+) ([\d.]+) ([\d.]+) ?\]", rep, o)


def rampa(L):
    xs = np.array([p for p, _ in RAMPA]); out = np.zeros(L.shape + (3,))
    for ch in range(3):
        out[..., ch] = np.interp(L, xs, [H(c)[ch] for _, c in RAMPA])
    return out


def recolor_img(arr, excluir=None):
    """Remapea los píxeles azul-violeta y aguamarina por luminosidad; respeta grises, blancos y fotos."""
    a = arr.astype(float) / 255
    mx, mn = a.max(-1), a.min(-1)
    L = (mx + mn) / 2
    S = np.where(mx - mn < 1e-6, 0, (mx - mn) / (1 - np.abs(2 * L - 1) + 1e-6))
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    hue = np.degrees(np.arctan2(np.sqrt(3) * (g - b), 2 * r - g - b)) % 360
    cian = (S > .12) & (hue > 150) & (hue <= 195)
    azul = (S > .12) & (hue > 195) & (hue < 290) | cian
    L = np.where(cian, np.clip(L + .3, 0, 1), L)   # el aguamarina pasa a hielo, legible sobre acero
    croma = mx - mn
    rojo = (croma > .12) & (r > g) & ((hue < 15) | (hue > 345))
    mask = azul.copy()
    if excluir is not None:
        x0, y0, x1, y1 = excluir; mask[y0:y1, x0:x1] = False; rojo[y0:y1, x0:x1] = False
    nueva = rampa(L)
    w = np.clip((S - .12) / .25, 0, 1)[..., None]   # mezcla gradual: sin halos en el antialias
    out = np.where(mask[..., None], a * (1 - w) + nueva * w, a)
    c = np.clip(croma / .8, 0, 1)[..., None]
    out = np.where(rojo[..., None], (1 - c) * a.max(-1, keepdims=True) + c * np.array(H("#B4535B")), out)
    return (out.clip(0, 1) * 255).astype(np.uint8)


def png(arr):
    b = io.BytesIO(); Image.fromarray(arr).save(b, "PNG", optimize=True); return b.getvalue()


def rgb_de(doc, xref):
    pix = fitz.Pixmap(doc, xref)
    if pix.n - pix.alpha != 3:
        pix = fitz.Pixmap(fitz.csRGB, pix)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, pix.n)[..., :3].copy()


def vectorial(nombre):
    doc = fitz.open(os.path.join(DL, nombre))
    for x in range(1, doc.xref_length()):          # degradados de encabezados y barras
        o = doc.xref_object(x)
        if "/ShadingType" in o:
            n = recolor_degradado(o)
            if n != o:
                doc.update_object(x, n)
    hechos = set()
    for page in doc:
        for c in page.get_contents():
            doc.update_stream(c, recolor_stream(doc.xref_stream(c).decode("latin1")).encode("latin1"))
        for im in page.get_images(full=True):
            xref, smask, w, h = im[0], im[1], im[2], im[3]
            if xref in hechos or (smask and w / h > 2):   # el logo blanco se conserva
                continue
            hechos.add(xref)
            page.replace_image(xref, stream=png(recolor_img(rgb_de(doc, xref))))
    return doc


def raster(nombre):
    """Página que es una sola imagen (con capa de texto OCR): remapea la imagen y la reemplaza."""
    doc = fitz.open(os.path.join(DL, nombre))
    page = doc[0]
    xref = page.get_images(full=True)[0][0]
    arr = rgb_de(doc, xref)
    k = arr.shape[1] / page.rect.width
    foto = tuple(int(round(v * k)) for v in (30, 511, 296, 700))   # la fotografía de los viales no se toca
    b = io.BytesIO(); Image.fromarray(recolor_img(arr, excluir=foto)).save(b, "JPEG", quality=92, subsampling=0)
    page.replace_image(xref, stream=b.getvalue())
    return doc


def imagen_polar(wp=2448, hp=342):
    """Encabezado ártico: degradado blanco → azul polar con las moléculas de vidrio de la web en blanco escarchado."""
    fr = Image.open(MOLECULAS).convert("L")
    w, h = fr.size; ch = int(w * hp / wp); y0 = int((h - ch) * .55)
    fr = fr.crop((0, y0, w, y0 + ch)).resize((wp, hp), Image.LANCZOS)
    L = np.asarray(fr, float) / 255
    d = L - np.asarray(fr.filter(ImageFilter.GaussianBlur(28)), float) / 255   # solo el relieve de las moléculas
    x = np.linspace(0, 1, wp)[None, :, None]; y = np.linspace(0, 1, hp)[:, None, None]
    base = np.array(H("#F4F8FB")) * (1 - x) + np.array(H("#BFD1DF")) * x
    base = base * (1 - .25 * y) + np.array(H("#E3ECF2")) * (.25 * y)
    pos = np.clip(d * 4.2, 0, 1)[..., None] ** .8; neg = np.clip(-d * 2.6, 0, 1)[..., None]
    mol = base + pos * (1 - base) - neg * (base - np.array(H("#7F9CB3"))) * .9
    m = np.clip((x - .42) / .22, 0, 1) ** 1.3   # el título queda limpio; las moléculas aparecen hacia la derecha
    out = base * (1 - m) + mol * m
    b = io.BytesIO(); Image.fromarray((out.clip(0, 1) * 255).astype(np.uint8)).save(b, "JPEG", quality=92, subsampling=0)
    return b.getvalue()


def encabezado_polar(doc):
    """Certificado: el encabezado acero pasa a polar (claro, con moléculas blancas); texto y logo en azul acero."""
    page = doc[0]
    antes = set(page.get_contents())
    xi = page.insert_image(fitz.Rect(0, 0, 1, 1), stream=imagen_polar(), overlay=False)
    nombre = next(im[7] for im in page.get_images(full=True) if im[0] == xi)
    for c in page.get_contents():
        if c not in antes:
            doc.update_stream(c, b" ")          # solo se necesitaba registrar la imagen en los recursos
    hecho = False
    for c in page.get_contents():
        s = doc.xref_stream(c).decode("latin1")
        m = re.search(r"/Pattern cs/P\d+ SCN/P\d+ scn\s*/G\d+ gs\s*0 0 816 114 re\s*f", s)
        if not m:
            continue
        nuevo = m.group(0)[:-1] + "n\nq 816 0 0 -114 0 114 cm /%s Do Q" % nombre   # el degradado se reemplaza por la imagen
        fin = m.end()
        for _ in range(3):                      # los tres textos del encabezado terminan en el tercer ET
            fin = s.index("ET", fin) + 2
        seg = s[m.end():fin]
        tonos = iter(["0.3647 0.4824 0.5843", "0.2902 0.3882 0.4706"])   # CERTIFICADO DE → acero claro; subtítulo → acero gris
        seg = re.sub(r"0\.8471 0\.8941 0\.9255 RG 0\.8471 0\.8941 0\.9255 rg",
                     lambda _: (lambda t: "%s RG %s rg" % (t, t))(next(tonos)), seg)
        seg = seg.replace("1 1 1 RG 1 1 1 rg", "0.2431 0.3725 0.4784 RG 0.2431 0.3725 0.4784 rg")   # AUTENTICIDAD → acero
        doc.update_stream(c, (s[:m.start()] + nuevo + seg + s[fin:]).encode("latin1"))
        hecho = True
        break
    assert hecho, "no se encontró el encabezado"
    # logo blanco → logo azul acero (mismo archivo vectorizado, solo cambia la tinta)
    xl = next(im[0] for im in page.get_images(full=True) if im[1] and im[2] / im[3] > 2)
    page.replace_image(xl, filename=LOGO_ACERO)
    return doc


def main():
    for n in DOCS:
        doc = raster(n) if n.startswith("Información") else vectorial(n)
        if n.startswith("Certificado"):
            doc = encabezado_polar(doc)
        dst = os.path.join(DL, os.path.splitext(n)[0] + "_Platino_Glacial.pdf")
        doc.save(dst, garbage=3, deflate=True)
        print("ok", dst)


if __name__ == "__main__":
    main()
