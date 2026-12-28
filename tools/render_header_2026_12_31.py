"""Dec 31 header: last week's Bust Your Butt Falls header with the date redrawn.

Re-dates 2026-12-24/header.jpg the same way render_header_2026_12_17.py did (paint over the date line
in Hemlock, redraw it in ABC Whyte Regular with matched size and tracking), then runs the Dec 24 Clay
recolor on it so the band and photo match last week.
"""
import glob, os, runpy
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = glob.glob("/root/.claude/skills/synced/*/visit-highlands-brand-guidelines/assets/fonts/abc-whyte/ABCWhyte-Regular.otf")[0]
im = Image.open(f"{ROOT}/2026-12-24/header.jpg").convert("RGB")
GREEN = im.getpixel((300, 950))
TXT = max((im.getpixel((x, y)) for x in range(618, 1181) for y in range(945, 969)), key=sum)
OLD, NEW = "THURSDAY, DECEMBER 24, 2026", "THURSDAY, DECEMBER 31, 2026"
d = ImageDraw.Draw(im)


def width(t, f, tr):
    return sum(d.textlength(c, font=f) for c in t) + tr * (len(t) - 1)


size = next(s for s in range(20, 60) if (lambda b: b[3] - b[1])(d.textbbox((0, 0), "T", font=ImageFont.truetype(FONT, s))) >= 20)
f = ImageFont.truetype(FONT, size)
tr = (563 - sum(d.textlength(c, font=f) for c in OLD)) / (len(OLD) - 1)
d.rectangle([560, 935, 1240, 980], fill=GREEN)
x = (im.width - width(NEW, f, tr)) / 2
top = 945 - d.textbbox((0, 0), "T", font=f)[1]
for c in NEW:
    d.text((x, top), c, font=f, fill=TXT)
    x += d.textlength(c, font=f) + tr
im.save(f"{ROOT}/2026-12-31/header.jpg", quality=90)
print(size, round(tr, 2), TXT)

# Clay band + snowy falls photo, exactly as last week
src = open(f"{ROOT}/tools/render_header_clay_2026_12_24.py", encoding="utf-8").read()
src = src.replace('OUT = f"{ROOT}/2026-12-24"', 'OUT = f"{ROOT}/2026-12-31"')
assert 'f"{ROOT}/2026-12-24/header-photo-bustbutt.jpg"' in src
exec(compile(src, "render_header_clay_2026_12_24.py", "exec"), {"__file__": f"{ROOT}/tools/render_header_clay_2026_12_24.py"})
