"""Рисует иконки приложения «Вовремя»: синее небо, белый самолёт, оранжевая точка-«время»."""
import math
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
PLANE = [(21, 16), (21, 14), (13, 9), (13, 3.5), (12.8, 2.75), (11.5, 2), (10.2, 2.75), (10, 3.5), (10, 9),
         (2, 14), (2, 16), (10, 13.5), (10, 19), (8, 20.5), (8, 22), (11.5, 21), (15, 22), (15, 20.5),
         (13, 19), (13, 13.5)]


def icon(size: int) -> Image.Image:
    S = size * 4  # рисуем крупно и уменьшаем — гладкие края
    img = Image.new("RGB", (S, S))
    top, bot = (15, 79, 168), (90, 169, 240)
    d = ImageDraw.Draw(img)
    for y in range(S):  # вертикальный градиент неба
        t = y / S
        d.line([(0, y), (S, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(top, bot)))
    over = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    o = ImageDraw.Draw(over)
    o.ellipse([S * .02, S * .76, S * .50, S * 1.0], fill=(255, 255, 255, 45))
    o.ellipse([S * .30, S * .70, S * .78, S * .98], fill=(255, 255, 255, 45))
    # самолёт: повернуть на 45°, по центру, ~58% размера (влезает в безопасную зону maskable)
    k, ang = S * .58 / 24, math.radians(45)
    pts = []
    for x, y in PLANE:
        x, y = x - 11.5, y - 12
        xr, yr = x * math.cos(ang) - y * math.sin(ang), x * math.sin(ang) + y * math.cos(ang)
        pts.append((S / 2 + xr * k, S * .48 + yr * k))
    o.polygon(pts, fill=(255, 255, 255, 255))
    # оранжевая точка — «вовремя»
    r = S * .07
    o.ellipse([S * .27 - r, S * .25 - r, S * .27 + r, S * .25 + r], fill=(255, 107, 74, 255))
    img = Image.alpha_composite(img.convert("RGBA"), over).convert("RGB")
    return img.resize((size, size), Image.LANCZOS)


for n, name in [(180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png"), (32, "favicon.png")]:
    icon(n).save(HERE / name, optimize=True)
    print("ok", name)
