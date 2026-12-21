"""Re-date the Dry Falls header for the Dec 24, 2026 issue.

Paints over last week's date line in Hemlock and redraws it in ABC Whyte Regular,
with size and letter spacing matched to the original line.
"""
import glob, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = glob.glob("/root/.claude/skills/synced/*/visit-highlands-brand-guidelines/assets/fonts/abc-whyte/ABCWhyte-Regular.otf")[0]
im = Image.open(f"{ROOT}/2026-12-10/header-dryfalls-v2.jpg").convert("RGB")
GREEN = im.getpixel((300, 950))
# text colour: brightest pixel in the old date line
TXT = max((im.getpixel((x, y)) for x in range(618, 1181) for y in range(945, 969)), key=sum)
OLD, NEW = "THURSDAY, DECEMBER 10, 2026", "THURSDAY, DECEMBER 24, 2026"
d = ImageDraw.Draw(im)

def width(t, f, tr):
    return sum(d.textlength(c, font=f) for c in t) + tr * (len(t) - 1)

# font size from cap height (T is 945-964, 20px), tracking from the old line width (563px)
size = next(s for s in range(20, 60) if (lambda b: b[3] - b[1])(d.textbbox((0, 0), "T", font=ImageFont.truetype(FONT, s))) >= 20)
f = ImageFont.truetype(FONT, size)
tr = (563 - sum(d.textlength(c, font=f) for c in OLD)) / (len(OLD) - 1)
d.rectangle([560, 935, 1240, 980], fill=GREEN)
x = (im.width - width(NEW, f, tr)) / 2
top = 945 - d.textbbox((0, 0), "T", font=f)[1]
for c in NEW:
    d.text((x, top), c, font=f, fill=TXT)
    x += d.textlength(c, font=f) + tr
im.save(f"{ROOT}/2026-12-24/header.jpg", quality=90)
print(size, round(tr, 2), TXT)
