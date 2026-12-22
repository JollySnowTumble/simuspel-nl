#!/usr/bin/env python3
"""Bouwt SimuSpel (simuspel-nl.pages.dev) naar public/. Gebruik: python3 build.py"""
import html, json, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import art  # noqa: E402
import art_kerst  # noqa: E402
import art_rijden  # noqa: E402
import art_winkel  # noqa: E402
import beelden  # noqa: E402
from content import ARTIKELEN, CATS  # noqa: E402

SITE = "https://simuspel-nl.pages.dev"
NAAM = "SimuSpel"
TAG = "Simulatiegames uitgelegd, met gecontroleerde bronnen"
MAIN = "https://spelletjeshihi.com/"
OUT = ROOT / "public"
e = html.escape
CATNAAM = {c["slug"]: c["naam"] for c in CATS}


def page(path, title, desc, body, nav="", ld=None, noindex=False, img=None):
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    items = [("/", "Home"), ("/artikelen/", "Artikelen")] + [(f"/categorie/{c['slug']}/", c["naam"]) for c in CATS] + [("/over/", "Over")]
    menu = "".join(f'<a href="{h}"{" class=on" if nav == h else ""}>{t}</a>' for h, t in items)
    doc = f'''<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="JbUV_dt0MOnE2t2debjHIx19GM4H_cSY7Qv_d1b9v8I" />
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="{'article' if path.startswith('/artikel/') else 'website'}">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="{NAAM}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
{f'<meta property="og:image" content="{img}">' if img else ''}
<meta name="theme-color" content="#faf7f0">
<link rel="icon" href="/img/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css?v=3">
{lds}
</head>
<body>
<a class="skip" href="#inhoud">Naar de inhoud</a>
<div class="strip"><div class="wrap"><span>Onafhankelijke uitleg over simulatiegames</span><span>Feiten eerst, dan pas de tekst</span></div></div>
<header class="mast"><a class="logo" href="/">{art.LOGO}<b>Simu<span>Spel</span></b></a><p class="tag">{TAG}</p></header>
<nav class="nav" aria-label="Hoofdmenu"><div class="wrap">{menu}</div></nav>
<main id="inhoud">
{body}
</main>
<footer class="foot"><div class="wrap">
<p>© 2026 {NAAM}. Alle merk- en spelnamen zijn eigendom van hun respectievelijke eigenaren.</p>
<p class="small">Hay Day-afbeeldingen: {beelden.NOTICE_SC}</p>
<p><a href="/over/">Over {NAAM}</a> · <a href="/privacy/">Privacy</a> · <a href="/sitemap.xml">Sitemap</a> · Netwerk: <a href="{MAIN}">SpelletjesHiHi</a></p>
</div></footer>
</body>
</html>
'''
    f = OUT / path.lstrip("/") / "index.html" if path.endswith("/") else OUT / path.lstrip("/")
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(doc, encoding="utf-8")


def illu(a, lazy=True, links=False):
    return (beelden.figuur(a.get("foto"), "art foto", lazy, links)
            or f'<div class="art"><img src="/img/{a["art"]}.svg" alt="" width="800" height="420"></div>')


def beeld_url(a):
    return f'{SITE}/img/foto/{a["foto"]}.jpg' if a.get("foto") in beelden.OK else f'{SITE}/img/{a["art"]}.svg'


def item(a, met_beeld=True):
    beeld = f'<a href="/artikel/{a["slug"]}/" tabindex="-1">{illu(a)}</a>' if met_beeld else ""
    return (f'<li><div><span class="kicker">{e(CATNAAM[a["cat"]])}</span>'
            f'<h3><a href="/artikel/{a["slug"]}/">{e(a["titel"])}</a></h3><p>{e(a["desc"])}</p>'
            f'<p class="meta">{e(a["datum_nl"])} · {minuten(a)} min lezen</p></div>{beeld}</li>')


def minuten(a):
    return max(2, round(len(re.sub(r"<[^>]+>", " ", a["body"]).split()) / 200))


def cta(a=None):
    tekst, knop = (a or {}).get("cta") or ("Zin om meteen iets te spelen? Op SpelletjesHiHi vind je gratis spelletjes die direct in je browser werken.",
                                            "Speel meer gratis spelletjes →")
    return f'<aside class="cta"><p>{tekst}</p><a class="btn" href="{(a or {}).get("speel") or MAIN}">{knop}</a></aside>'


def speelknop(a):
    return f'<p style="text-align:center;margin:18px 0 0"><a class="btn" href="{a["speel"]}">▶ Speel nu gratis</a></p>' if a.get("speel") else ""


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "img").mkdir(parents=True)
    shutil.copy(ROOT / "static" / "style.css", OUT / "style.css")
    (OUT / "img" / "logo.svg").write_text(art.LOGO.replace('width="44" height="44" ', ""), encoding="utf-8")
    for naam in ("tractor_scene", "phone_scene", "browser_scene"):
        (OUT / "img" / f"{naam}.svg").write_text(getattr(art, naam)(), encoding="utf-8")
    (OUT / "img" / "stad_scene.svg").write_text(art_rijden.stad_scene(), encoding="utf-8")
    (OUT / "img" / "winkel_scene.svg").write_text(art_winkel.winkel_scene(), encoding="utf-8")
    (OUT / "img" / "kerst_scene.svg").write_text(art_kerst.kerst_scene(), encoding="utf-8")
    beelden.download(OUT / "img" / "foto")

    top, rest = ARTIKELEN[0], ARTIKELEN[1:]
    cats = "".join(f'<a class="cat" href="/categorie/{c["slug"]}/"><b>{e(c["naam"])}</b><span>{e(c["intro"])}</span></a>' for c in CATS)
    home = f'''<div class="wrap">
<section class="lead"><div><span class="kicker">Uitgelicht · {e(CATNAAM[top["cat"]])}</span>
<h2><a href="/artikel/{top["slug"]}/">{e(top["titel"])}</a></h2><p>{e(top["desc"])}</p><p class="meta">{e(top["datum_nl"])} · {minuten(top)} min lezen</p></div>
<a href="/artikel/{top["slug"]}/" tabindex="-1">{illu(top)}</a></section>
<section class="sec"><h2 class="lab">Nieuw op {NAAM}</h2><ol class="list">{"".join(item(a) for a in rest)}</ol></section>
<section class="sec"><h2 class="lab">Categorieën</h2><div class="cats">{cats}</div></section>
{cta()}
</div>'''
    org = {"@type": "Organization", "name": NAAM, "url": SITE + "/"}
    page("/", f"{NAAM} – Simulatiegames uitgelegd: boerderij, stad en meer",
         "SimuSpel legt simulatiegames uit in het Nederlands: Farming Simulator, gratis boerderijspellen voor je telefoon en in je browser, met gecontroleerde bronnen.",
         home, "/", [{"@context": "https://schema.org", "@type": "WebSite", "name": NAAM, "url": SITE + "/", "inLanguage": "nl"}])
    page("/artikelen/", f"Alle artikelen – {NAAM}", "Alle artikelen van SimuSpel over simulatiegames, met bronnen per spel.",
         f'<div class="wrap sec"><h1>Alle artikelen</h1><ol class="list">{"".join(item(a) for a in ARTIKELEN)}</ol></div>', "/artikelen/")
    for c in CATS:
        lijst = [a for a in ARTIKELEN if a["cat"] == c["slug"]]
        page(f"/categorie/{c['slug']}/", f"{c['naam']}: simulatiegames uitgelegd – {NAAM}", f"{c['intro']} Artikelen over {c['naam'].lower()} op {NAAM}.",
             f'<div class="wrap sec"><p class="crumb"><a href="/">Home</a> › {e(c["naam"])}</p><h1>{e(c["naam"])}</h1><p class="dek">{e(c["intro"])}</p>'
             f'<ol class="list">{"".join(item(a) for a in lijst)}</ol></div>', f"/categorie/{c['slug']}/")

    for a in ARTIKELEN:
        toc = "".join(f'<li><a href="#{h}">{re.sub("<[^>]+>", "", t)}</a></li>' for h, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', a["body"]))
        nf = ' rel="nofollow noopener"'
        bron = "".join(f'<li><a href="{u}"{nf if "poki.com" in u else ""}>{e(n)}</a></li>' for n, u in a["bronnen"])
        body = f'''<article>
<div class="col ahead"><p class="crumb"><a href="/">Home</a> › <a href="/categorie/{a["cat"]}/">{e(CATNAAM[a["cat"]])}</a></p>
<span class="kicker">{e(CATNAAM[a["cat"]])}</span><h1>{e(a["titel"])}</h1><p class="dek">{e(a["desc"])}</p>
<p class="meta">Door de redactie van {NAAM} · {e(a["datum_nl"])} · {minuten(a)} min lezen · Feiten gecheckt op {e(a["datum_nl"])}</p>
{illu(a, lazy=False, links=True)}{speelknop(a)}</div>
<div class="col"><nav class="toc" aria-label="Inhoud"><b>In dit artikel</b><ol>{toc}<li><a href="#bronnen">Bronnen</a></li></ol></nav>
<div class="prose">{beelden.vul(a["body"])}</div>
{cta(a)}
<section class="bron"><h2 id="bronnen">Bronnen</h2><p class="small">Gecontroleerd op {e(a["datum_nl"])}. Prijzen en functies kunnen later veranderen.</p><ol>{bron}</ol></section>
</div></article>'''
        ld = [{"@context": "https://schema.org", "@type": "Article", "headline": a["titel"], "description": a["desc"],
               "datePublished": a["datum"], "dateModified": a["datum"], "inLanguage": "nl", "image": beeld_url(a),
               "author": {"@type": "Organization", "name": f"Redactie {NAAM}"}, "publisher": org,
               "mainEntityOfPage": f"{SITE}/artikel/{a['slug']}/", "citation": [u for _, u in a["bronnen"]]}]
        page(f"/artikel/{a['slug']}/", a["seo_titel"], a["desc"], body, "", ld, img=beeld_url(a))

    page("/over/", f"Over {NAAM}", "Wie is SimuSpel en hoe controleren we onze artikelen over simulatiegames?",
         f'''<div class="col sec prose"><h1>Over {NAAM}</h1><p>{NAAM} schrijft in gewone taal over simulatiegames: van tractoren en oogsten tot steden bouwen en restaurants runnen. We zoeken eerst de feiten op bij de makers zelf, bij app-winkels en bij Steam, en zetten onder elk artikel een bronnenlijst. Afbeeldingen van spellen komen uit het persmateriaal of de fan kit van de maker; onder elke afbeelding staat van wie ze is.</p>
<h2 id="netwerk">Netwerk</h2><p>{NAAM} hoort bij het netwerk van <a href="{MAIN}">SpelletjesHiHi</a>, waar je gratis browserspelletjes speelt. Dat staat duidelijk in elk artikel.</p></div>''', "/over/")
    page("/privacy/", f"Privacy – {NAAM}", "SimuSpel plaatst geen cookies en gebruikt geen tracking.",
         '<div class="col sec prose"><h1>Privacy</h1><p>SimuSpel plaatst geen cookies, toont geen advertenties en gebruikt geen analysediensten. De site wordt gehost door Cloudflare Pages, dat technische gegevens zoals je IP-adres verwerkt om pagina’s te leveren.</p><p>Klik je op een link naar een spel of app-winkel, dan geldt het privacybeleid van die site.</p></div>')
    page("/404.html", f"Pagina niet gevonden – {NAAM}", "Deze pagina bestaat niet.",
         '<div class="col sec"><h1>Deze pagina bestaat niet</h1><p><a class="btn" href="/">Naar de homepage</a></p></div>', noindex=True)

    nieuw = max(a["datum"] for a in ARTIKELEN)
    paths = ([(p, nieuw) for p in ["/", "/artikelen/"] + [f"/categorie/{c['slug']}/" for c in CATS]]
             + [(f"/artikel/{a['slug']}/", a["datum"]) for a in ARTIKELEN] + [("/over/", nieuw), ("/privacy/", nieuw)])
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                    + "".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{d}</lastmod></url>\n" for p, d in paths) + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print("OK:", len(paths), "pagina's,", len(ARTIKELEN), "artikelen")


if __name__ == "__main__":
    build()
