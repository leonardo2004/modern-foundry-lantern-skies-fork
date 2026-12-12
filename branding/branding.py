#!/usr/bin/env python3
"""Lantern Skies marks on the fork: the mod list logo and a small lantern on each book cover.

Originals are kept in branding/originals/ the first time, so running it again starts from them.
    python3 branding.py   (needs Pillow)"""
import shutil
from pathlib import Path
from PIL import Image, ImageDraw

AQUI = Path(__file__).resolve().parent
RES = AQUI.parent / "src/main/resources"
ICONE = AQUI.parents[1] / "art/out/icon-512.png"
ORIG = AQUI / "originals"
COVERS = RES / "assets/modernfoundry/book/images/covers"


def original(caminho):
    guarda = ORIG / caminho.relative_to(RES)
    if not guarda.exists():
        guarda.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(caminho, guarda)
    return Image.open(guarda).convert("RGBA")


def lanterna(altura):
    """the lantern of the pack icon, without the gear and the sky, at a pixel-art height"""
    img = Image.open(ICONE).convert("RGBA")
    corte = img.crop((140, 22, 372, 432))  # lantern body, top cap to base
    # drop the dark sky/gear background: keep only pixels that are bright or saturated
    px = corte.load()
    for y in range(corte.height):
        for x in range(corte.width):
            r, g, b, a = px[x, y]
            if max(r, g, b) < 70 or (abs(r - g) < 25 and abs(g - b) < 25 and max(r, g, b) < 120):
                px[x, y] = (0, 0, 0, 0)
    corte = corte.crop(corte.getchannel("A").getbbox())
    largura = max(1, round(corte.width * altura / corte.height))
    peq = corte.resize((largura, altura), Image.BOX)
    peq.putalpha(peq.getchannel("A").point(lambda v: 255 if v >= 110 else 0))
    return peq


def capas():
    for capa in sorted(COVERS.glob("*_cover.png")):
        img = original(capa)
        caixa = img.getchannel("A").getbbox()  # the cover sits in the top left of a 512 canvas
        emb = lanterna(max(12, (caixa[3] - caixa[1]) // 9))
        x = caixa[2] - emb.width - max(6, (caixa[2] - caixa[0]) // 22)
        y = caixa[3] - emb.height - max(6, (caixa[3] - caixa[1]) // 22)
        img.alpha_composite(emb, (x, y))
        img.save(capa)
        print("cover", capa.name)


def logo():
    caminho = RES / "logo.png"
    base = original(caminho)
    w, h = base.size
    img = base.copy()
    d = ImageDraw.Draw(img)
    # the old title out, our mark in: lantern on the left, two lines of text drawn with the original's ink colour
    d.rectangle((10, 10, w - 11, h - 11), fill=base.getpixel((40, 50)))
    emb = lanterna(h - 26)
    img.alpha_composite(emb, (24, 13))
    try:
        from PIL import ImageFont
        fonte = ImageFont.truetype("DejaVuSerif-Bold.ttf", 34)
        menor = ImageFont.truetype("DejaVuSerif.ttf", 20)
    except OSError:
        fonte = menor = None
    d.text((40 + emb.width, 14), "Modern Foundry", fill=(20, 14, 8, 255), font=fonte)
    d.text((42 + emb.width, 58), "Lantern Skies Fork", fill=(70, 45, 20, 255), font=menor)
    img.save(caminho)
    print("logo")


if __name__ == "__main__":
    capas()
    logo()
