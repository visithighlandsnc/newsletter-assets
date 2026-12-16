"""Build the Dec 17, 2026 community newsletter from the Dec 10 issue.

Carries over the cards still in the window, adds the new events Madison approved (CRM export plus
member sites, the Laurel calendar, Highlander's December calendar and the Laurel holiday dining
guide), updates Ongoing, drops last week's Thank You section, then writes the HTML, plain text and
link list into issues/2026-12-17/ and a preview into preview/.
"""
import re, os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import types  # noqa: E402

# Reuse the helpers from last week's build without running it (running it would rewrite the Dec 10 files).
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_2026_12_10.py"), encoding="utf-8").read()
_helpers = _src[:_src.index("# --- edits to carried-over cards")]
_text_and_links = _src[_src.index("# --- plain text and link list"):]
T = types.ModuleType("dec10_helpers")
T.__file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_2026_12_10.py")
exec(compile(_helpers, "build_2026_12_10.py", "exec"), T.__dict__)
T.DIVIDER = ('<tr>\n<!-- DIVIDER: Horizontal line and spacing between content blocks -->\n'
             '<td style="padding:18px 0;">\n<table align="center" cellpadding="0" cellspacing="0" width="76%">'
             '<tr><td style="border-top:1px solid #9fae9c;font-size:0;line-height:0;height:1px;"></td></tr></table>\n'
             '</td>\n</tr>\n')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ISSUE = "2026-12-17"
ISSUE_LONG = "Thursday, December 17, 2026"
ASSETS = f"https://visithighlandsnc.github.io/newsletter-assets/{ISSUE}"
T.ASSETS = ASSETS
keep, esc, set_p, set_comment = T.keep, T.esc, T.set_p, T.set_comment

last = open(f"{ROOT}/issues/2026-12-10/newsletter.html", encoding="utf-8").read()
B = T.blocks(last)
SV = "https://assets.simpleviewinc.com/simpleview/image/upload/c_limit,h_1200,q_75,w_1200/v1/crm/highlandsnc/"


# Photos for the new cards, fetched into 2026-12-17/ by the split-export Action (incoming/*.json crops)
PHOTOS = {
    "title-bartram.png": "photo-bartram.jpg", "title-caroling.png": "photo-caroling.jpg",
    "title-santa.png": "photo-santa.jpg", "title-bluechristmas.png": "photo-servicelight.jpg",
    "title-christmaseve.png": "photo-christmaseve.jpg", "title-ladensack.png": "photo-hb-eve.jpg",
    "title-madisons.png": "photo-madisons-real.jpg", "title-hbxmas.png": "photo-hb-xmas.jpg",
    "title-hmhxmas.png": "photo-grouse-xmas.jpg", "title-hbnye.png": "photo-hb-nye.jpg",
    "title-hmhnye.png": "photo-grouse-nye.jpg", "title-stubbornbull.png": "photo-stubbornbull.jpg",
    "title-stubbornbuddha.png": "photo-stubbornbuddha.jpg", "title-trailbornnye.png": "photo-trailborn-nye.jpg",
    "title-oysters.png": "photo-oysters.jpg", "title-naturalist.png": "photo-naturalist.jpg",
    "title-lino.png": "photo-lino.jpg", "title-abstract.png": "photo-abstract.jpg",
    "title-medallions.png": "photo-medallions.jpg", "title-backnblack.png": "photo-backnblack.jpg",
}
for _k, _v in list(PHOTOS.items()):  # prefer full-size church graphics when the Action got them
    _full = _v.replace(".jpg", "-full.jpg")
    if os.path.exists(f"{ROOT}/{ISSUE}/{_full}"):
        PHOTOS[_k] = _full


def local_photo(name):
    w, h = Image.open(f"{ROOT}/{ISSUE}/{name}").size
    return (f"{ASSETS}/{name}", w, h)


def card(title, host, date, place, desc, url, btn, img, photo=None):
    h = Image.open(f"{ROOT}/{ISSUE}/{img}").size[1] // 2
    if img in PHOTOS:
        photo = local_photo(PHOTOS[img])
    return T.card(title, host, date, place, desc, url, btn, photo, img, title_h=h)


# --- carried-over cards that change
jingle = set_comment(set_p(B[2], "Date and time", "Friday, December 18 | 5pm"), "Jingle Brew / Friday, December 18 | 5pm")
hearth = set_comment(set_p(B[8], "Date and time", "Saturday, December 19 | 10am"),
                     "Hearth & Hops Holiday Market / Saturday, December 19 | 10am")
def add_photo(block, name):
    src, w, h = local_photo(name)
    disp = 400 if w / h >= 1.25 else 360
    url = re.findall(r'<a href="([^"]+)"', block)[-1]
    alt = re.search(r'EVENT TITLE GRAPHIC.*?alt="([^"]*)"', block, re.S).group(1)
    img = (f'<!-- EDIT: Image click destination in href. Match the button destination below. -->\n'
           f'<a href="{url}" style="display:block;">\n'
           '<!-- EDIT: MAIN EVENT IMAGE OR FLYER: edit src URL and alt description. Width is 400 for landscape images, 360 for square or portrait. -->\n'
           f'<img alt="{alt}" height="{round(disp * h / w)}" src="{src}" style="display:block;margin:0 auto;width:100%;'
           f'max-width:{disp}px;height:auto;border:0;" width="{disp}">\n</a>\n')
    assert "MAIN EVENT IMAGE" not in block
    return re.sub(r'(<!-- EDIT: Organizer / presenter name -->\n<p[^>]*>.*?</p>\n)', lambda m: m.group(1) + img, block, count=1, flags=re.S)


B[25] = add_photo(B[25], "photo-wreaths.jpg")
# Headwaters Bird Alliance runs teams in the same Highlands count (its events page: Dec 18, lunch at Hudson Library)
B[20] = set_p(B[20], "Organizer / presenter name", "Highlands Biological Station & Headwaters Bird Alliance")
def retitle(block, name):
    h = Image.open(f"{ROOT}/{ISSUE}/{name}").size[1] // 2
    return re.sub(r'(EVENT TITLE GRAPHIC[^\n]*\n<img alt="[^"]*" height=")\d+(" src=")[^"]+"',
                  lambda m: m.group(1) + str(h) + m.group(2) + f'{ASSETS}/{name}"', block, count=1, flags=re.S)


B[22] = set_p(B[22], "Venue and address", "Skyline Lodge | 470 Skyline Lodge Rd")
B[22] = set_p(B[22], "Event description",
              "Bring the kids to brunch at Skyline Lodge for photos with Santa, cookie decorating and coloring. "
              "Reserve a table ahead.")
B[29] = set_p(B[29], "Venue and address", "Skyline Lodge | 470 Skyline Lodge Rd")
B[27] = B[27].replace("Christmas Carols", "Christmas carols")
B[23] = retitle(B[23], "title-watercolor1-v3.png")
B[26] = retitle(B[26], "title-watercolor3-v3.png")
tea = set_p(B[15], "Date and time", "Sunday & Monday, December 20 & 21 | 11:30am & 3pm")
tea = set_p(tea, "Event description",
            "Sip tea with Mrs. Claus and her North Pole friends at Highlands Bistro, with live holiday music, "
            "storytelling and a three-tier afternoon tea from The Kitchen. Seating is limited to 40 guests per show.")
tea = set_p(tea, "Organizer / presenter name", "Highlands Bistro")
tea = set_comment(tea, "A Holiday Tea / Sunday & Monday, December 20 & 21 | 11:30am & 3pm")

# --- new cards: This Week
trunk = card("Fine Jewelry Trunk Show", "Wish & Shoes", "December 17-19 | 10am-5pm", "Wish & Shoes | Highlands",
             "Browse fine jewelry from the Alkimya by Shagy collection during a three-day trunk show at Wish & Shoes, "
             "just in time for holiday gifts.", "https://www.wishandshoes.com", "Details", "title-trunkshow.png")
hwbirds = card("Headwaters Christmas Bird Count", "Headwaters Bird Alliance", "Friday, December 18 | 8:30am-2pm",
               "Count areas shared on sign-up",
               "Join Headwaters Bird Alliance for its annual Christmas Bird Count, open to new and experienced birders. "
               "Email the organizer to get your count area.",
               "https://thelaurelmagazine.com/local-event/headwaters-bird-alliance-christmas-bird-count", "Details",
               "title-headwatersbirds.png")
bartram = card("Third Friday Trail Workday", "Blue Ridge Bartram Trail Conservancy", "Friday, December 18 | 9am-3pm",
               "Bartram Trail | Location shared on RSVP",
               "Help keep the Bartram Trail open year round at the Conservancy’s monthly volunteer workday. Bring gloves, "
               "sturdy boots, water and lunch; tools are provided. RSVP required.",
               "https://blueridgebartram.org/event/dec18-tfwd/", "RSVP", "title-bartram.png")
uso = card("It’s A USO Christmas", "Overlook Theatre Company", "December 18-19 | 7pm",
           "Smoky Mountain Center for the Performing Arts | 1028 Georgia Rd, Franklin",
           "Watch the Overlook Theatre Company recreate a World War II USO holiday show, with entertainers bringing "
           "Christmas cheer to soldiers far from home. Tickets are $15 in advance or $18 at the door.",
           "https://www.smokymountainarts.com/event-details/its-a-uso-christmas-1", "Tickets", "title-uso.png")
caroling = card("Christmas Caroling at Highlander", "Highlander Mountain House", "Saturday, December 19 | 6-8pm",
                "Highlander Mountain House | 270 Main St",
                "Sing Christmas carols with friends and neighbors at Highlander Mountain House on Main Street, then "
                "stay for dinner or a drink.",
                "https://www.highlandermountainhouse.com/holiday", "Details", "title-caroling.png")
santa = card("Meet Santa Claus", "Sapphire Valley Resort", "Sunday, December 20 | 2-3pm",
             "Sapphire Valley Community Center | 127 Cherokee Trail, Sapphire",
             "Bring the kids to meet Santa at the Sapphire Valley Community Center, with free coloring books, snacks "
             "and drinks. Bring a camera for photos. Free.",
             "https://sapphirevalleyresorts.com/event/meet-santa-claus/", "Details", "title-santa.png")
bluexmas = card("Christmas Service of Light", "First Presbyterian Church", "Monday, December 21 | 5pm",
                "First Presbyterian Church | 471 Main St",
                "Find a quiet hour at this Blue Christmas service for anyone carrying grief, illness, job loss or "
                "divorce through the holidays. A prelude begins at 4:30pm, and all are welcome.",
                "https://fpchighlands.org/latest-news/", "Details", "title-bluechristmas.png")
longest = card("The Longest Night", "Four Seasons Grief Services", "Monday, December 21 | 6-7pm", "Online | Zoom",
               "Join Four Seasons online for The Longest Night, a holiday gathering for anyone grieving a loss this "
               "season. Register by emailing jgodfrey@fourseasonscfl.org.",
               "https://fourseasonscare.org/wp-content/uploads/2026/08/The-Longest-Night-2026-FY27.pdf", "Details",
               "title-longestnight.png")

# --- new cards: Upcoming
xmaseve = card("Christmas Eve Service", "First Presbyterian Church", "Thursday, December 24 | 5pm",
               "First Presbyterian Church Sanctuary | 471 Main St",
               "Celebrate Christmas Eve at First Presbyterian Church, beginning with a harp prelude by Jillian Plemmons "
               "at 4:30pm. All are invited.", "https://fpchighlands.org/latest-news/", "Details", "title-christmaseve.png")
greystone = card("Holiday Dinners at The Greystone Inn", "The Greystone Inn", "December 24, 25 & 31 | 5-9pm",
                 "The Greystone Inn | 220 Greystone Ln, Lake Toxaway",
                 "Celebrate with special holiday menus at The Greystone Inn on Christmas Eve, Christmas Day and New "
                 "Year’s Eve, plus Christmas Day brunch from 8am-2pm. Reservations required at (828) 966-4700.",
                 "https://greystoneinn.com", "Details", "title-greystone.png")
ladensack = card("Christmas Eve with Lee Ladensack", "Old Edwards Inn", "Thursday, December 24 | 6-10pm",
                 "Hummingbird Lounge, Old Edwards Inn | 445 Main St",
                 "Spend Christmas Eve by the fire in Old Edwards’ Hummingbird Lounge, with live music from Lee Ladensack "
                 "and holiday cocktails from the bar.",
                 "https://www.oldedwardsinn.com/restaurants-highlands-nc/hummingbird-lounge", "Details",
                 "title-ladensack.png")
madisons = card("Christmas Dinner at Madison’s", "Old Edwards Inn", "Friday, December 25 | 12-6pm",
                "Madison’s Restaurant, Old Edwards Inn | 445 Main St",
                "Have Christmas dinner at Madison’s for $92 per adult and $45 per child 12 and under, plus tax and "
                "gratuity. Inn guests book first, with a limited waitlist for the public at (828) 787-2525.",
                "https://www.madisonshighlands.com/", "Details", "title-madisons.png")
hbxmas = card("Christmas Day Music at the Hummingbird Lounge", "Old Edwards Inn",
              "Friday, December 25 | 12-4pm, 5-7pm & 7-9pm", "Hummingbird Lounge, Old Edwards Inn | 445 Main St",
              "Drop into the Hummingbird Lounge on Christmas Day for three sets of live music, with hot chocolate and "
              "holiday cocktails at the bar.",
              "https://www.oldedwardsinn.com/restaurants-highlands-nc/hummingbird-lounge", "Details",
              "title-hbxmas.png")
grousexmas = card("Christmas Day at Highlander", "Highlander Mountain House", "Friday, December 25 | 1-6pm",
                  "Highlander Mountain House | 270 Main St",
                  "Have Christmas dinner at Highlander Mountain House, with the regular menu plus holiday features, or "
                  "stop by the pub for a free Christmas Day pint. Reserve through Resy.",
                  "https://resy.com/cities/highlands-nc/venues/highlander-mountain-house-and-the-ruffed-grouse-tavern",
                  "Reserve", "title-hmhxmas.png")
moondance = card("New Year’s Eve Champagne Tasting", "Moondance Market & Wine Bar", "Thursday, December 31 | 5-7pm",
                 "Moondance Market & Wine Bar | 54 Blue Ridge Rd, Lake Toxaway",
                 "Toast the end of 2026 at a New Year’s Eve champagne tasting at Moondance Market & Wine Bar in "
                 "Lake Toxaway.", "https://moondance-market.com", "Details", "title-moondance.png")
verandah = card("New Year’s Eve at On the Verandah", "On the Verandah", "Thursday, December 31 | 5:30-9pm",
                "On the Verandah | 1536 Franklin Rd",
                "Ring in 2027 with a fixed menu New Year’s Eve dinner overlooking Lake Sequoyah at On the Verandah. "
                "Call (828) 526-2338 to reserve.",
                "https://www.google.com/maps/search/?api=1&query=On+the+Verandah+1536+Franklin+Rd+Highlands+NC",
                "Directions", "title-verandah.png")
hbnye = card("New Year’s Eve at the Hummingbird Lounge", "Old Edwards Inn", "Thursday, December 31 | 6pm-1am",
             "Hummingbird Lounge, Old Edwards Inn | 445 Main St",
             "Hear Daniel Ecke from 6-8:30pm and Lee Ladensack from 9pm-1am, then raise a glass at the midnight "
             "champagne toast. Dinner is served 6-9pm and the bar stays open until 1am.",
             "https://www.oldedwardsinn.com/restaurants-highlands-nc/hummingbird-lounge", "Details",
             "title-hbnye.png")
grousenye = card("New Year’s Eve at Highlander", "Highlander Mountain House", "Thursday, December 31 | 6:30-10pm",
                 "Highlander Mountain House | 270 Main St",
                 "Ring in 2027 with a $125 prix fixe dinner at Highlander Mountain House, with optional wine pairings and "
                 "a live band starting around 8pm.",
                 "https://www.highlandermountainhouse.com/holiday", "Details", "title-hmhnye.png")
paoletti = card("New Year’s Eve at Ristorante Paoletti", "Ristorante Paoletti", "Thursday, December 31",
                "Ristorante Paoletti | 440 Main St",
                "Celebrate New Year’s Eve at Paoletti with a special prix fixe menu, live music and dancing. Call "
                "(828) 526-4906 to reserve.", "https://paolettis.com", "Details", "title-paoletti.png")
stubbornbull = card("New Year’s Eve at The Stubborn Bull", "The Stubborn Bull", "Thursday, December 31 | 5-10pm",
                    "The Stubborn Bull | 445 N 4th St",
                    "Ring in 2027 with a four-course New Year’s Eve menu for $99 per person, live entertainment from "
                    "7:30pm and a complimentary toast at midnight. Book on Resy or call or text (828) 200-0813.",
                    "https://resy.com/cities/highlands-nc/venues/the-stubborn-bull", "Reserve", "title-stubbornbull.png")
stubbornbuddha = card("New Year’s Eve at The Stubborn Buddha", "The Stubborn Buddha", "Thursday, December 31",
                      "The Stubborn Buddha | 332 Main St",
                      "Celebrate New Year’s Eve with a four-course prix fixe dinner at The Stubborn Buddha. Call "
                      "(828) 200-0813 to reserve.", "https://thestubbornbuddha.com", "Details", "title-stubbornbuddha.png")
trailnye = card("New Year’s Eve at Trailborn", "Trailborn Highlands", "Thursday, December 31",
                "Trailborn Highlands | 96 Log Cabin Ln",
                "See out the year at Trailborn Highlands with a long dinner and a fire. Check the Trailborn site for "
                "New Year’s packages.", "https://www.trailborn.com/highlands/holidays/", "Details",
                "title-trailbornnye.png")
oysters = card("New Year’s Day Oyster Roast", "Highlander Mountain House", "Friday, January 1 | 3pm",
               "Highlander Mountain House | 270 Main St",
               "Start 2027 at a New Year’s Day oyster roast at Highlander Mountain House on Main Street.",
               "https://www.highlandermountainhouse.com/holiday", "Details", "title-oysters.png")
soundbath = card("Restorative Yoga + Sound Bath", "Yoga Highlands", "Monday, January 4 | 6pm",
                 "Yoga Highlands | 460 Carolina Way",
                 "Start the new year slowly with a restorative yoga class paired with a sound bath at Yoga Highlands.",
                 "https://yogahighlands.com/classes/", "Details", "title-soundbath.png")
naturalist = card("Naturalist Hike", "Highlands-Cashiers Land Trust", "Thursday, January 7 | 1:30-4:30pm",
                  "Future Trout Creek Preserve",
                  "Look for winter plants on a botany hike through the Land Trust’s future Trout Creek Preserve with HCLT "
                  "naturalist Andrew Renfro. Free; register to save your spot.",
                  "https://docs.google.com/forms/d/e/1FAIpQLSehS9nf_L3c7RzUJqrfJck8Mzf4RyfkIU-nln17ozykgir42A/viewform",
                  "Register", "title-naturalist.png")
lino = card("Lino Block Printing", "Highlands-Cashiers Land Trust", "Wednesday, January 13 | 5:30-8:30pm",
            "Sylvan Mercantile | Sylva",
            "Try lino block printing with the Land Trust at Sylvan Mercantile in Sylva. No experience is needed, and "
            "it’s free with registration.",
            "https://docs.google.com/forms/d/e/1FAIpQLSe42UqVsb945j6wj7UiNMtAHVbbdOucSYsHxOTGw6g9hOJXhA/viewform",
            "Register", "title-lino.png")
abstract = card("In the Abstract: Online Painting with Chris Groves", "The Bascom",
                "Starting Thursday, January 14 | 3-5pm", "Online",
                "Explore abstract painting from home in an online class with Chris Groves through The Bascom, running "
                "through March 25 for painters with a year or two of experience. Registration is $695.",
                "https://www.thebascom.org/all-events/events-by-age-group/adult/in-the-abstract-painting-online-with-chris-groves",
                "Register", "title-abstract.png")
medallions = card("The Swingin’ Medallions", "Walhalla Performing Arts Center", "Friday, January 15 | 7:30-9:30pm",
                  "Walhalla Performing Arts Center | 101 N. E. Broad St, Walhalla, SC",
                  "Dance to the beach music and party band behind “Double Shot (of My Baby’s Love),” still eight members "
                  "strong with a four-piece horn section since 1962.",
                  "https://ci.ovationtix.com/36289/production/1264004?performanceId=11754262", "Tickets",
                  "title-medallions.png",
                  (SV + "Swingin-Medallions2_F75BE02B-E7B9-BF66-F0E9E819AB2436C7_f75fd539-ca53-ccbe-7ff6e586a34047a2.jpg", 1200, 800))
backnblack = card("Back-N-Black: AC/DC Tribute", "Walhalla Performing Arts Center", "Saturday, January 16 | 7:30-9:30pm",
                  "Walhalla Performing Arts Center | 101 N. E. Broad St, Walhalla, SC",
                  "Hear four decades of AC/DC, from “Thunderstruck” to “Highway to Hell,” as Back-N-Black recreates the "
                  "full concert, schoolboy uniform, tolling bell and cannons included.",
                  "https://ci.ovationtix.com/36289/production/1264036?performanceId=11756467", "Tickets",
                  "title-backnblack.png",
                  (SV + "Back-in-Black_F7696D9D-0230-01A1-3E6739631C0D790B_f76c8b71-d98d-d576-ca7ebe75012e8b67.jpg", 1200, 800))

THIS_WEEK = [B[18], B[19],                      # Thu 17
             B[20], bartram, jingle, B[21],         # Fri 18
             hearth, B[22], B[23], B[24], B[25], B[26], caroling, B[27],  # Sat 19
             tea, santa, B[28], B[29],                            # Sun 20
             bluexmas]                                   # Mon 21
UPCOMING = [xmaseve, ladensack,                        # Thu 24
            madisons, hbxmas, grousexmas,                         # Fri 25
            B[30], stubbornbull, hbnye, grousenye, stubbornbuddha, trailnye,  # Thu 31
            oysters, B[31],                                       # Fri Jan 1
            B[32], B[33], naturalist, B[34], lino, abstract, medallions, backnblack]

DIVIDER = T.DIVIDER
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

# drop the Thank You section (heading, graphic and the divider after it)
t0 = last.index('<tr>\n<td align="center" style="padding:0;">\n<!-- THANK YOU HEADING -->')
t1 = last.index("<!-- SECTION: THIS WEEK -->")
src = last[:t0] + last[t1:]
start = src.index("<!-- START EVENT 1:")
end_m = list(re.finditer(r"<!-- END EVENT 34: .*? -->\n\n" + re.escape(DIVIDER), src))[0]
out = src[:start] + body + src[end_m.end():]


def sub1(old, new):
    global out
    assert out.count(old) == 1, old[:80]
    out = out.replace(old, new)


sub1("This edition is the Thursday, December 10, 2026 issue.", f"This edition is the {ISSUE_LONG} issue.")
sub1("Events run December 10 through January 10.", "Events run December 17 through January 17.")
sub1("<title>Community News | December 10, 2026 | Visit Highlands</title>",
     "<title>Community News | December 17, 2026 | Visit Highlands</title>")
PREVIEW = ("Christmas week in Highlands: Mike Kinnebrew, Breakfast with Santa, Wreaths Across America, "
           "Christmas Eve services and New Year’s Eve plans.")
out = re.sub(r'(color:#e8e2cf;">)A big holiday weekend.*?(</div>)', lambda m: m.group(1) + esc(PREVIEW) + m.group(2), out, count=1)
assert PREVIEW in out
sub1('alt="Highlands Chamber of Commerce Community News, Thursday, December 10, 2026" height="394" '
     'src="https://visithighlandsnc.github.io/newsletter-assets/2026-12-10/header-dryfalls-v2.jpg"',
     f'alt="Highlands Chamber of Commerce Community News, {ISSUE_LONG}" height="394" src="{ASSETS}/header.jpg"')
INTRO = ("*|IF:FNAME|*Hi *|FNAME|*,*|ELSE:|*Hi there,*|END:IF|* Merry almost Christmas from all of us at the "
         "Chamber! This last week before the holiday is full of reasons to get together, from Mike Kinnebrew’s show at "
         "the PAC on Thursday to holiday teas and Breakfast with Santa this weekend. Scroll down for Christmas Eve "
         "services and New Year’s Eve plans through January&nbsp;17.")
out = re.sub(r"(<p style=\"margin:0;font-family:Georgia,serif;font-size:18px;color:#2e5940;line-height:29px;\">)\*\|IF:FNAME\|\*.*?(</p>)",
             lambda m: m.group(1) + INTRO + m.group(2), out, count=1, flags=re.S)
assert "Merry almost Christmas" in out
assert "THANK YOU" not in out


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
            f'</td>\n</tr>\n<!-- END RECURRING LISTING: {org} -->\n\n')


def replace_listing(org_in_comment, new):
    global out
    pat = re.compile(r"<!-- START RECURRING LISTING: %s -->.*?<!-- END RECURRING LISTING: %s -->\n\n"
                     % (re.escape(org_in_comment), re.escape(org_in_comment)), re.S)
    assert pat.search(out), org_in_comment
    out = pat.sub(lambda m: new, out, count=1)


replace_listing("Unfurl Wellness Spa", listing("Unfurl Wellness Spa", [
    ("Ashtanga Yoga", "Sunday-Friday | 9am"),
    ("Saturday Sound Bath", "Saturdays | 4pm", "Crystal singing bowls and gentle percussion."),
], "https://unfurlwellnessspa.com/"))
replace_listing("Highlander Mountain House", listing("Highlander Mountain House", [
    ("Blues Night with Scott Low", "Thursdays | 6-9pm", "No Blues Night December 17."),
    ("Live Music on the Patio with Zorki", "Saturdays | 1-3pm"),
    ("Bluegrass Brunch", "Sundays | Music 11am-1pm", "No brunch December 20."),
], "https://www.highlandermountainhouse.com/"))
replace_listing("Mountain Findings Thrift Store", listing("Mountain Findings Thrift Store", [
    ("Winter Hours", "December 18 & 19 | 10am-1pm"),
], "https://www.facebook.com/people/Mountain-Findings-of-Highlands/100063636247991/"))
replace_listing("Hudson Library", listing("Hudson Library", [
    ("Tech Time", "Wednesdays | 10-11am", "One-on-one help with personal digital devices."),
    ("Kids Zone", "Thursdays | 3:30pm", "Activities designed for grades K–5. No Kids Zone December 24."),
    ("Family Storytime", "Thursdays | 10:40-11am", "No Storytime December 24."),
], "https://www.fontanalib.org/calendar.aspx?CID=25&showPastEvents=false"))
replace_listing("Trailborn Highlands", listing("Trailborn Highlands", [
    ("Carolina Concert Series", "Thursdays | 6-9pm"),
    ("Paint by Numbers and Sip", "Saturdays | 12pm"),
    ("Supper Club Sundays", "Sundays through December 27 | 4-6pm", "Live music with David Crisp."),
    ("Tea and Tarot", "Mondays, Thursdays & Saturdays", "A 30-minute private reading with tea. Book ahead."),
    ("Wood Burning Cutting Boards", "Thursdays-Saturdays", "Personalize an ash cutting board. Book ahead."),
    ("Winter Cyanotype", "Daily", "Print with pressed winter greenery. Book ahead."),
], "https://www.trailborn.com/highlands/experiences/"))

# Restorative Yoga + Sound Bath recurs on the first Monday of each month (Laurel calendar), so it goes in Ongoing
ym = re.search(r"(<!-- START RECURRING LISTING: Yoga Highlands -->.*?)(<!-- EDIT: More info destination)", out, re.S)
out = out[:ym.end(1)] + item("Restorative Yoga + Sound Bath", "First Monday of the month | 6pm") + out[ym.end(1):]

NEW_LISTINGS = [
    listing("High Country Wine & Provisions", [("Sunday NFL on the Big Screen", "Sundays | 12-8pm")],
            "https://www.highcountrywineprovisions.com/highlands-events"),
    listing("Hudson Library Foundation", [("The Bookworm Used Bookstore", "Tuesdays-Saturdays | 11am-4pm",
                              "All proceeds support Hudson Library.")], "https://www.facebook.com/bookwormhighlands"),
    listing("Spruce Interiors", [("Tuesday Tiles on the Terrace", "Tuesdays | 5pm", "Open play with refreshments. Sign up ahead.")],
            "https://tickets.signupgenius.com/#/wizard/org/org_2yf/events/evt_1sb"),
    listing("Highlands Plateau Greenway", [("Volunteer Work Day", "Third Saturdays | 9am",
                                            "December 19 and January 16. Meet at the Recreation Park; sign up ahead.")],
            "https://www.highlandsgreenway.com/"),
    listing("Brookings Anglers, Cashiers", [("Live Music at the Blue Line Bar", "Saturdays | 3-5pm")],
            "https://brookingsonline.com/pages/blue-line-bar"),
]
anchor = "<!-- END RECURRING LISTING: Highlands Food Pantry -->\n\n"
if anchor not in out:
    anchor = re.search(r"<!-- END RECURRING LISTING: [^>]*Food Pantry[^>]*-->\n\n", out).group(0)
out = out.replace(anchor, anchor + "".join(NEW_LISTINGS), 1)

# --- Food Pantry under the member organization (the Methodist church isn't a member)
sub1('line-height:16px;">Highlands United Methodist&nbsp;Church</p>',
     'line-height:16px;">' + keep("International Friendship Center & Highlands Food Pantry") + '</p>')

# Food Pantry: no More info link (Madison, Dec 16)
out, _n = re.subn(r'<!-- EDIT: More info destination in href -->\n<a href="https://thelaurelmagazine\.com/place/the-food-pantry-of-highlands"[^>]*>More info</a>\n',
                  "", out)
assert _n == 1, _n

# --- small divider between Ongoing listings (Madison, Dec 15)
SMALL_DIVIDER = ('<tr>\n<!-- DIVIDER: short line between Ongoing listings -->\n<td style="padding:4px 0;">\n'
                 '<table align="center" cellpadding="0" cellspacing="0" width="64"><tr>'
                 '<td style="border-top:1px solid #9fae9c;font-size:0;line-height:0;height:1px;"></td></tr></table>\n'
                 '</td>\n</tr>\n')
out, _n = re.subn(r"(<!-- END RECURRING LISTING: [^>]*-->)\s*(?=<!-- START RECURRING LISTING)",
                  lambda m: m.group(1) + "\n\n" + SMALL_DIVIDER + "\n", out)
assert _n == out.count("<!-- START RECURRING LISTING") - 1, _n

# --- the Hummingbird Lounge page moved (old address redirects); use the current one everywhere
out = out.replace("https://www.oldedwardshospitality.com/old-edwards-inn-spa/dine/hummingbird-lounge",
                  "https://www.oldedwardsinn.com/restaurants-highlands-nc/hummingbird-lounge")

# --- merch banner: Gift Highlands (from Madison, Dec 15)
sub1('<img alt="Just Landed: New Highlands merch, available online and in store." height="233" '
     'src="https://mcusercontent.com/5612f9987a716eb58baa95f30/images/b6de7b08-714d-8f99-0d7d-107b3018a8b7.jpg"',
     f'<img alt="Gift Highlands: Highlands merch that makes the perfect Christmas gift." height="234" '
     f'src="{ASSETS}/banner-gift-highlands.jpg"')
# Gift Highlands goes above Ongoing; Ask Mayor Pat stays at the bottom (boss edits, Dec 16)
_m0 = out.index("<!-- MERCHANDISE PROMOTION")
_m1 = out.index("<!-- ASK MAYOR PAT PROMOTION")
_merch = out[_m0:_m1]
out = out[:_m0] + out[_m1:]
sub1("<!-- SECTION: ONGOING EVENTS -->", _merch + DIVIDER + "\n<!-- SECTION: ONGOING EVENTS -->")
_old_promo = ('        "JUST LANDED: New Highlands merch, available online and in store.",\n'
              '        "Shop now: https://highlands-chamber-of-commerce.square.site/", "",\n')
assert _old_promo in _text_and_links
_text_and_links = _text_and_links.replace(_old_promo, "")
_text_and_links = _text_and_links.replace(
    'txt += [rule, "ONGOING EVENTS", rule, ""]',
    'txt += ["GIFT HIGHLANDS: Highlands merch that makes the perfect Christmas gift.", '
    '"Shop now: https://highlands-chamber-of-commerce.square.site/", "", rule, "ONGOING EVENTS", rule, ""]')
assert "GIFT HIGHLANDS" in _text_and_links

# --- transparent text images for dark mode (made by tools/transparent_2026_12_17.py)
GH = "https://visithighlandsnc.github.io/newsletter-assets/"
out = re.sub(GH + r"(\d{4}-\d\d-\d\d)/(title-[^\"]+\.png)",
             lambda m: f"{ASSETS}/tr-" + (m.group(2) if m.group(1) == ISSUE else f"{m.group(1)}-{m.group(2)}"), out)
sub1(f'src="{ASSETS}/header.jpg" style="display:block;width:100%;max-width:600px;height:auto;border:0;background:#f2edde;',
     f'src="{ASSETS}/header-clay.png" style="display:block;width:100%;max-width:600px;height:auto;border:0;')
for key, src in {"thisweek": "9406ae7e-3715-29f4-2096-3198a3da5791", "upcoming": "56a0953c-cd97-0923-600c-01fd0e109647",
                 "ongoing": "5f2f016a-8dd9-3218-7551-618c7d4f5356"}.items():
    sub1(f"https://mcusercontent.com/5612f9987a716eb58baa95f30/images/{src}.png", f"{ASSETS}/tr-heading-{key}.png")
for m in re.finditer(r'src="https://visithighlandsnc\.github\.io/newsletter-assets/(2026-12-17/[^"]+)"', out):
    assert os.path.exists(f"{ROOT}/{m.group(1)}"), m.group(1)

os.makedirs(f"{ROOT}/issues/{ISSUE}", exist_ok=True)
open(f"{ROOT}/issues/{ISSUE}/newsletter.html", "w", encoding="utf-8").write(out)
open(f"{ROOT}/preview/{ISSUE}.html", "w", encoding="utf-8").write(out)

# --- plain text and link list, same code as last week
H = T.H
BeautifulSoup = T.BeautifulSoup
exec(compile(_text_and_links, "build_2026_12_10.py", "exec"), globals())
