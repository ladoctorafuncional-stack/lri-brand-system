"""Recorta en alta resolución las piezas Platino Glacial aprobadas de la propuesta de marca → manual/assets/.

Fuente: "propuestas de marca LRI.pdf" (Descargas/REDES LRI), páginas 1a (paleta), 2a (elementos y Liquid Glass Kit),
3a (tipografía elegida) y 4a (piezas de muestra). Coordenadas medidas sobre el render a 110 dpi.
Uso: python tools/manual_recortes.py [ruta_al_pdf]
"""
import os, sys
import pymupdf
from PIL import Image

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "manual", "assets")
PDF = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.expanduser("~"), "Downloads", "REDES LRI", "propuestas de marca LRI.pdf")
DPI, BASE = 330, 110
K = DPI / BASE

# página: {nombre: (x0, y0, x1, y1) en px a 110 dpi}; se recorta 2 px hacia adentro para no arrastrar el fondo de la tarjeta
CROPS = {
    1: {"portada_propuesta": (0, 0, 909, 1286)},
    2: {"pieza_post_lanzamiento": (173, 165, 445, 504), "pieza_post_foto_vidrio": (464, 165, 736, 504),
        "pieza_banner_web": (173, 545, 736, 772), "pieza_story_dato": (173, 807, 366, 1148)},
    6: {"tipo_hero": (54, 161, 856, 626), "tipo_aa": (54, 640, 450, 915), "tipo_dato": (459, 640, 856, 915)},
    8: {"el_anillo": (84, 158, 326, 373), "el_horizonte": (334, 158, 575, 373), "el_eclipse": (584, 158, 825, 373),
        "el_fondo_fluido": (84, 380, 326, 595), "el_orbitas": (334, 380, 575, 595), "el_esfera": (584, 380, 825, 595),
        "kit_liquid_glass": (84, 653, 825, 1140)},
    10: {"paleta_hero": (62, 160, 848, 573), "paleta_degradados": (62, 762, 848, 828), "paleta_recursos": (62, 842, 848, 997),
         "paleta_logos": (62, 1014, 848, 1138)},
}


def main():
    os.makedirs(OUT, exist_ok=True)
    doc = pymupdf.open(PDF)
    for pno, items in CROPS.items():
        pix = doc[pno - 1].get_pixmap(dpi=DPI)
        page = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        for name, (x0, y0, x1, y1) in items.items():
            inset = 0 if name == "portada_propuesta" else 2
            box = tuple(round(v * K) for v in (x0 + inset, y0 + inset, x1 - inset, y1 - inset))
            im = page.crop(box)
            if im.width > 2200:
                im = im.resize((2200, round(im.height * 2200 / im.width)), Image.LANCZOS)
            im.save(os.path.join(OUT, name + ".jpg"), "JPEG", quality=88, optimize=True)
            print(name, im.size)


if __name__ == "__main__":
    main()
