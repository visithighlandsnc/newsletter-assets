"""Transparent versions of the text images in the Dec 17 issue, for dark mode.

Each strip is flat text on a flat background, so every pixel is a mix of the two colours.
We unmix it: alpha = how far the pixel sits from the background toward the text colour, and the
pixel becomes the pure text colour at that alpha. Edges stay smooth on any background.
Old folders are never changed: transparent copies go into 2026-12-17/ with a "tr-" prefix.
"""
import os, re, sys
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/2026-12-17"


def unmix(im, bg, fg):
    a = np.asarray(im.convert("RGB"), dtype=float)
    bg, fg = np.array(bg, float), np.array(fg, float)
    d = fg - bg
    alpha = np.clip(((a - bg) @ d) / (d @ d), 0, 1)
    rgba = np.zeros(a.shape[:2] + (4,), np.uint8)
    rgba[..., :3] = fg.astype(np.uint8)
    rgba[..., 3] = (alpha * 255).round().astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")


def strip_colors(im):
    """Background = most common colour; text = the pixel farthest from it."""
    a = np.asarray(im.convert("RGB")).reshape(-1, 3)
    vals, counts = np.unique(a, axis=0, return_counts=True)
    bg = vals[counts.argmax()]
    fg = a[np.abs(a.astype(int) - bg).sum(1).argmax()]
    return tuple(int(x) for x in bg), tuple(int(x) for x in fg)


def text_image(rel):
    """rel like '2026-11-25/title-tea.png' -> transparent copy, returns new file name."""
    im = Image.open(f"{ROOT}/{rel}")
    bg, fg = strip_colors(im)
    if bg == (242, 237, 222):
        fg = (130, 102, 56)  # Oak; a few Canva strips have darker edge pixels that would skew the unmix
    folder, name = rel.split("/")
    new = name if folder == "2026-12-17" else f"{folder}-{name}"
    new = "tr-" + new
    unmix(im, bg, fg).save(f"{OUT}/{new}", optimize=True)
    return new, bg, fg


def header():
    """Make the cream wave under the green band transparent; the photo and green stay opaque."""
    im = Image.open(f"{OUT}/header.jpg").convert("RGB")
    W, H = im.size
    green = np.array(im.getpixel((300, 950)), float)
    cream = np.array(im.getpixel((W // 2, H - 5)), float)
    a = np.asarray(im, dtype=float)
    out = np.dstack([a, np.full(a.shape[:2], 255.0)])
    y0 = 990  # below the date line; only the bottom wave is touched
    reg = a[y0:]
    d = cream - green
    t = np.clip(((reg - green) @ d) / (d @ d), 0, 1)  # 0 = green, 1 = cream
    out[y0:, :, :3] = green
    out[y0:, :, 3] = (1 - t) * 255
    img = Image.fromarray(out.round().astype(np.uint8), "RGBA").resize((1200, round(H * 1200 / W)), Image.LANCZOS)
    img.save(f"{OUT}/header.png", optimize=True)
    return img.size


HEADINGS = {"thisweek": "THIS WEEK IN Highlands", "upcoming": "Upcoming EVENTS", "ongoing": "Ongoing EVENTS"}


def headings():
    """Section headings, fetched from Mailchimp by the split-export Action into src-heading-*.png."""
    for n in HEADINGS:
        im = Image.open(f"{OUT}/src-heading-{n}.png")
        unmix(im, (242, 237, 222), (168, 155, 42)).save(f"{OUT}/tr-heading-{n}.png", optimize=True)


if __name__ == "__main__":
    headings()
    html = open(f"{ROOT}/issues/2026-12-17/newsletter.html", encoding="utf-8").read()
    rels = sorted(set(re.findall(r"newsletter-assets/(\d{4}-\d\d-\d\d/title-[^\"]+\.png)", html)))
    for r in rels:
        print(r, *text_image(r))
    print("header", header())
