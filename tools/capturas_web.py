"""Capturas de la web LRI para el manual y el kit (manual/assets/web_*.jpg), 1440×860.

Rehace las capturas donde aparecen la malla del hero, los planetas y el eclipse.
Requisitos: Playwright + Chrome, Pillow. Antes: make_web.py.
Uso: python tools/capturas_web.py
"""
import os, io, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = pathlib.Path(REPO, "web", "LRI_web_standalone.html").as_uri()
ASSETS = os.path.join(REPO, "manual", "assets")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
W, H = 1440, 860

# nombre -> (selector, desplazamiento extra en altos de pantalla)
TOMAS = {
    "web_hero_inicio": ("#inicio", 0),
    "web_hero": ("#inicio", 1.25),
    "web_instituto": ("#instituto", 2.5),
    "web_contacto": ("#contacto", 0.13),
}


def ir(pg, sel, extra):
    y = pg.evaluate("""([s,e])=>{const el=document.querySelector(s);let y=0,n=el;
        while(n){y+=n.offsetTop;n=n.offsetParent}return Math.round(y+e*innerHeight)}""", [sel, extra])
    # paso a paso para que ScrollTrigger recorra las animaciones
    actual = pg.evaluate("scrollY")
    pasos = max(1, abs(y - actual) // 200)
    for i in range(1, pasos + 1):
        pg.evaluate("y=>{window.lenis?lenis.scrollTo(y,{immediate:true}):scrollTo(0,y)}", actual + (y - actual) * i // pasos)
        pg.wait_for_timeout(40)
    pg.wait_for_timeout(2200)


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto(WEB)
        pg.wait_for_timeout(5000)
        for nombre, (sel, extra) in TOMAS.items():
            ir(pg, sel, extra)
            img = Image.open(io.BytesIO(pg.screenshot())).convert("RGB")
            if nombre == "web_contacto":   # quita el borde claro de la sección anterior
                img = img.crop((25, 30, W - 25, H)).resize((W, H), Image.LANCZOS)
            img.save(os.path.join(ASSETS, nombre + ".jpg"), quality=90)
            print("ok", nombre)
        b.close()


if __name__ == "__main__":
    main()
