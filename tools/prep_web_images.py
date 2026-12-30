"""Prepara las fotos de la web LRI (recorte, tono frío Platino Glacial, JPEG liviano).

Fuentes: mockups LRI y algunas imágenes generadas en Descargas.
Uso: python tools/prep_web_images.py
"""
import os
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageOps

DL = os.path.expanduser(r"~\Downloads")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web", "src", "img")
os.makedirs(OUT, exist_ok=True)


def cool(im, warm_cut=0.05, sat=0.82):
    """Enfría y desatura levemente para acercar la foto a la paleta Platino Glacial."""
    im = ImageEnhance.Color(im.convert("RGB")).enhance(sat)
    r, g, b = im.split()
    r = r.point(lambda v: v * (1 - warm_cut))
    b = b.point(lambda v: min(255, v * (1 + warm_cut * 0.8)))
    return Image.merge("RGB", (r, g, b))


def duotone(im, dark=(19, 32, 45), light=(216, 228, 236)):
    g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1)
    return ImageOps.colorize(g, black=dark, white=light, mid=(110, 140, 165))


def save(im, name, w, q=80):
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(os.path.join(OUT, name), "JPEG", quality=q, optimize=True, progressive=True)
    print(name, im.size, os.path.getsize(os.path.join(OUT, name)) // 1024, "KB")


save(duotone(Image.open(os.path.join(DL, "Gemini_Generated_Image_hqb2nhqb2nhqb2nh.jpg"))), "p_brain.jpg", 900)
save(duotone(Image.open(os.path.join(DL, "Gemini_Generated_Image_mrheqrmrheqrmrhe.jpg"))), "p_caps.jpg", 900)
save(duotone(Image.open(os.path.join(DL, "Gemini_Generated_Image_4kdoh44kdoh44kdo.jpg"))), "p_caps2.jpg", 900)


def cutout(im, tol=14, feather=1.1):
    """Quita el fondo blanco conectado al borde (relleno por inundación) y suaviza el canto."""
    im = im.convert("RGB")
    w, h = im.size
    r, g, b = im.split()
    dist = ImageChops.lighter(ImageChops.lighter(ImageOps.invert(r), ImageOps.invert(g)), ImageOps.invert(b))
    near = dist.point(lambda v: 255 if v <= tol else 0)
    for xy in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        if near.getpixel(xy) == 255:
            ImageDraw.floodfill(near, xy, 128)
    # apertura morfológica: elimina motas sueltas antes de suavizar el canto
    alpha = near.point(lambda v: 0 if v == 128 else 255).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.MaxFilter(7))
    alpha = alpha.filter(ImageFilter.GaussianBlur(feather))
    out = im.copy()
    out.putalpha(alpha)
    return out.crop(alpha.getbbox())


def save_png(im, name, w):
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(os.path.join(OUT, name), "PNG", optimize=True)
    print(name, im.size, os.path.getsize(os.path.join(OUT, name)) // 1024, "KB")


# Imágenes generadas por Carolina en Gemini (web/src/raw)
RAW = os.path.join(os.path.dirname(OUT), "raw")
for n in ("zoom1_burbujas", "zoom2_medio", "zoom3_vial"):
    save(Image.open(os.path.join(RAW, n + ".jpg")), n + ".jpg", 1920, 82)
save_png(cutout(Image.open(os.path.join(RAW, "capsula_hd.jpg"))), "capsula.png", 560)


def raw(n):
    return Image.open(os.path.join(RAW, n + ".jpg"))


# Fotos de producto (Gemini, logo LRI bien alineado en todas)
save(raw("tres_viales"), "band.jpg", 1100, 82)
save(raw("tres_viales"), "f_viales.jpg", 800)
save(raw("spray_frasco"), "f_spray.jpg", 800)
save(raw("bac_jeringa"), "f_bac.jpg", 800)
save(raw("vial_claro"), "know_vial.jpg", 900)
save(raw("vial_oscuro"), "card_vial.jpg", 900)
save(raw("escena_presentaciones"), "f_presentaciones.jpg", 1100, 82)
# Vidrio transparente: se usan sobre su propio fondo blanco, sin recorte.
save(raw("ampolla"), "ampolla.jpg", 800, 84)
for n in ("ps_vial", "ps_spray", "ps_frasco", "ps_tonico", "ps_crema", "ps_gotas_oftalmicas", "ps_gotas_sublinguales", "ps_spray_nasal"):
    save(raw(n), n + ".jpg", 600, 84)


# Secuencia del video Veo (vial -> burbujas) para reproducir con el scroll
def video_frames(path, outdir, every=4, width=1120, q=70):
    import cv2
    os.makedirs(outdir, exist_ok=True)
    for f in os.listdir(outdir):
        os.remove(os.path.join(outdir, f))
    cap = cv2.VideoCapture(path)
    i = k = 0
    total = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        if i % every == 0:
            im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
            dst = os.path.join(outdir, "f%03d.jpg" % k)
            im.save(dst, "JPEG", quality=q, optimize=True, progressive=True)
            total += os.path.getsize(dst)
            k += 1
        i += 1
    print("frames", k, total // 1024, "KB")


video_frames(os.path.join(RAW, "vial_zoom_veo.mp4"), os.path.join(os.path.dirname(OUT), "zoom_frames"))
