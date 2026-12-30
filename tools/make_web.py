"""Construye la web LRI (web/LRI_web.html) a partir de web/src/index.src.html.

Sistema Platino Glacial: Poppins incrustada (subconjunto latino, WOFF base64);
Instrument Serif e IBM Plex Mono llegan desde Google Fonts.
Incrusta el logo vectorizado exacto (tinta y metal), el shader del hero (web/src/hero.glsl)
y las fotos de web/src/img (preparadas con tools/prep_web_images.py).
Uso: python tools/make_web.py   (desde LRI-brand)
"""
import base64, io, json, os, re
from fontTools import subset
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SRC = os.path.join(REPO, "web", "src")


def lp(p):
    p = os.path.abspath(p)
    return "\\\\?\\" + p if os.name == "nt" and not p.startswith("\\\\?\\") else p


FONTS = [
    ("Poppins", 300, "normal", os.path.join(HERE, "fonts", "Poppins-Light.ttf")),
    ("Poppins", 400, "normal", os.path.join(HERE, "fonts", "Poppins-Regular.ttf")),
    ("Poppins", 500, "normal", os.path.join(HERE, "fonts", "Poppins-Medium.ttf")),
]
UNICODES = list(range(0x20, 0x7F)) + list(range(0xA0, 0x100)) + [
    0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x2192, 0x2190, 0x207A, 0x00B7]


def woff_b64(path):
    font = TTFont(lp(path))
    opts = subset.Options()
    opts.flavor = "woff"
    opts.layout_features = ["kern", "liga", "calt", "ccmp", "locl", "mark", "mkmk"]
    opts.name_IDs = ["*"]
    opts.notdef_outline = True
    sub = subset.Subsetter(opts)
    sub.populate(unicodes=UNICODES)
    sub.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff"
    font.save(buf)
    return base64.b64encode(buf.getvalue()).decode("ascii")


def main():
    src = open(lp(os.path.join(SRC, "index.src.html")), encoding="utf-8").read()
    faces = []
    for fam, w, st, path in FONTS:
        faces.append('@font-face{font-family:"%s";font-weight:%d;font-style:%s;font-display:swap;'
                     'src:url(data:font/woff;base64,%s) format("woff")}' % (fam, w, st, woff_b64(path)))
    svg = open(lp(os.path.join(REPO, "LRI_Logos", "SVG", "LRI_logo_petroleo.svg")), encoding="utf-8").read()
    inner = re.search(r"<g[^>]*>(.*)</g>", svg, re.S).group(1).strip()
    shader = open(lp(os.path.join(SRC, "hero.glsl")), encoding="utf-8").read().strip()

    def img(m):
        for ext, mime in ((".jpg", "image/jpeg"), (".png", "image/png"), (".svg", "image/svg+xml")):
            path = os.path.join(SRC, "img", m.group(1) + ext)
            if os.path.exists(lp(path)):
                return "data:%s;base64,%s" % (mime, base64.b64encode(open(lp(path), "rb").read()).decode("ascii"))
        raise FileNotFoundError(m.group(1))

    out = (src.replace("/*@FONTS@*/", "\n".join(faces))
           .replace("<!--@LOGO@-->", '<g fill="currentColor">%s</g>' % inner)
           .replace("<!--@LOGO_METAL@-->", '<g fill="url(#gMetal)">%s</g>' % inner)
           .replace('/*@SHADER@*/""', json.dumps(shader)))
    out = re.sub(r"\{\{img:([a-z0-9_]+)\}\}", img, out)
    # secuencia del video del vial (web/src/zoom_frames), en orden del video original
    fdir = os.path.join(SRC, "zoom_frames")
    frames = ["data:image/jpeg;base64," + base64.b64encode(open(lp(os.path.join(fdir, f)), "rb").read()).decode("ascii")
              for f in sorted(os.listdir(lp(fdir))) if f.endswith(".jpg")] if os.path.isdir(lp(fdir)) else []
    out = out.replace("/*@ZOOMFRAMES@*/[]", json.dumps(frames))
    assert "{{img:" not in out
    dst = os.path.join(REPO, "web", "LRI_web.html")
    open(lp(dst), "w", encoding="utf-8").write(out)
    print("ok", dst, round(len(out.encode("utf-8")) / 1024), "KB")
    # versión autónoma (para abrir en el navegador o subir a un hosting)
    head_end = out.index("</style>") + len("</style>")
    standalone = ('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n'
                  '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
                  + out[:head_end] + "\n</head>\n<body>\n" + out[head_end:] + "\n</body>\n</html>\n")
    dst2 = os.path.join(REPO, "web", "LRI_web_standalone.html")
    open(lp(dst2), "w", encoding="utf-8").write(standalone)
    print("ok", dst2)
    build_dist(src, faces, inner, shader)


def build_dist(src, faces, inner, shader):
    """Versión publicada (web/dist): HTML liviano + imágenes WebP aparte en /a/, con nombre por contenido
    para que el navegador las guarde en caché. La puerta de acceso (index.php) solo las entrega con sesión."""
    import hashlib, shutil
    from PIL import Image
    dist = os.path.join(REPO, "web", "dist")
    adir = os.path.join(dist, "a")
    if os.path.isdir(lp(dist)):
        shutil.rmtree(lp(dist))
    os.makedirs(lp(adir))

    def put(data, name, ext):
        fn = "%s.%s.%s" % (name, hashlib.sha256(data).hexdigest()[:8], ext)
        open(lp(os.path.join(adir, fn)), "wb").write(data)
        return "/a/" + fn

    def webp(path, q):
        im = Image.open(lp(path))
        im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=q, method=6)
        return buf.getvalue()

    def img(m):
        name = m.group(1)
        svg = os.path.join(SRC, "img", name + ".svg")
        if os.path.exists(lp(svg)):
            return put(open(lp(svg), "rb").read(), name, "svg")
        for ext in (".jpg", ".png"):
            path = os.path.join(SRC, "img", name + ext)
            if os.path.exists(lp(path)):
                return put(webp(path, 82), name, "webp")
        raise FileNotFoundError(name)

    out = (src.replace("/*@FONTS@*/", "\n".join(faces))
           .replace("<!--@LOGO@-->", '<g fill="currentColor">%s</g>' % inner)
           .replace("<!--@LOGO_METAL@-->", '<g fill="url(#gMetal)">%s</g>' % inner)
           .replace('/*@SHADER@*/""', json.dumps(shader)))
    out = re.sub(r"\{\{img:([a-z0-9_]+)\}\}", img, out)
    fdir = os.path.join(SRC, "zoom_frames")
    frames = [put(webp(os.path.join(fdir, f), 72), "z" + f[:-4], "webp")
              for f in sorted(os.listdir(lp(fdir))) if f.endswith(".jpg")] if os.path.isdir(lp(fdir)) else []
    out = out.replace("/*@ZOOMFRAMES@*/[]", json.dumps(frames))
    assert "{{img:" not in out and "data:image/jpeg" not in out
    head_end = out.index("</style>") + len("</style>")
    html = ('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<link rel="preload" as="script" href="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js">\n'
            + out[:head_end] + "\n</head>\n<body>\n" + out[head_end:] + "\n</body>\n</html>\n")
    open(lp(os.path.join(dist, "sitio.html")), "w", encoding="utf-8").write(html)
    total = sum(os.path.getsize(lp(os.path.join(adir, f))) for f in os.listdir(lp(adir)))
    print("ok", dist, "· HTML", round(len(html.encode("utf-8")) / 1024), "KB · imágenes", len(os.listdir(lp(adir))), "archivos,", round(total / 1024), "KB")


if __name__ == "__main__":
    main()
