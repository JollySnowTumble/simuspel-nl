# -*- coding: utf-8 -*-
"""Inhoud van SimuSpel. Elk feit komt uit de bron die bij het spel staat (gecontroleerd op 17 december 2026)."""

CATS = [
    {"slug": "boerderij", "naam": "Boerderij",
     "intro": "Farming Simulator en andere boerderijspellen: zaaien, oogsten, dieren verzorgen en je bedrijf laten groeien."},
    {"slug": "rijden", "naam": "Rijden",
     "intro": "Rijsimulators en bezorgspellen: met auto, scooter of vrachtwagen de weg op, van stadsritten tot racen."},
    {"slug": "winkel-restaurant", "naam": "Winkel en restaurant",
     "intro": "Simulatiegames over een winkel, café of restaurant runnen: bestellingen aannemen, drankjes en gerechten maken en klanten tevreden houden."},
    {"slug": "arcade", "naam": "Arcade",
     "intro": "Arcade- en behendigheidsspellen voor tussendoor: rennen, springen en levels halen, direct in je browser."},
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

TW_APP = "https://apps.apple.com/app/id6695750963"
TW_NEWS = "https://www.taiwannews.com.tw/news/5945665"
TW_BS = "https://www.bluestacks.com/apps/racing/taiwan-driver-car-racing-x-sim-on-pc.html"
TW_MUMU = "https://www.mumuplayer.com/games/taiwan-driver-car-racing-x-sim-on-pc.html"


def a_(u, t):
    return f'<a href="{u}">{t}</a>'


TW_BODY = (
    "<p>Taiwan Driver-Car Racing X Sim is een mobiel bezorgspel waarin je met een auto, motor of scooter door de straten van Taipei rijdt. "
    "In deze rijsimulator verdien je geld met afhaalmaaltijden bezorgen, maar je kunt ook vrij rondrijden en racen. "
    "Hieronder lees je hoe het spel werkt, op welke apparaten het draait en welke tips handig zijn voor beginners.</p>"
    '<h2 id="wat-is-het">Wat is Taiwan Driver?</h2>'
    f"<p>De game is gemaakt door ChiGames, ook bekend als Chi-Chi Games, en staat in de App Store op naam van Huai-Chih Hsiao, zo blijkt uit {a_(TW_APP, 'de officiële App Store-pagina')}. "
    f"Taiwan Driver verscheen eind september 2024 in de App Store, met versie 1.0 op 20 september 2024. Op 2 oktober 2024 had de Android-versie op Google Play al ruim 100.000 downloads bereikt, meldde {a_(TW_NEWS, 'Taiwan News')}.</p>"
    f"<p>De spelwereld is gebaseerd op het district Wanhua in Taipei. Je rijdt er langs herkenbare locaties zoals de Longshan Temple, Huaxi Street en de Monga Night Market, volgens {a_(TW_APP, 'de spelbeschrijving in de App Store')}. "
    f"Volgens {a_(TW_NEWS, 'Taiwan News')} is de kaart wel een stuk kleiner dan die van de bekende GTA-games.</p>"
    f"<p>Het spel ontstond na een eerder bezorgspel met vergelijkbare gameplay in het Japanse Osaka. Volgens {a_(TW_APP, 'de App Store-vermelding')} is de app gratis te downloaden voor spelers vanaf 9+ jaar, met optionele in-app aankopen. "
    "Dezelfde ontwikkelaar maakte ook Japan Postman Moto Simulator en Japan Taxi Simulator: Driving.</p>"
    '<h2 id="zo-speel-je">Zo speel je het spel</h2>'
    "<p>In Taiwan Driver kies je zelf hoe je speelt. Je wisselt bezorgritten eenvoudig af met vrij verkennen en snellere uitdagingen.</p>"
    "<h3>Bezorgen</h3>"
    f"<p>Het bezorgen van afhaalmaaltijden vormt een belangrijk onderdeel van de game. Volgens {a_(TW_NEWS, 'Taiwan News')} breng je onder andere stinky tofu en Taiwanese snacks rond om geld te verdienen. "
    "Je kunt achter het stuur van een auto kruipen of juist gaan scooter rijden. Elke afgeronde bestelling levert budget op voor nieuwe aankopen.</p>"
    "<h3>Vrij rondrijden</h3>"
    "<p>Wil je zonder tijdsdruk de stad verkennen, dan kun je vrij door de wijk Wanhua toeren. Je komt langs de Longshan Temple, Huaxi Street en de Monga Night Market terwijl het overige verkeer doorgaat. "
    f"Volgens {a_(TW_APP, 'de spelbeschrijving in de App Store')} bestaat het AI-verkeer uit bussen, taxi’s en vrachtwagens. Daardoor blijft het opletten op de weg, ook al is de kaart compact.</p>"
    "<h3>Rally en bergwegen</h3>"
    f"<p>Naast de stadsritten heeft Taiwan Driver Car Racing X Sim ook een sportievere kant. Op de rally- en bergwegen draait het om snelheid en bochtenwerk, inclusief driftuitdagingen, zoals vermeld op {a_(TW_APP, 'de App Store-pagina')}. "
    "Daarmee combineert het spel een luchtig racespel en autospel met ontspannen bezorgritten.</p>"
    "<h3>Geld, upgrades en je huis</h3>"
    f"<p>Het verdiende geld kun je op meerdere manieren inzetten. Zo kun je je voertuigen upgraden en aanpassen, blijkt uit {a_(TW_APP, 'de officiële spelinformatie')}. "
    "Daarnaast kun je met je inkomsten meubels kopen om je eigen huis in te richten. Wie sneller wil uitbreiden, ziet in de winkel ook losse muntpakketten als in-app aankoop.</p>"
    '<h2 id="besturing">Besturing op telefoon en computer</h2>'
    "<p>De game is ontwikkeld als mobiele app voor iOS en Android, maar laat zich ook op een computer gebruiken. Hoe de knoppen en toetsen precies zijn ingedeeld, is afhankelijk van je apparaat of emulator.</p>"
    "<h3>Op je telefoon of tablet</h3>"
    "<p>Op een iPhone of iPad met iOS 12 of nieuwer, of op een Android-toestel, bestuur je de game via aanraakknoppen op het scherm. "
    f"Volgens {a_(TW_APP, 'de versiegeschiedenis in de App Store')} voegde versie 1.6 een aparte springknop toe. Een vast knoppenschema wordt door de ontwikkelaar niet gedeeld, dus de indeling kan per apparaat verschillen.</p>"
    "<h3>Op pc of Mac</h3>"
    f"<p>Wil je Taiwan Driver spelen op pc, dan kun je de Android-versie starten via een Android-emulator. Zowel {a_(TW_BS, 'BlueStacks')} als {a_(TW_MUMU, 'MuMuPlayer')} biedt ondersteuning om de app op een computer te draaien. "
    f"Beide emulators laten je zelf toetsen instellen, waarbij de precieze bediening afhangt van je apparaat of emulator. Heb je een Mac met een M1-chip of nieuwer, dan kun je de app downloaden via {a_(TW_APP, 'de App Store')}, "
    "al geeft Apple daarbij aan dat het spel niet is geverifieerd voor macOS.</p>"
    '<h2 id="tips">Tips voor beginners</h2>'
    "<p>Ga je voor het eerst aan de slag met Taiwan Driver? Deze praktische tips helpen je op weg in dit mobiele autospel:</p><ul>"
    "<li><b>Leer eerst de wijk Wanhua kennen.</b> Rijd eerst rustig rond bij de Longshan Temple, Huaxi Street en de Monga Night Market om de routes te herkennen.</li>"
    "<li><b>Let goed op het AI-verkeer.</b> Bussen, taxi’s en vrachtwagens rijden steeds door de straten, dus rem op tijd bij drukke kruispunten.</li>"
    "<li><b>Wissel af tussen autorijden en scooter rijden.</b> Probeer beide voertuigtypen om te merken wat voor jou het prettigst stuurt bij bezorgingen en vrije ritten.</li>"
    "<li><b>Begin met bezorgen voor je de bergwegen opzoekt.</b> Met afhaalmaaltijden verdien je geld voor upgrades voordat je rally’s en driftuitdagingen start.</li>"
    "<li><b>Wen rustig aan de besturing.</b> Begin met een paar kalme ritten om het rijgevoel te leren kennen en test ook de springknop die in versie 1.6 is toegevoegd.</li>"
    "<li><b>Stel op de computer eerst je eigen toetsen in.</b> Speel je via BlueStacks of MuMuPlayer, loop dan eerst de emulatorinstellingen na voordat je drukke ritten begint.</li></ul>"
    '<h2 id="voor-en-nadelen">Voor- en nadelen</h2>'
    "<p>Zoals veel gratis mobiele games combineert Taiwan Driver sterke kanten met een paar duidelijke aandachtspunten uit reviews en nieuwsberichten.</p>"
    + tabel(["Voordelen", "Nadelen"], [
        ["Gratis te downloaden op iOS (iOS 12+) en Android.",
         f"Veel reclame bij de lancering; de update van 2 oktober 2024 verminderde dit deels volgens {a_(TW_NEWS, 'Taiwan News')}. Reclamevrij spelen vereist het “NoADS”-pakket (6,99 dollar in de Amerikaanse App Store; in Nederland kan de prijs in euro afwijken)."],
        ["Afwisseling tussen bezorgen, vrij rondrijden, rally’s en driftuitdagingen.", "Sommige spelers klagen in reviews in de App Store over de camerahoek en het rijgevoel."],
        ["Herkenbare locaties in Wanhua, zoals de Longshan Temple, Huaxi Street en de Monga Night Market.", "De kaart is een stuk kleiner dan in grote openwereldgames zoals GTA."],
        ["Voertuigen upgraden, aanpassen en je huis inrichten met meubels.", f"Op Mac-modellen met M1-chip of nieuwer is de app volgens {a_(TW_APP, 'de App Store')} niet geverifieerd voor macOS."]])
    + '<h2 id="faq">Veelgestelde vragen</h2>'
    "<h3>Is het spel gratis?</h3>"
    f"<p>Ja, je downloadt Taiwan Driver gratis op iOS en Android. De app heeft wel in-app aankopen, waaronder muntpakketten en een pakket zonder reclame, zo staat op {a_(TW_APP, 'de App Store-pagina')}. Je kunt dus kosteloos beginnen.</p>"
    "<h3>Kan ik het op pc spelen?</h3>"
    f"<p>Een aparte Windows-versie is er niet, maar je kunt de Android-app wel spelen op pc via een emulator zoals {a_(TW_BS, 'BlueStacks')} of {a_(TW_MUMU, 'MuMuPlayer')}. "
    "Op een Mac met een M1-chip of nieuwer is de app via de App Store te downloaden, al is deze niet geverifieerd voor macOS.</p>"
    "<h3>Kan ik het in de browser spelen?</h3>"
    "<p>Nee, Taiwan Driver is een mobiele app voor iOS en Android en geen browserspel. Je start de game dus niet rechtstreeks in je browser. "
    f"Zoek je een rijgame die je direct zonder downloaden online speelt, bekijk dan het aanbod op {a_('https://spelletjeshihi.com/', 'SpelletjesHiHi')}.</p>"
    "<h3>Voor welke leeftijd is deze rijsimulator geschikt?</h3>"
    f"<p>In {a_(TW_APP, 'de App Store')} heeft het spel een leeftijdsclassificatie van 9+. De focus ligt op rondrijden, bezorgen en racen. Houd als ouder wel rekening met advertenties en optionele in-app aankopen.</p>"
    "<h3>Hoe haal je de reclame weg?</h3>"
    f"<p>Bij de lancering zaten er veel reclames in de game, al bracht een update op 2 oktober 2024 dat volgens {a_(TW_NEWS, 'Taiwan News')} deels terug. "
    f"Volledig reclamevrij spelen kan via het in-app pakket “NoADS” (6,99 dollar in de Amerikaanse App Store; in Nederland kan de prijs in euro afwijken), zoals vermeld op {a_(TW_APP, 'de App Store-pagina')}.</p>"
    "<h3>Wie heeft de game gemaakt?</h3>"
    f"<p>De game is ontwikkeld door ChiGames (Chi-Chi Games) en staat in {a_(TW_APP, 'de App Store')} onder het account Huai-Chih Hsiao. "
    "Dezelfde ontwikkelaar maakte ook Japan Postman Moto Simulator en Japan Taxi Simulator: Driving. Taiwan Driver volgt op een eerder bezorgspel van dezelfde makers dat zich in Osaka afspeelt.</p>"
    '<h2 id="vergelijkbaar">Vergelijkbare spellen</h2>'
    "<p>Spreekt de combinatie van bezorgen, vrij rondrijden en stadsverkeer je aan? Dan passen deze bestaande games goed in hetzelfde straatje:</p><ul>"
    "<li><b>Japan Postman Moto Simulator</b> – een andere titel van ChiGames waarin je op een motor bezorgwerk doet in een Japanse omgeving.</li>"
    "<li><b>Japan Taxi Simulator: Driving</b> – eveneens van ChiGames, maar hier rijd je als taxichauffeur door Japanse straten.</li>"
    "<li><b>Crazy Taxi</b> – een bekende klassieke stadsgame waarin je passagiers zo vlot mogelijk door druk verkeer vervoert.</li>"
    "<li><b>Euro Truck Simulator 2</b> – een uitgebreide rijsimulator voor de computer waarin je vrachten aflevert en met je inkomsten je eigen wagenpark uitbouwt.</li></ul>"
    "<p>Taiwan Driver brengt bezorgen, vrij rondrijden en een luchtig racespel samen in een herkenbare wijk van de Taiwanese hoofdstad. "
    "Ondanks aandachtspunten rond reclame en besturing biedt de gratis app veel afwisseling op mobiel of via een pc-emulator. Zo weet je precies wat je kunt verwachten voordat je aan je eerste rit begint.</p>"
)

MM_EN = "https://www.samaote.com/game/55man/"
MM_ZH = "https://www.samaote.com/zh/game/55man/"
MM_4G = "https://www.4gamers.com.tw/news/detail/84038/55-man-bubble-tea-simulator-free-web-game"
MM_NOW = "https://www.nownews.com/news/6901593"

MM_BODY = (
    "<p>In 55 MAN Bubble Tea Simulator sta je om 15:00 uur achter de toonbank terwijl buiten 33 klanten wachten. "
    "Je collega steekt geen vinger uit, dus in dit hectische winkelspel vang jij de hele rij op. "
    "Hieronder lees je hoe het gratis browserspel werkt, hoe je het bestuurt en welke tips helpen.</p>"
    '<h2 id="wat-is-het">Wat is 55 MAN — Bubble Tea Simulator?</h2>'
    f"<p>55 MAN — Bubble Tea Simulator is een onafhankelijk simulatiespel van ontwikkelaar Sam Aoteman. Op {a_(MM_ZH, 'de Chinese spelpagina')} heet de game 《55男 一人手搖飲生存模擬器》 "
    "(vertaling: “55 Man: overleven als enige medewerker in een bubble-teawinkel”). Het speelt zich af in een zaak voor Taiwanese bubble tea, waar je zelf achter de balie staat.</p>"
    f"<p>Je kunt de game gratis spelen zonder downloaden via {a_(MM_EN, 'de officiële website van de maker')}. "
    f"Volgens {a_(MM_4G, '4Gamers')} (17 december 2026) gebruikte de ontwikkelaar AI (GPT 6.3 Astra) bij het maken. Zoals {a_(MM_NOW, 'NOWnews')} meldt, maakt een plagende AI-stem de chaos compleet. "
    f"Stemmen en ondertiteling zijn er volgens {a_(MM_EN, 'de officiële pagina')} in het Engels, Chinees (Taiwan), Japans en Koreaans, maar niet in het Nederlands.</p>"
    '<h2 id="zo-speel-je">Zo speel je het spel</h2>'
    "<p>In dit chaotische bubble tea spel schakel je razendsnel tussen drankjes maken en overleven achter de balie.</p>"
    "<h3>Bestellingen aannemen en drankjes maken</h3>"
    f"<p>Om 15:00 uur staan er 33 klanten buiten te wachten, volgens {a_(MM_EN, 'de officiële spelpagina')}. "
    f"Volgens {a_(MM_4G, '4Gamers')} neem je elke bestelling aan, bereid je de drank volgens recept en stel je de zoetheid en hoeveelheid ijs in. Daarna sluit je de beker af en geef je die aan de klant.</p>"
    "<h3>Collega Azhe</h3>"
    f"<p>Je werkt samen met collega Azhe (阿哲), al heb je daar weinig aan. Hij peutert in zijn neus, scrolt op zijn telefoon en heeft vooral praatjes, melden {a_(MM_4G, '4Gamers')} en {a_(MM_NOW, 'NOWnews')}. "
    f"Op {a_(MM_ZH, 'de Chinese spelpagina')} hangt hij bij de koelkast en vraagt hij je zelfs een drankje voor hem te maken. Halverwege de dienst gaat hij er bovendien even tussenuit. "
    f"Gooi je iets naar hem, dan werkt hij volgens {a_(MM_4G, '4Gamers')} 15 seconden mee.</p>"
    "<h3>Je sanity en gooien</h3>"
    f"<p>Hoe hoger de druk in dit winkelspel, hoe verder je sanity-meter zakt. Wordt het je even te veel, dan biedt het spel volgens {a_(MM_4G, '4Gamers')} een grappige uitlaatklep: "
    "je kunt drankjes gooien naar Azhe of rechtstreeks naar een klant.</p>"
    "<h3>Negen eindes</h3>"
    f"<p>Jouw keuzes achter de balie bepalen hoe de werkdag afloopt. Volgens {a_(MM_4G, '4Gamers')} heeft deze bubble tea simulator 9 verschillende eindes. "
    "Voorbeelden zijn 「我不幹了」 (vertaling: “Ik stop ermee”) en 「一星傳奇」 (vertaling: “Eénsterrenlegende”).</p>"
    '<h2 id="besturing">Besturing op telefoon en computer</h2>'
    f"<p>Je speelt 55 MAN Bubble Tea Simulator in de browser op telefoon of computer. De knoppen staan op {a_(MM_EN, 'de officiële website')}:</p>"
    "<h3>Op je telefoon</h3><ul>"
    "<li><b>Joystick links:</b> bewegen.</li><li><b>Over het scherm vegen:</b> rondkijken.</li>"
    "<li><b>Gele knop aantikken:</b> bestelling aannemen, dichterbij komen of een actie uitvoeren.</li>"
    "<li><b>Ingedrukt houden:</b> thee schenken.</li><li><b>“Throw” aantikken:</b> het voorwerp in je hand gooien.</li></ul>"
    "<h3>Op pc</h3><ul>"
    "<li><b>WASD:</b> bewegen.</li><li><b>Muis:</b> rondkijken.</li><li><b>E (twee keer drukken):</b> bestelling aannemen.</li>"
    "<li><b>Q (ingedrukt houden):</b> dichter bij de bereidingsbalie komen.</li><li><b>Linkermuisknop:</b> acties uitvoeren.</li>"
    "<li><b>Rechtermuisknop:</b> gooien.</li><li><b>Spatiebalk:</b> de beker schudden.</li><li><b>Esc:</b> pauzeren.</li></ul>"
    f"<p>Volgens {a_(MM_4G, '4Gamers')} werkt de virtuele joystick op een telefoon nog niet heel soepel. Wil je bestellingen foutloos verwerken, dan speelt een computer prettiger.</p>"
    '<h2 id="tips">Tips voor beginners</h2>'
    "<p>Met deze korte tips houd je de drukte in 55 MAN Bubble Tea Simulator beter onder controle:</p><ul>"
    "<li><b>Kies bij voorkeur voor een pc.</b> Muis en toetsenbord werken nauwkeuriger dan de virtuele joystick op je telefoon.</li>"
    "<li><b>Gooi op tijd iets naar Azhe.</b> Eén worp zet hem 15 seconden aan het werk, handig voordat hij met pauze vertrekt.</li>"
    "<li><b>Controleer zoetheid en ijs.</b> Check het recept, het suikerniveau en het ijs voordat je de beker afsluit.</li>"
    "<li><b>Let op je sanity-meter.</b> Hoe hoger de druk, hoe verder je sanity zakt.</li>"
    "<li><b>Speel opnieuw voor alle 9 eindes.</b> Probeer gerust andere keuzes uit om te zien welke aflopen je nog mist.</li></ul>"
    '<h2 id="voor-en-nadelen">Voor- en nadelen</h2>'
    "<p>Deze simulator biedt snelle humor, maar kent ook duidelijke minpunten.</p>"
    + tabel(["Voordelen", "Nadelen"], [
        [f"Gratis spelen zonder downloaden op {a_(MM_EN, 'de site van Sam Aoteman')}.", "Geen Nederlands beschikbaar (alleen Engels, Chinees, Japans en Koreaans)."],
        ["Komische opzet met 33 klanten, Azhe en een plagende AI-stem.", f"De virtuele joystick op mobiel voelt volgens {a_(MM_4G, '4Gamers')} nog niet soepel aan."],
        ["9 verschillende eindes moedigen opnieuw spelen aan.", "Hoge werkdruk, zeker zodra Azhe halverwege met pauze gaat."]])
    + '<h2 id="faq">Veelgestelde vragen</h2>'
    "<h3>Is het gratis?</h3>"
    f"<p>Ja, 55 MAN Bubble Tea Simulator is een gratis browserspel. Je speelt het zonder kosten op {a_(MM_EN, 'de website van Sam Aoteman')}.</p>"
    "<h3>Moet ik iets downloaden?</h3>"
    "<p>Nee, installeren is niet nodig. Dit bubble tea spel draait direct in de webbrowser op je telefoon of computer.</p>"
    "<h3>Kan ik het op mijn telefoon spelen?</h3>"
    f"<p>Ja, via de mobiele browser met virtuele knoppen. Wel geeft {a_(MM_4G, '4Gamers')} aan dat de joystick op mobiel nog niet soepel loopt en dat een pc beter werkt voor perfecte bestellingen.</p>"
    "<h3>Is er een Nederlandse versie?</h3>"
    f"<p>Nee, er is geen Nederlands. Volgens {a_(MM_EN, 'de officiële pagina')} zijn stemmen en ondertiteling alleen beschikbaar in het Engels, Chinees (Taiwan), Japans en Koreaans.</p>"
    "<h3>Hoeveel eindes zijn er?</h3>"
    f"<p>Volgens {a_(MM_4G, '4Gamers')} telt het spel 9 verschillende eindes. Voorbeelden zijn 「我不幹了」 (vertaling: “Ik stop ermee”) en 「一星傳奇」 (vertaling: “Eénsterrenlegende”).</p>"
    "<h3>Wie heeft het gemaakt?</h3>"
    f"<p>De game is ontwikkeld door de onafhankelijke maker Sam Aoteman. Volgens {a_(MM_4G, '4Gamers')} (17 december 2026) maakte hij daarbij gebruik van AI (GPT 6.3 Astra).</p>"
    '<h2 id="vergelijkbaar">Vergelijkbare spellen</h2>'
    "<p>Smaakt deze chaos rond Taiwanese bubble tea naar meer? Dan zijn deze titels op Steam ook leuk om te bekijken:</p><ul>"
    "<li><b>Boba Tea Shop Simulator</b> – een simulatiespel van NEMESOFT op Steam waarin je bubble tea maakt en je eigen winkel inricht.</li>"
    "<li><b>Boba Cafe Simulator</b> – een game op Steam die je solo of online met maximaal 8 spelers speelt.</li>"
    "<li><b>Bubble Tea Simulator</b> – een titel van CodeSensus Games, sinds 4 december 2026 in Early Access op Steam, met co-op voor maximaal 6 spelers.</li></ul>"
    "<p>55 MAN Bubble Tea Simulator maakt van een middagdienst een hilarische strijd met 33 klanten en een luie collega. "
    "Omdat de game gratis in je browser op de website van de maker draait, start je binnen enkele seconden. Pak bij voorkeur je muis en toetsenbord en ontdek welk van de 9 eindes jij haalt.</p>"
)

KR_SPEL = "https://spelletjeshihi.com/spel/rendieren-redden/"
KR_BODY = (
    '<p><a href="https://spelletjeshihi.com/spel/rendieren-redden/">Kerstman Rendieren Redden</a> is een gratis kerstspel van SpelletjesHiHi waarin je als de Kerstman 5 cadeaus per level bezorgt om alle 9 opgesloten rendieren te bevrijden. Je speelt dit platformspel in je eentje, direct in je browser en zonder download of account. Het hoort bij de genres Arcade en Behendigheid en draait op computer en telefoon, op een staand of liggend scherm. Ideaal voor iedereen die graag kerstman spelletjes speelt.</p>'
    '<h2 id="doel">Het doel van Kerstman Rendieren Redden en alle 9 rendieren</h2>'
    '<p>Als de Kerstman ren je over daken, ophaalbruggen en bevroren grachten. Het spel heeft 9 levels met elk 5 cadeaus en 1 opgesloten rendier, dus 45 cadeaus in totaal. Pas als alle 5 cadeaus bezorgd zijn, gaat de kooi open.</p>'
    '<p>Je bevrijdt de <a href="https://spelletjeshihi.com/blog/hoe-heten-de-rendieren-van-de-kerstman/">rendieren van de Kerstman</a> op volgorde: Dasher, Dancer, Prancer, Vixen, Comet, Cupid, Donder, Blitzen en Rudolph. Elk gered rendier trekt de slee naar het volgende level. Na level 9 vliegen ze samen naar huis.</p>'
    '<p>Elk level heeft een eigen sfeer: molendaken bij zonsopkomst, bevroren sluizen, de notenkrakerfabriek en vuurwerk op het plein. Het level van Rudolph is een mistige kerstavond, waar je zijn rode licht volgt tot aan de slee.</p>'
    '<h2 id="besturing">Besturing op computer en telefoon</h2>'
    '<p>Op toetsenbord en aanraakscherm heb je de besturing zo onder de knie.</p>'
    + tabel(['Actie', 'Computer', 'Telefoon'], [
        ['Lopen', 'A / D of ← / →', '◀ ▶'],
        ['Springen', 'W, ↑ of spatiebalk', '▲'],
        ['Klimmen', '↑', '▲'],
        ['Loslaten of langs een touw zakken', 'S of ↓', '▼'],
        ['Level opnieuw starten', 'R', '↻'],
        ['Pauzeren', 'Esc of P', '❚❚'],
    ])
    + '<p>Val je? Dan herstart je bij de laatst aangeraakte lantaarn of aan het begin van het level, en blijven je bezorgde cadeaus bewaard. Met R of ↻ begin je het hele level opnieuw, inclusief de cadeaus.</p>'
    '<h2 id="gevaren">Bruggen, hendels en gevaren onderweg overwinnen</h2><!--foto:kerstman-pakje-->'
    '<p>Om elk cadeau te bereiken gebruik je de omgeving slim. Duw rechtopstaande ophaalbruggen vooruit zodat ze over de gracht zakken, en haal gouden hendels over voor sluisdeuren of liften. Schuif kratten of houten sleeën op drukplaten, pak dakranden vast om omhoog te klimmen, en klim en slinger via touwen naar de overkant. Vuurwerktonnen schieten de Kerstman hoog de lucht in.</p>'
    '<p>Onderweg kom je meer gevaren tegen dan bij rustige kerstspelletjes. Pas op voor koud grachtenwater, ijsstekels, zagen, vallende ijspegels, slingers met stekels en krakend ijs. In latere levels komen daar notenkrakerpersen en rollende sneeuwballen bij. Kijk bij lastige stukken kort naar het ritme voordat je springt.</p>'
    '<h2 id="sterren">Zo haal je 3 sterren in Kerstman Rendieren Redden</h2>'
    '<p>Na elk level krijg je sterren, en je voortgang blijft bewaard op je eigen apparaat. Je scoort 3 sterren als je het level haalt zonder te vallen óf binnen de vastgestelde tijd. Anders krijg je 2 sterren.</p>'
    '<p>Daarbij helpt KERST-FEEST RUSH enorm. De balk loopt vol wanneer je cadeaus bezorgt of rakelings langs gevaren gaat. Een volle balk geeft 5 seconden lang extra kracht: je rent sneller, springt hoger, stuitert omhoog op stekels en zagen en breekt sneeuwballen. Alleen water en diepe afgronden blijven gevaarlijk.</p>'
    '<p>Met deze 5 tips pak je sneller 3 sterren:</p>'
    '<ol><li><b>Check de cadeauteller boven in beeld:</b> zo zie je direct hoeveel cadeaus er nog liggen en ren je niet te vroeg naar de kooi.</li><li><b>Blokkeer notenkrakerpersen slim:</b> duw een krat of houten slee onder een pers zodat die niet helemaal omlaag kan, en ren door zodra de pers omhooggaat.</li><li><b>Let op je KERST-FEEST RUSH:</b> die start vanzelf zodra de balk vol is. Is de balk bijna vol, bezorg je volgende cadeau dan vlak voor een lastig stuk en stuiter over stekels en zagen. Blijf wel uit het water.</li><li><b>Kies één route naar 3 sterren:</b> speel rustig zonder te vallen, of ga vol voor de tijd. Beide tegelijk hoeft niet.</li><li><b>Oefen eerst, herstart daarna:</b> na een val ga je verder bij de laatst aangeraakte lantaarn, zodat je de route rustig leert kennen. Druk daarna op R of ↻ voor een schone poging.</li></ol>'
    '<h2 id="faq">Veelgestelde vragen</h2>'
    '<h3>Kan ik Kerstman Rendieren Redden gratis op mijn telefoon spelen?</h3>'
    '<p>Ja, je speelt dit kerstspel online helemaal gratis in je browser, zonder download en zonder account. Het spel werkt op zowel je telefoon als je computer, op een staand of liggend scherm. Je sterren en voortgang worden op het gebruikte apparaat bewaard.</p>'
    '<h3>Kun je de kleur van het kerstpak veranderen?</h3>'
    '<p>Ja, in het menu vind je de knop KERSTPAK WISSELEN. Daarmee kies je of de Kerstman een rood, oranje of blauw pak draagt tijdens zijn tocht over de daken. Het spel onthoudt je keuze, zodat je in de volgende levels in dezelfde kleur verderspeelt.</p>'
    '<h3>Raak ik mijn cadeaus kwijt als ik val?</h3>'
    '<p>Nee, alle cadeaus die je al hebt bezorgd blijven gewoon behouden wanneer je valt. Je start dan opnieuw bij de laatst aangeraakte lantaarn of aan het begin van het level. Alleen wanneer je het level zelf herstart met R of ↻, begint alles opnieuw, inclusief alle cadeaus.</p>'
    '<h3>Waar vind ik meer spellen in dit genre?</h3>'
    '<p>Kerstman Rendieren Redden is gemaakt door SpelletjesHiHi en hoort bij de genres Arcade en Behendigheid. Heb je alle 9 rendieren veilig thuisgebracht en wil je verder? Neem dan een kijkje in <a href="https://spelletjeshihi.com/categorie/arcade/">de arcadecategorie van SpelletjesHiHi</a> voor nog meer spellen direct in je browser.</p>'
    '<p>Met de juiste timing, een slimme inzet van KERST-FEEST RUSH en oog voor de cadeauteller haal je in Kerstman Rendieren Redden stap voor stap 3 sterren in alle 9 levels. Kies je favoriete kerstpak, bezorg alle 45 cadeaus en <a href="https://spelletjeshihi.com/spel/rendieren-redden/">start het spel direct gratis in je browser</a> om alle rendieren te bevrijden!</p>'
)

WH_SPEL = "https://doghousepixels.com/wokhei/"
WH_MAKER = "https://doghousepixels.com/"
WH_TERMS = "https://doghousepixels.com/wokhei/terms.html"
WH_FP = "https://foundplay.io/games/wok-hei"

WH_BODY = (
    "<p>Wok Hei is een gratis 3D-kooksimulatie die je direct zonder download in je browser speelt. Je runt een eetkraam op een avondmarkt in Penang en bereidt daar lokale wokgerechten voor je gasten. "
    "In deze gids over het Wok Hei spel lees je hoe het koken werkt, welke besturing je gebruikt en hoe je slim begint.</p>"
    '<h2 id="wat-is-het">Wat is Wok Hei?</h2>'
    f"<p>De volledige titel is {a_(WH_SPEL, 'Wok Hei – Night Market')}, van Jim Luong (Doghouse Pixels), een game artist uit Ontario, Canada. "
    "Dit kookspel in je browser speelt op een avondmarkt in Penang, Maleisië, met Char Kway Teow als eerste gerecht. Sinds 18 december 2026 staat de game op Foundplay.</p>"
    "<p>“Wok hei” is Kantonees voor “adem van de wok”: het rokerige aroma dat ontstaat bij roerbakken op heel hoog vuur.</p>"
    '<h2 id="zo-speel-je">Zo speel je het Wok Hei spel</h2>'
    "<h3>Een gerecht koken</h3>"
    "<p>Elke bestelling volgt vaste stappen:</p><ol>"
    "<li>Kies een gerecht in het <b>Recipe book</b> (receptenboek).</li>"
    "<li>Klik op <b>Light burner</b> (brander aansteken).</li>"
    "<li>Voeg olie toe en verdeel die over de wok.</li>"
    "<li>Voeg de ingrediënten toe en stel het vuur in.</li>"
    "<li>Gebruik <b>Stir</b> (roeren) en <b>toss</b> (opschudden) tot het gerecht klaar is.</li>"
    "<li>Klik op <b>Serve</b> (serveren).</li></ol>"
    "<p>Klanten hebben soms extra wensen, zoals Extra egg (extra ei). Klik je te vroeg op Serve, dan verschijnt “Serve this dish early?” (dit gerecht te vroeg serveren?). "
    "Je kiest dan Keep cooking (doorkoken) of Serve anyway (toch serveren). De bon toont achteraf de gerechtprijs en fooi.</p>"
    "<h3>Nieuwe gerechten vrijspelen</h3>"
    "<p>De Wok Hei game telt 15 gerechten. Char Kway Teow is het uitleggerecht; Maggi Goreng en Nasi Goreng Kampung vereisen geen bord. "
    "De andere 12 speel je vrij door borden te kopen met R, virtuele valuta die niet inwisselbaar is voor echt geld.</p>"
    "<p>Zo kosten Hokkien Mee 30 R (Celadon Plate), Egg Fried Rice 40 R, Beef Hor Fun 50 R, Char Koay Kak 60 R, Nasi Goreng Pattaya 70 R, Kangkung Belacan 75 R, "
    "Sang Har Mee 100 R, Oyster Omelette 120 R en Chilli Crab 150 R. Salted Egg Prawns en Hokkien Delight kosten elk 80 R en Pad Thai 90 R.</p>"
    "<h3>Je kraam uitbreiden</h3>"
    "<p>In dit streetfoodspel stijgt je kraamniveau met het aantal bestellingen: Roadside cart (0), Night market stall (5), Kopitiam (15), Neighbourhood favourite (30), "
    "Famous hawker stall (50), Wok Hei legend (100) en Osmanthus Pavilion (200). De winkel verkoopt ook eetstokjes en spatels.</p>"
    "<p>Elk gerecht kent vijf doelen voor Recipe mastery (receptbeheersing): één betaalde bestelling, juist vuur en techniek tegelijk, drie keer goed afronden, "
    "alle vijf de verzoeken vervullen en vijf sterren in één bestelling.</p>"
    '<h2 id="besturing">Besturing</h2>'
    "<h3>Besturing op de computer</h3>"
    "<p>Op de computer bestuur je dit kookspel met toetsenbord en muis:</p><ul>"
    "<li><b>Space (spatiebalk):</b> naar de gele knop van de volgende stap.</li>"
    "<li><b>S:</b> roeren.</li><li><b>T:</b> wok opschudden.</li>"
    "<li><b>Pijltje omhoog/omlaag:</b> vuur regelen.</li><li><b>Pijltje links/rechts:</b> beeld draaien.</li>"
    "<li><b>1–5:</b> camera kiezen.</li><li><b>Scrollwiel:</b> zoomen.</li>"
    "<li><b>Home:</b> beeld resetten.</li><li><b>R:</b> Recipe book openen.</li></ul>"
    "<h3>Besturing op een touchscreen</h3>"
    "<p>Het Wok Hei spel heeft ook aanraakbediening, al kan de werking per telefoon verschillen. Zo werkt het:</p><ul>"
    "<li><b>Tik op de gele knop:</b> volgende stap.</li><li><b>Slepen in de wok of Stir vasthouden:</b> roeren.</li>"
    "<li><b>Omhoog vegen vanuit de wok:</b> opschudden.</li><li><b>Heat-balk (hitte) verslepen:</b> vuur regelen.</li>"
    "<li><b>Knijpen met twee vingers:</b> zoomen.</li><li><b>Twee keer tikken:</b> beeld resetten.</li></ul>"
    '<h2 id="tips">Tips voor beginners</h2><ul>'
    "<li><b>Laat de beginhulp aanstaan.</b> Guided cooking (begeleid koken) op “Auto” helpt bij de eerste drie gerechten. Met Hints (aanwijzingen) zet je tips per gerecht aan of uit.</li>"
    "<li><b>Stem vuur en garing af.</b> Hoog vuur bij het laatste roeren en opschudden geeft vaak wok hei; zeevruchten gaan meestal eerst op middelhoog vuur. Garnalen moeten roze zijn voor je serveert.</li>"
    "<li><b>Lees klantwensen vooraf.</b> Gasten vragen soms om extra’s zoals Extra egg, dus check dat voor je kookt.</li>"
    "<li><b>Gebruik Discard (weggooien) bij fouten.</b> Je herstart met een lege wok zonder geld of voortgang te verliezen.</li>"
    "<li><b>Zet bij vastlopers Compatibility mode (compatibiliteitsmodus) aan.</b> Je vindt deze optie in Settings (instellingen).</li>"
    "<li><b>Pas op met Start over (opnieuw beginnen).</b> Die knop wist alle gastvoortgang en kan niet ongedaan worden gemaakt.</li></ul>"
    '<h2 id="voor-en-nadelen">Voor- en nadelen</h2>'
    + tabel(["Voordelen", "Nadelen"], [
        ["Gratis in je browser zonder download", "Alleen Engels, geen Nederlandse versie"],
        ["15 gerechten en 7 kraamniveaus", "Gastvoortgang blijft lokaal in één browser"],
        ["Begeleide start en optionele hints", "Werking op telefoon kan per toestel verschillen"]])
    + '<h2 id="faq">Veelgestelde vragen</h2>'
    "<h3>Is Wok Hei gratis?</h3>"
    "<p>Ja, dit gratis kookspelletje speel je zonder betaling en ook als gast. De munt R is virtueel en niet inwisselbaar voor echt geld. "
    "Het optionele pakket First Flame is een eenmalige aankoop met negen decoratieve voorwerpen.</p>"
    "<h3>Moet ik iets downloaden?</h3>"
    "<p>Nee, je hoeft niets te downloaden. Wok Hei is een 3D-kooksimulatie die direct in je browser draait. "
    "Je opent de spelpagina van Doghouse Pixels en kunt zonder account meteen als gast beginnen met koken.</p>"
    "<h3>Kan ik Wok Hei op mijn telefoon spelen?</h3>"
    "<p>Ja, de game heeft aanraakbediening, al kan de werking per telefoon verschillen. "
    "Je kunt tikken op de gele knop, slepen om te roeren en omhoog vegen om de wok op te schudden.</p>"
    "<h3>Is er een Nederlandse versie?</h3>"
    "<p>Nee, er is geen Nederlandse versie en de interface is Engels. "
    "Gerechten en knoppen zoals Recipe book en Serve staan in het Engels, al helpen Guided cooking op Auto en Hints tijdens het spelen.</p>"
    "<h3>Hoeveel gerechten kun je koken?</h3>"
    "<p>Je kunt 15 gerechten koken in het spel Wok Hei. Char Kway Teow is het uitleggerecht, Maggi Goreng en Nasi Goreng Kampung vragen geen bord "
    "en de andere 12 speel je vrij door borden te kopen met R.</p>"
    "<h3>Hoe bewaar ik mijn voortgang?</h3>"
    "<p>Als gast blijft je voortgang bewaard in je huidige browser. Wis je je browsergegevens of speel je in een privévenster, dan kun je die voortgang kwijtraken. "
    "Voor cloudopslag maak je een account aan met je e-mailadres. Start over wist je gastvoortgang definitief.</p>"
    "<h3>Wat betekent wok hei?</h3>"
    "<p>Wok hei is een Kantonese term, vaak vertaald als “adem van de wok”. Het staat voor het rokerige aroma dat ontstaat bij roerbakken op heel hoog vuur. "
    "In de game bereik je dit vaak tijdens het laatste roeren en opschudden.</p>"
    '<h2 id="tot-slot">Tot slot</h2>'
    "<p>Met Wok Hei kook je gratis in je browser op een avondmarkt in Penang, van Char Kway Teow tot Chilli Crab. "
    "Met de stappen, besturing en tips hierboven start je goed. Zin in nog een horecaspel? Bekijk ook onze gids over "
    '<a href="/artikel/55-man-bubble-tea-simulator/">55 MAN Bubble Tea Simulator</a>.</p>'
)

ARTIKELEN = [
    {"slug": "wok-hei-spel", "cat": "winkel-restaurant", "art": "winkel_scene", "foto": "wokhei-wok", "speel": WH_SPEL,
     "datum": "2026-12-23", "datum_nl": "23 december 2026",
     "seo_titel": "Wok Hei Spel: Uitleg, Besturing En Tips Voor Beginners",
     "titel": "Wok Hei Spel: Complete Gids Voor Je Eigen Kraam In Penang",
     "desc": "Ontdek het Wok Hei spel in je browser. Leer stap voor stap koken, bekijk de besturing en lees handige tips voor je kraam in Penang. Lees nu verder!",
     "body": WH_BODY,
     "cta": ("Klaar om je eigen wokkraam te openen? Speel Wok Hei gratis, direct in je browser op de site van de maker.",
             "▶ Speel nu"),
     "bronnen": [("Spelpagina Wok Hei (v49) – Doghouse Pixels", WH_SPEL), ("Doghouse Pixels", WH_MAKER),
                 ("Voorwaarden van Wok Hei", WH_TERMS), ("Wok Hei – Foundplay", WH_FP)]},
    {"slug": "kerstman-rendieren-redden-tips-3-sterren", "cat": "arcade", "art": "kerst_scene", "foto": "kerstman-level1", "speel": KR_SPEL + "?spelen=1",
     "datum": "2026-12-22", "datum_nl": "22 december 2026",
     "seo_titel": "Kerstman Rendieren Redden spelen: tips voor 3 sterren",
     "titel": "Speelgids voor Kerstman Rendieren Redden: zo bevrijd je alle 9 rendieren",
     "desc": "Lees hoe je in Kerstman Rendieren Redden alle 9 rendieren bevrijdt en 3 sterren haalt per level. Pak deze tips mee en speel nu gratis in je browser!",
     "body": KR_BODY,
     "cta": ("Klaar om alle 9 rendieren te bevrijden? Speel Kerstman Rendieren Redden gratis, direct in je browser.",
             "▶ Speel nu"),
     "bronnen": [("Kerstman Rendieren Redden – SpelletjesHiHi", KR_SPEL)]},
    {"slug": "55-man-bubble-tea-simulator", "cat": "winkel-restaurant", "art": "winkel_scene", "foto": "55man-azhe",
     "datum": "2026-12-18", "datum_nl": "18 december 2026",
     "seo_titel": "55 MAN Bubble Tea Simulator: overleef de middagdrukte",
     "titel": "55 MAN — Bubble Tea Simulator: zo overleef je de middagdrukte",
     "desc": "Gratis in je browser: in 55 MAN Bubble Tea Simulator help je 33 klanten terwijl collega Azhe niets doet. Besturing, tips, eindes en veelgestelde vragen.",
     "body": MM_BODY,
     "cta": ("Zin om nog meer gratis kook- en winkelspelletjes direct in je browser te spelen, zonder te downloaden?",
             "Ontdek meer gratis browserspellen op SpelletjesHiHi →"),
     "bronnen": [("Officiële website (Engels) – Sam Aoteman", MM_EN), ("Officiële website (Chinees) – Sam Aoteman", MM_ZH),
                 ("4Gamers – artikel over 55 MAN — Bubble Tea Simulator", MM_4G), ("NOWnews – nieuwsbericht over 55 MAN — Bubble Tea Simulator", MM_NOW)]},
    {"slug": "taiwan-driver-car-racing-x-sim", "cat": "rijden", "art": "stad_scene", "foto": "taiwan-bezorger",
     "datum": "2026-12-18", "datum_nl": "18 december 2026",
     "seo_titel": "Taiwan Driver: complete gids en tips voor deze mobiele game",
     "titel": "Taiwan Driver-Car Racing X Sim: zo speel je deze rijsimulator",
     "desc": "Bezorgen, vrij rondrijden en racen in Taipei: zo werkt Taiwan Driver-Car Racing X Sim, zo speel je op telefoon of pc, plus tips en veelgestelde vragen.",
     "body": TW_BODY,
     "cta": ("Liever direct racen en rijden zonder iets te downloaden? Ontdek gratis online rij- en racespellen die je meteen in je browser speelt op SpelletjesHiHi.",
             "Speel gratis op SpelletjesHiHi →"),
     "bronnen": [("App Store – Taiwan Driver-Car Racing X Sim", TW_APP), ("Taiwan News – artikel over Taiwan Driver", TW_NEWS),
                 ("BlueStacks – Taiwan Driver-Car Racing X Sim op pc", TW_BS), ("MuMuPlayer – Taiwan Driver-Car Racing X Sim op pc", TW_MUMU)]},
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
