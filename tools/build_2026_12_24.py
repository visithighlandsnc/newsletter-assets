"""Build the Dec 24, 2026 community newsletter from the Dec 17 issue.

This Week (Dec 24-30) is the Christmas cards carried from last week's Upcoming. Upcoming (Dec 31-Jan 24)
keeps last week's New Year's and January cards with Madison's Dec 21 decisions: Naturalist Hike on Friday,
Jan 8; Balsam Range on Saturday, Jan 16 (Walhalla's site); The Swingin' Medallions and Back-N-Black dropped
(gone from Walhalla's site). Four new cards from the CRM export: Botanical Drawing, The Bellamy Brothers,
Wild New Beginnings and Gene Watson. Church service times go in a separate social post, not here.
Writes issues/2026-12-24/ (HTML, plain text, link list) and preview/2026-12-24.html.
"""
import re, os, sys, types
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

ISSUE = "2026-12-24"
ISSUE_LONG = "Thursday, December 24, 2026"
GH = "https://visithighlandsnc.github.io/newsletter-assets"
ASSETS = f"{GH}/{ISSUE}"
T.ASSETS = ASSETS
keep, esc, set_p, set_comment = T.keep, T.esc, T.set_p, T.set_comment

last = open(f"{ROOT}/issues/2026-12-17/newsletter.html", encoding="utf-8").read()
B = T.blocks(last)
assert len(B) == 40, len(B)


def photo(name):
    w, h = Image.open(f"{ROOT}/{ISSUE}/{name}").size
    return (f"{ASSETS}/{name}", w, h)


def card(title, host, date, place, desc, url, btn, title_img, photo_name):
    h = Image.open(f"{ROOT}/{ISSUE}/{title_img}").size[1] // 2
    return T.card(title, host, date, place, desc, url, btn, photo(photo_name), title_img, title_h=h)


def href_all(block, url):
    return re.sub(r'<a href="[^"]+"', f'<a href="{url}"', block)


# --- carried-over cards that change
naturalist = set_comment(set_p(B[35], "Date and time", "Friday, January 8 | 1:30-4:30pm"),
                         "Naturalist Hike / Friday, January 8 | 1:30-4:30pm")
balsam = set_comment(set_p(B[36], "Date and time", "Saturday, January 16 | 7:30-9:30pm"),
                     "Balsam Range: American Acoustic Bluegrass / Saturday, January 16 | 7:30-9:30pm")
RESY_HMH = "https://resy.com/cities/highlands-nc/venues/highlander-mountain-house-and-the-ruffed-grouse-tavern"
oysters = set_p(B[31], "Event description", "Start 2027 on the patio at Highlander Mountain House with "
                "all-you-can-shuck oysters, a first beer from Munkle Brewing and live bluegrass from Flat Bridge "
                "String Band. Tickets are on Resy.")
oysters = href_all(oysters, RESY_HMH).replace(">Details</a>", ">Tickets</a>")
oysters = oysters.replace(f"{GH}/2026-12-17/tr-title-oysters.png", f"{ASSETS}/tr-title-oysters.png")
oysters = oysters.replace('alt="New Year’s Day Oyster Roast"', 'alt="New Year’s Day Oyster Roast &amp; Bluegrass"')
assert f'height="72" src="{ASSETS}/tr-title-oysters.png"' in oysters  # new strip is also two lines (144px)
oysters = set_comment(oysters, "New Year’s Day Oyster Roast & Bluegrass / Friday, January 1 | 3pm")
concert = href_all(B[32], "https://www.daviswines.com/orderwine/p/newyearsdayconcert")

# --- new cards (CRM export, Dec 21); copy written for this issue
LT = "Highlands-Cashiers Land Trust"
WPAC = "Walhalla Performing Arts Center"
WPAC_PLACE = "Walhalla Performing Arts Center | 101 N. E. Broad St, Walhalla, SC"
botanical = card("Botanical Drawing with Dayna Walton", LT, "Wednesday, January 20 | 1:30-4:30pm",
                 "Peggy Crosby Center | Highlands",
                 "Learn botanical illustration with local artist and botanical clothing printer Dayna Walton at the "
                 "Peggy Crosby Center. No experience needed, and beginners are welcome. Free with RSVP.",
                 "https://docs.google.com/forms/d/e/1FAIpQLScE5zJFhjuj2xCD0WO0IxW0maZzYs_lAsAI6DwkIaiG0FMGpA/viewform",
                 "RSVP", "tr-title-botanical.png", "photo-botanical.jpg")
bellamy = card("The Bellamy Brothers: The Love Still Flows", WPAC, "Friday, January 22 | 7:30-9:30pm", WPAC_PLACE,
               "Hear Howard and David Bellamy on their Love Still Flows tour. The Florida brothers started on the pop "
               "charts in the ’70s, moved to country in the ’80s and paved the way for duos like Brooks & Dunn.",
               "https://ci.ovationtix.com/36289/production/1265705?performanceId=11766747", "Tickets",
               "tr-title-bellamy.png", "photo-bellamy.jpg")
wildnew = card("Wild New Beginnings", LT, "Saturday, January 23 | 1:30-4:30pm", "Trout Creek Preserve | Details with RSVP",
               "Welcome the new year at an intention setting ceremony in nature, with a campfire and warm tea, led by "
               "Kayla Watson and Topher Stephens. Free with RSVP to the Land Trust.",
               "https://docs.google.com/forms/d/e/1FAIpQLSfkGo49lGgim30drVDaCS88pRXF_CwhhbI9Em6xZSNElpVa9A/viewform",
               "RSVP", "tr-title-wildnew.png", "photo-wildnew.jpg")
watson = card("Gene Watson: Country Legend Weekend", WPAC, "Saturday, January 23 | 7:30-9:30pm", WPAC_PLACE,
              "Hear Gene Watson, known as The Singer’s Singer, with The Farewell Party Band. Watson has kept "
              "traditional country music going strong since his Capitol Records debut in 1975.",
              "https://ci.ovationtix.com/36289/production/1265706?performanceId=11766756", "Tickets",
              "tr-title-watson.png", "photo-watson.jpg")

THIS_WEEK = [B[20], B[21],                 # Thu 24: FPC Christmas Eve, Lee Ladensack
             B[22], B[23]]                 # Fri 25: Madison's, Hummingbird
# B[24] Christmas Day at Highlander Mountain House moved to the Holiday Hours list (Madison, Dec 22)
UPCOMING = [B[25], B[26], B[27], B[28], B[29], B[30],   # Thu 31: skate, Stubborn Bull, Hummingbird, Highlander, Buddha, Trailborn
            oysters, concert,                            # Fri Jan 1
            B[33], B[34],                                # We Love Locals, Honeyjoon (Sun 3)
            naturalist, B[37], B[38], balsam,            # Jan 8, 13, 14, 16
            botanical, bellamy, wildnew, watson]         # Jan 20, 22, 23, 23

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
end_m = list(re.finditer(r"<!-- END EVENT 40: .*? -->\n\n" + re.escape(DIVIDER), last))[0]
out = last[:start] + body + last[end_m.end():]


def sub1(old, new):
    global out
    assert out.count(old) == 1, (out.count(old), old[:90])
    out = out.replace(old, new)


sub1("This edition is the Thursday, December 17, 2026 issue.", f"This edition is the {ISSUE_LONG} issue.")
sub1("Events run December 17 through January 17.", "Events run December 24 through January 24.")
sub1("<title>Community News | December 17, 2026 | Visit Highlands</title>",
     "<title>Community News | December 24, 2026 | Visit Highlands</title>")
PREVIEW = ("Merry Christmas Eve! Christmas services and dinners, New Year’s Eve plans and January events "
           "in Highlands.")
out = re.sub(r'(color:#e8e2cf;">)Christmas week in Highlands.*?(</div>)', lambda m: m.group(1) + esc(PREVIEW) + m.group(2),
             out, count=1)
assert esc(PREVIEW) in out
sub1(f"{GH}/2026-12-17/header-clay.png", f"{ASSETS}/header-clay.png")
sub1('alt="Highlands Chamber of Commerce Community News, Thursday, December 17, 2026"',
     f'alt="Highlands Chamber of Commerce Community News, {ISSUE_LONG}"')
INTRO = ("*|IF:FNAME|*Hi *|FNAME|*,*|ELSE:|*Hi there,*|END:IF|* Merry Christmas Eve from all of us at the Chamber! "
         "Tonight you can catch a harp prelude and Christmas Eve service on Main Street or live music by the fire at "
         "the Hummingbird Lounge. Next week, ring in 2027 with prix fixe dinners and a late skate at Founders Park, "
         "then start the new year with an oyster roast and a Bascom Cootie concert on New Year’s&nbsp;Day.")
out = re.sub(r"(<p style=\"margin:0;font-family:Georgia,serif;font-size:18px;color:#2e5940;line-height:29px;\">)\*\|IF:FNAME\|\*.*?(</p>)",
             lambda m: m.group(1) + INTRO + m.group(2), out, count=1, flags=re.S)
assert "Merry Christmas Eve from all" in out


# --- Ongoing
def item(name, when, note=""):
    nb = f"<br>{keep(note)}" if note else ""
    return ('<p style="margin:0 0 6px;font-family:Georgia,serif;font-size:16px;color:#2e5940;line-height:25px;">\n'
            '<!-- EDIT: Activity name; schedule and any notes follow the closing strong tag. -->\n'
            f'<strong style="font-family:Arial,sans-serif;font-size:16px;font-weight:bold;">{"&nbsp;".join(esc(name).split())}</strong>\n'
            f'<br>{keep(when)}{nb}\n</p>\n')


def listing(org, items, url):
    more = ('<!-- EDIT: More info destination in href -->\n'
            f'<a href="{T.H.escape(url, quote=True)}" style="font-family:Arial,sans-serif;font-size:12px;color:#2e5940;'
            'text-decoration:underline;">More info</a>\n') if url else ""
    return (f'<!-- START RECURRING LISTING: {org} -->\n<tr>\n<td style="padding:16px 0;text-align:center;">\n'
            '<!-- EDIT: Organizer name -->\n'
            '<p style="margin:0 0 8px;font-family:Arial,sans-serif;font-size:12px;letter-spacing:2px;'
            f'text-transform:uppercase;color:#826638;line-height:16px;">{keep(org)}</p>\n'
            + "".join(item(*i) for i in items) + more +
            f'</td>\n</tr>\n<!-- END RECURRING LISTING: {org} -->')


def replace_listing(org, new):
    global out
    pat = re.compile(r"<!-- START RECURRING LISTING: %s -->.*?<!-- END RECURRING LISTING: %s -->"
                     % (re.escape(org), re.escape(org)), re.S)
    assert pat.search(out), org
    out = pat.sub(lambda m: new, out, count=1)


replace_listing("Highlander Mountain House", listing("Highlander Mountain House", [
    ("Blues Night with Scott Low", "Thursdays | 6-9pm"),
    ("Live Music on the Patio with Zorki", "Saturdays | 1-3pm"),
    ("Bluegrass Brunch", "Sundays | Music 11am-1pm"),
], "https://www.highlandermountainhouse.com/"))
replace_listing("Mountain Findings Thrift Store", listing("Mountain Findings Thrift Store", [
    ("Winter Hours", "January 8-9 & 22-23 | 10am-1pm"),
], "https://www.facebook.com/people/Mountain-Findings-of-Highlands/100063636247991/"))
replace_listing("Hudson Library", listing("Hudson Library", [
    ("Tech Time", "January 13 & 27 | 1-3pm", "One-on-one help with personal digital devices."),
    ("Kids Zone", "Thursdays | 3:30pm", "Activities designed for grades K–5."),
    ("Family Storytime", "Thursdays | 10:40-11am", "The library is closed December 24-27."),
], "https://www.fontanalib.org/calendar.aspx?CID=25&showPastEvents=false"))
replace_listing("Trailborn Highlands", listing("Trailborn Highlands", [
    ("Nordic Spa", "Daily | 10am-7pm"),
    ("Lil Sprouts", "Daily | 11am-2pm"),
    ("Carolina Concert Series", "Thursdays | 6-9pm"),
    ("Paint by Numbers and Sip", "Saturdays | 12pm"),
    ("Supper Club Sundays", "Sunday, December 27 | 4-6pm", "Live music with David Crisp."),
    ("Tea and Tarot", "Mondays, Thursdays & Saturdays", "A 30-minute private reading with tea. Book ahead."),
], "https://www.trailborn.com/highlands/experiences/"))

# Literacy & Learning Center: GED runs 5:30-7:30pm; ESL meets Tuesdays and Thursdays (center's site)
sub1("<br>Mondays&nbsp;|&nbsp;5:30-6:30pm</span>", "<br>Mondays&nbsp;|&nbsp;5:30-7:30pm</span>")
sub1('Clases semanales&nbsp;gratuitas<br>Tuesdays / Los <span style="white-space:nowrap;">martes&nbsp;|&nbsp;6-7pm</span>',
     'Clases semanales&nbsp;gratuitas<br>Tuesdays &amp; Thursdays / Los martes y <span style="white-space:nowrap;">'
     'jueves&nbsp;|&nbsp;6-7pm</span>')
# Greenway: December 19 has passed
sub1("<br>December 19 and January 16. Meet at the Recreation Park;",
     "<br>Next: January 16. Meet at the Recreation Park;")
# Yoga Highlands: no classes Dec 24 & 26 (studio calendar)
ym = re.search(r'(<!-- START RECURRING LISTING: Yoga Highlands -->.*?Slow&nbsp;Flow&nbsp;Yoga</strong>\n.*?)(\n</p>)', out, re.S)
out = out[:ym.end(1)] + "<br>No class December&nbsp;24." + out[ym.end(1):]
ym = re.search(r'(<!-- START RECURRING LISTING: Yoga Highlands -->.*?Align&nbsp;\+&nbsp;Flow</strong>\n.*?)(\n</p>)', out, re.S)
out = out[:ym.end(1)] + "<br>No class December&nbsp;26." + out[ym.end(1):]
# --- Holiday Hours section (Madison, Dec 22): places that are simply open or closed, not holding an event.
# Source: The Laurel, "Who's Serving Christmas and New Year's" (Nov 30, 2026), Chamber members only;
# Bryson's from its own site; Hudson Library and Highlander as already confirmed for this issue.
HOLIDAY = [
    ("4118 Kitchen & Bar", [("Christmas Eve & Christmas Day", "Closed"), ("New Year’s Eve", "Open")]),
    ("Bryson’s Food Store", [("Christmas Day", "Closed")]),
    ("Four65 Woodfire Bistro & Bar", [("Christmas Day", "Closed"), ("New Year’s Eve", "Food until 9pm, drinks until 10pm")]),
    ("Highlander Mountain House", [("Christmas Day", "1-6pm",
        "Regular menu plus holiday features, and a free Christmas Day pint in the pub. Reserve on Resy.")]),
    ("Highlands Burrito", [("Christmas Day", "Closed"), ("New Year’s Eve", "11am-3pm")]),
    ("Highlands Dive", [("Christmas Day", "Closed"), ("New Year’s Eve", "Open")]),
    ("Highlands Smokehouse", [("Christmas Day", "Closed"), ("New Year’s Eve", "Regular hours")]),
    ("Highlands Supper Club", [("Christmas Day", "4-8pm"), ("New Year’s Eve", "5-9pm")]),
    ("Hudson Library", [("December 24-27", "Closed")]),
    ("Oak Steakhouse at Skyline Lodge", [("Christmas Eve & Christmas Day", "4-8pm"),
                                         ("New Year’s Eve", "Bar from 4pm, dinner 5-9pm")]),
    ("One Wicker Cheese Co.", [("Christmas Day", "Closed"), ("New Year’s Eve", "Open until 5pm")]),
    ("The Spa at Old Edwards Inn", [("New Year’s Eve", "9am-4pm")]),
    ("The Stubborn Bull & The Stubborn Buddha", [("Christmas Eve", "5-8:30pm"), ("Christmas Day", "Closed")]),
    ("The Ugly Dog Public House", [("Christmas Day", "Closed"), ("New Year’s Eve", "Open")]),
    ("Whole Life Market", [("Christmas Day", "Closed"), ("New Year’s Eve", "10am-5pm")]),
]
HOLIDAY_INTRO = "Christmas and New Year’s hours for Chamber members, as posted. Call ahead to confirm."
_small = re.search(r"<tr>\n<!-- DIVIDER: short line between Ongoing listings -->.*?</tr>\n", out, re.S).group(0)
_hl = [listing(org, items, None).replace("RECURRING LISTING", "HOLIDAY LISTING") for org, items in HOLIDAY]
_hsec = ('<!-- SECTION: HOLIDAY HOURS -->\n<!-- EDIT: Section heading graphic URL in src; heading wording in alt -->\n'
         '<tr>\n<td align="center" style="padding:0;">\n'
         f'<img alt="Holiday HOURS" height="35" src="{ASSETS}/tr-heading-holiday.png" style="display:block;width:100%;'
         'max-width:600px;height:auto;border:0;font-family:Arial,sans-serif;font-size:24px;letter-spacing:3px;color:#a89b2a;" width="600">\n'
         '</td>\n</tr>\n<tr>\n<td style="padding:22px 0 28px;">\n'
         '<table align="center" cellpadding="0" cellspacing="0" width="76%"><tr><td style="border-top:1px solid #9fae9c;'
         'font-size:0;line-height:0;height:1px;"></td></tr></table>\n</td>\n</tr>\n'
         '<tr>\n<td class="px" style="padding:0 48px 24px;">\n'
         '<!-- EDIT: Holiday Hours intro -->\n'
         f'<p style="margin:0 0 8px;font-family:Georgia,serif;font-size:16px;color:#2e5940;line-height:25px;text-align:center;">{keep(HOLIDAY_INTRO)}</p>\n'
         '<table cellpadding="0" cellspacing="0" width="100%">\n\n'
         + ("\n" + _small + "\n").join(_hl) +
         '\n\n</table>\n</td>\n</tr>\n\n' + DIVIDER + '\n\n')
# Madison, Dec 22: holiday hours are going on a website landing page instead, so the section stays out
# of the email. The HOLIDAY list above is kept as the source for that page.
INCLUDE_HOLIDAY = False
if INCLUDE_HOLIDAY:
    _oi = out.index("<!-- MERCHANDISE PROMOTION")
    out = out[:_oi] + _hsec + out[_oi:]
# Highlander: full name in the New Year's Eve title too (Madison, Dec 22)
out = out.replace(f"{GH}/2026-12-17/tr-title-hmhnye.png", f"{ASSETS}/tr-title-hmhnye.png")
assert out.count("New Year’s Eve at Highlander") == 4, out.count("New Year’s Eve at Highlander")
out = out.replace("New Year’s Eve at Highlander", "New Year’s Eve at Highlander Mountain House")
# Spruce Interiors: Madison thinks Tuesday Tiles has ended (Dec 21), so drop the listing and its divider
_s = out.index("<!-- START RECURRING LISTING: Spruce Interiors -->")
_e = out.index("<!-- END RECURRING LISTING: Spruce Interiors -->") + len("<!-- END RECURRING LISTING: Spruce Interiors -->\n\n")
_d = out.rindex("<tr>\n<!-- DIVIDER: short line between Ongoing listings -->", 0, _s)
assert _s - _d < 600, _s - _d
out = out[:_d] + out[_e:]

# --- merch banner: winter version built in Canva (DAHed5L4HAo, "Winter Highlands Merch Banner"), Dec 22,
# replacing last week's Gift Highlands now that Christmas is past
sub1('<img alt="Gift Highlands: Highlands merch that makes the perfect Christmas gift." height="234" '
     f'src="{GH}/2026-12-17/banner-gift-highlands.jpg"',
     '<img alt="Winter Highlands: Highlands merch for cold mountain days, online and in store." height="233" '
     f'src="{ASSETS}/banner-winter-highlands.jpg"')
_old_promo = ('        "JUST LANDED: New Highlands merch, available online and in store.",\n'
              '        "Shop now: https://highlands-chamber-of-commerce.square.site/", "",\n')
assert _old_promo in _text_and_links
_text_and_links = _text_and_links.replace(_old_promo, "").replace(
    'txt += [rule, "ONGOING EVENTS", rule, ""]',
    'txt += ["WINTER HIGHLANDS: Highlands merch for cold mountain days, online and in store.", '
    '"Shop now: https://highlands-chamber-of-commerce.square.site/", "", rule, "ONGOING EVENTS", rule, ""]')

# plain text: Holiday Hours block before Ongoing
_hold = 'txt += ["WINTER HIGHLANDS:'
assert _text_and_links.count(_hold) == 1
if INCLUDE_HOLIDAY:
  _text_and_links = _text_and_links.replace(_hold, (
    'txt += [rule, "HOLIDAY HOURS", rule, "", HOLIDAY_INTRO, ""]\n'
    'for _org, _items in HOLIDAY:\n'
    '    txt.append(_org.upper())\n'
    '    for _it in _items:\n'
    '        txt.append(f"{_it[0]} | {_it[1]}")\n'
    '        if len(_it) > 2: txt.append("  " + _it[2])\n'
    '    txt.append("")\n'
    'txt += [rule, ""]\n') + _hold)

# --- every event photo the same size (Madison, Dec 21): 1050x600 crops made by standardize_photos_2026_12_24.py
sys.path.insert(0, HERE)
import standardize_photos_2026_12_24 as STD
# card 5 (Highlander Christmas Day) left the event list on Dec 22, so later cards shift up by one
STD_NAME = {i + 1: name for i, name in enumerate(nm for _, nm, _, _ in STD.SRC if nm != "std-05-hmhxmas.jpg")}


def std_photo(m):
    n = int(m.group(1))
    block = m.group(0)
    new_img = (f'<img alt="\\1" height="229" src="{ASSETS}/{STD_NAME[n]}" style="display:block;margin:0 auto;'
               'width:100%;max-width:400px;height:auto;border:0;" width="400">')
    block, k = re.subn(r'(<!-- EDIT: MAIN EVENT IMAGE[^>]*-->\n)<img alt="([^"]*)"[^>]*>',
                       lambda mm: mm.group(1) + new_img.replace("\\1", mm.group(2)), block, count=1)
    assert k == 1, n
    return block


out, _k = re.subn(r"<!-- START EVENT (\d+):.*?<!-- END EVENT \1:", std_photo, out, flags=re.S)
assert _k == 22, _k

assert "Swingin" not in out and "Back-N-Black" not in out
for m in re.finditer(r'src="https://visithighlandsnc\.github\.io/newsletter-assets/(\d{4}-\d\d-\d\d/[^"]+)"', out):
    assert os.path.exists(f"{ROOT}/{m.group(1)}"), m.group(1)

# Cache-busting (Dec 22): several photos were replaced under the same file name, and browsers and the
# GitHub Pages CDN kept showing the old ones. Tag every image from this issue's folder with a hash of its bytes.
import hashlib
def _bust(m):
    rel = m.group(1)
    h8 = hashlib.md5(open(f"{ROOT}/{rel}", "rb").read()).hexdigest()[:8]
    return f'src="https://visithighlandsnc.github.io/newsletter-assets/{rel}?v={h8}"'
out, _nb = re.subn(r'src="https://visithighlandsnc\.github\.io/newsletter-assets/(2026-12-24/[^"?]+)"', _bust, out)
print("cache-busted", _nb)
os.makedirs(f"{ROOT}/issues/{ISSUE}", exist_ok=True)
open(f"{ROOT}/issues/{ISSUE}/newsletter.html", "w", encoding="utf-8").write(out)
open(f"{ROOT}/preview/{ISSUE}.html", "w", encoding="utf-8").write(out)

H = T.H
BeautifulSoup = T.BeautifulSoup
exec(compile(_text_and_links, "build_2026_12_10.py", "exec"), globals())
