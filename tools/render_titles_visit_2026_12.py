"""Render the December 2026 visitor newsletter titles in the brand fonts.

New Kansas ExtraSwash Light Italic for titles, ABC Whyte for the small caps lead-in.
Images are drawn at 2x on the Natural background and shown at half size in the email.
"""
import os
from PIL import Image, ImageDraw, ImageFont
F = "/root/.claude/skills/synced/dee05582-d4e6-418f-8b67-766ee0239bf8_ac0b6d4b-ee8b-4ca4-9e26-e73273f3f5bd/visit-highlands-brand-guidelines/assets/fonts/"
SWASH = F + "new-kansas-extraswash/NewKansasExtraSwash-LightItalic.otf"
WHYTE = F + "abc-whyte/ABCWhyte-Regular.otf"
OTR = F + "office-times-round/OfficeTimesRound-Regular.otf"
HEMLOCK = (46, 89, 64)
BG, FOREST = (242, 237, 222), (26, 46, 34)
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "visit-2026-12")


def wrap(text, font, width, d):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    # avoid a single word alone on the last line
    if len(lines) > 1 and len(lines[-1].split()) == 1:
        prev = lines[-2].split()
        moved = prev[-1] + " " + lines[-1]
        if len(prev) > 1 and d.textlength(moved, font=font) <= width:
            lines[-2], lines[-1] = " ".join(prev[:-1]), moved
    return lines


def swash_title(name, text, width, size, align="left", lh=1.18):
    font = ImageFont.truetype(SWASH, size)
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    padx = round(size * 0.16)
    lines = wrap(text, font, width - 2 * padx, d)
    asc, desc = font.getmetrics()
    line_h = round(size * lh)
    pad_top, pad_bot = round(size * 0.12), round(size * 0.30)
    H = pad_top + line_h * (len(lines) - 1) + asc + desc + pad_bot
    im = Image.new("RGB", (width, H), BG)
    dr = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        w = dr.textlength(ln, font=font)
        x = padx if align == "left" else (width - w) / 2
        dr.text((x, pad_top + i * line_h), ln, font=font, fill=FOREST)
    im.save(os.path.join(OUT, name), optimize=True)
    return im.size


def lead_title(name, lead, word, width, size):
    sw, wh = ImageFont.truetype(SWASH, size), ImageFont.truetype(WHYTE, round(size * 0.62))
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    lead = lead.upper()
    gap = round(size * 0.3)
    lw, ww = d.textlength(lead, font=wh), d.textlength(word, font=sw)
    asc, desc = sw.getmetrics()
    H = round(size * 0.12) + asc + desc + round(size * 0.2)
    im = Image.new("RGB", (width, H), BG)
    dr = ImageDraw.Draw(im)
    x = (width - (lw + gap + ww)) / 2
    base = round(size * 0.12) + asc
    dr.text((x, base), lead, font=wh, fill=FOREST, anchor="ls")
    dr.text((x + lw + gap, base), word, font=sw, fill=FOREST, anchor="ls")
    im.save(os.path.join(OUT, name), optimize=True)
    return im.size


def press_title(name, text, width, size):
    """Centered Office Times Round in Hemlock, wrapping to more lines when needed."""
    font = ImageFont.truetype(OTR, size)
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    lines = wrap(text, font, width - 40, d)
    asc, desc = font.getmetrics()
    line_h = round(size * 1.3)
    top = round(size * 0.1)
    H = top + line_h * (len(lines) - 1) + asc + desc + round(size * 0.1)
    im = Image.new("RGB", (width, H), BG)
    dr = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        w = dr.textlength(ln, font=font)
        dr.text(((width - w) / 2, top + i * line_h), ln, font=font, fill=HEMLOCK)
    im.save(os.path.join(OUT, name), optimize=True)
    return im.size


if __name__ == "__main__":
    sizes = {}
    sizes["title-intro.png"] = lead_title("title-intro.png", "Holidays in", "Highlands", 1040, 68)
    sizes["title-press.png"] = swash_title("title-press.png", "Talking About Our Town", 1040, 64, "center")
    for key, text in [("waterfalls", "The Wonder of Winter Waterfalls"),
                      ("gifts", "Holiday Gifts From Highlands Shops"),
                      ("2027", "Save the Dates: Highlands in 2027"),
                      ("angler", "The Off Season Angler")]:
        sizes[f"title-{key}.png"] = swash_title(f"title-{key}.png", text, 456, 48)
    for i, t in enumerate(["Top Five Luxury Spa Getaways in the Southeast", "Highland Fling", "Autumn Issue",
                              "Some of the Most Charming Weekend Getaways in America Are Hiding in These North Carolina Towns"], 1):
        sizes[f"press-{i}.png"] = press_title(f"press-{i}.png", t, 1040, 40)
    for k, v in sizes.items():
        print(k, v)
