"""Page-turning GIF of the 2027 Experience Guide: cover, then three photo openers from the guide."""
import os, subprocess
import numpy as np
from PIL import Image, ImageChops, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = f"{ROOT}/visit-2027-01"
W, H, PW, PH = 640, 440, 302, 392
X0, Y0 = W // 2, (H - PH) // 2
BG = (242, 237, 222)   # only tints the 1px edge blend; everything outside the book is transparent
cover = Image.open(f"{ROOT}/guide-2027/hero.jpg").convert("RGB").crop((221, 503, 977, 1513)).resize((PW, PH), Image.LANCZOS)
sp = []
for i in (1, 2, 3):
    im = Image.open(f"{D}/src/guide-spread-{i}.jpg").convert("RGB")
    k = im.width / 1396
    im = im.crop(tuple(round(v * k) for v in (121, 9, 1275, 756))).resize((PW * 2, PH), Image.LANCZOS)
    sp.append((im.crop((0, 0, PW, PH)), im.crop((PW, 0, PW * 2, PH))))


def persp(dst, src):
    A = []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
    return np.linalg.solve(np.array(A, float), np.array(src, float).reshape(8))


def base(left, right, dx=0):
    im = Image.new("RGB", (W, H), BG)
    im.cover = Image.new("L", (W, H), 0)                  # where the book is
    ImageDraw.Draw(im.cover).rectangle([X0 + dx - (PW if left else 0), Y0, X0 + dx + (PW if right else 0) - 1, Y0 + PH - 1], fill=255)
    if left: im.paste(left, (X0 + dx - PW, Y0))
    if right: im.paste(right, (X0 + dx, Y0))
    if left:
        g = Image.new("L", (W, H), 0); px = g.load()
        for i in range(22):
            v = int(80 * (1 - i / 22) ** 1.6)
            for y in range(Y0, Y0 + PH):
                px[X0 + dx + i, y] = v; px[X0 + dx - 1 - i, y] = v
        im.paste((0, 0, 0), (0, 0), g)
    return im


def turn(im, front, back, t, dx=0):
    """Page hinged on the spine, t from 0 (flat right) to 1 (flat left)."""
    c = np.cos(np.pi * t); w = abs(c) * PW; lift = np.sin(np.pi * t) * 20
    pg = front if c > 0 else back
    a = X0 + dx; e = a + (w if c > 0 else -w)
    q = [(a, Y0), (e, Y0 - lift), (e, Y0 + PH + lift), (a, Y0 + PH)]
    s = [(0, 0), (PW, 0), (PW, PH), (0, PH)] if c > 0 else [(PW, 0), (0, 0), (0, PH), (PW, PH)]
    k = persp(q, s)
    shade = Image.blend(pg, Image.new("RGB", pg.size, (0, 0, 0)), 0.30 * np.sin(np.pi * t))
    lay = shade.transform((W, H), Image.PERSPECTIVE, k, Image.BICUBIC)
    m = Image.new("L", (W * 2, H * 2), 0); ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in q], fill=255)
    m = m.resize((W, H), Image.LANCZOS)
    im.paste(lay, (0, 0), m); im.cover = ImageChops.lighter(im.cover, m); return im


fr, du = [], []
add = lambda im, d: (fr.append(im), du.append(d))
C = -PW // 2
add(base(None, cover, C), 160)
steps = (0.12, 0.3, 0.5001, 0.7, 0.88)
for t in steps:
    dx = round(C * (1 - t)); im = base(None, sp[0][1], dx); add(turn(im, cover, sp[0][0], t, dx), 7)
add(base(*sp[0]), 170)
for i in (0, 1):
    for t in steps:
        add(turn(base(sp[i][0], sp[i + 1][1]), sp[i][1], sp[i + 1][0], t), 7)
    add(base(*sp[i + 1]), 170)
for t in steps[::-1]:
    dx = round(C * (1 - t)); im = base(None, sp[2][1], dx); add(turn(im, cover, sp[2][0], t, dx), 7)
raw = "/tmp/guide_raw.gif"
fs = []
for f in fr:
    q = f.quantize(255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG)
    px = np.array(q); px[np.array(f.cover) < 128] = 255
    pal = (q.getpalette() + [0] * 768)[:765] + list(BG)
    o = Image.fromarray(px, "P"); o.putpalette(pal); o.info["transparency"] = 255; fs.append(o)
fs[0].save(raw, save_all=True, append_images=fs[1:], duration=[d * 10 for d in du], loop=0, disposal=2, transparency=255, optimize=False)
subprocess.run([os.environ["GIFSICLE"], "-O3", "--lossy=80", raw, "-o", f"{D}/guide-opening-v2.gif"], check=True)
print(len(fr), os.path.getsize(f"{D}/guide-opening-v2.gif") // 1024, "KB")
