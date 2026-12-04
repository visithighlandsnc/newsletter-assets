"""Build the December 2026 Visit Highlands visitor newsletter (monthly).

Layout follows the Canva template (DAHcyPXV5s8): header image, intro, alternating
story cards, Talking About Our Town, partner logos, merch banner, footer.
Images are kept to the header, partner logos and merch banner (hosted here) plus
story photos already on Simpleview. Everything else is live HTML text.
"""
import os, html as H
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = "https://visithighlandsnc.github.io/newsletter-assets/visit-2026-12"
SV = "https://assets.simpleviewinc.com/simpleview/image/upload/c_fill,h_560,q_80,w_560/v1/clients/highlandsnc/"

NATURAL, FOREST, HEMLOCK, OAK, SAND, BG = "#f2edde", "#1a2e22", "#2e5940", "#7a3320", "#dce6e4", "#2e5940"
MIST = "#80918f"
SERIF, SANS = "Georgia,'Times New Roman',serif", "Arial,Helvetica,sans-serif"

INTRO_TITLE = "Holidays in Highlands"
INTRO = [
    "If you know Highlands best in summer or fall, winter is worth a trip of its own. The trails and rivers are quiet, and Main Street is dressed for the&nbsp;holidays.",
    "This month, we&#8217;re sharing a few reasons to come back before spring, along with the dates to save for next&nbsp;year.",
]
STORIES = [
    dict(key="waterfalls", eyebrow="A Cold Weather Walk", title="The Wonder of Winter&nbsp;Waterfalls",
         body="You may know Dry Falls and Bridal Veil Falls from a summer drive down U.S. 64. After a few days below freezing, both look completely different, with ice along the rock and water still running down the middle. Neither takes a hike to&nbsp;see.",
         button="See the Falls", url="https://www.highlandschamber.org/articles/post/winter-wonder-waterfalls/",
         img="Frozen_Dry_Falls_Always_Credit_Robert_J_Wagner__785bc05e-0bab-4635-8073-74cbf4ce8086.jpg",
         alt="Ice formations at Dry Falls near Highlands, North Carolina. Photo by Robert J. Wagner"),
    dict(key="gifts", eyebrow="Shop Main Street", title="Holiday Gifts From Highlands&nbsp;Shops",
         body="For the family and friends who love Highlands as much as you do, our gift guide has picks from more than 20 local shops, galleries, and outfitters, sorted by who you&#8217;re shopping&nbsp;for.",
         button="Browse the Gift Guide", url="https://www.highlandschamber.org/articles/post/holiday-gift-guide/",
         img="one_wicker_1795551a-7a9d-4f0d-b3a2-16b905e8724b.jpg",
         alt="Artisan cheeses and gift baskets at One Wicker Cheese Co. in Highlands, North Carolina"),
    dict(key="angler", eyebrow="On the River", title="The Off Season&nbsp;Angler",
         body="If you&#8217;ve always meant to try fly fishing, winter is a good time to start. Trout in the Cullasaja and upper Chattooga keep feeding through the cold months, and with the rivers empty, local guides have time to work on your&nbsp;cast.",
         button="Plan a Fishing Trip", url="https://www.highlandschamber.org/articles/post/the-off-season-angler/",
         img="winter_fly_fishing_2__2bc942ad-c55e-49f9-91c9-ea378430988a.jpg",
         alt="Angler casting a fly rod in the snow near Highlands, North Carolina"),
    dict(key="2027", eyebrow="Mark Your Calendar", title="Save the Dates: Highlands in&nbsp;2027",
         body="Highlands Biological Station turns 100 in 2027. Our preview of the year has the dates for the summer concerts, the Motoring Festival, the Chamber Music Festival, and Porchfest, so you can plan your next visit around your&nbsp;favorites.",
         button="See the 2027 Dates", url="https://www.highlandschamber.org/articles/post/highlands-2027/",
         img="Kelsey_Music_July_4__a58aae01-24f8-4b93-9f74-a7a01bd463ff.jpg",
         alt="Crowd at a summer concert in Kelsey-Hutchinson Founders Park, Highlands, North Carolina"),
]
PRESS = [
    ("Top Five Luxury Spa Getaways in the Southeast", "USA Today",
     "https://www.usatoday.com/story/studiog/travel/2026/11/20/top-five-luxury-spa-getaways-in-the-southeast/91004690007/"),
    ("Highland Fling", "Sophisticated Living Nashville", "https://www.sophisticatedlivingmag.com/home/nashville"),
    ("Autumn Issue", "HDG Magazine", "https://www.flipsnack.com/E8D7E5B569B/hdg-magazine-autumn-issue?p=22"),
    ("Some of the Most Charming Weekend Getaways in America Are Hiding in These North Carolina Towns", "Ever After in the Woods",
     "https://everafterinthewoods.com/some-of-the-most-charming-weekend-getaways-in-america-are-hiding-in-these-north-carolina-towns-95f7f913/"),
]
PARTNERS = [
    ("dutchmans", "Dutchmans Casual Living", "https://dutchmanscasualliving.com/"),
    ("sothebys", "Highlands Sotheby's International Realty", "http://www.sothebysrealty.com/highlandssir"),
    ("first-bank", "First Bank", "https://www.localfirstbank.com/"),
    ("old-edwards", "Old Edwards Inn and Spa", "https://www.oldedwardsinn.com/"),
    ("landmark", "Landmark", "https://www.landmarkrg.com/"),
]
MERCH = "https://highlands-chamber-of-commerce.square.site/"
PREHEADER = "Frozen waterfalls, winter trout and the shops on Main Street."


def p(t, size=16, lh=25, color=FOREST, mb=14, align="left", font=SERIF, extra=""):
    return f'<p style="margin:0 0 {mb}px;font-family:{font};font-size:{size}px;line-height:{lh}px;color:{color};text-align:{align};{extra}">{t}</p>'


from PIL import Image as _Img


def title_img(name, alt, w, scale, center=False):
    W, Hh = _Img.open(f"{ROOT}/visit-2026-12/{name}").size
    h = round(Hh * w / W)
    alt = H.unescape(alt.replace("&nbsp;", " "))
    al = "margin:0 auto 12px;" if center else "margin:0 0 10px -4px;"
    return (f'<img alt="{H.escape(alt)}" height="{h}" src="{A}/{name}" width="{w}" '
            f'style="display:block;{al}width:{w}px;max-width:100%;height:auto;border:0;font-family:{SERIF};font-size:24px;line-height:30px;font-style:italic;color:{HEMLOCK};">')


def press_img(i, t):
    W, Hh = _Img.open(f"{ROOT}/visit-2026-12/press-{i}.png").size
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
           f'<a href="{s["url"]}"><img alt="{H.escape(s["alt"])}" class="photo" height="264" src="{SV}{s["img"]}" width="264" '
           f'style="display:block;width:264px;height:264px;border:0;border-radius:2px;font-family:{SANS};font-size:13px;color:{HEMLOCK};"></a></td>')
    gut = '<td class="gut" width="28" style="width:28px;font-size:0;line-height:0;">&nbsp;</td>'
    txt = (f'<td class="stack" valign="middle" style="padding:0;" dir="ltr">'
           + p(s["eyebrow"], 11, 16, OAK, 6, font=SANS, extra="letter-spacing:2px;text-transform:uppercase;font-weight:bold;")
           + title_img(f'title-{s["key"]}.png', s["title"], 228, 2)
           + p(s["body"], 16, 25, FOREST, 16)
           + button(s["button"], s["url"]) + '</td>')
    cells = (txt + gut + img) if flip else (img + gut + txt)
    return (f'<!-- START STORY: {s["key"]} -->\n<tr><td class="px" style="padding:0 40px 34px;">'
            f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" dir="{"rtl" if flip else "ltr"}"><tr>'
            + (img + gut + txt if not flip else img.replace('dir="ltr"', 'dir="ltr"') + gut + txt)
            + f'</tr></table></td></tr>\n<!-- END STORY: {s["key"]} -->')


def build():
    rows = []
    rows.append(f'<tr><td style="padding:0;font-size:0;line-height:0;"><img alt="Visit Highlands, December 2026. The latest from our corner of the Blue Ridge" '
                f'height="444" src="{A}/header-v2.png" width="600" style="display:block;width:100%;max-width:600px;height:auto;border:0;font-family:{SANS};font-size:16px;color:{HEMLOCK};"></td></tr>')
    rows.append(f'<tr><td class="px" align="center" style="padding:14px 56px 22px;text-align:center;">'
                + title_img("title-intro.png", INTRO_TITLE, 400, 2, True)
                + f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" width="160"><tr><td style="border-top:1px solid {SAND};font-size:0;line-height:0;height:1px;">&nbsp;</td></tr></table>'
                + '<div style="height:16px;line-height:16px;font-size:0;">&nbsp;</div>'
                + "".join(p(t, 17, 27, FOREST, 12, "center") for t in INTRO) + '</td></tr>')
    rows.append(divider())
    for i, s in enumerate(STORIES):
        if i:
            rows.append(divider())
        rows.append(story(s, i % 2 == 1))
    rows.append(divider())
    press = "".join(
        f'<tr><td align="center" style="padding:0 0 16px;text-align:center;">'
        f'<a href="{u}" style="display:block;text-decoration:none;">{press_img(i, t)}</a>'
        f'<span style="font-family:{SANS};font-size:11px;line-height:18px;letter-spacing:2px;text-transform:uppercase;color:{OAK};font-weight:bold;">{H.escape(o)}</span></td></tr>'
        for i, (t, o, u) in enumerate(PRESS, 1))
    rows.append(f'<!-- START PRESS: Talking About Our Town -->\n<tr><td class="px" align="center" style="padding:0 56px 22px;text-align:center;">'
                + title_img("title-press.png", "Talking About Our Town", 400, 2, True)
                + f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" width="160"><tr><td style="border-top:1px solid {SAND};font-size:0;line-height:0;height:1px;">&nbsp;</td></tr></table>'
                + f'<div style="height:20px;line-height:20px;font-size:0;">&nbsp;</div><table role="presentation" align="center" cellpadding="0" cellspacing="0" width="100%">{press}</table>'
                + '</td></tr>\n<!-- END PRESS -->')
    cells = []
    for k, name, url in PARTNERS:
        cells.append(f'<td class="logo" width="50%" align="center" style="padding:0;"><a href="{url}"><img alt="{H.escape(name)}" height="121" src="{A}/logo-{k}-v2.png" width="260" '
                     f'style="display:block;width:260px;max-width:100%;height:auto;border:0;font-family:{SANS};font-size:13px;color:{FOREST};"></a></td>')
    grid = ""
    for i in range(0, len(cells), 2):
        pair = cells[i:i + 2]
        if len(pair) == 1:
            grid += f'<tr><td colspan="2" align="center" style="padding:0;"><table role="presentation" align="center" cellpadding="0" cellspacing="0"><tr>{pair[0].replace(chr(39)+"50%"+chr(39),"")}</tr></table></td></tr>'
        else:
            grid += f'<tr>{"".join(pair)}</tr>'
    rows.append(f'<!-- START PARTNERS -->\n<tr><td bgcolor="{SAND}" align="center" style="background:{SAND};padding:26px 30px 22px;text-align:center;">'
                + p("&#8226;&nbsp;&nbsp;Brought to you by our partners&nbsp;&nbsp;&#8226;", 12, 18, FOREST, 6, "center", font=SANS,
                    extra="letter-spacing:2px;text-transform:uppercase;font-weight:bold;")
                + f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" width="100%">{grid}</table></td></tr>\n<!-- END PARTNERS -->')
    rows.append(f'<!-- MERCH PROMOTION --><tr><td style="padding:0;font-size:0;line-height:0;"><a href="{MERCH}"><img alt="Holiday gifts from Highlands. Shop official Highlands merchandise" '
                f'height="188" src="{A}/merch-banner-v2.jpg" width="600" style="display:block;width:100%;max-width:600px;height:auto;border:0;font-family:{SANS};font-size:16px;color:{HEMLOCK};"></a></td></tr>')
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
VISIT HIGHLANDS VISITOR NEWSLETTER: December 2026 (monthly)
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
<title>One More Trip Before Spring | December 2026 | Visit Highlands</title>
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<style type="text/css">
body {{ margin:0; padding:0; }}
a {{ color:{HEMLOCK}; }}
@media (max-width: 620px) {{
.stack {{ display:block!important; width:100%!important; }}
.gut {{ display:none!important; }}
.photo {{ width:100%!important; height:auto!important; margin:0 0 18px!important; }}
.px {{ padding-left:24px!important; padding-right:24px!important; }}
.logo {{ display:inline-block!important; width:50%!important; }}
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
    out = ["VISIT HIGHLANDS | December 2026", "The latest from our corner of the Blue Ridge", "", INTRO_TITLE.upper(), ""]
    clean = lambda t: H.unescape(t.replace("&nbsp;", " "))
    out += [clean(t) for t in INTRO] + [""]
    for s in STORIES:
        out += [clean(s["eyebrow"]).upper(), clean(s["title"]), clean(s["body"]), f'{clean(s["button"])}: {s["url"]}', ""]
    out += ["TALKING ABOUT OUR TOWN", ""] + [f"{t} ({o})\n{u}\n" for t, o, u in PRESS]
    out += ["BROUGHT TO YOU BY OUR PARTNERS", ""] + [f"{n}: {u}" for _, n, u in PARTNERS]
    out += ["", f"Holiday gifts from Highlands: {MERCH}", "", "Copyright *|CURRENT_YEAR|* *|LIST:COMPANY|*. All rights reserved.",
            "*|LIST_ADDRESS|*", "Update your preferences: *|UPDATE_PROFILE|*", "Unsubscribe: *|UNSUB|*"]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    d = f"{ROOT}/issues/visit-2026-12"
    os.makedirs(d, exist_ok=True)
    h = build()
    open(f"{d}/newsletter.html", "w", encoding="utf-8").write(h)
    open(f"{d}/plain-text.txt", "w", encoding="utf-8").write(plain())
    open(f"{ROOT}/preview/visit-2026-12.html", "w", encoding="utf-8").write(h)
    print("wrote", d)
