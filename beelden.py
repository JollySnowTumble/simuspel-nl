# -*- coding: utf-8 -*-
"""Officiële afbeeldingen van de makers, met bronvermelding.

De bestanden staan niet in de repo: build.py downloadt ze tijdens de build uit het
persmateriaal / de fan kit van de maker. Lukt een download niet, dan valt de site
terug op de eigen SVG-illustratie (of laat de foto in een sectie weg).

Rechten:
- GIANTS Software: screenshots uit het GIANTS Press Center (press.giants-software.com), persmateriaal.
- Supercell (Hay Day): Hay Day Fan Kit; gebruik volgens de Supercell Fan Content Policy,
  die een niet-officieel-melding verplicht (zie NOTICE_SC).
- Taiwan Driver (ChiGames): schermafbeelding uit het spel, in de repo (static/), met bronvermelding.
- 55 MAN (Sam Aoteman): officiële deelafbeelding van samaote.com, bijgesneden tot 600x337, in de repo (static/).
"""
import html
import re
import pathlib
import urllib.request

GP = "https://press.giants-software.com/img/thumbs/screenshots/"
GIANTS = ("© GIANTS Software, persmateriaal", "https://press.giants-software.com/")
SC = ("© Supercell, Hay Day Fan Kit", "https://fankit.supercell.com/hayday")
KRR = ("© SpelletjesHiHi, schermafbeelding uit Kerstman Rendieren Redden", "https://spelletjeshihi.com/spel/rendieren-redden/")
NOTICE_SC = ("Dit materiaal is niet officieel en wordt niet goedgekeurd door Supercell. Voor meer informatie over het Beleid voor fancontent, "
             'gaat u naar <a href="https://supercell.com/en/fan-content-policy/nl/">http://supercell.com/en/fan-content-policy/nl/</a>.')

FOTOS = {
    "fs25-zaaien": dict(url=GP + "FS25-Announcement-03_en_667ab4d05a20f-5212fbc10a75ce23d690d91944276cada112a21d-600x337.jpg",
                        w=600, h=337, bron=GIANTS, alt="Een tractor met zaaimachine op een akker in Farming Simulator 25"),
    "fs25-oogst": dict(url=GP + "FS25-Announcement-01_en_667ab4bda6741-c45bbaed38ec8a2cd9f8844ee8d524a1b7cb9cfb-600x337.jpg",
                       w=600, h=337, bron=GIANTS, alt="Een maaidorser oogst graan in Farming Simulator 25"),
    "fs26-zonnebloemen": dict(url=GP + "FS26_Release-sunflowerField-cows_EN_6a07341100017-fb7bbda21801442e70aa2ade4edcf310c4df80cb-600x337.jpg",
                              w=600, h=337, bron=GIANTS, alt="Een boerderij met zonnebloemveld en koeien in Farming Simulator 26"),
    "fs23-akker": dict(url=GP + "02-Lemken_en_6450f983d8fb6-7bb7ea4aff8c02ee88835240cfa8bdb879458e70-600x337.jpg",
                       w=600, h=337, bron=GIANTS, alt="Een tractor met grondbewerker op een akker in Farming Simulator 23"),
    "fs22-oogst": dict(url=GP + "FS22_CinematicTrailer-Harvest_en-c12659a193e5a33b4a450486320e61f5467cc7f2-600x337.jpg",
                       w=600, h=337, bron=GIANTS, alt="Een maaidorser lost graan in een vrachtwagen in Farming Simulator 22"),
    "hayday-kuikens": dict(url="https://media.ffycdn.net/eu/supercell/5Yqs5qw7N9F6DAwLT5Hc.png?width=1400",
                           w=1400, h=788, bron=SC, notice=NOTICE_SC, alt="Kuikens bij een kippenhok op de boerderij, illustratie uit Hay Day"),
    "taiwan-bezorger": dict(lokaal="static/taiwan-driver-bezorger.jpg", w=600, h=337,
                            bron=("Taiwan Driver-Car Racing X Sim © ChiGames, schermafbeelding", "https://apps.apple.com/app/id6695750963"),
                            alt="Een bezorger op een scooter met een groene bezorgbox in een straat in Taipei, in Taiwan Driver-Car Racing X Sim"),
    "55man-azhe": dict(lokaal="static/55man-azhe.jpg", w=600, h=337,
                       bron=("© Sam Aoteman, 55 MAN — Bubble Tea Simulator", "https://www.samaote.com/game/55man/"),
                       alt="Je houdt een beker bubble tea vast terwijl collega Azhe voor de koelkast in zijn neus peutert, in 55 MAN — Bubble Tea Simulator"),
    "kerstman-level1": dict(lokaal="static/kerstman-level1.jpg", w=1200, h=675, bron=KRR,
                            alt="De Kerstman met een zak pakjes op een besneeuwd dak in level 1 van Kerstman Rendieren Redden"),
    "kerstman-pakje": dict(lokaal="static/kerstman-pakje.jpg", w=1200, h=675, bron=KRR,
                           alt="Een blij kind met een bezorgd kerstpakje naast een hoge ophaalbrug in Kerstman Rendieren Redden"),
    "wokhei-wok": dict(url="https://doghousepixels.com/assets/wok-hei.jpg", w=992, h=632,
                       bron=("© Doghouse Pixels, schermafbeelding uit Wok Hei", "https://doghousepixels.com/wokhei/"),
                       alt="Een wok met Char Kway Teow, garnalen en taugé boven een gasbrander op een avondmarkt in Wok Hei"),
}

OK = set()


def download(outdir):
    """Downloadt alle foto's naar outdir/<key>.jpg; vult OK met de keys die gelukt zijn."""
    outdir = pathlib.Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    for key, f in FOTOS.items():
        try:
            if f.get("lokaal"):
                (outdir / f"{key}.jpg").write_bytes((pathlib.Path(__file__).parent / f["lokaal"]).read_bytes())
                OK.add(key)
                continue
            req = urllib.request.Request(f["url"], headers={"User-Agent": "SimuSpel-build/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                data, ctype = r.read(), r.headers.get("Content-Type", "")
            if not ctype.startswith("image/") or not 10_000 < len(data) < 3_000_000:
                raise ValueError(f"onverwacht: {ctype}, {len(data)} bytes")
            (outdir / f"{key}.jpg").write_bytes(data)
            OK.add(key)
        except Exception as fout:  # noqa: BLE001 - build mag niet stoppen op één foto
            print(f"  ! foto {key} overgeslagen: {fout}")
    print(f"  foto's: {len(OK)}/{len(FOTOS)} gedownload")


def figuur(key, cls="foto", lazy=True, links=True):
    """HTML <figure> met bronvermelding, of '' als de foto er niet is."""
    if key not in OK:
        return ""
    f = FOTOS[key]
    tekst, link = f["bron"]
    extra = f'<br>{f["notice"]}' if f.get("notice") and links else ""
    load = ' loading="lazy"' if lazy else ""
    onder = f'Afbeelding: <a href="{link}">{tekst}</a>{extra}'
    if not links:  # binnen een <a> (lijsten): geen links; de Supercell-melding staat dan in de footer
        onder = re.sub(r"<a [^>]*>|</a>", "", onder)
    return (f'<figure class="{cls}"><img src="/img/foto/{key}.jpg" alt="{html.escape(f["alt"])}" width="{f["w"]}" height="{f["h"]}"{load}>'
            f'<figcaption>{onder}</figcaption></figure>')


def vul(body):
    """Vervangt <!--foto:key--> in een artikeltekst door de figuur (of niets)."""
    for key in FOTOS:
        body = body.replace(f"<!--foto:{key}-->", figuur(key))
    return body
