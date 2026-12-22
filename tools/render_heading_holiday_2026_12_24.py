"""'Holiday HOURS' section heading for the Dec 24, 2026 issue, matched to the Ongoing EVENTS heading.

Sizes are fitted so 'Ongoing' and 'EVENTS' drawn here land on the same widths and heights as the
Mailchimp heading in 2026-12-17/src-heading-ongoing.png; then the same settings draw 'Holiday HOURS'.
Color #a89b2a on transparent, 1200x70, shown at 600px.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = "/root/.claude/skills/synced/dee05582-d4e6-418f-8b67-766ee0239bf8_ac0b6d4b-ee8b-4ca4-9e26-e73273f3f5bd/visit-highlands-brand-guidelines/assets/fonts/"
SW = F + "new-kansas-extraswash/NewKansasExtraSwash-LightItalic.otf"
WH = F + "abc-whyte/ABCWhyte-Regular.otf"
COL = (168, 155, 42)
W, H, GAP = 1200, 70, 31


def ink(font, text, track=0):
    im = Image.new("L", (1600, 200), 0)
    d = ImageDraw.Draw(im)
    x = 20
    for ch in text:
        d.text((x, 40), ch, font=font, fill=255)
        x += d.textlength(ch, font=font) + track
    a = np.asarray(im)
    ys, xs = np.where(a > 0)
    return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))


def fit_script():
    for s in np.arange(40, 90, 0.5):
        if ink(ImageFont.truetype(SW, s), "Ongoing").width >= 290:
            return ImageFont.truetype(SW, s)


def fit_caps():
    for s in np.arange(30, 70, 0.5):
        f = ImageFont.truetype(WH, s)
        if ink(f, "E").height >= 44:
            for tr in np.arange(0, 30, 0.25):
                if ink(f, "EVENTS", tr).width >= 260:
                    return f, tr


def heading(script, caps, base=56):
    """Both words share one baseline (the caps sit on row 56 in the Mailchimp heading)."""
    sf = fit_script()
    cf, tr = fit_caps()
    wa, wb = ink(sf, script).width, ink(cf, caps, tr).width
    canvas = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(canvas)
    x = (W - (wa + GAP + wb)) / 2 - (d.textbbox((0, 0), script, font=sf, anchor="ls")[0])
    d.text((x, base), script, font=sf, fill=255, anchor="ls")
    x += d.textbbox((0, 0), script, font=sf, anchor="ls")[2] + GAP
    for ch in caps:
        d.text((x, base), ch, font=cf, fill=255, anchor="ls")
        x += d.textlength(ch, font=cf) + tr
    out = Image.new("RGBA", (W, H), COL + (0,))
    out.putalpha(canvas)
    return out


if __name__ == "__main__":
    heading("Ongoing", "EVENTS").save(os.path.join(ROOT, "2026-12-24", "check-heading-ongoing.png"))
    heading("Holiday", "HOURS").save(os.path.join(ROOT, "2026-12-24", "tr-heading-holiday.png"), optimize=True)
