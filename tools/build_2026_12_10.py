"""Build the Dec 10, 2026 community newsletter from the Dec 3 issue.

Reuses last week's event blocks, drops the Leadership reminder, reorders them
into This Week (Dec 10-16) and Upcoming (Dec 17-Jan 10), adds seven new cards, then writes the HTML, plain text and
link list into issues/2026-12-03/ and a preview into preview/.
"""
import re, html as H, os
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ISSUE = "2026-12-10"
ISSUE_LONG = "Thursday, December 10, 2026"
ASSETS = f"https://visithighlandsnc.github.io/newsletter-assets/{ISSUE}"

last = open(f"{ROOT}/issues/2026-12-03/newsletter.html", encoding="utf-8").read()


def blocks(h):
    out = {}
    for m in re.finditer(r"<!-- START EVENT (\d+): (.*?) -->.*?<!-- END EVENT \1: .*? -->", h, re.S):
        out[int(m.group(1))] = m.group(0)
    return out


B = blocks(last)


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
def swap(block, old, new, count=1):
    assert block.count(old) >= 1, old[:80]
    return block.replace(old, new) if count == 0 else block.replace(old, new, count)


tea = set_p(B[18], "Date and time", "Sundays & Mondays through December 21 | 11:30am & 3pm")
tea = set_comment(tea, "A Holiday Tea / Sundays & Mondays through December 21 | 11:30am & 3pm")
jingle = set_p(B[5], "Date and time", "Fridays, December 11 & 18 | 5pm")
jingle = set_comment(jingle, "Jingle Brew / Fridays, December 11 & 18 | 5pm")
hearth = set_p(B[9], "Date and time", "Saturdays, December 12 & 19 | 10am")
hearth = set_comment(hearth, "Hearth & Hops Holiday Market / Saturdays, December 12 & 19 | 10am")

# --- new cards
SV = "https://assets.simpleviewinc.com/simpleview/image/upload/c_limit,h_1200,q_75,w_1200/v1/crm/highlandsnc/"
haleys = card(
    "Haley’s Holiday Party", "Haley’s Fine Lingerie",
    "Friday, December 11 | 5-7pm", "Haley’s Fine Lingerie | 201 S 4th St",
    "Shop for gifts at Haley’s Fine Lingerie during their holiday party, with exclusive discounts, "
    "a raffle giveaway and complimentary gift wrapping for everything on your list.",
    "https://haleysfinelingerie.com/", "Details",
    (f"{ASSETS}/photo-haleys.png", 1080, 1350), "title-haleys.png")
jazzy = card(
    "A Jazzy Christmas Affair with Dominique Hammons", "Chapman Cultural Center",
    "Friday, December 11 | 7:30-9:30pm", "Chapman Cultural Center | 200 E Saint John St, Spartanburg, SC",
    "Hear violinist Dominique Hammons blend soul, jazz and R&B into holiday favorites with a four-piece band, "
    "after an opening set from the vocal trio BAJ. Tickets are $55, or $85 for VIP seating and a meet and greet.",
    "https://www.mychapman.org/events/117/a-jazzy-christmas-affair-featuring-dominique-hammons", "Tickets",
    (SV + "Dominique-Hammons-2_6479FDFF-9E7B-6B34-6231B4578B39955C_647e9c01-b93e-482b-9bc65473b5fdee07.jpg", 1200, 960),
    "title-jazzy.png")
present = card(
    "All Ages Pottery: Present Box with a Bow", "The Bascom",
    "Saturday, December 19 | 10am-12pm", "The Bascom, Dave Drake Barn | 323 Franklin Rd",
    "Handbuild a lidded clay present box from slabs with instructor Riley Larkworthy, choosing its shape, "
    "texture and decorations. Ages 5 and up; 4-year-olds join with an adult. Registration is $80.",
    "https://www.thebascom.org/resident-artist-series/present-box-with-a-bow", "Register",
    (f"{ASSETS}/photo-presentbox.jpg", 692, 696), "title-presentbox.png")
water3 = card(
    "Intro to Watercolor III: Practicing Skills", "The Bascom",
    "Saturday, December 19 | 2-4pm", "The Bascom, Hughes Children’s Studio | 323 Franklin Rd",
    "Build on your strokes and washes in an afternoon watercolor workshop with instructor Caryn Raming, "
    "made for adults who have painted in watercolor before. All materials are provided. Registration is $75.",
    "https://www.thebascom.org/all-events/events-by-type/classes-workshops/intro-to-watercolor-practicing-skills-dec",
    "Register", (f"{ASSETS}/photo-watercolor3.jpg", 1050, 700), "title-watercolor3.png")
hmhtea = card(
    "Holiday High Tea", "Highlander Mountain House",
    "Sunday, December 20", "Highlander Mountain House | 270 Main St",
    "Gather for a holiday high tea at Highlander Mountain House on Main Street. "
    "Seatings are booked through Resy, so reserve your table ahead.",
    "https://resy.com/cities/highlands-nc/venues/highlander-mountain-house-and-the-ruffed-grouse-tavern/events/holiday-high-tea-2026-12-20-6",
    "Reserve", (f"{ASSETS}/photo-hmhtea.jpg", 800, 450), "title-hmhtea.png")
locals_ = card(
    "We Love Locals", "Old Edwards Hospitality",
    "January 3-March 21", "Old Edwards Inn and Spa | 445 Main St",
    "Residents of nine North Carolina and Georgia mountain counties get special room rates at Old Edwards Inn "
    "and Half-Mile Farm, sparkling wine at Madison’s, spa pricing and 25% off most items at Acorns.",
    "https://www.oldedwardshospitality.com/locallove", "Learn More",
    (SV + "web-local-love-240924-OEI-lifestyle-Aleks-D-0090-edit_57C4143E-BD77-0038-6BC1425D6BDDBB27_5e5f827a-d59f-65b2-b546107dc513699d.jpg", 1200, 747),
    "title-lovelocals.png")
balsam = card(
    "Balsam Range: American Acoustic Bluegrass", "Walhalla Performing Arts Center",
    "Saturday, January 9 | 7:30-9:30pm", "Walhalla Performing Arts Center | 101 N. E. Broad St, Walhalla, SC",
    "Hear Balsam Range, the Haywood County band named IBMA Entertainer of the Year in 2018, with 13 IBMA awards "
    "and a string of No. 1 bluegrass singles from albums like Mountain Voodoo and Kinetic Tone.",
    "https://ci.ovationtix.com/36289/production/1266835?performanceId=11771317", "Tickets",
    (SV + "Balsam-Range_526A4657-BD5A-F95E-8C4E0330498E7997_5270d18a-c699-2d78-4ee00a8fc8084942.jpg", 420, 315),
    "title-balsam.png")

THIS_WEEK = [B[21], jingle, haleys, B[22], B[23], B[24], jazzy, hearth, B[25], B[26], B[27], B[28],
             B[29], B[30], tea, B[31], B[32]]
UPCOMING = [B[33], B[34], B[35], B[36], B[37], B[38], present, B[39], water3, B[40], hmhtea, B[41],
            B[42], B[43], locals_, B[44], balsam]

DIVIDER = ('<tr>\n<!-- DIVIDER: Horizontal line and spacing between content blocks -->\n'
           '<td style="padding:18px 0;">\n<table align="center" cellpadding="0" cellspacing="0" width="76%">'
           '<tr><td style="border-top:1px solid #9fae9c;font-size:0;line-height:0;height:1px;"></td></tr></table>\n'
           '</td>\n</tr>\n')

up_head = re.search(r"<!-- SECTION: UPCOMING EVENTS -->.*?</tr>\n<tr>\n<td style=\"padding:22px 0 28px;\">.*?</tr>\n", last, re.S).group(0)

n = 0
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

# drop the Friendly Reminder section (heading + Leadership card + its divider)
r0 = last.index("<!-- SECTION: REMINDER -->")
r1 = last.index("<!-- SECTION: THIS WEEK -->")
src = last[:r0] + last[r1:]
start = src.index("<!-- START EVENT 2:")
end_m = list(re.finditer(r"<!-- END EVENT 44: .*? -->\n\n" + re.escape(DIVIDER), src))[0]
out = src[:start] + body + src[end_m.end():]

# --- top of file, title, preview, header, intro
def sub1(old, new):
    global out
    assert out.count(old) == 1, old[:80]
    out = out.replace(old, new)

sub1("This edition is the Thursday, December 3, 2026 issue.", "This edition is the Thursday, December 10, 2026 issue.")
sub1("Events run December 3 through January 3.", "Events run December 10 through January 10.")
sub1("<title>Community News | December 3, 2026 | Visit Highlands</title>",
     "<title>Community News | December 10, 2026 | Visit Highlands</title>")
PREVIEW = "A big holiday weekend in Highlands: Haley’s holiday party, Frozen at the PAC, holiday markets and more."
out = re.sub(r'(color:#e8e2cf;">)Christmas parade weekend.*?(</div>)', lambda m: m.group(1) + H.escape(PREVIEW, quote=False) + m.group(2), out, count=1)
assert PREVIEW in out
sub1('alt="Highlands Chamber of Commerce Community News, Thursday, December 3, 2026" height="394" '
     'src="https://visithighlandsnc.github.io/newsletter-assets/2026-12-03/header-v5.png"',
     f'alt="Highlands Chamber of Commerce Community News, {ISSUE_LONG}" height="394" src="{ASSETS}/header.png"')
INTRO = ("*|IF:FNAME|*Hi *|FNAME|*,*|ELSE:|*Hi there,*|END:IF|* it’s a big holiday weekend on the plateau. "
         "Friday evening, stop by Haley’s Fine Lingerie for their holiday party, then catch Frozen at the PAC "
         "(with two more shows Saturday). On Saturday, shop holiday markets at Western Carolina Brew &amp; Wine, "
         "Sapphire Valley and the Folk School, or make hand-stamped wrapping paper at HBF Headquarters. "
         "Here’s everything happening&nbsp;this&nbsp;week.")
out = re.sub(r"(<p style=\"margin:0;font-family:Georgia,serif;font-size:18px;color:#2e5940;line-height:29px;\">)\*\|IF:FNAME\|\*.*?(</p>)",
             lambda m: m.group(1) + INTRO + m.group(2), out, count=1, flags=re.S)
assert "Haley’s Fine Lingerie for their" in out

# --- Ongoing changes
# Rotary Bingo was a one-off on Dec 3
out = re.sub(r"<!-- START RECURRING LISTING: Rotary Club of Highlands -->.*?<!-- END RECURRING LISTING: Rotary Club of Highlands -->\n\n",
             "", out, flags=re.S)
assert "Rotary" not in out
# Mountain Findings: Dec 5 & 6 hours have passed
sub1('<br>December 5 &amp; <span style="white-space:nowrap;">6&nbsp;|&nbsp;12-3pm</span>\n', '')


def yoga(name, when):
    return ('<p style="margin:0 0 6px;font-family:Georgia,serif;font-size:16px;color:#2e5940;line-height:25px;">\n'
            '<!-- EDIT: Activity name; schedule and any notes follow the closing strong tag. -->\n'
            f'<strong style="font-family:Arial,sans-serif;font-size:16px;font-weight:bold;">{"&nbsp;".join(esc(name).split())}</strong>\n'
            f'<br>{keep(when)}\n</p>\n')


ym = re.search(r"(<!-- START RECURRING LISTING: Yoga Highlands -->.*?Yoga&nbsp;Highlands</p>\n)(.*?)(<!-- EDIT: More info destination)", out, re.S)
classes = "".join(yoga(a, b) for a, b in [
    ("Yoga Foundations", "Mondays | 9am"),
    ("Pilates Mat Foundations", "Wednesdays | 9am"),
    ("Slow Flow Yoga", "Thursdays | 10am"),
    ("Align & Stretch", "Fridays | 10am"),
    ("Align + Flow", "Saturdays | 9:30am"),
    ("Yin Yoga", "Third Monday of the month | 6pm"),
])
out = out[:ym.start(2)] + classes + out[ym.end(2):]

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
       "View this email in your browser: *|ARCHIVE|*", "", H.unescape(INTRO), "", ""]
links = [f"Community News, {ISSUE_LONG}: links in newsletter order", "",
         "Header image: https://www.highlandschamber.org", ""]
sec = None
for m in evs:
    t, title, href = event_txt(m.group(0))
    num = int(m.group(1))
    want = "UPCOMING EVENTS" if m.start() > up_at else "THIS WEEK IN HIGHLANDS"
    if want != sec:
        sec = want
        txt += [rule, sec, rule, ""]
        links += ["", sec] if sec.startswith("UP") else [sec]
    txt.append(t)
    when = m.group(2).split(" / ", 1)[-1]
    links += [f"{num}. {title} ({when})", f"   {href or '(no link)'}"]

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
print("this week", len(THIS_WEEK), "upcoming", len(UPCOMING))
