"""Build the Dec 31, 2026 community newsletter from the Dec 24 issue.

This Week (Dec 31-Jan 6) is last week's New Year's Eve, New Year's Day and Jan 3 cards. Upcoming (Jan 7-31)
keeps the January cards and adds two from the Dec 28 CRM export: Women in Business Networking (Jan 28)
and Alex Miller (Jan 29). Following Madison's Dec 21 rule, Walhalla shows that aren't on Walhalla's own
calendar stay out (Swingin' Medallions, Back-N-Black, Commotion). The two new cards have no photo yet.
Writes issues/2026-12-31/ (HTML, plain text, link list) and preview/2026-12-31.html.
"""
import re, os, sys, types, hashlib
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
_src = open(os.path.join(HERE, "build_2026_12_10.py"), encoding="utf-8").read()
_helpers = _src[:_src.index("# --- edits to carried-over cards")]
_text_and_links = _src[_src.index("# --- plain text and link list"):]
T = types.ModuleType("dec10_helpers")
T.__file__ = os.path.join(HERE, "build_2026_12_10.py")
exec(compile(_helpers, "build_2026_12_10.py", "exec"), T.__dict__)
DIVIDER = ('<tr>\n<!-- DIVIDER: Horizontal line and spacing between content blocks -->\n'
           '<td style="padding:18px 0;">\n<table align="center" cellpadding="0" cellspacing="0" width="76%">'
           '<tr><td style="border-top:1px solid #9fae9c;font-size:0;line-height:0;height:1px;"></td></tr></table>\n'
           '</td>\n</tr>\n')

ISSUE = "2026-12-31"
ISSUE_LONG = "Thursday, December 31, 2026"
GH = "https://visithighlandsnc.github.io/newsletter-assets"
ASSETS = f"{GH}/{ISSUE}"
T.ASSETS = ASSETS
keep, esc, set_p, set_comment = T.keep, T.esc, T.set_p, T.set_comment

last = open(f"{ROOT}/issues/2026-12-24/newsletter.html", encoding="utf-8").read()
B = T.blocks(last)
assert len(B) == 22, len(B)


def card(title, host, date, place, desc, url, btn, title_img, photo_name=None):
    h = Image.open(f"{ROOT}/{ISSUE}/{title_img}").size[1] // 2
    ph = None
    if photo_name:
        w, hh = Image.open(f"{ROOT}/{ISSUE}/{photo_name}").size
        ph = (f"{ASSETS}/{photo_name}", w, hh)
    return T.card(title, host, date, place, desc, url, btn, ph, title_img, title_h=h)


# --- carried-over cards that change
hmh = set_p(B[8], "Event description", "Ring in 2027 with a $125 prix fixe dinner at Highlander Mountain House, "
            "with optional wine pairings and a live band from about 8pm until midnight.")

# --- new cards (CRM export, Dec 28); copy written for this issue
wib = card("Women in Business Networking", "Highlands Chamber of Commerce", "Thursday, January 28 | 5-6:30pm",
           "Highland Hiker | 601 Main St",
           "Meet other women in business for a drop-in hour at Highland Hiker to swap stories and support each "
           "other. It’s free, Chamber membership isn’t required, and the RSVP details are on the event page.",
           "https://www.highlandschamber.org/event/e/3126/", "Details", "tr-title-wib.png")
miller = card("Alex Miller: Kentucky Raised, Country Made", "Walhalla Performing Arts Center",
              "Friday, January 29 | 7:30-9:30pm",
              "Walhalla Performing Arts Center | 101 N. E. Broad St, Walhalla, SC",
              "Hear Kentucky country singer Alex Miller, who went from American Idol in 2021 to a record deal and "
              "singles like “I’m Over You, So Get Over Me” and “Don’t Let the Barn Door Hit Ya.” Tickets are $39-59.",
              "https://ci.ovationtix.com/36289/production/1273337?performanceId=11800544", "Tickets",
              "tr-title-alexmiller.png")

THIS_WEEK = [B[5], B[6], B[7], hmh, B[9], B[10],   # Thu 31: skate, Stubborn Bull, Hummingbird, Highlander, Buddha, Trailborn
             B[11], B[12],                         # Fri Jan 1: oysters, Bascom Cootie
             B[13], B[14]]                         # Sun Jan 3: We Love Locals, Honeyjoon
UPCOMING = [B[15], B[16], B[17], B[18],            # Jan 8, 13, 14, 16
            B[19], B[20], B[21], B[22],            # Jan 20, 22, 23, 23
            wib, miller]                           # Jan 28, 29

up_head = re.search(r"<!-- SECTION: UPCOMING EVENTS -->.*?</tr>\n<tr>\n<td style=\"padding:22px 0 28px;\">.*?</tr>\n",
                    last, re.S).group(0)
n = 0


def renumber(b):
    global n
    n += 1
    return re.sub(r"<!-- (START|END) EVENT \d+:", lambda m: f"<!-- {m.group(1)} EVENT {n}:", b)


parts = [renumber(b) + "\n\n" + DIVIDER for b in THIS_WEEK] + [up_head] + \
        [renumber(b) + "\n\n" + DIVIDER for b in UPCOMING]
body = "\n".join(parts)
start = last.index("<!-- START EVENT 1:")
end_m = list(re.finditer(r"<!-- END EVENT 22: .*? -->\n\n" + re.escape(DIVIDER), last))[0]
out = last[:start] + body + last[end_m.end():]


def sub1(old, new):
    global out
    assert out.count(old) == 1, (out.count(old), old[:90])
    out = out.replace(old, new)


sub1("This edition is the Thursday, December 24, 2026 issue.", f"This edition is the {ISSUE_LONG} issue.")
sub1("Events run December 24 through January 24.", "Events run December 31 through January 31.")
sub1("<title>Community News | December 24, 2026 | Visit Highlands</title>",
     "<title>Community News | December 31, 2026 | Visit Highlands</title>")
PREVIEW = ("Happy New Year’s Eve! Late skating, prix fixe dinners and midnight toasts, plus New Year’s Day "
           "and January events in Highlands.")
sub1("Merry Christmas Eve! Christmas services and dinners, New Year’s Eve plans and January events in Highlands.",
     esc(PREVIEW))
out, k = re.subn(r'src="https://visithighlandsnc\.github\.io/newsletter-assets/2026-12-24/header-clay\.png\?v=[0-9a-f]+"',
                 f'src="{ASSETS}/header-clay.png"', out)
assert k == 1
sub1('alt="Highlands Chamber of Commerce Community News, Thursday, December 24, 2026"',
     f'alt="Highlands Chamber of Commerce Community News, {ISSUE_LONG}"')
INTRO = ("*|IF:FNAME|*Hi *|FNAME|*,*|ELSE:|*Hi there,*|END:IF|* Happy New Year’s Eve from all of us at the Chamber! "
         "Tonight you can skate until 1am at Founders Park, hear live music before a midnight champagne toast in the "
         "Hummingbird Lounge, or book a prix fixe dinner around town. Start 2027 tomorrow with an oyster roast at "
         "Highlander Mountain House or 70s and 80s hits from Bascom Cootie, then catch Honeyjoon at the PAC on Sunday. "
         "Later this month, the Land Trust has free winter hikes and art workshops and Walhalla PAC has a full "
         "calendar of&nbsp;concerts.")
out = re.sub(r"(<p style=\"margin:0;font-family:Georgia,serif;font-size:18px;color:#2e5940;line-height:29px;\">)\*\|IF:FNAME\|\*.*?(</p>)",
             lambda m: m.group(1) + INTRO + m.group(2), out, count=1, flags=re.S)
assert "Happy New Year’s Eve from all" in out


# --- Ongoing: drop notes that are out of date after Christmas week
sub1("\n<br>Extended hours Christmas week; closed <span style=\"white-space:nowrap;\">Christmas&nbsp;Day</span>", "")
sub1("<br>Thursdays&nbsp;|&nbsp;10am<br>No class December&nbsp;24.", "<br>Thursdays&nbsp;|&nbsp;10am")
sub1("<br>Saturdays&nbsp;|&nbsp;9:30am<br>No class December&nbsp;26.", "<br>Saturdays&nbsp;|&nbsp;9:30am")
sub1("<br>Thursdays&nbsp;|&nbsp;10:40-11am<br>The library is closed <span style=\"white-space:nowrap;\">December&nbsp;24-27.</span>",
     "<br>Thursdays&nbsp;|&nbsp;10:40-11am")


def drop_item(org, name_html):
    """Remove one activity <p> from an Ongoing listing."""
    global out
    s = out.index(f"<!-- START RECURRING LISTING: {org} -->")
    e = out.index(f"<!-- END RECURRING LISTING: {org} -->")
    seg = out[s:e]
    pat = re.compile(r'<p style="margin:0 0 6px;[^"]*">\n<!-- EDIT: Activity name;[^\n]*\n<strong[^>]*>%s</strong>\n.*?</p>\n'
                     % re.escape(name_html), re.S)
    seg2, k = pat.subn("", seg, count=1)
    assert k == 1, (org, name_html)
    out = out[:s] + seg2 + out[e:]


drop_item("The Bascom", "Holiday&nbsp;Market")
drop_item("Trailborn Highlands", "Supper&nbsp;Club&nbsp;Sundays")

# --- merch banner and plain-text promo, as in the Dec 24 build
_old_promo = ('        "JUST LANDED: New Highlands merch, available online and in store.",\n'
              '        "Shop now: https://highlands-chamber-of-commerce.square.site/", "",\n')
assert _old_promo in _text_and_links
_text_and_links = _text_and_links.replace(_old_promo, "").replace(
    'txt += [rule, "ONGOING EVENTS", rule, ""]',
    'txt += ["HIGHLANDS MERCH: Highlands merch for cold mountain days, online and in store.", '
    '"Shop now: https://highlands-chamber-of-commerce.square.site/", "", rule, "ONGOING EVENTS", rule, ""]')

assert "Swingin" not in out and "Back-N-Black" not in out and "Commotion" not in out
for bad in ("Christmas&nbsp;Day", "December&nbsp;24", "December&nbsp;26", "Holiday&nbsp;Market", "Supper&nbsp;Club"):
    assert bad not in out, bad

# images from this issue's folder must exist locally; tag them with a hash of their bytes (cache-busting)
for m in re.finditer(r'src="https://visithighlandsnc\.github\.io/newsletter-assets/(\d{4}-\d\d-\d\d/[^"?]+)', out):
    assert os.path.exists(f"{ROOT}/{m.group(1)}"), m.group(1)


def _bust(m):
    rel = m.group(1)
    h8 = hashlib.md5(open(f"{ROOT}/{rel}", "rb").read()).hexdigest()[:8]
    return f'src="https://visithighlandsnc.github.io/newsletter-assets/{rel}?v={h8}"'


out, _nb = re.subn(r'src="https://visithighlandsnc\.github\.io/newsletter-assets/(2026-12-31/[^"?]+)"', _bust, out)
print("cache-busted", _nb)
# Dec 28: Madison's new header (Downtown Highlands after a Big Snow) comes from Canva design DAHfCrMWOBM and
# replaces 2026-12-31/header-clay.png when she uploads the folder, so its URL carries no hash of the old file.
out, _k = re.subn(r'(src="https://visithighlandsnc\.github\.io/newsletter-assets/2026-12-31/header-clay\.png)\?v=[0-9a-f]+"',
                  r'\1"', out)
assert _k == 1
os.makedirs(f"{ROOT}/issues/{ISSUE}", exist_ok=True)
open(f"{ROOT}/issues/{ISSUE}/newsletter.html", "w", encoding="utf-8").write(out)
open(f"{ROOT}/preview/{ISSUE}.html", "w", encoding="utf-8").write(out)

H = T.H
BeautifulSoup = T.BeautifulSoup
exec(compile(_text_and_links, "build_2026_12_10.py", "exec"), globals())
