"""Redraw the Dec 10 title strips that came out undersized.

Matches the regular Canva strips: New Kansas ExtraSwash Light Italic, 51px with 2px letter spacing at 2x,
Oak #826638 centered on Natural #f2edde, 800px wide, 80px tall for one line plus
64px per extra line. Shown at 400px in the email.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
F = "/root/.claude/skills/synced/dee05582-d4e6-418f-8b67-766ee0239bf8_ac0b6d4b-ee8b-4ca4-9e26-e73273f3f5bd/visit-highlands-brand-guidelines/assets/fonts/"
SWASH = ImageFont.truetype(F + "new-kansas-extraswash/NewKansasExtraSwash-LightItalic.otf", 51)
OAK, BG = (130, 102, 56), (242, 237, 222)
W, MAXW, LINE, TOP, TRACK = 800, 700, 64, 3, 2
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "2026-12-10")

def tw(t, d):
    return d.textlength(t, font=SWASH) + TRACK * (len(t) - 1)

def wrap(text, d):
    """Fewest lines that fit, with breaks chosen to keep lines even."""
    words = text.split()
    from itertools import combinations
    for n in range(1, len(words) + 1):
        best = None
        for cuts in combinations(range(1, len(words)), n - 1):
            b = (0,) + cuts + (len(words),)
            lines = [" ".join(words[b[i]:b[i + 1]]) for i in range(n)]
            if n > 1 and len(lines[-1].split()) == 1: continue
            widths = [tw(l, d) for l in lines]
            if max(widths) <= MAXW and (best is None or max(widths) - min(widths) < best[0]):
                best = (max(widths) - min(widths), lines)
        if best: return best[1]
    return [text]

def render(name, text):
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    lines = text.split("\n") if "\n" in text else wrap(text, d)
    off = TOP - d.textbbox((0, 0), "Hg", font=SWASH)[1]
    im = Image.new("RGB", (W, 80 + LINE * (len(lines) - 1)), BG)
    dr = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        x = (W - tw(ln, dr)) / 2
        for ch in ln:
            dr.text((x, off + i * LINE), ch, font=SWASH, fill=OAK)
            x += dr.textlength(ch, font=SWASH) + TRACK
    im.save(os.path.join(OUT, name), optimize=True)
    return im.size

TITLES = {
    "title-jinglebrew.png": "Jingle Brew",
    "title-haleys-v2.png": "Haley’s Holiday Party",
    "title-jazzy-v2.png": "A Jazzy Christmas Affair with Dominique Hammons",
    "title-presentbox-v2.png": "All Ages Pottery: Present Box with a Bow",
    "title-wreaths-v3.png": "Wreaths Across America",
    "title-watercolor3-v2.png": "Intro to Watercolor III:\nPracticing Skills",
    "title-hmhtea-v2.png": "Holiday High Tea",
    "title-nyeskate-v3.png": "New Year’s Eve Skate",
    "title-nydconcert-v3.png": "New Year’s Day Concert",
    "title-lovelocals-v2.png": "We Love Locals",
    "title-honeyjoon-v3.png": "HCFF Prelude #2: Honeyjoon",
    "title-balsam-v2.png": "Balsam Range: American Acoustic Bluegrass",
}
if __name__ == "__main__":
    for n, t in TITLES.items(): print(n, render(n, t))


def render_heading(name, text, size=72, color=OAK):
    """Larger swash heading, e.g. the Thank You heading over the holiday graphic."""
    font = ImageFont.truetype(SWASH.path, size)
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    tr = round(TRACK * size / 51)
    width = d.textlength(text, font=font) + tr * (len(text) - 1)
    bb = d.textbbox((0, 0), text, font=font)
    pad = round(size * 0.12)
    im = Image.new("RGB", (W, bb[3] - bb[1] + 2 * pad), BG)
    dr = ImageDraw.Draw(im)
    x = (W - width) / 2
    for ch in text:
        dr.text((x, pad - bb[1]), ch, font=font, fill=color)
        x += dr.textlength(ch, font=font) + tr
    im.save(os.path.join(OUT, name), optimize=True)
    return im.size
