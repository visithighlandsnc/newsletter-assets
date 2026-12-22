"""Crop every event photo in the Dec 24 issue to one shape (1.75:1, 1050x600) so all cards match.

Madison, Dec 21: event images should be consistent in size. Flyers whose text would be cut were swapped
for real photos (Chamber archive photos by Greg Newington, or the host's own photo).
anchor = share of the spare height (or width, for wide images) cut from the top (or left).
"""
import os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/2026-12-24"
W, H = 1050, 600
SRC = [  # (card number, output name, source file, anchor)
    (1, "std-01-christmaseve.jpg", "2026-12-24/src-fpc-church.jpg", 0.6),  # Madison picked this one, Dec 21
    (2, "std-02-ladensack.jpg", "2026-12-17/photo-hb-eve.jpg", 0.5),
    (3, "std-03-madisons.jpg", "2026-12-17/photo-madisons-real.jpg", 0.5),
    (4, "std-04-hbxmas.jpg", "2026-12-17/photo-hb-xmas.jpg", 0.5),
    (5, "std-05-hmhxmas.jpg", "2026-12-17/photo-grouse-xmas.jpg", 0.5),
    (6, "std-06-skate.jpg", "2026-12-03/photo-iceskate.jpg", 0.4),
    (7, "std-07-stubbornbull.jpg", "2026-12-24/cand-bull-champagne.png", 0.5),
    (8, "std-08-hbnye.jpg", "2026-12-24/src-hbnye-lounge.jpg", 0.62),  # Madison asked for a better photo, Dec 22
    (9, "std-09-hmhnye.jpg", "2026-12-17/photo-grouse-nye.jpg", 0.5),
    (10, "std-10-buddha.jpg", "2026-12-17/photo-stubbornbuddha.jpg", 0.5),
    (11, "std-11-trailbornnye.jpg", "2026-12-17/photo-trailborn-nye.jpg", 0.5),
    (12, "std-12-oysters.jpg", "2026-12-17/photo-oysters.jpg", 0.5),
    (13, "std-13-nydconcert.jpg", "2026-12-24/src-nydconcert-bascomcootie.jpg", 0.5),  # Madison sent the flyer, Dec 22
    (14, "std-14-lovelocals.jpg", "2026-12-24/cand-14.jpg", 0.5),
    (15, "std-15-honeyjoon.jpg", "2026-12-24/cand-honeyjoon1.jpg", 0.5),
    (16, "std-16-naturalist.jpg", "2026-12-24/cand-GN8_6710.jpg", 0.5),
    (17, "std-17-lino.jpg", "2026-12-17/photo-lino.jpg", 0.5),
    (18, "std-18-abstract.jpg", "2026-12-17/photo-abstract.jpg", 0.5),
    (19, "std-19-balsam.jpg", "2026-12-24/cand-19.jpg", 0.3),
    (20, "std-20-botanical.jpg", "2026-12-24/photo-botanical.jpg", 0.5),
    (21, "std-21-bellamy.jpg", "2026-12-24/photo-bellamy.jpg", 0.15),
    (22, "std-22-wildnew.jpg", "2026-12-24/src-wildnew-firepit.jpg", 0.62),  # Madison asked for a fire pit, Dec 22
    (23, "std-23-watson.jpg", "2026-12-24/src-watson-new.jpg", 0.25),  # Madison sent this photo, Dec 22
]


def trim_white(im):
    """Drop near-white bands baked into some sources (letterboxing)."""
    import numpy as np
    a = np.asarray(im).astype(int).min(2)
    rows = np.where((a < 235).mean(1) > 0.05)[0]
    cols = np.where((a < 235).mean(0) > 0.05)[0]
    return im.crop((cols.min(), rows.min(), cols.max() + 1, rows.max() + 1))


def crop(src, anchor):
    im = Image.open(f"{ROOT}/{src}").convert("RGB")
    im = trim_white(im)
    w, h = im.size
    if w / h > W / H:  # too wide: trim the sides
        nw = round(h * W / H)
        x = round((w - nw) * anchor)
        im = im.crop((x, 0, x + nw, h))
    else:  # too tall: trim top and bottom
        nh = round(w * H / W)
        y = round((h - nh) * anchor)
        im = im.crop((0, y, w, y + nh))
    return im.resize((W, H), Image.LANCZOS)


if __name__ == "__main__":
    for n, name, src, a in SRC:
        if not os.path.exists(f"{ROOT}/{src}"):  # candidate downloads were removed after cropping
            continue
        crop(src, a).save(f"{OUT}/{name}", quality=86, optimize=True)
        print(name)
