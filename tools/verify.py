"""Superpone el vector sobre el original a la misma escala y mide la diferencia."""
import os
from PIL import Image
from proof import shot

HERE = os.path.dirname(os.path.abspath(__file__))


def gray(path):
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); bg.alpha_composite(im)
    return bg.convert("L")


if __name__ == "__main__":
    orig = gray(os.path.join(HERE, "original_LRI.png"))
    W, H = orig.size
    svg = open(os.path.join(HERE, "check_same_canvas.svg"), encoding="utf-8").read()
    svg = svg.replace(f'width="{W}" height="{H}"', 'width="100%" height="100%"', 1)
    html = os.path.join(HERE, "check.html")
    for scale, name in ((1, "check_1x.png"), (4, "check_4x.png")):
        open(html, "w", encoding="utf-8").write(
            f"<html><body style='margin:0;background:#fff'><div style='width:{W*scale}px;height:{H*scale}px'>{svg}</div></body></html>")
        shot(html, os.path.join(HERE, name), W * scale, H * scale)
    ours = gray(os.path.join(HERE, "check_1x.png"))
    o, v = list(orig.getdata()), list(ours.getdata())
    ink = [(1 - a / 255, 1 - b / 255) for a, b in zip(o, v)]
    inter = sum(min(a, b) for a, b in ink); union = sum(max(a, b) for a, b in ink)
    diffs = [abs(a - b) for a, b in ink]
    ink_px = [d for (a, b), d in zip(ink, diffs) if max(a, b) > 0.05]
    print(f"IoU de tinta: {inter / union * 100:.2f} %")
    print(f"Diferencia media en píxeles con tinta: {sum(ink_px) / len(ink_px) * 100:.2f} %")
    print(f"Píxeles con diferencia > 25 %: {sum(d > .25 for d in diffs)} de {len(ink_px)} con tinta")
    # visual: negro = coinciden · cian = solo original · rojo = solo vector
    big_o = orig.resize((W * 4, H * 4), Image.BICUBIC)
    big_v = gray(os.path.join(HERE, "check_4x.png"))
    vis = Image.merge("RGB", (big_o, big_v, big_v))
    vis.save(os.path.join(HERE, "overlay_4x.png"))
    # tira comparativa original | vector
    strip = Image.new("RGB", (W * 2 + 30, H + 40), "white")
    strip.paste(orig.convert("RGB"), (0, 40)); strip.paste(ours.convert("RGB"), (W + 30, 40))
    strip.save(os.path.join(HERE, "side_by_side.png"))
