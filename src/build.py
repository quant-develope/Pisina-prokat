#!/usr/bin/env python3
"""Static site generator for the third pools site, Pisina Prokat - Spartakos (Greek + English).

Run: python3 src/build.py   (rewrites ../site, which the Cloudflare worker serves as-is)
Content: content_el.py / content_en.py (one dict per page, same keys in both languages).
Inside page text two short codes are expanded:
  {{k:KEY|text}}  link to page KEY in the same language (checked at build time)
  {{ph:NAME}}     photo NAME from src/photos with its caption (photos.py)
"""
import hashlib
import html
import json
import os
import re
import shutil
import sys
from datetime import date

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "site")
sys.path.insert(0, HERE)

from photos import PHOTOS  # noqa: E402
import content_el  # noqa: E402
import content_en  # noqa: E402


def site_url():
    """The site address lives in one place: vars.SITE_URL in wrangler.jsonc."""
    with open(os.path.join(ROOT, "wrangler.jsonc"), encoding="utf-8") as f:
        conf = json.loads(re.sub(r"^\s*//.*$", "", f.read(), flags=re.M))
    return conf["vars"]["SITE_URL"].rstrip("/")


DOMAIN = site_url()
TODAY = date.today().isoformat()
VER = "1103b"
IMG = {}  # name -> (w, h) of the published jpg

PHONE, PHONE_TEL = "+30 212 104 8320", "+302121048320"
MOBILE, WA = "+30 693 650 5824", "306936505824"
EMAIL = "pisina.gr@gmail.com"
MAPS = "https://maps.google.com/?cid=370785818317058797"
FB = "https://www.facebook.com/pisina.com.gr"
IG = "https://www.instagram.com/pisines.spartakos"
NAME = {"el": "Pisina Prokat - Spartakos", "en": "Pisina Prokat - Spartakos"}
CONTENT = {"el": content_el, "en": content_en}
ADDR = {"el": "Ξενοφώντος 112, 176 74 Καλλιθέα, Αττική", "en": "Xenofontos 112, 176 74 Kallithea, Attica, Greece"}

UI = {
    "el": dict(skip="Μετάβαση στο περιεχόμενο", menu="Μενού", quote="Ζητήστε προσφορά", home="Αρχική", call="Κλήση",
               toc="Σε αυτή τη σελίδα", faq="Ερωτήσεις για το θέμα", rel="Διαβάστε επίσης", gal="Φωτογραφίες",
               side_h="Μιλήστε με τον τεχνικό", side_p="Στείλτε μας μια φωτογραφία του χώρου στο WhatsApp ή στο Viber και θα σας πούμε τι γίνεται εκεί.",
               lang="EN", lang_t="English", priv="Απόρρητο & φωτογραφίες", tag="Πισίνες προκάτ · σχεδιασμός & κατασκευή",
               price="Τιμή: κατόπιν επικοινωνίας, υπολογίζεται για κάθε πισίνα χωριστά.", zoom="Μεγέθυνση",
               rights="Pisina Prokat - Spartakos. Πισίνες προκάτ με γαλβανισμένο σκελετό και liner.", copy="© Πισίνες Σπάρτακος"),
    "en": dict(skip="Skip to content", menu="Menu", quote="Ask for a quote", home="Home", call="Call",
               toc="On this page", faq="Questions on this topic", rel="Read also", gal="Photos",
               side_h="Talk to the technician", side_p="Send a photo of your plot on WhatsApp or Viber and we will tell you what fits there.",
               lang="ΕΛ", lang_t="Ελληνικά", priv="Privacy & photos", tag="Prefab pools · design & build",
               price="Price: on request, worked out for each pool.", zoom="Enlarge",
               rights="Pisina Prokat - Spartakos. Prefab pools with galvanised steel frame and liner.", copy="© Spartakos Pools"),
}


def esc(s):
    return html.escape(s, quote=True)


def strip(s):
    return re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", s)).strip()


# ---------------- images ----------------
def build_images():
    """src/photos/NAME.jpg -> img/NAME.jpg (max 1200 wide, what Google Images indexes) + NAME-640.webp + NAME-1200.webp."""
    src, dst = os.path.join(HERE, "photos"), os.path.join(OUT, "img")
    os.makedirs(dst, exist_ok=True)
    for f in sorted(os.listdir(src)):
        if not f.endswith(".jpg"):
            continue
        name = f[:-4]
        if name not in PHOTOS:
            sys.exit("photo without caption in photos.py: " + name)
        im = ImageOps.exif_transpose(Image.open(os.path.join(src, f))).convert("RGB")
        big = im.copy()
        big.thumbnail((1200, 1500), Image.LANCZOS)
        IMG[name] = big.size
        jpg = os.path.join(dst, name + ".jpg")
        if not os.path.exists(jpg):
            big.save(jpg, quality=82, optimize=True, progressive=True)
        for w in (640, 1200):
            out = os.path.join(dst, "%s-%d.webp" % (name, w))
            if not os.path.exists(out):
                r = im.copy()
                r.thumbnail((w, w * 2), Image.LANCZOS)
                r.save(out, "WEBP", quality=76, method=6)
        og = os.path.join(dst, name + "-og.jpg")
        if not os.path.exists(og) and not name.startswith("liner-haogenplast"):
            ImageOps.fit(im, (1200, 630), Image.LANCZOS).save(og, quality=80, optimize=True, progressive=True)


def pic(name, lang, sizes="(min-width: 980px) 50vw, 100vw", eager=False, zoom=True, alt=None):
    w, h = IMG[name]
    alt = alt or PHOTOS[name][0 if lang == "el" else 1]
    srcset = "/img/%s-640.webp 640w" % name + (", /img/%s-1200.webp 1200w" % name if w >= 900 else "")
    img = '<picture><source type="image/webp" srcset="%s" sizes="%s"><img src="/img/%s.jpg" width="%d" height="%d" alt="%s"%s></picture>' % (
        srcset, sizes, name, w, h, esc(alt), ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"')
    if zoom:
        return '<a class="zoom" href="/img/%s.jpg" data-cap="%s" title="%s">%s</a>' % (name, esc(alt), UI[lang]["zoom"], img)
    return img


def fig(name, lang, sizes="(min-width: 980px) 640px, 100vw", cls="fig"):
    cap = PHOTOS[name][0 if lang == "el" else 1]
    return '<figure class="%s">%s<figcaption>%s</figcaption></figure>' % (cls, pic(name, lang, sizes), cap)


def gallery(names, lang, cls="gal"):
    return '<div class="%s">%s</div>' % (cls, "".join(fig(n, lang, "(min-width: 980px) 30vw, 50vw", "gfig") for n in names))


# ---------------- pages ----------------
PAGES = {}  # (lang, key) -> page dict


def path_of(lang, key):
    return PAGES[(lang, key)]["path"]


def expand(text, lang, used):
    def link(m):
        key, label = m.group(1), m.group(2)
        if (lang, key) not in PAGES:
            raise SystemExit("unknown link key %s in %s" % (key, lang))
        return '<a href="%s">%s</a>' % (path_of(lang, key), label)

    def photo(m):
        used.append(m.group(1))
        return fig(m.group(1), lang)
    text = re.sub(r"\{\{k:([a-z0-9_]+)\|([^}]+)\}\}", link, text)
    return re.sub(r"\{\{ph:([a-z0-9-]+)\}\}", photo, text)


LOGO = open(os.path.join(HERE, "static", "logo.svg"), encoding="utf-8").read().replace("<svg ", '<svg aria-hidden="true" class="logo" ', 1)


def header(p):
    lang, u = p["lang"], UI[p["lang"]]
    C = CONTENT[lang]
    nav = "".join('<a href="%s"%s>%s</a>' % (path_of(lang, k), ' aria-current="page"' if k == p["key"] else "", n) for k, n in C.NAV)
    groups = "".join('<div class="mg"><p>%s</p>%s</div>' % (g, "".join('<a href="%s">%s</a>' % (path_of(lang, k), n) for k, n in links))
                     for g, links in C.MENU)
    other = "en" if lang == "el" else "el"
    return """<a class="skip" href="#main">{skip}</a>
<header class="hdr"><div class="w hdr-in">
 <a class="brand" href="{home}">{logo}<span class="bw"><b>Pisina Prokat<i> - </i>Spartakos</b><small>{tag}</small></span></a>
 <nav class="nav" aria-label="main">{nav}</nav>
 <div class="hdr-act">
  <a class="lang" href="{alt}" hreflang="{other}" lang="{other}" title="{lang_t}">{lang_b}</a>
  <a class="btn btn-s hide-m" href="{contact}#forma">{quote}</a>
  <details class="menu"><summary aria-label="{menu}"><span></span><span></span></summary>
   <div class="menu-p"><div class="w mgrid">{groups}
    <div class="mg mg-c"><p>{call}</p><a href="tel:{tel}">{phone}</a><a href="https://wa.me/{wa}">WhatsApp · Viber {mobile}</a><a href="mailto:{email}">{email}</a></div>
   </div></div>
  </details>
 </div>
</div></header>
""".format(skip=u["skip"], home=path_of(lang, "home"), logo=LOGO, tag=u["tag"], nav=nav, alt=path_of(other, p["key"]),
           other=other, lang_t=u["lang_t"], lang_b=u["lang"], contact=path_of(lang, "contact"), quote=u["quote"],
           menu=u["menu"], groups=groups, call=u["call"], tel=PHONE_TEL, phone=PHONE, wa=WA, mobile=MOBILE, email=EMAIL)


def crumbs_list(p):
    lang = p["lang"]
    items = [(UI[lang]["home"], path_of(lang, "home"))]
    if p.get("parent"):
        pp = PAGES[(lang, p["parent"])]
        items.append((pp.get("short", pp["h1"]), pp["path"]))
    items.append((p.get("short", p["h1"]), p["path"]))
    return items


def crumbs(p):
    items = crumbs_list(p)
    li = "".join('<li><a href="%s">%s</a></li>' % (h, esc(n)) for n, h in items[:-1])
    li += '<li><span aria-current="page">%s</span></li>' % esc(items[-1][0])
    return '<nav class="crumbs" aria-label="breadcrumb"><ol>%s</ol></nav>' % li


def form(lang):
    C = CONTENT[lang]
    f = C.FORM
    opts = "".join("<option>%s</option>" % o for o in f["opts"])
    return """<section class="qsec" id="forma"><div class="w q-in">
 <div class="q-txt"><p class="eyebrow">{eb}</p><h2>{h}</h2><p>{p}</p>
  <ul class="q-ways"><li><a href="tel:{tel}">{phone}</a><span>{l1}</span></li><li><a href="https://wa.me/{wa}">{mobile}</a><span>WhatsApp · Viber</span></li><li><a href="mailto:{email}">{email}</a><span>Email</span></li></ul>
 </div>
 <form class="qform" novalidate>
  <label>{name}<input name="name" autocomplete="name" required></label>
  <label>{phl}<input name="phone" type="tel" autocomplete="tel" required></label>
  <label>{area}<input name="area"></label>
  <label>{type}<select name="type">{opts}</select></label>
  <label>{dims}<input name="dims"></label>
  <label class="full">{msg}<textarea name="msg" rows="3"></textarea></label>
  <input class="hp" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
  <div class="full qbtns"><button class="btn" type="submit">{send}</button>
   <span class="qalt">{alt} <button class="lnk" type="button" data-via="wa">WhatsApp</button> · <button class="lnk" type="button" data-via="viber">Viber</button> · <button class="lnk" type="button" data-via="mail">Email</button></span></div>
  <div class="full qres" hidden role="status"></div>
  <p class="full small">{note} <a href="{priv}">{privt}</a></p>
 </form>
</div></section>
""".format(opts=opts, tel=PHONE_TEL, phone=PHONE, wa=WA, mobile=MOBILE, email=EMAIL, priv=path_of(lang, "privacy"),
           phl=f["phone"], **{k: v for k, v in f.items() if k not in ("opts", "phone")})


def footer(p):
    lang, u = p["lang"], UI[p["lang"]]
    C = CONTENT[lang]
    cols = "".join('<div><h3>%s</h3>%s</div>' % (g, "".join('<a href="%s">%s</a>' % (path_of(lang, k), n) for k, n in links))
                   for g, links in C.MENU[:3])
    return """<footer class="ftr"><div class="w ftr-g">
 <div class="ftr-b"><a class="brand" href="{home}">{logo}<span class="bw"><b>Pisina Prokat<i> - </i>Spartakos</b><small>{tag}</small></span></a>
  <p>{addr}<br><a href="tel:{tel}">{phone}</a> · <a href="https://wa.me/{wa}">{mobile}</a><br><a href="mailto:{email}">{email}</a></p>
  <p><a href="{maps}" rel="noopener">Google Maps</a> · <a href="{fb}" rel="noopener">Facebook</a> · <a href="{ig}" rel="noopener">Instagram</a></p>
  <p class="small">{price}</p></div>
 {cols}
</div><div class="w ftr-e"><span>© 2026 {rights}</span><a href="{priv}">{privt}</a></div></footer>
<nav class="mbar" aria-label="contact"><a href="tel:{tel}">{call}</a><a href="https://wa.me/{wa}">WhatsApp</a><a href="viber://chat?number=%2B{wa}">Viber</a><a class="mbar-q" href="{contact}#forma">{quote}</a></nav>
<div class="lb" hidden><button class="lb-x" aria-label="close">×</button><button class="lb-p" aria-label="previous">‹</button><figure><img alt=""><figcaption></figcaption></figure><button class="lb-n" aria-label="next">›</button></div>
""".format(home=path_of(lang, "home"), logo=LOGO, tag=u["tag"], addr=ADDR[lang], tel=PHONE_TEL, phone=PHONE, wa=WA,
           mobile=MOBILE, email=EMAIL, maps=MAPS, fb=FB, ig=IG, price=u["price"], cols=cols, rights=u["rights"],
           priv=path_of(lang, "privacy"), privt=u["priv"], call=u["call"], contact=path_of(lang, "contact"), quote=u["quote"])


def business_ld(lang):
    return {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": DOMAIN + "/#business",
        "name": NAME[lang], "alternateName": ["Πισίνα Προκάτ", "Πισίνες Σπάρτακος", "Spartakos Pools"],
        "url": DOMAIN + path_of(lang, "home"), "logo": DOMAIN + "/icon-512.png",
        "image": DOMAIN + "/img/pisina-prokat-veranta-thea-thalassa.jpg", "telephone": PHONE_TEL, "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "Ξενοφώντος 112" if lang == "el" else "Xenofontos 112",
                    "addressLocality": "Καλλιθέα" if lang == "el" else "Kallithea", "postalCode": "176 74",
                    "addressRegion": "Αττική" if lang == "el" else "Attica", "addressCountry": "GR"},
        "geo": {"@type": "GeoCoordinates", "latitude": 37.9556, "longitude": 23.7024},
        "hasMap": MAPS, "areaServed": {"@type": "Country", "name": "Ελλάδα" if lang == "el" else "Greece"},
        "sameAs": [FB, IG, MAPS],
        "contactPoint": [{"@type": "ContactPoint", "telephone": "+" + WA, "contactType": "customer service", "availableLanguage": ["el", "en"]}],
    }


def image_ld(names, p):
    lang = p["lang"]
    out = []
    for i, n in enumerate(dict.fromkeys(names)):
        d = PHOTOS[n][0 if lang == "el" else 1]
        w, h = IMG[n]
        out.append({"@context": "https://schema.org", "@type": "ImageObject", "contentUrl": "%s/img/%s.jpg" % (DOMAIN, n),
                    "url": "%s/img/%s.jpg" % (DOMAIN, n), "name": d, "caption": d, "description": d,
                    "width": w, "height": h, "encodingFormat": "image/jpeg", "inLanguage": lang,
                    "creditText": "Πισίνες Σπάρτακος / Pisina Prokat - Spartakos", "copyrightNotice": UI[lang]["copy"],
                    "creator": {"@type": "Organization", "name": "Πισίνες Σπάρτακος"},
                    "license": DOMAIN + path_of(lang, "privacy") + "#photos",
                    "acquireLicensePage": DOMAIN + path_of(lang, "contact"),
                    "representativeOfPage": i == 0})
    return out


def head(p, images):
    lang = p["lang"]
    other = "en" if lang == "el" else "el"
    url = DOMAIN + p["path"]
    el, en = (p["path"], path_of("en", p["key"])) if lang == "el" else (path_of("el", p["key"]), p["path"])
    alt = ('<link rel="alternate" hreflang="el" href="%s%s"><link rel="alternate" hreflang="en" href="%s%s">'
           '<link rel="alternate" hreflang="x-default" href="%s%s">') % (DOMAIN, el, DOMAIN, en, DOMAIN, el)
    og = "%s/img/%s-og.jpg" % (DOMAIN, p["hero"])
    ld = [business_ld(lang)]
    if p["key"] != "home":
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + h} for i, (n, h) in enumerate(crumbs_list(p))]})
    ld.append({"@context": "https://schema.org", "@type": "Article" if p.get("article") else "WebPage", "@id": url + "#page",
               ("headline" if p.get("article") else "name"): p["h1"], "description": p["desc"], "url": url, "inLanguage": lang,
               "primaryImageOfPage": {"@type": "ImageObject", "contentUrl": "%s/img/%s.jpg" % (DOMAIN, p["hero"])},
               "image": ["%s/img/%s.jpg" % (DOMAIN, n) for n in list(dict.fromkeys(images))[:6]],
               "isPartOf": {"@type": "WebSite", "name": NAME[lang], "url": DOMAIN + "/"},
               "publisher": {"@id": DOMAIN + "/#business"}, "dateModified": p.get("mod", TODAY)})
    if p.get("faq"):
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in p["faq"]]})
    ld += image_ld(images, p)
    lds = "".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld)
    return """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">{alt}
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="Pisina Prokat - Spartakos">
<meta property="og:locale" content="{locale}">
<meta property="og:locale:alternate" content="{olocale}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{ogalt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b6e74">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;700;800&display=swap">
<link rel="stylesheet" href="/assets/site.css?v={ver}">
{lds}
</head>
""".format(lang=lang, title=esc(p["title"]), desc=esc(p["desc"]), url=url, alt=alt, og=og,
           robots="noindex, follow" if p.get("noindex") else "index, follow, max-image-preview:large",
           ogtype="article" if p.get("article") else "website", locale="el_GR" if lang == "el" else "en_GB",
           olocale="en_GB" if lang == "el" else "el_GR", ogalt=esc(PHOTOS[p["hero"]][0 if lang == "el" else 1]),
           ver=VER, lds=lds)


def sid(t):
    return "s-" + hashlib.md5(t.encode("utf-8")).hexdigest()[:6]


def article_body(p, used):
    lang, u = p["lang"], UI[p["lang"]]
    secs = []
    toc = []
    for h2, body in p["secs"]:
        i = sid(h2)
        toc.append('<li><a href="#%s">%s</a></li>' % (i, h2))
        secs.append('<section id="%s"><h2>%s</h2>%s</section>' % (i, h2, expand(body, lang, used)))
    facts = ""
    if p.get("facts"):
        facts = '<ul class="facts">%s</ul>' % "".join("<li><b>%s</b><span>%s</span></li>" % f for f in p["facts"])
    used.insert(0, p["hero"])
    top = """<div class="phead"><div class="w phead-in">
 <div class="phead-t">{crumbs}<p class="eyebrow">{kicker}</p><h1>{h1}</h1><p class="lead">{lead}</p>{facts}</div>
 <figure class="phead-i">{img}<figcaption>{cap}</figcaption></figure>
</div></div>""".format(crumbs=crumbs(p), kicker=p.get("kicker", ""), h1=p["h1"], lead=expand(p["lead"], lang, used), facts=facts,
                       img=pic(p["hero"], lang, "(min-width: 980px) 44vw, 100vw", eager=True), cap=PHOTOS[p["hero"]][0 if lang == "el" else 1])
    aside = """<aside class="side"><div class="side-in">
 <nav class="toc" aria-label="{toc}"><p>{toc}</p><ol>{items}</ol></nav>
 <div class="side-c"><p><b>{sh}</b></p><p>{sp}</p><a class="btn btn-s" href="https://wa.me/{wa}">WhatsApp</a> <a class="btn btn-s btn-o" href="tel:{tel}">{phone}</a></div>
</div></aside>""".format(toc=u["toc"], items="".join(toc), sh=u["side_h"], sp=u["side_p"], wa=WA, tel=PHONE_TEL, phone=PHONE)
    out = top + '<div class="w art-g"><article class="art">%s</article>%s</div>' % ("".join(secs), aside)
    if p.get("gal"):
        used.extend(p["gal"])
        out += '<section class="band"><div class="w"><h2>%s</h2>%s</div></section>' % (u["gal"], gallery(p["gal"], lang))
    return out


def faq_html(faq, lang, title):
    return '<section class="band band-faq"><div class="w w-n"><h2>%s</h2>%s</div></section>' % (title, "".join(
        '<details class="qa"><summary>%s</summary><div><p>%s</p></div></details>' % (q, a) for q, a in faq))


def related(p, used):
    lang = p["lang"]
    cards = []
    for k in p.get("rel", []):
        r = PAGES[(lang, k)]
        used.append(r["hero"])
        cards.append('<a class="rc" href="%s">%s<span><b>%s</b><small>%s</small></span></a>' % (
            r["path"], pic(r["hero"], lang, "(min-width: 980px) 22vw, 50vw", zoom=False, alt=r.get("short", r["h1"])),
            r.get("short", r["h1"]), r.get("card", r["desc"])))
    if not cards:
        return ""
    return '<section class="band band-soft"><div class="w"><h2>%s</h2><div class="rcs">%s</div></div></section>' % (UI[lang]["rel"], "".join(cards))


def render(p):
    lang = p["lang"]
    used = []
    if p.get("secs"):
        main = article_body(p, used)
    else:
        used.append(p["hero"])
        main = expand(p["body"](p, sys.modules[__name__]) if callable(p["body"]) else p["body"], lang, used)
    if p.get("faq"):
        main += faq_html(p["faq"], lang, p.get("faq_title", UI[lang]["faq"]))
    main += related(p, used)
    if not p.get("no_form"):
        main += form(lang)
    used += re.findall(r'src="/img/([a-z0-9-]+)\.jpg"', main)
    used = [u for u in dict.fromkeys(used)]
    p["images"] = used
    return "".join([head(p, used), '<body class="%s">' % p.get("cls", "pg"), header(p), '<main id="main">', main, "</main>",
                    footer(p), '<script src="/assets/site.js?v=%s" defer></script></body></html>\n' % VER])


def write(path, text):
    full = os.path.join(OUT, path.lstrip("/"))
    if full.endswith("/"):
        full += "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def lastmods(pages):
    """lastmod changes only when a page's own text changes (src/lastmod.json, commit it)."""
    fn = os.path.join(HERE, "lastmod.json")
    try:
        old = json.load(open(fn, encoding="utf-8"))
    except FileNotFoundError:
        old = {}
    new = {}
    for p in pages:
        h = hashlib.sha1((DOMAIN + strip(p["html"].split('<main id="main">', 1)[1])).encode("utf-8")).hexdigest()[:12]
        prev = old.get(p["path"])
        new[p["path"]] = prev if prev and prev[0] == h else [h, TODAY]
    json.dump(new, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    return {k: v[1] for k, v in new.items()}


def sitemaps(pages):
    mod = lastmods(pages)
    rows, irows = [], []
    for p in pages:
        if p.get("noindex"):
            continue
        el, en = path_of("el", p["key"]), path_of("en", p["key"])
        alts = ('<xhtml:link rel="alternate" hreflang="el" href="%s%s"/><xhtml:link rel="alternate" hreflang="en" href="%s%s"/>'
                '<xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>') % (DOMAIN, el, DOMAIN, en, DOMAIN, el)
        rows.append("<url><loc>%s%s</loc><lastmod>%s</lastmod>%s</url>" % (DOMAIN, p["path"], mod[p["path"]], alts))
        imgs = "".join("<image:image><image:loc>%s/img/%s.jpg</image:loc></image:image>" % (DOMAIN, n) for n in p["images"][:50])
        irows.append("<url><loc>%s%s</loc>%s</url>" % (DOMAIN, p["path"], imgs))
    head_ = '<?xml version="1.0" encoding="UTF-8"?>\n'
    write("/sitemap-pages.xml", head_ + '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(rows) + "\n</urlset>\n")
    write("/sitemap-images.xml", head_ + '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
          + "\n".join(irows) + "\n</urlset>\n")
    write("/sitemap.xml", head_ + '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join("<sitemap><loc>%s/%s</loc><lastmod>%s</lastmod></sitemap>\n" % (DOMAIN, f, max(mod.values()))
                    for f in ("sitemap-pages.xml", "sitemap-images.xml")) + "</sitemapindex>\n")


def main():
    if os.path.isdir(OUT):
        for f in os.listdir(OUT):
            if f != "img":
                full = os.path.join(OUT, f)
                shutil.rmtree(full) if os.path.isdir(full) else os.remove(full)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    build_images()
    for f in os.listdir(os.path.join(HERE, "static")):
        shutil.copy(os.path.join(HERE, "static", f), os.path.join(OUT, "assets" if f.endswith((".css", ".js")) else "", f))
    for lang in ("el", "en"):
        for key, p in CONTENT[lang].PAGES.items():
            p.update(key=key, lang=lang)
            p.setdefault("path", ("/" if lang == "el" else "/en/") + (p["slug"] + "/" if p.get("slug") else ""))
            PAGES[(lang, key)] = p
    keys = {lang: {k for (l, k) in PAGES if l == lang} for lang in ("el", "en")}
    if keys["el"] != keys["en"]:
        sys.exit("pages missing in one language: %s" % (keys["el"] ^ keys["en"]))
    pages = list(PAGES.values())
    for p in pages:
        p["html"] = render(p)
        write(p["path"], p["html"])
    # checks: internal links, title/description length, duplicate titles
    paths = {p["path"] for p in pages}
    bad = sorted({(p["path"], h) for p in pages for h in re.findall(r'href="(/[^"#?]*)', p["html"])
                  if not h.startswith(("/img/", "/assets/")) and "." not in h.rsplit("/", 1)[-1] and h not in paths})
    for b in bad:
        print("BROKEN LINK", *b)
    titles = {}
    for p in pages:
        titles.setdefault(p["title"], []).append(p["path"])
        if not 25 <= len(p["title"]) <= 70:
            print("TITLE LENGTH %d %s" % (len(p["title"]), p["path"]))
        if not 70 <= len(p["desc"]) <= 165:
            print("DESC LENGTH %d %s" % (len(p["desc"]), p["path"]))
    for t, ps in titles.items():
        if len(ps) > 1:
            print("DUPLICATE TITLE", t, ps)
    nf = dict(content_el.NOT_FOUND, key="home", lang="el", path="/404.html", noindex=True)
    write("/404.html", render(nf))
    sitemaps(pages)
    write("/robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % DOMAIN)
    write("/_headers", "/img/*\n  Cache-Control: public, max-age=2592000\n/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n"
          "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")
    write("/site.webmanifest", json.dumps({"name": "Pisina Prokat - Spartakos", "short_name": "Pisina Prokat", "start_url": "/", "display": "browser",
                                           "background_color": "#fbfaf6", "theme_color": "#0b6e74",
                                           "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                                                     {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}))
    for f in os.listdir(os.path.join(OUT, "img")):
        if re.sub(r"(-640|-1200|-og)?\.(webp|jpg)$", "", f) not in IMG:
            os.remove(os.path.join(OUT, "img", f))
    words = sum(len(strip(p["html"].split('<main id="main">', 1)[1]).split()) for p in pages)
    print("pages:", len(pages), "words:", words, "photos:", len(IMG), "broken links:", len(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
