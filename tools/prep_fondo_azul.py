"""Pasa la ampolla (fondo blanco) al fondo azul hielo de las demás fotos y el frasco de cápsulas de "Sabemos".

Solo se reemplaza el fondo: el vidrio, la etiqueta y la tapa conservan su color original.
Uso: python tools/prep_fondo_azul.py
"""
import os
import numpy as np
from PIL import Image, ImageFilter, ImageOps
from scipy import ndimage

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(REPO, "web", "src", "raw")
OUT = os.path.join(REPO, "web", "src", "img")


def fondo(w, h, top=(176, 193, 209), bottom=(214, 226, 235)):
    """Degradado vertical del set de fotos de presentaciones (muestreado de escena_presentaciones)."""
    t = np.linspace(0, 1, h)[:, None, None]
    g = np.array(top, float) * (1 - t) + np.array(bottom, float) * t
    g = np.repeat(g, w, axis=1)
    # luz suave arriba a la izquierda, como en las fotos de estudio
    yy, xx = np.mgrid[0:h, 0:w]
    glow = np.exp(-(((xx - w * .25) / (w * .6)) ** 2 + ((yy - h * .2) / (h * .5)) ** 2))
    return np.clip(g + glow[..., None] * 18, 0, 255)


def cambiar_fondo(src, dst, thr=246, feather=2.2, w=800, recorte=None, margen=0):
    im = Image.open(os.path.join(RAW, src)).convert("RGB")
    if margen:   # amplía el lienzo blanco para dar aire alrededor del producto
        im = ImageOps.expand(im, margen, fill=(255, 255, 255))
    a = np.asarray(im).astype(float)
    claro = a.min(axis=2) >= thr
    # fondo = región clara conectada con los bordes (el blanco dentro del producto no se toca)
    lab, _ = ndimage.label(claro)
    bordes = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    m = np.isin(lab, list(bordes)).astype(np.uint8) * 255
    m = Image.fromarray(m).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(feather))
    m = np.asarray(m).astype(float)[..., None] / 255
    # transición suave: en el borde, el blanco residual se convierte en el tono del fondo
    bg = fondo(im.width, im.height)
    luz = a.min(axis=2, keepdims=True) / 255
    borde = np.clip((luz - .86) / .14, 0, 1) * (1 - m) * (m > 0)
    out = a * (1 - m) + bg * m
    out = out * (1 - borde * .5) + (a / 255 * bg) * (borde * .5)
    out = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    if recorte:
        out = out.crop(recorte)
    if out.width > w:
        out = out.resize((w, round(out.height * w / out.width)), Image.LANCZOS)
    out.save(os.path.join(OUT, dst), "JPEG", quality=84, optimize=True, progressive=True)
    print(dst, out.size)


cambiar_fondo("ampolla.jpg", "ampolla_azul.jpg")   # tarjeta de formatos; la fila de presentaciones usa la blanca
# Frasco LRI de cápsulas para "Sabemos": cuadrado centrado en el frasco
cambiar_fondo("ps_frasco.jpg", "know_frasco.jpg", w=900, margen=300, recorte=(300 - 154, 300 + 90, 300 + 1646, 300 + 1890))

