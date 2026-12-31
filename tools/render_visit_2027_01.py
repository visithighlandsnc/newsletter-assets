"""Render the January 2027 visitor newsletter images: header, titles, press lines, guide and archive photos, partner logos."""
import os, io, glob, subprocess, runpy
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/visit-2027-01"; SRC = f"{OUT}/src"
S = glob.glob("/root/.claude/skills/synced/*/visit-highlands-brand-guidelines/assets/")[0]
T = runpy.run_path(f"{ROOT}/tools/render_titles_visit_2026_12.py", run_name="lib")
for f in ("swash_title", "lead_title", "press_title"):
    T[f].__globals__["OUT"] = OUT
_wrap = T["wrap"]
T["press_title"].__globals__["wrap"] = lambda t, f, w, d: t.split("|") if "|" in t else _wrap(t, f, w, d)
NATURAL, FOREST, SAND, HEMLOCK = (242, 237, 222), (26, 46, 34), (212, 190, 138), (46, 89, 64)
SWASH, WHYTE = S + "fonts/new-kansas-extraswash/NewKansasExtraSwash-LightItalic.otf", S + "fonts/abc-whyte/ABCWhyte-Medium.otf"


def curves():
    """Ridge lines from the December header, which came from Madison's Canva template."""
    im = np.array(Image.open(f"{ROOT}/visit-2026-12/header-v2.png").convert("RGB")).astype(int)
    m = abs(im - np.array([220, 230, 228])).sum(2) < 14
    top, bot = [], []
    for x in range(800):
        y = 345
        while y > 250 and m[y - 1, x]: y -= 1
        top.append(y); y = 548
        while y < 591 and m[y + 1, x]: y += 1
        bot.append(y)
    k = np.ones(25) / 25
    sm = lambda a: np.convolve(np.pad(np.array(a, float), 12, mode="edge"), k, "valid")
    return sm(top), sm(bot)


def svg(path, w, color=None):
    s = open(path, encoding="utf-8").read()
    if color:
        s = s.replace("<svg ", f'<svg fill="#{"%02x%02x%02x" % color}" ', 1)
    p = subprocess.run(["rsvg-convert", "-w", str(w)], input=s.encode(), capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(p)).convert("RGBA")


def tint(im, color):
    c = Image.new("RGBA", im.size, color + (0,)); c.putalpha(im.getchannel("A")); return c


def header():
    k = 1.5 * 2                                            # draw at 2x, save 1200 wide
    W, Hh = 2400, round(592 * k)
    top, bot = curves()
    ph = Image.open(f"{SRC}/whiteside.jpg").convert("RGB")
    ph = ph.crop((0, 260, 1200, 260 + 518)).resize((W, 1036), Image.LANCZOS)
    im = Image.new("RGB", (W, Hh), NATURAL); im.paste(ph, (0, 0))
    d = ImageDraw.Draw(im)
    xs = [i * k for i in range(800)] + [W]
    t = [v * k for v in top] + [top[-1] * k]; b = [v * k for v in bot] + [bot[-1] * k]
    d.polygon(list(zip(xs, t)) + list(zip(xs, b))[::-1], fill=FOREST)
    logo = svg(S + "logos/26_VisitHighlands_Logotype_Black.svg", 820)
    logo = tint(logo, SAND)
    im.paste(logo, ((W - logo.width) // 2, 1034), logo)

    def tracked(text, y, size, tr):
        f = ImageFont.truetype(WHYTE, size)
        w = sum(d.textlength(c, font=f) for c in text) + tr * (len(text) - 1); x = (W - w) / 2
        for c in text:
            d.text((x, y), c, font=f, fill=NATURAL, anchor="ls"); x += d.textlength(c, font=f) + tr
    tracked("•  JANUARY 2027  •", 1512, 68, 11)
    d.text((W / 2, 1620), "The latest from our corner of the Blue Ridge", font=ImageFont.truetype(SWASH, 64), fill=NATURAL, anchor="ms")
    im.resize((1200, 888), Image.LANCZOS).save(f"{OUT}/header.jpg", quality=88, optimize=True)


def guide():
    c = Image.open(f"{ROOT}/guide-2027/hero.jpg").convert("RGB").crop((219, 501, 979, 1515))
    h = 480; c = c.resize((round(760 * h / 1014), h), Image.LANCZOS)
    im = Image.new("RGB", (560, 560), HEMLOCK)
    x, y = (560 - c.width) // 2, 40
    sh = Image.new("L", (560, 560), 0); ImageDraw.Draw(sh).rectangle([x + 6, y + 10, x + c.width + 6, y + h + 10], fill=120)
    im.paste(FOREST, (0, 0), sh.filter(ImageFilter.GaussianBlur(10)))
    im.paste(c, (x, y)); im.save(f"{OUT}/photo-guide.jpg", quality=88, optimize=True)


def archive():
    im = Image.open(f"{SRC}/conference-1930.jpg").convert("RGB").crop((362, 101, 978, 717))
    im.resize((560, 560), Image.LANCZOS).save(f"{OUT}/photo-century.jpg", quality=88, optimize=True)


def logos():
    """Each logo keeps its own colors on a rounded tile; 520x260, shown at 260x130."""
    def tile(name, logo, bg, w):
        big = Image.new("RGB", (520, 260), FOREST)
        ImageDraw.Draw(big).rounded_rectangle([14, 14, 505, 245], 10, fill=bg)
        logo = logo.resize((w, round(logo.height * w / logo.width)), Image.LANCZOS)
        big.paste(logo, ((520 - w) // 2, (260 - logo.height) // 2), logo)
        big.save(f"{OUT}/logo-{name}.png", optimize=True)

    def cut(im):                                          # white background to transparent
        a = np.array(im.convert("RGB")).astype(float)
        al = 255 - a.min(2)
        al = np.where(al < 14, 0, np.clip(al * 1.25, 0, 255)).astype("uint8")
        o = im.convert("RGBA"); o.putalpha(Image.fromarray(al)); return o.crop(o.getchannel("A").getbbox())
    tile("highland-peaks", svg(f"{SRC}/logo-highland-peaks.svg", 1000), HEMLOCK, 420)
    br = Image.open(f"{SRC}/logo-brysons.png").convert("RGBA")
    base = Image.new("RGBA", br.size, (255, 255, 255, 255)); base.alpha_composite(br)
    tile("brysons", cut(base), NATURAL, 400)
    tile("laurel", cut(Image.open(f"{SRC}/logo-laurel.jpg")), NATURAL, 430)


def titles():
    r = {}
    r["intro"] = T["lead_title"]("title-intro.png", "A New Year in", "Highlands", 1040, 68)
    r["press"] = T["swash_title"]("title-press.png", "Talking About Our Town", 1040, 64, "center")
    for key, text in [("guide", "Meet the 2027 Experience Guide"), ("time", "Making Time for What Matters in 2027"),
                      ("branches", "The Beauty of Bare Branches"), ("century", "A Century of Discovering Highlands")]:
        r[key] = T["swash_title"](f"title-{key}.png", text, 456, 48)
    for i, t in enumerate(["Embracing Adventure and Wellness|in the Blue Ridge Mountains",
                           "Travel with Terri to Highlands, North Carolina:|A Luxurious Escape in the Clouds",
                           "8 Southern Hotels for an Old-Fashioned Christmas"], 1):
        r[f"press-{i}"] = T["press_title"](f"press-{i}.png", t, 1040, 40)
    print(r)


if __name__ == "__main__":
    header(); guide(); archive(); logos(); titles()
