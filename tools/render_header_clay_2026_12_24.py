"""Dec 24 header (same photo as Dec 17): town square holiday lights photo, band recolored from Hemlock to Clay (#7A3320).

Starts from the re-dated Dry Falls header (2026-12-17/header.jpg) so the logotype, Community News
line and date stay exactly as Canva drew them. Per column it finds where the green band starts,
puts the new photo above that line, and recolors the band by unmixing green vs. the cream type.
The cream wave under the band is made transparent, as in the dark-mode header.
"""
import os
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/2026-12-24"
CLAY = np.array([0x7A, 0x33, 0x20], float)
PHOTO_TOP = 0.60  # share of the photo's spare height cut from the top

base = Image.open(f"{OUT}/header.jpg").convert("RGB")
W, H = base.size
a = np.asarray(base, float)
G = a[950, 300].copy()                       # Hemlock as rendered in the header
TXT = np.array([247, 255, 242], float)        # cream type in the band
CREAM = a[H - 5, W // 2].copy()               # cream ground under the bottom wave

# top edge of the band, per column: first run of green below the photo
near = np.abs(a - G).sum(2) < 24
top = np.zeros(W, int)
for x in range(W):
    col = near[300:700, x]
    run = np.convolve(col, np.ones(6), "valid") >= 6
    top[x] = 300 + int(np.argmax(run))
top = np.round(np.convolve(np.pad(top, 4, mode="edge"), np.ones(9) / 9, "valid")).astype(int)

ph = Image.open(f"{ROOT}/2026-12-17/header-photo-townsquare.jpg").convert("RGB")
ph = ph.resize((W, round(ph.height * W / ph.width)), Image.LANCZOS)
spare = ph.height - (top.max() + 10)
y0 = int(spare * PHOTO_TOP)
photo = np.asarray(ph, float)[y0:y0 + H]
if photo.shape[0] < H:
    photo = np.vstack([photo, np.zeros((H - photo.shape[0], W, 3))])

out = np.zeros((H, W, 4), float)
out[..., 3] = 255
ys = np.arange(H)[:, None]
d = TXT - G
t = np.clip(((a - G) @ d) / (d @ d), 0, 1)[..., None]    # 0 = green, 1 = cream type
band = CLAY + t * (TXT - CLAY)
# blend photo -> band over a 3px soft edge at the top of the wave
w = np.clip((ys - (top[None, :] - 1)) / 3.0, 0, 1)[..., None]
out[..., :3] = photo * (1 - w) + band * w
# bottom wave: cream ground becomes transparent, the band edge stays Clay
y_cut = 990
dc = CREAM - G
tc = np.clip(((a[y_cut:] - G) @ dc) / (dc @ dc), 0, 1)
out[y_cut:, :, :3] = CLAY
out[y_cut:, :, 3] = (1 - tc) * 255

img = Image.fromarray(out.round().astype(np.uint8), "RGBA").resize((1200, round(H * 1200 / W)), Image.LANCZOS)
img.save(f"{OUT}/header-clay.png", optimize=True)
print(img.size, "photo offset", y0, "band top", top.min(), top.max())
