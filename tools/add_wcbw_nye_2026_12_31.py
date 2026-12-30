"""Dec 30: add New Year's Eve at Western Carolina Brew and Wine to the finished Dec 31 issue (edits the committed files in place)."""
import os, re, sys, types, hashlib
import numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); D = "2026-12-31"
sys.path.insert(0, HERE)
FLYER = sys.argv[1]
# image: flyer cropped to the shared 1.75:1 shape, keeping the title through the music/karaoke row
im = Image.open(FLYER).convert("RGB"); y0, y1 = 334, 1022
c = cv2.cvtColor(np.asarray(im.crop((0, y0, im.width, y1))), cv2.COLOR_RGB2BGR)
m = np.zeros(c.shape[:2], np.uint8); m[0:22, 505:655] = 255               # sliver of the logo ring at the top edge
c = cv2.inpaint(c, m, 5, cv2.INPAINT_TELEA)
w = round((y1 - y0) * 1.75); pad = max(0, w - im.width); l = pad // 2
e = 12; hh = c.shape[0]  # widen by stretching the empty outer edge
c = np.hstack([cv2.resize(c[:, :e], (e + l, hh), interpolation=cv2.INTER_CUBIC), c[:, e:-e], cv2.resize(c[:, -e:], (e + pad - l, hh), interpolation=cv2.INTER_CUBIC)])
Image.fromarray(cv2.cvtColor(c, cv2.COLOR_BGR2RGB)).resize((1050, 600), Image.LANCZOS).save(f"{ROOT}/{D}/std-20-wcbw-nye.jpg", quality=90)
# title
import render_titles_2026_12_10 as R, transparent_2026_12_17 as TR
R.OUT = TR.OUT = f"{ROOT}/{D}"
print(R.render("title-wcbw-nye.png", "New Year’s Eve at Western Carolina Brew and Wine")); TR.text_image(f"{D}/title-wcbw-nye.png"); os.replace(f"{ROOT}/{D}/tr-{D}-title-wcbw-nye.png", f"{ROOT}/{D}/tr-title-wcbw-nye.png")
if len(sys.argv) > 2: sys.exit()
src = open(f"{HERE}/build_2026_12_10.py", encoding="utf-8").read(); T = types.ModuleType("h"); T.__file__ = f"{HERE}/build_2026_12_10.py"
exec(compile(src[:src.index("# --- edits to carried-over cards")], "h", "exec"), T.__dict__)
A = f"https://visithighlandsnc.github.io/newsletter-assets/{D}"; T.ASSETS = A
bust = lambda f: hashlib.md5(open(f"{ROOT}/{D}/{f}", "rb").read()).hexdigest()[:8]
URL = "https://www.facebook.com/profile.php?id=61572771205225"
TITLE, HOST, DATE = "New Year’s Eve at Western Carolina Brew and Wine", "Western Carolina Brew and Wine", "Thursday, December 31 | 4pm-12am"
PLACE = "Western Carolina Brew and Wine | 454 Carolina Way"
DESC = ("Welcome 2027 with live music, karaoke and heavy appetizers at Western Carolina Brew and Wine. "
        "The celebration starts at 9pm, with a $20 cover charge.")
h = Image.open(f"{ROOT}/{D}/tr-title-wcbw-nye.png").size[1] // 2
card = T.card(TITLE, HOST, DATE, PLACE, DESC, URL, "Details", (f"{A}/std-20-wcbw-nye.jpg", 1050, 600), "tr-title-wcbw-nye.png", title_h=h)
for f in ("std-20-wcbw-nye.jpg", "tr-title-wcbw-nye.png"): card = card.replace(f'{f}"', f'{f}?v={bust(f)}"')
p = f"{ROOT}/issues/{D}/newsletter.html"; s = open(p, encoding="utf-8").read(); assert "WESTERN CAROLINA BREW AND WINE /" not in s and TITLE not in s
s = re.sub(r"(<!-- (?:START|END) EVENT )(\d+):", lambda k: f"{k[1]}{int(k[2]) + (int(k[2]) >= 2)}:", s)
card = re.sub(r"(<!-- (?:START|END) EVENT )[^:]*:", r"\g<1>2:", card).strip("\n")
i = s.index("<!-- START EVENT 3:"); a = s.index("<!-- END EVENT 1:"); a = s.index("\n", a) + 1; div = s[a:i]
s = s[:i] + card + "\n" + div + s[i:]
open(p, "w", encoding="utf-8").write(s); open(f"{ROOT}/preview/{D}.html", "w", encoding="utf-8").write(s)
p = f"{ROOT}/issues/{D}/plain-text.txt"; t = open(p, encoding="utf-8").read(); k = "NEW YEAR’S EVE AT THE STUBBORN BULL\n"; assert t.count(k) == 1
t = t.replace(k, f"{TITLE.upper()}\n{HOST}\n{DATE}\n{PLACE}\n\n{DESC}\nDetails: {URL}\n\n\n{k}"); open(p, "w", encoding="utf-8").write(t)
p = f"{ROOT}/issues/{D}/link-list.txt"; t = open(p, encoding="utf-8").read()
t = re.sub(r"^(\d+)\. ", lambda k: f"{int(k[1]) + (int(k[1]) >= 2)}. ", t, flags=re.M); k = "3. New Year’s Eve at The Stubborn Bull"; assert t.count("\n" + k) == 1
t = t.replace("\n" + k, f"\n2. {TITLE} ({DATE})\n   {URL}\n{k}"); open(p, "w", encoding="utf-8").write(t)
