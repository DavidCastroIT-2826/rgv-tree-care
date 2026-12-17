"""Builds the static pages of the RGV Tree Care site.

Edit the content below, then run:  python3 build.py
It writes index.html, residential.html, commercial.html, gallery.html and contact.html.
"""
from html import escape as e

PHONE = "(956) 756-4128"
TEL = "+19567564128"
EMAIL = "jangel8913@gmail.com"
FB = "https://www.facebook.com/jangel8913"
GMAPS = "https://maps.google.com/?cid=5494866523919856525"
MAP_EMBED = "https://maps.google.com/maps?q=26.1704,-98.0519%20(RGV%20Tree%20Care%2C%20Donna%20TX)&z=12&output=embed"
TOWN = "Donna, TX"

CITIES = ["Donna", "Weslaco", "Alamo", "San Juan", "Pharr", "McAllen", "Edinburg", "Mission",
          "Mercedes", "Elsa", "Edcouch", "La Feria", "Progreso", "Hidalgo", "Harlingen", "Brownsville"]

# file, caption, tags (removal / trim / palm / stump), audience (res / com)
PHOTOS = [
    ("g08", "Palm trimming at a commercial property", "palm", "com"),
    ("p3", "Dead palm taken down in sections", "removal", "com"),
    ("g21", "Large oak raised and cleaned up", "trim", "res"),
    ("p4", "Climber removing a dead tree beside a home", "removal", "res"),
    ("g37", "Stump ground flush with the lawn", "stump", "res"),
    ("p8", "Palm grove trimmed on commercial grounds", "palm", "com"),
    ("g01", "Backyard palms trimmed and skinned", "palm", "res"),
    ("p7", "Root ball excavation with machinery", "stump", "com"),
    ("g34", "Front-yard oak thinned and shaped", "trim", "res"),
    ("g35", "Fan palms cleaned up at an industrial site", "palm", "com"),
    ("p2", "Tree removal, cut and stacked for haul-off", "removal", "res"),
    ("g03", "Sabal palms trimmed along a property line", "palm", "res"),
    ("g04", "Oak trimmed back from the walkway", "trim", "res"),
    ("g28", "Parking-lot palms trimmed", "palm", "com"),
    ("g24", "Stump ground out in a backyard", "stump", "res"),
    ("g23", "Oak crown thinned over a driveway", "trim", "res"),
    ("p0", "Date palm trimmed on a corner lot", "palm", "res"),
    ("g14", "Backyard palm cleanup", "palm", "res"),
    ("g38", "Queen palm trimmed", "palm", "res"),
    ("p4", None, None, None),
]
PHOTOS = [p for p in PHOTOS if p[1]]
TAGNAME = {"removal": "Tree removal", "trim": "Trimming", "palm": "Palms", "stump": "Stumps"}

SERVICES = [
    ("p3", "Tree removal",
     "Dead, leaning, storm-damaged or in the way. Large trees near homes and lines come down in sections with ropes and rigging."),
    ("g21", "Tree trimming and pruning",
     "Crown thinning, raising, deadwood and clearance from roofs, driveways and streets, cut the right way to keep trees healthy."),
    ("g01", "Palm trimming",
     "Dead fronds, seed pods and boots cleaned up on fan, sabal, date and queen palms, without over-cutting the healthy crown."),
    ("p7", "Stump removal",
     "Full extraction of the stump and root ball when you need the ground clear for concrete, a pool or new planting."),
    ("g37", "Stump grinding",
     "Stumps ground below grade and left level with the yard. Fast, tidy and far less digging than full removal."),
    ("p2", "Cleanup and haul-off",
     "Every job ends with the debris loaded up and hauled away and the yard raked clean."),
]

REVIEWS = [
    ("Jose is prompt, professional and knowledgeable about trees.",
     "He took on a large oak that hadn't been touched in years, along with overgrown flower beds.", "Dillon K.", "Local Guide"),
    ("They responded quickly, showed up on time, and got straight to work.",
     "The crew was efficient, professional, and clearly knew what they were doing.", "Soledad V.", "Google review"),
    ("Great service and response time.",
     "Called them for an emergency and they rescued a cat stuck up a palm tree in just a few minutes.", "Santiago P.", "Google review"),
]

ICON = {
    "phone": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>',
    "fb": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8V6.5c0-.8.2-1.3 1.4-1.3H17V2.2c-.3 0-1.3-.2-2.5-.2C12 2 10.5 3.5 10.5 6.2V8H8v3.2h2.5V22H14V11.2h2.7l.4-3.2z"/></svg>',
    "map": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm9 7.2L4 7.3V17h16V7.3z"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1.1-4.6A8 8 0 1 1 21 12z"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>',
}


def head(title, desc, page):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="img/g08.jpg">
<link rel="icon" href="img/logo-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"LocalBusiness","name":"RGV Tree Care","description":"Tree removal, tree trimming, palm trimming, stump removal and stump grinding in the Rio Grande Valley.","telephone":"{TEL}","email":"{EMAIL}","address":{{"@type":"PostalAddress","addressLocality":"Donna","addressRegion":"TX","addressCountry":"US"}},"areaServed":"Rio Grande Valley, Texas","openingHours":"Mo-Su 00:00-23:59","sameAs":["{FB}"],"aggregateRating":{{"@type":"AggregateRating","ratingValue":"5.0","reviewCount":"12"}}}}</script>
</head>
<body>
<div class="top"><div class="wrap"><span>Based in {TOWN} · Serving the whole Rio Grande Valley</span><span><span class="hide-sm">Open 24 hours · </span><a href="mailto:{EMAIL}">{EMAIL}</a></span></div></div>
<header class="main"><div class="wrap">
 <a class="brand" href="index.html"><img src="img/logo.png" alt="RGV Tree Care, Quality Services, Reasonable Prices" width="91" height="72"></a>
 <button class="burger" type="button" aria-label="Menu" aria-expanded="false">{ICON['menu']}</button>
 <nav class="menu">{''.join(f'<a href="{h}"{" aria-current=page" if h == page else ""}>{t}</a>' for h, t in [("index.html", "Home"), ("residential.html", "Residential"), ("commercial.html", "Commercial"), ("gallery.html", "Our Work"), ("contact.html", "Contact")])}</nav>
 <div class="hcta"><a class="btn w" href="tel:{TEL}"><small>Free Estimate</small>{PHONE}</a></div>
</div></header>
<main>
"""


def foot():
    return f"""</main>
<footer>
 <div class="wrap">
  <div class="cols">
   <div><a class="flogo" href="index.html"><img src="img/logo.png" alt="RGV Tree Care" width="110" height="86"></a>
    <p>Tree removal, trimming, palm care and stump grinding for homes, businesses, cities and school districts across the Rio Grande Valley.</p>
    <div class="social"><a href="{FB}" target="_blank" rel="noopener" aria-label="RGV Tree Care on Facebook">{ICON['fb']}</a><a href="{GMAPS}" target="_blank" rel="noopener" aria-label="RGV Tree Care on Google Maps">{ICON['map']}</a><a href="mailto:{EMAIL}" aria-label="Email RGV Tree Care">{ICON['mail']}</a></div>
   </div>
   <div><h4>Services</h4><ul><li><a href="residential.html">Residential tree service</a></li><li><a href="commercial.html">Commercial tree service</a></li><li><a href="gallery.html">Our work</a></li><li><a href="contact.html">Free estimate</a></li></ul></div>
   <div><h4>Contact</h4><ul><li><a href="tel:{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{TOWN}</li><li><a href="{GMAPS}" target="_blank" rel="noopener">Find us on Google</a></li></ul></div>
   <div><h4>Hours</h4><ul><li>Open 24 hours, 7 days a week</li><li>Call or text anytime, including storms and emergencies</li></ul><p style="margin-top:14px"><a class="btn w" href="tel:{TEL}">Call now</a></p></div>
  </div>
  <div class="legal"><span>© 2026 RGV Tree Care. All rights reserved.</span><span>Quality Services, Reasonable Prices</span></div>
 </div>
</footer>
<div class="callbar"><a href="tel:{TEL}">{ICON['phone']} Call now</a><a href="contact.html#quote">Free estimate</a></div>
<button id="chatbtn" type="button" aria-expanded="false" aria-controls="chat">{ICON['chat']}Chat with us</button>
<div id="chat" role="dialog" aria-label="Chat assistant">
 <div class="ct"><div><b>RGV Tree Care assistant</b><small>Here to help 24/7</small></div><button type="button" id="chatx" aria-label="Close chat">×</button></div>
 <div id="msgs" aria-live="polite"></div>
 <div class="qr" id="qr"></div>
 <form id="chatf"><input id="chatin" placeholder="Type a message" aria-label="Message" autocomplete="off"><button>Send</button></form>
</div>
<div class="lb" id="lb" role="dialog" aria-label="Photo viewer"><img alt=""><p></p><button class="x" type="button" aria-label="Close">×</button><button class="pv" type="button" aria-label="Previous photo">‹</button><button class="nx" type="button" aria-label="Next photo">›</button></div>
<script src="js/site.js"></script>
</body>
</html>
"""


def hero(img, title, tag, text, short=False, pos="center"):
    return f"""<div class="hero{' short' if short else ''}" style="background-image:url(img/{img}.jpg);background-position:{pos}">
 <div class="wrap"><div class="panel">
  <h1>{title}</h1>
  <span class="tag">{tag}</span>
  <p>{text}</p>
  <div class="ctas"><a class="btn w" href="#quote">Get a free estimate</a><a class="link" href="tel:{TEL}" style="color:#fff">Call {PHONE} {ICON['arrow']}</a></div>
 </div></div>
</div>
"""


STRIP = f"""<div class="strip"><div class="wrap">
 <div><b>20+</b><span>Years of experience</span></div>
 <div><b>5.0 ★</b><span>Google rating</span></div>
 <div><b>24/7</b><span>Open every day</span></div>
 <div><b>Free</b><span>Estimates Valley-wide</span></div>
</div></div>
"""


def gallery(items, filters=True, full_link=False):
    f = ""
    if filters:
        f = '<div class="filters"><button type="button" data-f="all" aria-pressed="true">All work</button>' + "".join(
            f'<button type="button" data-f="{k}" aria-pressed="false">{v}</button>' for k, v in TAGNAME.items()) + "</div>"
    g = '<div class="gallery">' + "".join(
        f'<button type="button" data-full="img/{p}.jpg" data-cap="{e(c)}" data-tags="{t} {a}"><img src="img/{p}.jpg" alt="{e(c)}" loading="lazy"><span class="cap">{e(c)}</span></button>'
        for p, c, t, a in items) + "</div>"
    more = f'<p style="margin-top:26px"><a class="btn og" href="gallery.html">See all our work</a></p>' if full_link else ""
    return f + g + more


def before_after(pairs):
    return '<div class="ba">' + "".join(
        f'<figure><div class="pair"><div><span>Before</span><img src="img/{b}.jpg" alt="{e(t)}, before" loading="lazy"></div><div><span>After</span><img src="img/{a}.jpg" alt="{e(t)}, after" loading="lazy"></div></div><figcaption>{e(t)}<small>{e(s)}</small></figcaption></figure>'
        for b, a, t, s in pairs) + "</div>"


BA = [
    ("g30", "p8", "Commercial palm grove", "Dead fronds and seed stalks cleared from a full stand of palms."),
    ("g36", "g35", "Industrial site palms", "Overgrown skirts of dead fronds cut back to clean, safe trunks."),
    ("p2", "g37", "Backyard removal to finished lawn", "The tree came down, the stump was ground, and the yard was left level."),
]


def reviews():
    return '<div class="reviews">' + "".join(
        f'<blockquote><span class="stars" aria-label="5 stars">★★★★★</span><p><b>“{e(q)}”</b> {e(r)}</p><cite>{e(n)}<small>{e(s)}</small></cite></blockquote>'
        for q, r, n, s in REVIEWS) + "</div>"


def area_map():
    return f"""<div class="area">
 <div class="info">
  <h3>Based in {TOWN}</h3>
  <p style="margin-top:10px;color:var(--mut)">We cover Hidalgo and Cameron counties. If your town isn't listed, call. We probably come out there too.</p>
  <div class="cities">{''.join(f'<span>{c}</span>' for c in CITIES)}</div>
  <dl><dt>Phone</dt><dd><a href="tel:{TEL}">{PHONE}</a></dd><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd><dt>Hours</dt><dd>Open 24 hours</dd></dl>
  <p style="margin-top:22px"><a class="btn og" href="{GMAPS}" target="_blank" rel="noopener">{ICON['map']} Open in Google Maps</a></p>
 </div>
 <iframe title="Map of RGV Tree Care in {TOWN}" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
</div>
"""


def quote_form(kind):
    res = kind == "Residential"
    com = kind == "Commercial"
    svcs = ["Tree removal", "Tree trimming", "Palm trimming", "Stump removal", "Stump grinding", "Storm or emergency"]
    if com:
        svcs += ["Recurring maintenance", "Lot or line clearing", "Not sure yet"]
    else:
        svcs += ["Cleanup and haul-off", "Senior discount", "Not sure yet"]
    chips = "".join(f'<label><input type="checkbox" name="service" value="{s}">{s}</label>' for s in svcs)

    def sel(name, label, opts):
        return f'<label class="f">{label}<select name="{name}" data-label="{label}">' + "".join(f"<option>{o}</option>" for o in opts) + "</select></label>"

    if com:
        org = f"""<div class="grid2"><label class="f">Company or agency <span class="opt">(optional)</span><input name="company" data-label="Company" autocomplete="organization"></label>
{sel('ptype', 'Property type', ['Business or retail', 'Office or industrial', 'HOA or apartment complex', 'City or county', 'School district', 'Church', 'Other'])}</div>
<div class="grid2">{sel('qty', 'How many trees?', ['1 to 5', '6 to 20', '21 to 50', 'More than 50'])}
{sel('billing', 'Paperwork needed', ['Just a quote', 'Formal bid', 'Purchase order', 'Certificate of insurance', 'Not sure'])}</div>"""
    else:
        org = f"""<div class="grid2">{sel('qty', 'How many trees or stumps?', ['1', '2 to 3', '4 to 10', 'More than 10'])}
{sel('ht', 'About how tall?', ['Under 15 ft', '15 to 30 ft', '30 to 50 ft', 'Over 50 ft', 'Not sure'])}</div>
<div class="grid2">{sel('risk', 'Near anything?', ['Open yard', 'Near the house', 'Near a fence or pool', 'Near power lines', 'Not sure'])}
{sel('when', 'When do you need it?', ['As soon as possible', 'Within 2 weeks', 'This month', 'Just getting prices'])}</div>"""
    if com:
        org += f"""<div class="grid2">{sel('when', 'Timing', ['As soon as possible', 'This month', 'Next quarter', 'Ongoing schedule', 'Just budgeting'])}
<label class="f">Your title <span class="opt">(optional)</span><input name="title" data-label="Title" autocomplete="organization-title"></label></div>"""
    choose = ""
    if kind == "General":
        choose = sel("kind", "This is for a", ["Home", "Business", "City or school district"])
    return f"""<form class="qform" data-kind="{kind}" novalidate>
 <h3>{'Request your free estimate' if not com else 'Request a commercial estimate'}</h3>
 <p class="hint">{'Takes about a minute. We reply fast, usually the same day.' if not com else 'Tell us about the property. We can work with bids, POs and recurring service.'}</p>
 {choose}
 <fieldset class="svc"><legend>What do you need?</legend><div class="chips">{chips}</div></fieldset>
 {org}
 <div class="grid2"><label class="f">Street address <span class="opt">(optional)</span><input name="address" data-label="Address" autocomplete="street-address"></label>
 <label class="f">City<input name="city" data-label="City" list="cities-{kind}" autocomplete="address-level2"></label></div>
 <datalist id="cities-{kind}">{''.join(f'<option value="{c}">' for c in CITIES)}</datalist>
 <label class="f">Anything else we should know? <span class="opt">(optional)</span><textarea name="notes" data-label="Notes" placeholder="{'Gate code, dogs in the yard, leaning tree, etc.' if not com else 'Number of sites, access hours, safety requirements, etc.'}"></textarea></label>
 <label class="f">Photos <span class="opt">(optional, they help us price it)</span><input type="file" accept="image/*" multiple></label>
 <div class="thumbs"></div>
 <div class="grid2" style="margin-top:14px"><label class="f">{'Contact name' if com else 'Your name'}<input name="name" data-label="Name" autocomplete="name"></label>
 <label class="f">Phone<input name="phone" data-label="Phone" type="tel" autocomplete="tel" placeholder="(956) 555-0123"></label></div>
 <div class="grid2"><label class="f">Email <span class="opt">(optional)</span><input name="email" data-label="Email" type="email" autocomplete="email"></label>
 {sel('pref', 'Best way to reach you', ['Text message', 'Phone call', 'Email'])}</div>
 <p class="err" role="alert"></p>
 <button class="btn g" type="submit" style="width:100%">Send my request</button>
 <div class="done" role="status"><div class="ok">{ICON['check']}</div><h3>Almost done</h3><p style="margin-top:10px">Your email app should open with your request filled in. Press send there and we'll get back to you fast.</p><p>If it didn't open, <a class="mail" href="#">tap here to try again</a>, or call or text <a href="tel:{TEL}">{PHONE}</a>.</p></div>
</form>
"""


def quote_section(kind, title, aside_points):
    return f"""<section class="soft" id="quote"><div class="wrap">
 <span class="eyebrow">Free estimate</span><h2>{title}</h2>
 <div class="qwrap">
  {quote_form(kind)}
  <aside class="aside">
   <h3>Rather talk to someone?</h3>
   <a class="big" href="tel:{TEL}">{PHONE}</a>
   <p style="color:#d6e3d6;margin-top:-8px">Call or text. Open 24 hours.</p>
   <hr>
   <h3>What you can expect</h3>
   <ul>{''.join(f'<li>{p}</li>' for p in aside_points)}</ul>
   <a class="btn o" href="{FB}" target="_blank" rel="noopener">{ICON['fb']} See us on Facebook</a>
  </aside>
 </div>
</div></section>
"""


BAND = f"""<div class="band"><div class="wrap">
 <div><h2>Got a tree problem?</h2><p>Free estimates anywhere in the Valley. Senior discounts available.</p></div>
 <div class="ctas"><a class="btn w" href="contact.html#quote">Get a free estimate</a><a class="btn o" href="tel:{TEL}">Call {PHONE}</a></div>
</div></div>
"""


def page_home():
    cards = "".join(
        f'<article class="card"><img src="img/{i}.jpg" alt="{e(t)}" loading="lazy"><div class="body"><h3>{t}</h3><p>{d}</p><a class="link" href="contact.html#quote">Get a quote {ICON["arrow"]}</a></div></article>'
        for i, t, d in SERVICES[:4])
    cards2 = "".join(
        f'<article class="card"><img src="img/{i}.jpg" alt="{e(t)}" loading="lazy"><div class="body"><h3>{t}</h3><p>{d}</p><a class="link" href="contact.html#quote">Get a quote {ICON["arrow"]}</a></div></article>'
        for i, t, d in SERVICES[4:])
    return head("RGV Tree Care | Tree Service in Donna, TX and the Rio Grande Valley",
                "RGV Tree Care in Donna, TX: tree removal, tree trimming, palm trimming, stump removal and stump grinding across the Rio Grande Valley. 5.0 stars on Google. Open 24 hours. Free estimates: (956) 756-4128.",
                "index.html") + hero(
        "g08", "Professional tree service across the Rio Grande Valley", f"Based in {TOWN}",
        "Tree removal, trimming, palm care and stump grinding for homeowners, businesses, cities and school districts. 20+ years of experience, 5.0 stars on Google, and free estimates Valley-wide.",
        pos="center 30%").replace('href="#quote"', 'href="contact.html#quote"') + STRIP + f"""
<section><div class="wrap split">
 <div class="stack2"><img src="img/p4.jpg" alt="RGV Tree Care climber removing a dead tree" loading="lazy"><img src="img/g21.jpg" alt="Large oak after trimming" loading="lazy"></div>
 <div>
  <span class="eyebrow">Quality services, reasonable prices</span>
  <h2>Local crew. Done right. Cleaned up.</h2>
  <p class="lead" style="margin-top:18px">RGV Tree Care is a Valley-owned tree service run by Jose Angel and his crew. We handle everything from a single backyard palm to public contracts for local cities and school districts, and we leave every property cleaner than we found it.</p>
  <ul class="checks"><li>Residential</li><li>Commercial</li><li>Tree removal</li><li>Tree trimming</li><li>Palm trimming</li><li>Stump grinding</li><li>Storm cleanup</li><li>Senior discounts</li></ul>
  <a class="btn g" href="contact.html#quote">Get a free estimate</a>
 </div>
</div></section>

<section class="soft"><div class="wrap">
 <span class="eyebrow">What we do</span><h2>Tree services</h2>
 <p class="lead" style="margin-top:14px">Every job includes cleanup and haul-off. Estimates are always free.</p>
 <div class="cards">{cards}</div>
 <div class="cards" style="grid-template-columns:repeat(2,minmax(0,1fr));margin-top:24px">{cards2}</div>
</div></section>

<div class="tiles">
 <a class="tile" href="residential.html" style="background-image:url(img/g34.jpg)"><div class="in"><span class="eyebrow" style="color:#cfe5b4">For homeowners</span><h2>Residential tree service</h2><p>Trimming, removals, palms and stumps for your home, with senior discounts and free estimates.</p><span class="btn w">Residential services</span></div></a>
 <a class="tile" href="commercial.html" style="background-image:url(img/p8.jpg)"><div class="in"><span class="eyebrow" style="color:#cfe5b4">For businesses and agencies</span><h2>Commercial tree service</h2><p>Trusted on contracts with local cities and school districts. Bids, POs and recurring maintenance.</p><span class="btn w">Commercial services</span></div></a>
</div>

<section><div class="wrap">
 <span class="eyebrow">Before and after</span><h2>See the difference</h2>
 {before_after(BA)}
</div></section>

<section class="soft"><div class="wrap">
 <span class="eyebrow">Recent projects</span><h2>Our work</h2>
 <p class="lead" style="margin-top:14px">Real jobs from our crew across the Valley. Tap a photo to see it larger.</p>
 {gallery(PHOTOS[:12], filters=False, full_link=True)}
</div></section>

<section class="dark"><div class="wrap">
 <span class="eyebrow">How it works</span><h2>From call to cleanup</h2>
 <div class="steps">
  <div><b>1</b><h3>Reach out</h3><p>Call, text, chat, or send the quote form with a few photos.</p></div>
  <div><b>2</b><h3>Free estimate</h3><p>We look at the job and give you a clear, upfront price.</p></div>
  <div><b>3</b><h3>We do the work</h3><p>Trained climbers and the right equipment, scheduled around you.</p></div>
  <div><b>4</b><h3>Clean and done</h3><p>Debris hauled off, stumps ground if you want, yard raked clean.</p></div>
 </div>
</div></section>

<section><div class="wrap">
 <span class="eyebrow">Reviews</span><h2>5.0 stars from every Google review</h2>
 <a class="gbadge" href="{GMAPS}" target="_blank" rel="noopener"><b>5.0</b><span><span style="color:#e3a400;letter-spacing:2px">★★★★★</span><br>12 reviews on Google</span></a>
 {reviews()}
</div></section>

<section class="soft"><div class="wrap">
 <span class="eyebrow">Service area</span><h2>Serving the Rio Grande Valley</h2>
 {area_map()}
</div></section>
""" + BAND + foot()


def page_res():
    items = [p for p in PHOTOS if p[3] == "res"]
    return head("Residential Tree Service | RGV Tree Care, Donna TX",
                "Residential tree removal, trimming, palm trimming and stump grinding for homeowners in Donna, Weslaco, McAllen and across the Rio Grande Valley. Free estimates and senior discounts.",
                "residential.html") + hero(
        "g34", "Residential tree service", "For homeowners across the Valley",
        "Keep your trees healthy and your home safe. We trim, remove and clean up, then haul it all away. Free estimates and senior discounts.",
        short=True, pos="center 35%") + STRIP + f"""
<section><div class="wrap split">
 <div>
  <span class="eyebrow">Your yard, handled</span>
  <h2>Tree care for your home</h2>
  <p class="lead" style="margin-top:18px">Overgrown oaks over the roof, palms dropping dead fronds, a stump in the middle of the lawn. We take care of it safely and leave your yard clean.</p>
  <ul class="checks one">
   <li>Tree trimming and crown thinning, cut to keep the tree healthy</li>
   <li>Palm trimming for fan, sabal, date and queen palms</li>
   <li>Dead or leaning tree removal, in sections near the house</li>
   <li>Stump grinding and full stump removal</li>
   <li>Storm damage cleanup, 24 hours a day</li>
   <li>Free estimates and senior discounts</li>
  </ul>
  <a class="btn g" href="#quote">Get my free estimate</a>
 </div>
 <div class="stack2"><img src="img/g01.jpg" alt="Backyard palms trimmed" loading="lazy"><img src="img/g37.jpg" alt="Stump ground flush with the lawn" loading="lazy"></div>
</div></section>

<section class="soft"><div class="wrap">
 <span class="eyebrow">Recent residential jobs</span><h2>Homes we've worked on</h2>
 {gallery(items, filters=False)}
</div></section>

<section><div class="wrap">
 <span class="eyebrow">Reviews</span><h2>What homeowners say</h2>
 {reviews()}
</div></section>
""" + quote_section("Residential", "Get your residential estimate",
                    ["A quick call or text to confirm the details", "A clear price before any work starts",
                     "Full cleanup and haul-off included", "Senior discounts available"]) + foot()


def page_com():
    items = [p for p in PHOTOS if p[3] == "com"]
    return head("Commercial Tree Service | RGV Tree Care, Donna TX",
                "Commercial tree service for businesses, property managers, HOAs, cities and school districts in the Rio Grande Valley. Palm trimming, removals, stump grinding and recurring maintenance.",
                "commercial.html") + hero(
        "p8", "Commercial tree service", "Businesses, HOAs, cities and school districts",
        "We already work on contracts with local cities and school districts. We can handle your grounds too, from one-time removals to recurring palm and tree maintenance.",
        short=True, pos="center 40%") + STRIP + f"""
<section><div class="wrap split">
 <div class="stack2"><img src="img/g08.jpg" alt="Commercial palm trimming" loading="lazy" style="object-position:30% center"><img src="img/g35.jpg" alt="Palms trimmed at an industrial site" loading="lazy"></div>
 <div>
  <span class="eyebrow">Public and private grounds</span>
  <h2>A crew you can put on contract</h2>
  <p class="lead" style="margin-top:18px">Municipal right-of-ways, school campuses, shopping centers, apartment complexes and industrial yards. We work around your hours and keep the site safe and clean.</p>
  <ul class="checks one">
   <li>Contract work for local cities and school districts</li>
   <li>Palm trimming for parking lots, entrances and campuses</li>
   <li>Hazard tree removal and storm response</li>
   <li>Stump grinding and root removal with machinery</li>
   <li>Recurring maintenance schedules</li>
   <li>Formal bids and purchase orders</li>
  </ul>
  <a class="btn g" href="#quote">Request a commercial estimate</a>
 </div>
</div></section>

<section class="soft"><div class="wrap">
 <span class="eyebrow">Before and after</span><h2>Commercial results</h2>
 {before_after(BA[:2])}
</div></section>

<section><div class="wrap">
 <span class="eyebrow">Recent commercial jobs</span><h2>Grounds we've worked on</h2>
 {gallery(items, filters=False)}
</div></section>
""" + quote_section("Commercial", "Get your commercial estimate",
                    ["A site visit at a time that works for you", "Written estimates, bids and POs",
                     "Work scheduled around your hours", "One-time jobs or recurring service"]) + foot()


def page_gallery():
    return head("Our Work | RGV Tree Care, Donna TX",
                "Photos of tree removal, tree trimming, palm trimming and stump grinding jobs by RGV Tree Care across the Rio Grande Valley.",
                "gallery.html") + hero(
        "g03", "Our work", "Real jobs from our crew",
        "Browse removals, trimming, palm care and stump work from homes and commercial properties across the Valley.",
        short=True, pos="center 35%").replace('href="#quote"', 'href="contact.html#quote"') + f"""
<section><div class="wrap">
 <span class="eyebrow">Before and after</span><h2>See the difference</h2>
 {before_after(BA)}
</div></section>
<section class="soft"><div class="wrap">
 <span class="eyebrow">Project photos</span><h2>Browse by service</h2>
 {gallery(PHOTOS)}
 <p style="margin-top:28px"><a class="btn og" href="{FB}" target="_blank" rel="noopener">{ICON['fb']} More photos and videos on Facebook</a></p>
</div></section>
""" + BAND + foot()


def page_contact():
    return head("Contact and Free Estimates | RGV Tree Care, Donna TX",
                "Get a free tree service estimate from RGV Tree Care in Donna, TX. Call or text (956) 756-4128, open 24 hours, or send a quote request online.",
                "contact.html") + hero(
        "g21", "Free estimates", f"Call or text {PHONE}",
        "Open 24 hours. Send the form below, or call, text or email and we'll get back to you fast.",
        short=True, pos="center 30%") + quote_section("General", "Request your free estimate",
        ["A quick call or text to confirm the details", "A clear price before any work starts",
         "Full cleanup and haul-off included", "Need a bid or PO? Use the commercial form."]).replace(
        "<h3>What you can expect</h3>", '<h3>What you can expect</h3>').replace(
        "Need a bid or PO? Use the commercial form.", 'Need a bid or PO? Use the <a href="commercial.html#quote">commercial form</a>.') + f"""
<section><div class="wrap">
 <span class="eyebrow">Find us</span><h2>Based in {TOWN}</h2>
 {area_map()}
</div></section>
""" + foot()


for name, fn in [("index.html", page_home), ("residential.html", page_res), ("commercial.html", page_com),
                 ("gallery.html", page_gallery), ("contact.html", page_contact)]:
    with open(name, "w") as fh:
        fh.write(fn())
    print("wrote", name)
