"""Build the Dec 3, 2026 community newsletter from the Nov 25 issue.

Reuses last week's event blocks (and the Jingle Brew block from Nov 19),
reorders them into This Week (Dec 3-9) and Upcoming (Dec 10-Jan 3), edits the
few that changed, adds four new cards, then writes the HTML, plain text and
link list into issues/2026-12-03/ and a preview into preview/.
"""
import re, html as H, os
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ISSUE = "2026-12-03"
ISSUE_LONG = "Thursday, December 3, 2026"
ASSETS = f"https://visithighlandsnc.github.io/newsletter-assets/{ISSUE}"

last = open(f"{ROOT}/issues/2026-11-25/newsletter.html", encoding="utf-8").read()
nov19 = open(f"{ROOT}/issues/2026-11-19/newsletter.html", encoding="utf-8").read()


def blocks(h):
    out = {}
    for m in re.finditer(r"<!-- START EVENT (\d+): (.*?) -->.*?<!-- END EVENT \1: .*? -->", h, re.S):
        out[int(m.group(1))] = m.group(0)
    return out


B = blocks(last)
jingle = [b for b in blocks(nov19).values() if "START EVENT" in b and ": Jingle Brew /" in b.split("\n")[0]][0]


def esc(t):
    return H.escape(t, quote=False).replace("'", "’")


def keep(t):
    toks = esc(t).split(" ")
    real = [i for i, w in enumerate(toks) if w not in ("|", "&amp;")]
    if len(real) < 3:
        return "&nbsp;".join(toks)
    n = 3 if len(toks[real[-1]]) + len(toks[real[-2]]) < 12 and len(real) > 3 else 2
    cut = real[-n]
    return (" ".join(toks[:cut]) + ' <span style="white-space:nowrap;">'
            + "&nbsp;".join(toks[cut:]) + "</span>")


def set_p(block, marker, text, plain_header=None):
    """Replace the inner text of the <p> right after an EDIT marker comment."""
    pat = re.compile(r"(<!-- EDIT: %s[^>]*-->\n<p[^>]*>)(.*?)(</p>)" % re.escape(marker), re.S)
    assert pat.search(block), marker
    block = pat.sub(lambda m: m.group(1) + keep(text) + m.group(3), block, count=1)
    return block


def set_comment(block, label):
    first = block.split("\n", 1)[0]
    n = re.match(r"<!-- START EVENT (\d+):", first).group(1)
    block = re.sub(r"<!-- START EVENT \d+: .*? -->", f"<!-- START EVENT {n}: {label} -->", block, count=1)
    block = re.sub(r"<!-- END EVENT \d+: .*? -->", f"<!-- END EVENT {n}: {label} -->", block, count=1)
    return block


def card(title, host, date, place, desc, url, btn, photo, title_img, title_h=28):
    """New card in the same markup as the template. photo = (src, w, h) or None."""
    alt = H.escape(title, quote=True)
    url = H.escape(url, quote=True)
    if photo:
        src, w, h = photo
        disp = 400 if w / h >= 1.25 else 360
        img = f'''<!-- EDIT: Image click destination in href. Match the button destination below. -->
<a href="{url}" style="display:block;">
<!-- EDIT: MAIN EVENT IMAGE OR FLYER: edit src URL and alt description. Width is 400 for landscape images, 360 for square or portrait. -->
<img alt="{alt}" height="{round(disp * h / w)}" src="{src}" style="display:block;margin:0 auto;width:100%;max-width:{disp}px;height:auto;border:0;" width="{disp}">
</a>
'''
    else:
        img = ""
    return f'''<!-- START EVENT 0: {title} / {date} -->
<tr>
<td align="center" class="px" style="padding:0 64px;text-align:center;">
<!-- EDIT: Organizer / presenter name -->
<p style="font:12px/18px Arial,sans-serif;letter-spacing:2px;text-transform:uppercase;color:#826638;margin:0 0 14px;">{keep(host)}</p>
{img}</td>
</tr>
<tr>
<td align="center" style="padding:0;text-align:center;">
<!-- EDIT: EVENT TITLE GRAPHIC: edit src and alt. Made in Canva, hosted at visithighlandsnc.github.io/newsletter-assets -->
<img alt="{alt}" height="{title_h}" src="{ASSETS}/{title_img}" style="display:block;margin:16px auto 0;width:100%;max-width:400px;height:auto;border:0;font-family:Georgia,serif;font-size:22px;font-style:italic;color:#826638;" width="400">
</td>
</tr>
<tr>
<td align="center" class="px" style="padding:0 64px;text-align:center;">
<!-- EDIT: Date and time -->
<p style="font:bold 13px/20px Arial,sans-serif;letter-spacing:1.5px;text-transform:uppercase;color:#826638;margin:0 0 2px;">{keep(date)}</p>
<!-- EDIT: Venue and address -->
<p style="font:12px/18px Arial,sans-serif;letter-spacing:1px;text-transform:uppercase;color:#826638;margin:0 0 14px;">{keep(place)}</p>
<!-- EDIT: Event description. Georgia 16px with 25px line spacing. -->
<p style="font:16px/25px Georgia,serif;color:#2e5940;margin:0 0 18px;">{keep(desc)}</p>
<table align="center" cellpadding="0" cellspacing="0" style="margin:0 auto;">
<tr>
<td style="border:1px solid #2e5940;">
<!-- EDIT: Button destination in href; button label is the text before </a>. -->
<a href="{url}" style="text-decoration:none;display:block;padding:8px 20px;font:12px/18px Arial,sans-serif;letter-spacing:1.5px;text-transform:uppercase;color:#2e5940;">{esc(btn)}</a>
</td>
</tr>
</table>
</td>
</tr>
<!-- END EVENT 0: {title} / {date} -->'''


# --- edits to carried-over cards
jingle = set_p(jingle, "Date and time", "Fridays through December 18 | 5pm")
jingle = set_comment(jingle, "Jingle Brew / Fridays through December 18 | 5pm")
hearth = set_p(B[8], "Date and time", "Saturdays through December 19 | 10am")
hearth = set_comment(hearth, "Hearth & Hops Holiday Market / Saturdays through December 19 | 10am")
frozen = set_p(B[32], "Date and time", "December 11-12 | Fri 7pm, Sat 3pm & 7pm")
frozen = set_comment(frozen, "Frozen The Musical / December 11-12 | Fri 7pm, Sat 3pm & 7pm")


def swap(block, old, new, count=1):
    assert block.count(old) >= 1, old[:80]
    return block.replace(old, new) if count == 0 else block.replace(old, new, count)


# Madison's Dec 3 review fixes
# Jingle Brew: the Chamber event page says the event has passed; link to WC Brew & Wine instead
jingle = swap(jingle, "https://www.highlandschamber.org/event/jingle-brew-decking-halls-and-filling-glasses/3028/",
              "https://www.wcbrewandwine.com/", count=0)
# Holiday Crawl: drop "participating businesses will be announced soon"
B[19] = swap(B[19], ' Participating businesses will <span style="white-space:nowrap;">be&nbsp;announced&nbsp;soon.</span>', '')
B[19] = swap(B[19], 'and pick up a few gifts along the way.', 'and pick up a few gifts <span style="white-space:nowrap;">along&nbsp;the&nbsp;way.</span>')
# Holiday Tea: website price is $85
B[27] = swap(B[27], '<span style="white-space:nowrap;">$110&nbsp;per&nbsp;guest.</span>', '<span style="white-space:nowrap;">$85&nbsp;per&nbsp;guest.</span>')
# Frozen: Squarespace screenshot URL (with a hidden special space) doesn't display; use the copy hosted with the issue
frozen = re.sub(r'src="https://static1\.squarespace\.com/[^"]*Screenshot[^"]*"', f'src="{ASSETS}/photo-frozen.jpg"', frozen)
assert "photo-frozen.jpg" in frozen
# Holiday Tea: the flyer prints the old $110 price; use a crop without the price line
B[27] = re.sub(r'<img alt="([^"]*)" height="\d+" src="[^"]*photo-tea\.jpg" style="([^"]*)max-width:\d+px([^"]*)" width="\d+">',
               lambda m: f'<img alt="{m.group(1)}" height="240" src="{ASSETS}/photo-tea-noprice.jpg" style="{m.group(2)}max-width:400px{m.group(3)}" width="400">', B[27])
assert "photo-tea-noprice.jpg" in B[27]
# Sapphire Valley: link to the festival's event page, not the home page
B[35] = swap(B[35], 'href="https://sapphirevalleyresorts.com/"',
             'href="https://sapphirevalleyresorts.com/event/sapphire-valley-resort-holiday-festival-2/"', count=0)

# --- new cards
wreaths = card(
    "Wreaths Across America", "Friends of Wreaths Across America Highlands",
    "Saturday, December 19 | 12-1:30pm", "Highlands Community Building | 869 N 4th St",
    "Honor local veterans at the Wreaths Across America ceremony at the Community Building. "
    "Remembrance wreaths are laid on veterans’ graves right after, as each veteran’s name is read aloud. Free.",
    "https://www.wreathsacrossamerica.org/pages/42674/Overview/?relatedId=0", "Details",
    None, "title-wreaths-v2.png")
nye = card(
    "New Year’s Eve Skate", "Highlands Parks & Recreation",
    "Thursday, December 31 | 1pm-1am", "Kelsey-Hutchinson Founders Park | 411 Pine St",
    "Ring in 2027 on the ice at Kelsey-Hutchinson Founders Park, where the rink stays open until 1am "
    "on New Year’s Eve. Admission is $8 with or without skates.",
    "https://www.highlandschamber.org/things-to-do/outdoors/ice-skating/", "Learn More",
    (f"{ASSETS}/photo-iceskate.jpg", 800, 640), "title-nyeskate-v2.png")
NYD_PHOTO = PHOTO_SIZES = {}
try:
    from PIL import Image
    for k in ("nydconcert", "honeyjoon"):
        p = f"{ROOT}/{ISSUE}/photo-{k}.jpg"
        if os.path.exists(p):
            PHOTO_SIZES[k] = Image.open(p).size
except ImportError:
    pass


def photo(k):
    if k in PHOTO_SIZES:
        w, h = PHOTO_SIZES[k]
        return (f"{ASSETS}/photo-{k}.jpg", w, h)
    return None


nyd = card(
    "New Year’s Day Concert", "High Country Wine & Provisions",
    "Friday, January 1 | 5-7pm", "High Country Wine & Provisions | 621 Franklin Rd",
    "Start 2027 with 70s and 80s hits from local tribute band Bascom Cootie at High Country Wine & Provisions. "
    "Tickets are $25 per person.",
    "https://www.highcountrywineprovisions.com/highlands-events", "Tickets",
    photo("nydconcert"), "title-nydconcert-v2.png")
honey = card(
    "HCFF Prelude #2: Honeyjoon", "Highlands-Cashiers Film Festival",
    "Sunday, January 3 | 4pm", "Highlands Performing Arts Center | 507 Chestnut St",
    "Watch Honeyjoon, the dark comedy that won Best Narrative at the 2026 festival, as the "
    "Highlands-Cashiers Film Festival’s Prelude series continues at the PAC. Tickets are $20 plus fees.",
    "https://www.highlandsperformingarts.com/events-tickets/hcff-prelude-2-honeyjoon", "Tickets",
    photo("honeyjoon"), "title-honeyjoon-v2.png")

THIS_WEEK = [B[13], B[14], B[15], jingle, B[16], B[17], B[18], hearth, B[19], B[20], B[21],
             B[22], B[23], B[24], B[25], B[26], B[27], B[28], B[29]]
UPCOMING = [B[30], B[31], frozen] + [B[n] for n in range(33, 48)] + [wreaths, B[48], B[49], nye, nyd, honey]

DIVIDER = ('<tr>\n<!-- DIVIDER: Horizontal line and spacing between content blocks -->\n'
           '<td style="padding:18px 0;">\n<table align="center" cellpadding="0" cellspacing="0" width="76%">'
           '<tr><td style="border-top:1px solid #9fae9c;font-size:0;line-height:0;height:1px;"></td></tr></table>\n'
           '</td>\n</tr>\n')

up_head = re.search(r"<!-- SECTION: UPCOMING EVENTS -->.*?</tr>\n<tr>\n<td style=\"padding:22px 0 28px;\">.*?</tr>\n", last, re.S).group(0)

n = 1  # Leadership reminder is event 1
parts = []


def renumber(b):
    global n
    n += 1
    return re.sub(r"<!-- (START|END) EVENT \d+:", lambda m: f"<!-- {m.group(1)} EVENT {n}:", b)


for b in THIS_WEEK:
    parts.append(renumber(b) + "\n\n" + DIVIDER)
parts.append(up_head)
for b in UPCOMING:
    parts.append(renumber(b) + "\n\n" + DIVIDER)
body = "\n".join(parts)

start = last.index("<!-- START EVENT 2:")
end_m = list(re.finditer(r"<!-- END EVENT 49: .*? -->\n\n" + re.escape(DIVIDER), last))[0]
out = last[:start] + body + last[end_m.end():]

# --- top of file, title, preview, header, intro
out = out.replace("This edition is the Wednesday, November 25, 2026 issue (Thanksgiving week).",
                  "This edition is the Thursday, December 3, 2026 issue.")
out = out.replace("Events run November 25 through December 25.", "Events run December 3 through January 3.")
out = out.replace("<title>Community News | November 25, 2026 | Visit Highlands</title>",
                  "<title>Community News | December 3, 2026 | Visit Highlands</title>")
PREVIEW = "Christmas parade weekend in Highlands: the menorah lighting, Saturday’s parade, holiday markets and more."
out = re.sub(r'(color:#e8e2cf;">)Thanksgiving weekend.*?(</div>)', lambda m: m.group(1) + H.escape(PREVIEW, quote=False) + m.group(2), out, count=1)
out = out.replace('alt="Highlands Chamber of Commerce Community News, Wednesday, November 25, 2026" height="394" '
                  'src="https://visithighlandsnc.github.io/newsletter-assets/2026-11-25/header-v7.png"',
                  f'alt="Highlands Chamber of Commerce Community News, {ISSUE_LONG}" height="394" src="{ASSETS}/header-v5.png"')
INTRO = ("*|IF:FNAME|*Hi *|FNAME|*,*|ELSE:|*Hi there,*|END:IF|* it’s Christmas parade weekend in Highlands! "
         "On Friday, everyone is welcome to Light The Menorahs, 5pm at the Highlands Community Building. "
         "Saturday morning, find a spot on Main Street for the parade at 10am, then warm up with hot chocolate at "
         "The Bascom’s Holiday Market reception or sing carols at First Presbyterian. On Sunday, catch Papertown "
         "at the PAC to open the Film Festival’s Prelude series. Here’s everything happening&nbsp;this&nbsp;week.")
out = re.sub(r"(<p style=\"margin:0;font-family:Georgia,serif;font-size:18px;color:#2e5940;line-height:29px;\">)\*\|IF:FNAME\|\*.*?(</p>)",
             lambda m: m.group(1) + INTRO + m.group(2), out, count=1, flags=re.S)

# header PNG has a transparent bottom wave; the img background must match the cream page, not green
out = out.replace('height:auto;border:0;background:#2e5940;font-family:Arial,sans-serif;font-size:18px;color:#f2edde;',
                  'height:auto;border:0;background:#f2edde;font-family:Arial,sans-serif;font-size:18px;color:#2e5940;', 1)

# --- Ongoing changes
def sub1(old, new):
    global out
    assert out.count(old) == 1, old[:80]
    out = out.replace(old, new)

sub1('<span style="white-space:nowrap;"><br>Sundays&nbsp;|&nbsp;1-5pm</span>\n</p>',
     '<span style="white-space:nowrap;"><br>Sundays&nbsp;|&nbsp;1-5pm</span>\n'
     '<br>Extended hours Christmas week; closed <span style="white-space:nowrap;">Christmas&nbsp;Day</span>\n</p>')
sub1('<br>Mondays through <span style="white-space:nowrap;">Saturdays&nbsp;|&nbsp;10am-5pm</span>',
     '<br>Tuesdays through <span style="white-space:nowrap;">Saturdays&nbsp;|&nbsp;10am-5pm</span>'
     '<br>Through <span style="white-space:nowrap;">December&nbsp;26</span>')
sub1('<br>Sundays | Music&nbsp;10:30am-1pm', '<br>Sundays | Music&nbsp;11am-1pm')
sub1('<br>November 28 &amp; <span style="white-space:nowrap;">29&nbsp;|&nbsp;10am-1pm</span>\n', '')
sub1('Second &amp; fourth <span style="white-space:nowrap;">Wednesdays&nbsp;|&nbsp;1-3pm</span>',
     '<span style="white-space:nowrap;">Wednesdays&nbsp;|&nbsp;10-11am</span>')
# Ice rink: the Town page returns an error; use the Chamber's ice skating page
sub1('<a href="https://www.highlandsnc.org/highlands-parks-and-recreation-department/page/ice-rink"',
     '<a href="https://www.highlandschamber.org/things-to-do/outdoors/ice-skating/"')
# Unfurl had no More info link
sub1('<span style="white-space:nowrap;"><br>Sunday-Friday&nbsp;|&nbsp;9am</span>\n</p>\n',
     '<span style="white-space:nowrap;"><br>Sunday-Friday&nbsp;|&nbsp;9am</span>\n</p>\n'
     '<!-- EDIT: More info destination in href -->\n'
     '<a href="https://unfurlwellnessspa.com/" style="font-family:Arial,sans-serif;font-size:12px;color:#2e5940;text-decoration:underline;">More info</a>\n')

os.makedirs(f"{ROOT}/issues/{ISSUE}", exist_ok=True)
os.makedirs(f"{ROOT}/preview", exist_ok=True)
open(f"{ROOT}/issues/{ISSUE}/newsletter.html", "w", encoding="utf-8").write(out)
open(f"{ROOT}/preview/{ISSUE}.html", "w", encoding="utf-8").write(out)

# --- plain text and link list from the finished HTML
soup = BeautifulSoup(out, "html.parser")


def clean(t):
    return re.sub(r"\s+", " ", t.replace("\xa0", " ")).strip()


def event_txt(block_html):
    s = BeautifulSoup(block_html, "html.parser")
    ps = [clean(p.get_text()) for p in s.find_all("p")]
    imgs = s.find_all("img")
    title = clean(imgs[-1]["alt"]) if imgs else ""
    a = s.find_all("a")
    btn = a[-1] if a else None
    lines = [title.upper()] + ps[:-1] + ["", ps[-1]] if ps else [title.upper()]
    if btn:
        lines.append(f"{clean(btn.get_text())}: {btn['href']}")
    return "\n".join(lines) + "\n\n", title, (btn["href"] if btn else "")


evs = list(re.finditer(r"<!-- START EVENT (\d+): (.*?) -->.*?<!-- END EVENT \1: .*? -->", out, re.S))
up_at = out.index("<!-- SECTION: UPCOMING EVENTS -->")
rule = "=" * 40
txt = [f"COMMUNITY NEWS | {ISSUE_LONG.upper()}", "Highlands Chamber of Commerce", "",
       "View this email in your browser: *|ARCHIVE|*", "", H.unescape(INTRO), "", "",
       rule, "A FRIENDLY REMINDER", rule, ""]
links = [f"Community News, {ISSUE_LONG}: links in newsletter order", "",
         "Header image: https://www.highlandschamber.org", ""]
sec = None
for m in evs:
    t, title, href = event_txt(m.group(0))
    num = int(m.group(1))
    if num == 1:
        txt.append(t)
        links += ["A FRIENDLY REMINDER", f"1. {title}", f"   {href}", ""]
        continue
    want = "UPCOMING EVENTS" if m.start() > up_at else "THIS WEEK IN HIGHLANDS"
    if want != sec:
        sec = want
        txt += [rule, sec, rule, ""]
        links += ["", sec] if sec.startswith("UP") else [sec]
    txt.append(t)
    when = m.group(2).split(" / ", 1)[-1]
    links += [f"{num}. {title} ({when})", f"   {href}"]

txt += [rule, "ONGOING EVENTS", rule, ""]
links += ["", "ONGOING EVENTS (More info links)"]
for lm in re.finditer(r"<!-- START RECURRING LISTING: (.*?) -->(.*?)<!-- END RECURRING LISTING", out, re.S):
    s = BeautifulSoup(lm.group(2), "html.parser")
    ps = s.find_all("p")
    txt.append(clean(ps[0].get_text()).upper())
    for p in ps[1:]:
        ls = [clean(x) for x in p.get_text("\n").split("\n") if clean(x)]
        txt.append(ls[0])
        txt += ["  " + x for x in ls[1:]]
    a = s.find("a")
    if a:
        txt.append("More info: " + a["href"])
        links.append(f"{lm.group(1)}: {a['href']}")
    txt.append("")
txt += ["", rule, "",
        "JUST LANDED: New Highlands merch, available online and in store.",
        "Shop now: https://highlands-chamber-of-commerce.square.site/", "",
        "ASK MAYOR PAT", "Send your question: https://askmayorpat.com/contact-pat", "", rule, "",
        "Copyright © *|CURRENT_YEAR|* *|LIST:COMPANY|*. All rights reserved.",
        "*|IFNOT:ARCHIVE_PAGE|**|LIST:DESCRIPTION|**|END:IF|*", "",
        "Our mailing address is:", "*|IFNOT:ARCHIVE_PAGE|**|LIST_ADDRESS|**|END:IF|*", "",
        "Want to change how you receive these emails?",
        "Update your preferences: *|UPDATE_PROFILE|*", "Unsubscribe: *|UNSUB|*", ""]
links += ["", "PROMOS", "Merch: https://highlands-chamber-of-commerce.square.site/",
          "Ask Mayor Pat: https://askmayorpat.com/contact-pat", ""]
open(f"{ROOT}/issues/{ISSUE}/plain-text.txt", "w", encoding="utf-8").write("\n".join(txt))
open(f"{ROOT}/issues/{ISSUE}/link-list.txt", "w", encoding="utf-8").write("\n".join(links))
print("this week", len(THIS_WEEK), "upcoming", len(UPCOMING), "photos", PHOTO_SIZES)
