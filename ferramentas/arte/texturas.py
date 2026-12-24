"""Texturas de feltro do CSS (img/feltro-creme.webp, feltro-papel.webp, feltro-marinho.webp): ladrilhos de 256 px
com fibras curtas em direções aleatórias, claras e escuras, sobre a cor do feltro. As bordas dão a volta (o desenho
é feito numa tela 3x3 e recortado no meio), então o ladrilho repete sem emenda. WebP sem perda, para não borrar.
Uso: python3 ferramentas/arte/texturas.py img/"""
import sys, os, math, random
from PIL import Image, ImageDraw

def ladrilho(cor, tam=256, n=2600, seed=7):
    r = random.Random(seed)
    base = tuple(int(cor[i:i + 2], 16) for i in (1, 3, 5))
    im = Image.new("RGB", (tam * 3, tam * 3), base)
    dr = ImageDraw.Draw(im, "RGBA")
    for _ in range(n):
        x, y = r.uniform(0, tam), r.uniform(0, tam)
        a, c = r.uniform(0, math.pi), r.uniform(3, 9)
        claro = r.random() < .5
        tom = (255, 255, 255, r.randint(18, 40)) if claro else (0, 0, 0, r.randint(14, 32))
        for dx in (0, tam, 2 * tam):
            for dy in (0, tam, 2 * tam):
                x0, y0 = x + dx, y + dy
                dr.line((x0, y0, x0 + math.cos(a) * c, y0 + math.sin(a) * c), fill=tom, width=1)
    return im.crop((tam, tam, 2 * tam, 2 * tam))

if __name__ == "__main__":
    out = sys.argv[1]
    for nome, cor in (("feltro-creme", "#f6efe2"), ("feltro-papel", "#fbf5ea"), ("feltro-marinho", "#22355e")):
        ladrilho(cor).save(os.path.join(out, nome + ".webp"), lossless=True)
