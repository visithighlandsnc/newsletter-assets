"""Download one tall Canva PNG export and cut it into the email images.

Manifest (incoming/<issue>.json):
  {"url": "...", "out": "2026-11-19", "page_width": 800,
   "pages": [["header.png", 525], ["title-01.png", 56], ...]}
Page heights are in Canva units; the export is scaled to page_width.
"""
import json, sys, urllib.request, urllib.error, io, os
from PIL import Image

m = json.load(open(sys.argv[1]))

# Link-check mode: {"linkcheck": [urls], "out": "2026-12-17/linkcheck.json"}
# Opens each URL like a browser would and records the final status and address.
if "linkcheck" in m:
    res = {}
    for u in m["linkcheck"]:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                                                 "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36",
                                                 "Accept": "text/html,image/*,*/*"})
        try:
            r = urllib.request.urlopen(req, timeout=30)
            res[u] = {"status": r.status, "final": r.geturl(), "type": r.headers.get("Content-Type", "")}
        except urllib.error.HTTPError as e:
            res[u] = {"status": e.code, "final": u, "type": ""}
        except Exception as e:
            res[u] = {"status": "error", "final": u, "type": str(e)[:200]}
        print(res[u]["status"], u)
    os.makedirs(os.path.dirname(m["out"]), exist_ok=True)
    json.dump(res, open(m["out"], "w"), indent=1)
    sys.exit(0)

# Crop mode: {"crops": [{"url": ..., "out": "2026-11-19/photo-x.jpg",
#   "ratio": 1.25, "anchor": 0.5}]}  ratio = max height / width,
#   anchor = share of the extra height cut from the top (0 top, 0.5 center).
if "crops" in m:
    failed = []
    for c in m["crops"]:
        if "page" in c:  # find the photo from a page's og:image (Chamber event pages)
            try:
                pg = urllib.request.urlopen(urllib.request.Request(c["page"], headers={"User-Agent": "Mozilla/5.0"}),
                                            timeout=60).read().decode("utf-8", "replace")
                import re as _re
                mm = (_re.search(r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)', pg)
                      or _re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image', pg))
                c["url"] = mm.group(1).replace("&amp;", "&")
                print("og:image", c["page"], c["url"])
                if m.get("og_log"):
                    _log = json.load(open(m["og_log"])) if os.path.exists(m["og_log"]) else {}
                    _log[c["out"]] = c["url"]
                    os.makedirs(os.path.dirname(m["og_log"]), exist_ok=True)
                    json.dump(_log, open(m["og_log"], "w"), indent=1)
            except Exception as e:
                failed.append(c["out"])
                print("FAILED page", c["out"], c["page"], e)
                continue
        req = urllib.request.Request(c["url"], headers={"User-Agent": "Mozilla/5.0"})
        try:
            im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read()))
        except Exception as e:  # one blocked or missing image shouldn't stop the rest
            failed.append(c["out"])
            print("FAILED", c["out"], c["url"], e)
            continue
        # keep transparency for PNG outputs; JPGs need RGB
        im = im.convert("RGBA" if c["out"].lower().endswith(".png") else "RGB")
        W, H = im.size
        keep_h = min(H, round(W * c.get("ratio", 1.25)))
        top = round((H - keep_h) * c.get("anchor", 0.5))
        os.makedirs(os.path.dirname(c["out"]), exist_ok=True)
        out_im = im.crop((0, top, W, top + keep_h))
        if c["out"].lower().endswith(".png"):
            out_im.save(c["out"], optimize=True)
        else:
            out_im.save(c["out"], quality=88, optimize=True)
        print("cropped", c["out"], W, keep_h)
    print("failed:", len(failed), failed)
    sys.exit(0)
data = urllib.request.urlopen(m["url"]).read()
im = Image.open(io.BytesIO(data)).convert("RGBA")
W, H = im.size
scale = W / m["page_width"]
total = sum(h for _, h in m["pages"]) * scale
print(f"export {W}x{H}, expected height {total:.0f}")
if abs(total - H) > len(m["pages"]) * 2:
    sys.exit(f"height mismatch: got {H}, expected {total:.0f}")
os.makedirs(m["out"], exist_ok=True)
y = 0.0
for name, h in m["pages"]:
    top, bottom = round(y), round(y + h * scale)
    im.crop((0, top, W, bottom)).save(os.path.join(m["out"], name), optimize=True)
    y += h * scale
print("saved", len(m["pages"]), "images to", m["out"])
