# -*- coding: utf-8 -*-
"""Inhoud van SimuSpel. Elk feit komt uit de bron die bij het spel staat (gecontroleerd op 17 december 2026)."""

CATS = [
    {"slug": "boerderij", "naam": "Boerderij",
     "intro": "Farming Simulator en andere boerderijspellen: zaaien, oogsten, dieren verzorgen en je bedrijf laten groeien."},
]

NF = ' rel="nofollow noopener"'


def spel(n, naam, alineas, fiche, links, foto=None):
    tekst = "".join(f"<p>{p}</p>" for p in alineas)
    rijen = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in fiche)
    bron = " · ".join(f'<a href="{u}"{NF if "poki.com" in u else ""}>{t}</a>' for t, u in links)
    beeld = f"<!--foto:{foto}-->" if foto else ""
    return f'<h3>{n}. {naam}</h3>{beeld}{tekst}<div class="fiche"><dl>{rijen}<dt>Bron</dt><dd>{bron}</dd></dl></div>'


def tabel(kop, rijen):
    th = "".join(f"<th>{k}</th>" for k in kop)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rijen)
    return f"<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>"


FS = "https://www.farming-simulator.com/newsArticle.php?news_id="
STEAM25 = "https://store.steampowered.com/app/2300320/"
STEAM22 = "https://store.steampowered.com/app/1248130/"
NIN23 = "https://www.nintendo.com/en-gb/Games/Nintendo-Switch-games/Farming-Simulator-23-Nintendo-Switch-Edition-2349578.html"

FS_BODY = (
    "<p>Wie in 2026 naar farming simulator zoekt, vindt meerdere delen tegelijk in de winkel. Dat is verwarrend, want het hoogste nummer is niet automatisch het juiste spel voor jouw apparaat. "
    "GIANTS Software maakt de serie sinds 2008. Hieronder zetten we vijf versies naast elkaar, met de feiten van de maker en van Steam en Nintendo.</p>"
    '<h2 id="twee-lijnen">Eén serie, twee lijnen</h2>'
    "<p>De serie loopt in twee sporen. De grote delen, zoals Farming Simulator 22 en 25, verschijnen op pc en consoles. Daarnaast komen er aparte delen voor telefoon en Nintendo Switch, zoals Farming Simulator 23 en 26. "
    "Farming Simulator 26 is dus geen kleinere kopie van deel 25, maar een eigen spel voor onderweg. De Signature Edition is weer iets anders: dat is de inhoud van Farming Simulator 25, gemaakt voor Nintendo Switch 2.</p>"
    '<h2 id="versies">De vijf versies op een rij</h2>'
    + spel(1, "Farming Simulator 25", [
        "Het nieuwste grote deel verscheen op 12 november 2024. Je rijdt met meer dan 400 voertuigen en werktuigen van ruim 150 merken, zoals Case IH, CLAAS, Fendt, John Deere en Kubota. "
        "Er zijn 25 gewassen, waaronder rijst, en nieuwe dieren zoals buffels en geiten. Je boert in Noord-Amerika, Midden-Europa of een Oost-Aziatisch landschap met rijstvelden.",
        "Handig voor beginners is de GPS-hulp bij het sturen. Je speelt alleen of online samen met anderen. Volgens GIANTS ging Farming Simulator 25 al vijf miljoen keer over de toonbank. "
        "Er kwamen twee grote uitbreidingen uit: Highlands Fishing en Beans &amp; Alpacas, met een nieuwe kaart in Zuid-Amerika."],
        [("Maker", "GIANTS Software"), ("Verschenen", "12 november 2024"), ("Platform", "pc (Windows, macOS), PlayStation 5, Xbox Series X|S"),
         ("Spelers", "alleen of online samen"), ("Nederlands", "menu’s in het Nederlands")],
        [("Steam", STEAM25), ("GIANTS Software", "https://www.giants-software.com/")], "fs25-oogst")
    + spel(2, "Farming Simulator 26", [
        "Dit deel kwam op 19 mei 2026 uit voor Nintendo Switch en voor iPhone, iPad en Android. Je kiest uit twee nieuwe kaarten, Dawnridge en Harbruck: de ene ligt in Europa, de andere in Noord-Amerika. "
        "Er zijn meer dan 120 machines van merken als Case IH, John Deere en Fendt, 15 gewassen en dieren zoals koeien, schapen, kippen en geiten. Ook bosbouw zit erin.",
        "Nieuw is een uitdagingssysteem: je kunt wekelijkse of seizoensopdrachten doen en daarvoor beloningen krijgen. Het is optioneel, dus rustig boeren op je eigen tempo blijft mogelijk. "
        "Machines met GPS en betere uitleg in het spel maken het makkelijker om te beginnen."],
        [("Maker", "GIANTS Software"), ("Verschenen", "19 mei 2026"), ("Platform", "Nintendo Switch, iPhone, iPad, Android"),
         ("Nieuw", "uitdagingen met beloningen, nieuwe productieketens")],
        [("Farming Simulator", FS + "678")], "fs26-zonnebloemen")
    + spel(3, "Farming Simulator: Signature Edition", [
        "Heb je een Nintendo Switch 2, dan is dit de versie om naar te kijken. De Signature Edition is gebaseerd op Farming Simulator 25. "
        "Je krijgt meer dan 400 machines van ruim 150 merken, waaronder Mercedes-Benz Trucks, 25 gewassen plus kasplanten en bomen, en drie kaarten in Europa, Noord-Amerika en Oost-Azië."],
        [("Maker", "GIANTS Software"), ("Platform", "Nintendo Switch 2"), ("Gebaseerd op", "Farming Simulator 25")],
        [("Farming Simulator", FS + "642")])
    + spel(4, "Farming Simulator 23", [
        "Farming Simulator 23 verscheen op 23 mei 2023 voor Nintendo Switch en mobiel, als opvolger van Farming Simulator 20. Naast koeien, paarden, varkens en schapen kwamen er kippen bij. "
        "Je kunt ook druiven en olijven oogsten. Op de Switch krijg je meteen meer dan 130 machines, op mobiel meer dan 100.",
        "De Switch-versie heeft PEGI 3 en ondersteunt Nederlands. Je speelt hem alleen; er is op de Switch geen multiplayer."],
        [("Maker", "GIANTS Software"), ("Verschenen", "23 mei 2023"), ("Platform", "Nintendo Switch, iPhone, iPad, Android"),
         ("Leeftijd", "PEGI 3 (Switch)"), ("Nederlands", "ja, op de Switch")],
        [("Nintendo", NIN23), ("Farming Simulator", FS + "471")], "fs23-akker")
    + spel(5, "Farming Simulator 22", [
        "Ouder, maar in Nederland nog steeds veel gezocht. Farming Simulator 22 kwam in november 2021 uit en heeft meer dan 400 machines en werktuigen van ruim 100 merken. "
        "Je boert in Zuid-Frankrijk aan de Middellandse Zee, in het Amerikaanse Midwesten of in de Alpen. Je speelt alleen of online samen, ook met spelers op andere platforms."],
        [("Maker", "GIANTS Software"), ("Verschenen", "november 2021"), ("Platform", "pc (Steam)"),
         ("Spelers", "alleen of online samen, crossplay"), ("Nederlands", "menu’s in het Nederlands")],
        [("Steam", STEAM22)], "fs22-oogst")
    + '<h2 id="kiezen">Welke Farming Simulator kies je?</h2>'
    + tabel(["Versie", "Platform", "Verschenen", "Kies deze als…"], [
        ["Farming Simulator 25", "pc, Mac, PS5, Xbox Series", "nov. 2024", "je de grootste, nieuwste versie wilt"],
        ["Farming Simulator 26", "Switch, iPhone, iPad, Android", "mei 2026", "je onderweg wilt boeren, met uitdagingen"],
        ["Signature Edition", "Nintendo Switch 2", "–", "je FS25-inhoud op de Switch 2 wilt"],
        ["Farming Simulator 23", "Switch, iPhone, iPad, Android", "mei 2023", "je een eenvoudiger deel voor onderweg zoekt"],
        ["Farming Simulator 22", "pc (Steam)", "nov. 2021", "je het vorige grote deel wilt spelen"]])
    + '<h2 id="fs27">En Farming Simulator 27?</h2>'
    + "<p>In Nederland wordt steeds vaker naar Farming Simulator 27 gezocht. Toen we dit artikel controleerden, stond er op de officiële site van Farming Simulator nog geen aankondiging van dat deel. "
      "Zie je ergens een releasedatum, kijk dan eerst bij GIANTS Software zelf.</p>"
)

APP = "https://apps.apple.com/"
MOB_BODY = (
    "<p>Een boerderij op je telefoon kost meestal niets om te downloaden. Toch zijn bijna alle gratis boerderijspellen afhankelijk van aankopen in de app. "
    "Daarom zetten we bij vijf bekende titels niet alleen op een rij wat je doet, maar ook wat er te koop is en voor welke leeftijd de App Store ze geschikt vindt.</p>"
    '<h2 id="apps">Vijf gratis boerderijspellen voor je telefoon</h2>'
    + spel(1, "Hay Day", [
        "De klassieker van Supercell. Je bouwt en versiert een boerderij, zaait tarwe en maïs en oogst opnieuw. Gewassen rotten in Hay Day nooit, dus je hoeft niet op tijd terug te komen. "
        "Kippen, varkens en koeien leveren eieren, spek en zuivel, en in een bakkerij of suikermolen maak je daar producten van.",
        "Je handelt met buren via je vrachtwagen of stoomboot. In een buurt speel je met maximaal 30 spelers samen, en elke week is er een derby met prijzen."],
        [("Maker", "Supercell"), ("Prijs", "gratis, met aankopen in de app (diamanten vanaf € 2,49, Farm Pass € 5,99)"),
         ("Platform", "iPhone en iPad"), ("Leeftijd", "9+ (App Store)"), ("Nederlands", "ja")],
        [("App Store", APP + "nl/app/hay-day/id506627515"), ("Hay Day", "https://hayday.com/")])
    + spel(2, "Township", [
        "Township van Playrix combineert een boerderij met een stad. Je verbouwt gewassen en bouwt huizen, fabrieken en openbare gebouwen. "
        "Met match-3-puzzels verdien je extra beloningen, en er zijn seizoensevenementen en zeilwedstrijden. Je kunt ook offline spelen."],
        [("Maker", "Playrix"), ("Prijs", "gratis, met aankopen in de app (pakketten van € 1,99 tot € 9,99)"),
         ("Platform", "iPhone en iPad"), ("Leeftijd", "13+ (App Store)"), ("Nederlands", "ja")],
        [("App Store", APP + "nl/app/township/id638689075")])
    + spel(3, "FarmVille 3", [
        "FarmVille begon in 2009 op Facebook. Het derde deel van Zynga draait om dieren: je fokt en verzorgt meer dan 150 rassen, van koeien en kippen tot exotische dieren als bruine beren en ijsberen. "
        "De dieren leveren producten zoals wol en boter op, waarmee je je boerderij laat groeien."],
        [("Maker", "Zynga"), ("Prijs", "gratis, met aankopen in de app"), ("Platform", "iPhone, iPad, Android en Mac met Apple-chip"),
         ("Leeftijd", "4+ (App Store)")],
        [("App Store", APP + "app/id843506607")])
    + spel(4, "Big Farm: Mobile Harvest", [
        "Big Farm: Mobile Harvest van Goodgame Studios is een online boerderij die je met vrienden en familie speelt. Je zaait, oogst en verzorgt koeien, geiten, kippen, paarden en varkens. "
        "Heb je te veel maïs maar te weinig aardbeien, dan ruil je op de markt.",
        "Let op: dit is een los spel en niet de pc-versie van Big Farm. Je hebt altijd een internetverbinding nodig."],
        [("Maker", "Goodgame Studios"), ("Prijs", "gratis, met aankopen in de app en een abonnement"), ("Platform", "iPhone en iPad"),
         ("Leeftijd", "4+ (App Store)")],
        [("App Store", APP + "app/id1215668882")])
    + spel(5, "Family Island", [
        "Family Island van Melsoft mengt boeren met avontuur. Een familie uit de steentijd strandt na een vulkaanuitbarsting op een eiland. "
        "Jij helpt ze een nieuwe boerderij te beginnen: gewassen telen, koken, spullen maken en ruilen, en nieuwe eilanden verkennen."],
        [("Maker", "Melsoft"), ("Prijs", "gratis, met aankopen in de app"), ("Platform", "iPhone en iPad"),
         ("Leeftijd", "12+ (App Store), onder meer vanwege eng- en angstthema’s")],
        [("App Store", APP + "app/id1464689103")])
    + '<h2 id="kosten">Gratis, maar let op de kosten</h2>'
    + "<p>Alle vijf de spellen zijn gratis te downloaden, maar verkopen extra’s in de app. Bij Hay Day en Township kun je volgens de App Store ook willekeurige items kopen. "
      "Wil je niet per ongeluk betalen, zet aankopen in de app dan uit in de instellingen van je telefoon. Kijk bij kinderen ook naar de leeftijd die de App Store aangeeft.</p>"
    + tabel(["Spel", "Maker", "Leeftijd", "Goed om te weten"], [
        ["Hay Day", "Supercell", "9+", "gewassen rotten niet, buurten tot 30 spelers"],
        ["Township", "Playrix", "13+", "boerderij plus stad, ook offline"],
        ["FarmVille 3", "Zynga", "4+", "draait om dieren, 150+ rassen"],
        ["Big Farm: Mobile Harvest", "Goodgame Studios", "4+", "altijd online, los van de pc-versie"],
        ["Family Island", "Melsoft", "12+", "avontuur op eilanden"]])
)

POKI = "https://poki.com/nl/g/"
WEB_BODY = (
    "<p>Geen app, geen download: deze boerderij spelletjes speel je gewoon in je browser. De meeste werken op een computer én op je telefoon of tablet. "
    "Vier van de vijf staan in de lijst met beste gratis boerderij spelletjes van Poki; de vijfde, Farmerama, heeft een eigen website.</p>"
    '<h2 id="spellen">Vijf gratis boerderij spelletjes in je browser</h2>'
    + spel(1, "Farmerama", [
        "Farmerama is een gratis boerderij in je browser, zonder download. Je ploegt, zaait en geeft je gewassen water om bestellingen op de markt te vullen. "
        "Je houdt dieren, verkoopt of ruilt je oogst, versiert je erf en bakt producten.",
        "Elke dag kun je aan het boerderijrad draaien voor prijzen, en je stuurt vrienden cadeaus en berichten. De site is er ook in het Nederlands en in het Belgisch-Nederlands."],
        [("Uitgever", "Bigpoint"), ("Prijs", "gratis te spelen"), ("Platform", "browser"), ("Nederlands", "ja")],
        [("Farmerama", "https://www.farmerama.com/")])
    + spel(2, "Little Farm World", [
        "In Little Farm World bouw je je droomboerderij vanaf niets op. Je plant gewassen, oogst, fokt dieren en breidt je land uit. "
        "Naarmate je beter wordt, speel je nieuwe gebouwen en gereedschap vrij. Het is het eerste spel van Tapfire op Poki."],
        [("Maker", "Tapfire"), ("Bediening", "WASD, pijltjestoetsen of joystick; klik of tik om te kiezen"), ("Platform", "browser op pc, telefoon en tablet")],
        [("Poki", POKI + "little-farm-world")])
    + spel(3, "Harvest Simulator", [
        "Hier zit je zelf in de combine. Je oogst zonnebloemen en tarwe, verdient geld en verbetert je machines. "
        "Een leuk extraatje: je kunt met je oogstpatroon kunstwerken in het veld maken."],
        [("Maker", "Camu"), ("Bediening", "W of ↑ vooruit, S of ↓ achteruit, A/D of ←/→ sturen, E voor de camera"), ("Platform", "browser op pc, telefoon en tablet")],
        [("Poki", POKI + "harvest-simulator")])
    + spel(4, "Grow My Farm", [
        "In Grow My Farm run je je eigen landbouwbedrijf. Je plant zaadjes, geeft water, oogst en verkoopt je producten in de winkel. "
        "Met de opbrengst koop je nieuwe zaden en maak je je boerderij groter."],
        [("Maker", "Emolingo Games"), ("Bediening", "WASD, pijltjestoetsen of joystick; cijfertoetsen om spullen te pakken, linkermuisknop om ze te gebruiken"),
         ("Platform", "browser")],
        [("Poki", POKI + "grow-my-farm")])
    + spel(5, "Idle Farming Business", [
        "Weinig tijd? In dit idle-spel groeit je boerderij ook als je even niets doet. Je plant, oogst en verbetert je gewassen, en met weersboosts verdien je meer. "
        "Oogsten doe je door met de muis over de gewassen te slepen."],
        [("Maker", "MarketJS"), ("Bediening", "klikken en slepen"), ("Platform", "browser op pc, telefoon en tablet")],
        [("Poki", POKI + "idle-farming-business")])
    + '<h2 id="vergelijken">Welk spel past bij jou?</h2>'
    + tabel(["Spel", "Soort", "Bediening", "Apparaat"], [
        ["Farmerama", "online boerderij met vrienden", "muis", "browser"],
        ["Little Farm World", "boerderij opbouwen", "toetsen of tikken", "pc, telefoon, tablet"],
        ["Harvest Simulator", "rijden met een combine", "toetsen", "pc, telefoon, tablet"],
        ["Grow My Farm", "zaaien, oogsten, verkopen", "toetsen en muis", "browser"],
        ["Idle Farming Business", "idle, weinig klikken", "klikken en slepen", "pc, telefoon, tablet"]])
)

ARTIKELEN = [
    {"slug": "farming-simulator-welke-versie", "cat": "boerderij", "art": "tractor_scene", "foto": "fs25-zaaien",
     "datum": "2026-12-17", "datum_nl": "17 december 2026",
     "seo_titel": "Farming Simulator 2026: welke versie kies je? FS22 t/m FS26",
     "titel": "Farming Simulator 22, 23, 25 en 26: welke versie past bij jou?",
     "desc": "Farming Simulator 22, 23, 25, 26 of de Signature Edition? We zetten alle versies naast elkaar: platform, releasedatum, nieuwe functies en voor wie ze zijn.",
     "body": FS_BODY,
     "bronnen": [("Farming Simulator 25 – Steam", STEAM25), ("GIANTS Software", "https://www.giants-software.com/"),
                 ("Farming Simulator 26 – farming-simulator.com", FS + "678"), ("Signature Edition – farming-simulator.com", FS + "642"),
                 ("Farming Simulator 23 – Nintendo", NIN23), ("Farming Simulator 23 – farming-simulator.com", FS + "471"),
                 ("Farming Simulator 22 – Steam", STEAM22)]},
    {"slug": "gratis-boerderijspellen-telefoon", "cat": "boerderij", "art": "phone_scene", "foto": "hayday-kuikens",
     "datum": "2026-12-17", "datum_nl": "17 december 2026",
     "seo_titel": "Gratis boerderijspellen voor je telefoon: 5 bekende apps",
     "titel": "Gratis boerderijspellen voor je telefoon: 5 bekende apps op een rij",
     "desc": "Hay Day, Township, FarmVille 3, Big Farm en Family Island: wat doe je in deze gratis boerderijspellen, wat kost het in de app en voor welke leeftijd zijn ze?",
     "body": MOB_BODY,
     "bronnen": [("Hay Day – App Store", APP + "nl/app/hay-day/id506627515"), ("Hay Day – officiële site", "https://hayday.com/"),
                 ("Township – App Store", APP + "nl/app/township/id638689075"), ("FarmVille 3 – App Store", APP + "app/id843506607"),
                 ("Big Farm: Mobile Harvest – App Store", APP + "app/id1215668882"), ("Family Island – App Store", APP + "app/id1464689103")]},
    {"slug": "boerderij-spelletjes-browser", "cat": "boerderij", "art": "browser_scene",
     "datum": "2026-12-17", "datum_nl": "17 december 2026",
     "seo_titel": "Boerderij spelletjes gratis in je browser: 5 zonder download",
     "titel": "Gratis boerderij spelletjes in je browser: 5 spellen zonder download",
     "desc": "Boerderij spelletjes zonder download: Farmerama, Little Farm World, Harvest Simulator, Grow My Farm en Idle Farming Business, met bediening en apparaat per spel.",
     "body": WEB_BODY,
     "bronnen": [("Farmerama", "https://www.farmerama.com/"), ("Little Farm World – Poki", POKI + "little-farm-world"),
                 ("Harvest Simulator – Poki", POKI + "harvest-simulator"), ("Grow My Farm – Poki", POKI + "grow-my-farm"),
                 ("Idle Farming Business – Poki", POKI + "idle-farming-business"), ("Boerderij Spelletjes – Poki", "https://poki.com/nl/boerderij")]},
]
