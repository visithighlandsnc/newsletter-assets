"""Build the January 2027 Visit Highlands visitor newsletter (monthly).

Layout follows the Canva template (DAHcyPXV5s8): header image, intro, alternating
story cards, Talking About Our Town, partner logos, merch banner, footer.
Images are kept to the header, partner logos and merch banner (hosted here) plus
story photos already on Simpleview. Everything else is live HTML text.
"""
import os, html as H
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = "https://visithighlandsnc.github.io/newsletter-assets/visit-2027-01"
SV = "https://assets.simpleviewinc.com/simpleview/image/upload/c_fill,h_560,q_80,w_560/v1/clients/highlandsnc/"

NATURAL, FOREST, HEMLOCK, OAK, SAND, BG = "#f2edde", "#1a2e22", "#2e5940", "#2e5940", "#d4be8a", "#80918f"
MIST = "#d4be8a"; LABEL = "#826638"
SERIF, SANS = "Georgia,'Times New Roman',serif", "Arial,Helvetica,sans-serif"

INTRO_TITLE = "A Clear View of the New Year"
INTRO = [
    "One of the pleasures of beginning the year in Highlands is seeing how much of the mountains is revealed once the leaves have fallen. A familiar drive through the Cullasaja Gorge offers views of the river and cliffs largely hidden in summer. These same mountains have fascinated generations of researchers at the Highlands Biological Station, which celebrates its centennial this&nbsp;year.",
    "Town is a little quieter after the holidays, too, making winter an especially enjoyable time to return to familiar places and discover a few new favorites. Our 2027 Experience Guide has just arrived, and we hope it gives you some inspiration as you plan your next visit, perhaps in a season you’ve yet to&nbsp;experience.",
]
IMG = A + "/"
crop = lambda n, x, y: SV.replace("c_fill,h_560,q_80,w_560", f"c_fill,h_800,w_1200/c_crop,g_north_west,h_{n},w_{n},x_{x},y_{y}/c_scale,q_85,w_560")
STORIES = [
    dict(key="guide", eyebrow="Just Released", title="Meet the 2027 Experience&nbsp;Guide",
         body="The 2027 guide has arrived, with our favorite waterfalls and trails, tables worth reserving, and a few stories even longtime visitors may not know. Read it online, or order a complimentary print copy for the coffee&nbsp;table.",
         button="Read the 2027 Guide", url="https://www.highlandschamber.org/experience-guide/",
         more=("Order a free print copy", "https://square.link/u/Zy3okKFd"),
         src=IMG + "guide-opening-v2.gif", alt="Pages turning in the 2027 Visit Highlands Experience Guide"),
    dict(key="time", eyebrow="New Year, New Plans", title="Making Time for What Matters in&nbsp;2027",
         body="Most of us can name something we meant to do last year. Maybe it was the art class you kept putting off, or the fly rod still waiting in the garage. This could be the year you take that lesson at The Bascom, learn to cast on a mountain river, or stay up on Sunset Rock with the dog until the light is&nbsp;gone.",
         button="Plan Your Year", url="https://www.highlandschamber.org/articles/post/making-time-for-what-matters-in-2027/",
         src=crop(800, 285, 0) + "GN8_5709wideDog_c267c222-082d-498f-94e7-0da9af340639.jpg",
         alt="Man and his dog watching the sunset from Sunset Rock in Highlands, North Carolina"),
    dict(key="branches", eyebrow="Long Range Views", title="The Beauty of Bare&nbsp;Branches",
         body="You may know the Cullasaja Gorge by heart, but it’s another drive altogether in January, when you can see all the way down to the river. Bring your boots, too. We’ve picked five hikes with long views, including Satulah Mountain, 3&nbsp;miles round trip from&nbsp;downtown.",
         button="See the Five Hikes", url="https://www.highlandschamber.org/articles/post/the-beauty-of-bare-branches/",
         src=crop(620, 240, 180) + "hikers_and_layered_mountain_view_highlands_52_bee21a7c-09f8-4f1a-bb3f-a70d91d10b0b.jpg",
         alt="Couple looking out at Whiteside Mountain from Satulah Mountain in Highlands, North Carolina"),
    dict(key="century", eyebrow="100 Years of Science", title="A Century of Discovering&nbsp;Highlands",
         body="Highlands Biological Station began with a conversation at a picnic on Satulah Mountain in the summer of 1927. A hundred years on, scientists still come to study our salamanders and rare plants, and the Botanical Gardens are free to explore any day of the&nbsp;week.",
         button="Read the Story", url="https://www.highlandschamber.org/articles/post/a-century-of-discovering-highlands/",
         src=crop(740, 330, 60) + "Salamander_82f1dc3c-5eda-41b3-ae99-8b37da0f4857.jpg",
         alt="Red salamander on moss in Highlands, North Carolina"),
]
PRESS = [
    ("Embracing Adventure and Wellness in the Blue Ridge Mountains", "Ottawa Life Magazine",
     "https://www.traveltrektour.com/allcontent/embracing-adventure-and-wellness-in-the-blue-ridge-mountains"),
    ("Travel with Terri to Highlands, North Carolina: A Luxurious Escape in the Clouds", "Cross Timbers Gazette",
     "https://www.crosstimbersgazette.com/2026/12/05/travel-with-terri-to-highlands-north-carolina-a-luxurious-escape-in-the-clouds/"),
    ("8 Southern Hotels for an Old-Fashioned Christmas", "Taste of the South",
     "https://tasteofthesouthmagazine.com/8-southern-hotels-for-an-old-fashioned-christmas/"),
]
PARTNERS = [
    ("brysons", "Bryson's Food Store", "https://www.brysonsfoodstore.com/"),
    ("highland-peaks", "Highland Peaks Retreat", "https://highlandpeaksretreat.com/"),
    ("laurel", "The Laurel Magazine", "https://thelaurelmagazine.com/"),
]
MERCH = "https://highlands-chamber-of-commerce.square.site/"
PREHEADER = "Read our new Experience Guide, find a winter hike, and start planning your next visit."


def p(t, size=16, lh=25, color=FOREST, mb=14, align="left", font=SERIF, extra=""):
    return f'<p style="margin:0 0 {mb}px;font-family:{font};font-size:{size}px;line-height:{lh}px;color:{color};text-align:{align};{extra}">{t}</p>'


from PIL import Image as _Img


def title_img(name, alt, w, scale, center=False):
    W, Hh = _Img.open(f"{ROOT}/visit-2027-01/{name}").size
    h = round(Hh * w / W)
    alt = H.unescape(alt.replace("&nbsp;", " "))
    al = "margin:0 auto 12px;" if center else "margin:0 0 10px -4px;"
    return (f'<img alt="{H.escape(alt)}" height="{h}" src="{A}/{name}" width="{w}" '
            f'style="display:block;{al}width:{w}px;max-width:100%;height:auto;border:0;font-family:{SERIF};font-size:24px;line-height:30px;font-style:italic;color:{HEMLOCK};">')


def press_img(i, t):
    W, Hh = _Img.open(f"{ROOT}/visit-2027-01/press-{i}.png").size
    return (f'<img alt="{H.escape(t)}" height="{round(Hh * 520 / W)}" src="{A}/press-{i}.png" width="520" '
            f'style="display:block;margin:0 auto 2px;width:520px;max-width:100%;height:auto;border:0;font-family:{SERIF};font-size:19px;line-height:25px;color:{HEMLOCK};">')


def button(label, url):
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
            f'<td bgcolor="{OAK}" style="border-radius:22px;background:{OAK};">'
            f'<a href="{url}" style="display:inline-block;padding:11px 22px;font-family:{SANS};font-size:12px;line-height:14px;'
            f'letter-spacing:1.5px;text-transform:uppercase;color:#ffffff;text-decoration:none;font-weight:bold;white-space:nowrap;">{label}</a>'
            f'</td></tr></table>')


def divider():
    return (f'<tr><td style="padding:8px 0 30px;"><table role="presentation" align="center" cellpadding="0" cellspacing="0" width="76%">'
            f'<tr><td style="border-top:1px solid {MIST};font-size:0;line-height:0;height:1px;">&nbsp;</td></tr></table></td></tr>')


def story(s, flip):
    img = (f'<td class="stack" width="264" valign="middle" style="width:264px;padding:0;" dir="ltr">'
           f'<a href="{s["url"]}"><img alt="{H.escape(s["alt"])}" class="photo" height="264" src="{s["src"]}" width="264" '
           f'style="display:block;width:264px;height:264px;border:0;border-radius:2px;font-family:{SANS};font-size:13px;color:{HEMLOCK};"></a></td>')
    gut = '<td class="gut" width="28" style="width:28px;font-size:0;line-height:0;">&nbsp;</td>'
    txt = (f'<td class="stack" valign="middle" style="padding:0;" dir="ltr">'
           + p(s["eyebrow"], 11, 16, LABEL, 6, font=SANS, extra="letter-spacing:2px;text-transform:uppercase;font-weight:bold;")
           + title_img(f'title-{s["key"]}.png', s["title"], 228, 2)
           + p(s["body"], 16, 25, FOREST, 16)
           + button(s["button"], s["url"])
           + (p(f'<a href="{s["more"][1]}" style="color:{HEMLOCK};text-decoration:underline;">{s["more"][0]}</a>', 15, 22, HEMLOCK, 0, extra="padding-top:12px;") if s.get("more") else "") + '</td>')
    cells = (txt + gut + img) if flip else (img + gut + txt)
    return (f'<!-- START STORY: {s["key"]} -->\n<tr><td class="px" style="padding:0 40px 34px;">'
            f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" dir="{"rtl" if flip else "ltr"}"><tr>'
            + (img + gut + txt if not flip else img.replace('dir="ltr"', 'dir="ltr"') + gut + txt)
            + f'</tr></table></td></tr>\n<!-- END STORY: {s["key"]} -->')


def feature(s):
    """The lead story: full-width animated image with centered text below."""
    btn = button(s["button"], s["url"]).replace("<table role=\"presentation\"", "<table role=\"presentation\" align=\"center\"", 1)
    return (f'<!-- START STORY: {s["key"]} -->\n<tr><td style="padding:0 0 22px;font-size:0;line-height:0;">'
            f'<a href="{s["url"]}"><img alt="{H.escape(s["alt"])}" height="413" src="{s["src"]}" width="600" '
            f'style="display:block;width:100%;max-width:600px;height:auto;border:0;font-family:{SANS};font-size:13px;line-height:18px;color:{HEMLOCK};"></a></td></tr>'
            f'<tr><td class="px" align="center" style="padding:0 64px 32px;text-align:center;">'
            + p(s["eyebrow"], 11, 16, LABEL, 6, "center", SANS, "letter-spacing:2px;text-transform:uppercase;font-weight:bold;")
            + title_img("title-guide-v2.png", s["title"], 400, 2, True)
            + p(s["body"], 16, 25, FOREST, 16, "center") + btn
            + p(f'<a href="{s["more"][1]}" style="color:{HEMLOCK};text-decoration:underline;">{s["more"][0]}</a>', 15, 22, HEMLOCK, 0, "center", extra="padding-top:12px;")
            + f'</td></tr>\n<!-- END STORY: {s["key"]} -->')


def build():
    rows = []
    rows.append(f'<tr><td style="padding:0;font-size:0;line-height:0;"><img alt="Visit Highlands, January 2027. The latest from our corner of the Blue Ridge" '
                f'height="444" src="{A}/header-v2.jpg" width="600" style="display:block;width:100%;max-width:600px;height:auto;border:0;font-family:{SANS};font-size:16px;color:{HEMLOCK};"></td></tr>')
    rows.append(f'<tr><td class="px" align="center" style="padding:14px 56px 22px;text-align:center;">'
                + title_img("title-intro-v2.png", INTRO_TITLE, 400, 2, True)
                + f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" width="160"><tr><td style="border-top:1px solid {SAND};font-size:0;line-height:0;height:1px;">&nbsp;</td></tr></table>'
                + '<div style="height:16px;line-height:16px;font-size:0;">&nbsp;</div>'
                + "".join(p(t, 17, 27, FOREST, 12, "center") for t in INTRO) + '</td></tr>')
    rows.append(divider())
    for i, s in enumerate(STORIES):
        if i:
            rows.append(divider())
        rows.append(feature(s) if s["key"] == "guide" else story(s, i % 2 == 1))
    rows.append(divider())
    press = "".join(
        f'<tr><td align="center" style="padding:0 0 16px;text-align:center;">'
        f'<a href="{u}" style="display:block;text-decoration:none;">{press_img(i, t)}</a>'
        f'<span style="font-family:{SANS};font-size:11px;line-height:18px;letter-spacing:2px;text-transform:uppercase;color:{LABEL};font-weight:bold;">{H.escape(o)}</span></td></tr>'
        for i, (t, o, u) in enumerate(PRESS, 1))
    rows.append(f'<!-- START PRESS: Talking About Our Town -->\n<tr><td class="px" align="center" style="padding:0 56px 22px;text-align:center;">'
                + title_img("title-press.png", "Talking About Our Town", 400, 2, True)
                + f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" width="160"><tr><td style="border-top:1px solid {SAND};font-size:0;line-height:0;height:1px;">&nbsp;</td></tr></table>'
                + f'<div style="height:20px;line-height:20px;font-size:0;">&nbsp;</div><table role="presentation" align="center" cellpadding="0" cellspacing="0" width="100%">{press}</table>'
                + '</td></tr>\n<!-- END PRESS -->')
    cells = []
    for k, name, url in PARTNERS:
        cells.append(f'<td class="logo" width="50%" align="center" style="padding:0;"><a href="{url}"><img alt="{H.escape(name)}" height="110" src="{A}/logo-{k}-v2.png" width="260" '
                     f'style="display:block;width:260px;max-width:100%;height:auto;border:0;font-family:{SANS};font-size:13px;color:{NATURAL};"></a></td>')
    grid = ""
    for i in range(0, len(cells), 2):
        pair = cells[i:i + 2]
        if len(pair) == 1:
            grid += f'<tr><td colspan="2" align="center" style="padding:0;"><table role="presentation" align="center" cellpadding="0" cellspacing="0"><tr>{pair[0].replace(chr(34)+"50%"+chr(34), chr(34)+"260"+chr(34)).replace(chr(34)+"logo"+chr(34), chr(34)+"solo"+chr(34))}</tr></table></td></tr>'
        else:
            grid += f'<tr>{"".join(pair)}</tr>'
    rows.append(f'<!-- START PARTNERS -->\n<tr><td bgcolor="{FOREST}" align="center" style="background:{FOREST};padding:28px 30px 24px;text-align:center;">'
                + p("&#8226;&nbsp;&nbsp;Brought to you by our partners&nbsp;&nbsp;&#8226;", 11, 18, NATURAL, 12, "center", font=SANS,
                    extra="letter-spacing:1px;text-transform:uppercase;font-weight:bold;")
                + f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" width="100%">{grid}</table></td></tr>\n<!-- END PARTNERS -->')
    rows.append(f'<!-- MERCH PROMOTION --><tr><td style="padding:0;font-size:0;line-height:0;"><a href="{MERCH}"><img alt="Highlands Merch: Highlands merch for cold mountain days, online and in store" '
                f'height="233" src="https://visithighlandsnc.github.io/newsletter-assets/2026-12-24/banner-winter-highlands.jpg" width="600" style="display:block;width:100%;max-width:600px;height:auto;border:0;font-family:{SANS};font-size:16px;color:{HEMLOCK};"></a></td></tr>')
    foot = lambda t, mb=4: p(t, 12, 18, HEMLOCK, mb, "center", font=SANS)
    rows.append(f'<tr><td class="px" align="center" style="padding:26px 48px 26px;text-align:center;">'
                + foot("Copyright &copy; *|CURRENT_YEAR|* *|LIST:COMPANY|*. All&nbsp;rights&nbsp;reserved.")
                + "*|IFNOT:ARCHIVE_PAGE|*" + foot("*|LIST:DESCRIPTION|*") + "*|END:IF|*"
                + foot("Our mailing address&nbsp;is:") + "*|IFNOT:ARCHIVE_PAGE|*" + foot("*|LIST_ADDRESS|*", 12) + "*|END:IF|*"
                + foot("Want to change how you receive these&nbsp;emails?")
                + foot(f'You can <a href="*|UPDATE_PROFILE|*" style="color:{HEMLOCK};text-decoration:underline;">update your preferences</a>&nbsp;or&nbsp;'
                       f'<a href="*|UNSUB|*" style="color:{HEMLOCK};text-decoration:underline;">unsubscribe</a>', 0)
                + '</td></tr>')
    body = "\n".join(rows)
    return f'''<!DOCTYPE html>
<!--
VISIT HIGHLANDS VISITOR NEWSLETTER: January 2027 (monthly)
Copy the entire file into the Mailchimp HTML editor.
Images: header, title images (New Kansas Swash), partner logos and merch banner are hosted at {A}/
Story photos load from Simpleview. Everything else is live text.
Keep all Mailchimp merge tags and Outlook conditional comments.
-->
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta content="width=device-width, initial-scale=1" name="viewport">
<meta content="IE=edge" http-equiv="X-UA-Compatible">
<meta content="light" name="color-scheme">
<meta content="light" name="supported-color-schemes">
<title>Your 2027 Guide to Highlands | January 2027 | Visit Highlands</title>
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<style type="text/css">
body {{ margin:0; padding:0; }}
a {{ color:{HEMLOCK}; }}
@media (max-width: 620px) {{
.stack {{ display:block!important; width:100%!important; }}
.gut {{ display:none!important; }}
.photo {{ width:100%!important; height:auto!important; margin:0 0 18px!important; }}
.px {{ padding-left:24px!important; padding-right:24px!important; }}
.logo {{ width:50%!important; }}
.solo {{ width:160px!important; }}
.solo img {{ width:160px!important; margin:0 auto; }}
}}
</style>
</head>
<body style="margin:0;padding:0;background:{BG};">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:{BG};">{PREHEADER}</div>
<table role="presentation" bgcolor="{BG}" cellpadding="0" cellspacing="0" style="background:{BG};" width="100%">
<tr>
<td align="center" style="padding:24px 8px 24px;">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" bgcolor="{NATURAL}" cellpadding="0" cellspacing="0" style="background:{NATURAL};width:100%;max-width:600px;" width="600">
{body}
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td>
</tr>
</table>
</body>
</html>
'''


def plain():
    out = ["VISIT HIGHLANDS | January 2027", "The latest from our corner of the Blue Ridge", "", INTRO_TITLE.upper(), ""]
    clean = lambda t: H.unescape(t.replace("&nbsp;", " "))
    out += [clean(t) for t in INTRO] + [""]
    for s in STORIES:
        out += [clean(s["eyebrow"]).upper(), clean(s["title"]), clean(s["body"]), f'{clean(s["button"])}: {s["url"]}'] + ([f'{s["more"][0]}: {s["more"][1]}'] if s.get("more") else []) + [""]
    out += ["TALKING ABOUT OUR TOWN", ""] + [f"{t} ({o})\n{u}\n" for t, o, u in PRESS]
    out += ["BROUGHT TO YOU BY OUR PARTNERS", ""] + [f"{n}: {u}" for _, n, u in PARTNERS]
    out += ["", f"Highlands merch for cold mountain days, online and in store: {MERCH}", "", "Copyright *|CURRENT_YEAR|* *|LIST:COMPANY|*. All rights reserved.",
            "*|LIST_ADDRESS|*", "Update your preferences: *|UPDATE_PROFILE|*", "Unsubscribe: *|UNSUB|*"]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    d = f"{ROOT}/issues/visit-2027-01"
    os.makedirs(d, exist_ok=True)
    h = build()
    open(f"{d}/newsletter.html", "w", encoding="utf-8").write(h)
    open(f"{d}/plain-text.txt", "w", encoding="utf-8").write(plain())
    open(f"{ROOT}/preview/visit-2027-01.html", "w", encoding="utf-8").write(h)
    print("wrote", d)
