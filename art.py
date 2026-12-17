"""Eigen SVG-illustraties voor SimuSpel (geen screenshots of merkbeelden)."""

LOGO = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="44" height="44" aria-hidden="true">'
        '<circle cx="32" cy="32" r="30" fill="#2f6b3a"/>'
        '<path d="M10 40c8-6 16-6 22 0s14 6 22 0v14H10z" fill="#e9d9a6"/>'
        '<rect x="22" y="20" width="20" height="16" rx="2" fill="#faf7f0"/>'
        '<path d="M20 21l12-9 12 9z" fill="#b5523b"/>'
        '<rect x="29" y="27" width="6" height="9" fill="#2f6b3a"/></svg>')

HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 420" role="img" aria-label="{}">'


def _defs():
    return ('<defs>'
            '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f9e3bd"/><stop offset=".55" stop-color="#f3efe0"/><stop offset="1" stop-color="#e8f0df"/></linearGradient>'
            '<radialGradient id="sun"><stop offset="0" stop-color="#fff3c4"/><stop offset=".45" stop-color="#f6cf6a"/><stop offset="1" stop-color="#f6cf6a" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="hill1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bcd6a6"/><stop offset="1" stop-color="#a3c48c"/></linearGradient>'
            '<linearGradient id="hill2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fbb74"/><stop offset="1" stop-color="#6f9f5a"/></linearGradient>'
            '<linearGradient id="field" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eed48a"/><stop offset="1" stop-color="#d9b25c"/></linearGradient>'
            '<linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8774a"/><stop offset="1" stop-color="#8a5c35"/></linearGradient>'
            '<linearGradient id="green" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f8a4b"/><stop offset="1" stop-color="#2a6335"/></linearGradient>'
            '<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6f3f7"/><stop offset="1" stop-color="#a9cbd6"/></linearGradient>'
            '<linearGradient id="bg2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eaf3e4"/><stop offset="1" stop-color="#f7ecd2"/></linearGradient>'
            '<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#3a3326" flood-opacity=".22"/></filter>'
            '</defs>')


def _cloud(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#fff" opacity=".85">'
            '<ellipse cx="0" cy="0" rx="46" ry="16"/><ellipse cx="-20" cy="-10" rx="24" ry="18"/><ellipse cx="14" cy="-14" rx="28" ry="22"/></g>')


def _tree(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-4" y="0" width="8" height="26" fill="#6b4a2f"/>'
            '<circle cx="0" cy="-10" r="22" fill="#4f8a45"/><circle cx="-14" cy="0" r="15" fill="#5c9a50"/><circle cx="14" cy="-2" r="16" fill="#46803d"/></g>')


def _barn(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<rect x="118" y="-6" width="42" height="136" rx="4" fill="#ddd6c6"/><ellipse cx="139" cy="-6" rx="21" ry="12" fill="#bfb6a3"/>'
            '<rect x="118" y="20" width="42" height="5" fill="#c9c0ad"/><rect x="118" y="60" width="42" height="5" fill="#c9c0ad"/>'
            '<rect x="0" y="40" width="120" height="90" fill="#b5523b"/><path d="M-10 44L60 0l70 44z" fill="#8f3f2d"/>'
            '<path d="M-10 44L60 0l70 44" fill="none" stroke="#faf7f0" stroke-width="4"/>'
            '<rect x="38" y="72" width="44" height="58" fill="#faf7f0"/><rect x="42" y="76" width="36" height="54" fill="#9c4532"/>'
            '<path d="M42 76l36 54M78 76l-36 54" stroke="#faf7f0" stroke-width="4"/><rect x="50" y="48" width="20" height="16" fill="#faf7f0"/></g>')


def _bale(x, y, r=22):
    return (f'<g transform="translate({x} {y})"><ellipse cx="4" cy="{r - 2}" rx="{r + 4}" ry="7" fill="#8a6a2a" opacity=".35"/><circle r="{r}" fill="#e8c76f" stroke="#b58d34" stroke-width="3"/><circle r="{r * .65:.0f}" fill="none" stroke="#b58d34" stroke-width="3"/>'
            f'<circle r="{r * .3:.0f}" fill="none" stroke="#b58d34" stroke-width="3"/></g>')


def _wheel(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#2e2b26"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - 4}" fill="none" stroke="#45413a" stroke-width="6" stroke-dasharray="7 6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * .45:.0f}" fill="#f0c94a"/><circle cx="{cx}" cy="{cy}" r="{r * .15:.0f}" fill="#8a7a3a"/>')


def _tractor(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh)">'
            '<path d="M-70 60l40-14h30v20h-40z" fill="#6d6a63"/>'
            '<rect x="0" y="20" width="170" height="52" rx="10" fill="url(#green)"/>'
            '<rect x="0" y="20" width="170" height="10" rx="5" fill="#57a463" opacity=".7"/>'
            '<path d="M70 20V-44h78l14 64z" fill="url(#green)"/><path d="M80 14V-34h60l10 48z" fill="url(#glass)"/>'
            '<path d="M86 -30l20 0-18 40h-8z" fill="#fff" opacity=".45"/>'
            '<rect x="64" y="-50" width="92" height="9" rx="4" fill="#24542d"/>'
            '<rect x="20" y="-18" width="8" height="40" rx="3" fill="#3a3833"/>'
            '<circle cx="24" cy="-30" r="9" fill="#d9d4c7" opacity=".8"/><circle cx="36" cy="-46" r="12" fill="#e4dfd2" opacity=".6"/>'
            '<rect x="150" y="40" width="26" height="12" rx="3" fill="#f3e6a6"/>'
            + _wheel(120, 76, 62) + _wheel(18, 92, 34) + '</g>')


def tractor_scene():
    furrows = "".join(f'<path d="M{x} 420L{400 + (x - 400) * .18:.0f} 262" stroke="#c99f4c" stroke-width="5" opacity=".7"/>' for x in range(-200, 1001, 80))
    birds = "".join(f'<path d="M{x} {y}q7 -7 14 0q7 -7 14 0" fill="none" stroke="#5b5346" stroke-width="2.5"/>' for x, y in ((190, 70), (226, 92), (258, 64)))
    return (HEAD.format("Illustratie: tractor ploegt een veld bij zonsopkomst, met schuur, silo en hooibalen") + _defs()
            + '<rect width="800" height="420" fill="url(#sky)"/><circle cx="610" cy="118" r="110" fill="url(#sun)"/><circle cx="610" cy="118" r="44" fill="#f8d878"/>'
            + _cloud(150, 110, 1.1) + _cloud(470, 70, .8) + birds
            + '<path d="M0 230C140 180 260 190 390 222S640 250 800 196V420H0z" fill="url(#hill1)"/>'
            + _tree(70, 206, .9) + _tree(120, 200, .7) + _tree(720, 186, .8)
            + '<path d="M0 270C170 236 330 238 470 258S690 270 800 246V420H0z" fill="url(#hill2)"/>'
            + _barn(560, 130, .95)
            + "".join(f'<rect x="{x}" y="252" width="5" height="22" fill="#8a6a44"/>' for x in range(300, 540, 34))
            + '<rect x="300" y="257" width="240" height="4" fill="#8a6a44"/>'
            + '<path d="M0 262H800V420H0z" fill="url(#field)"/>' + furrows
            + '<path d="M0 292C90 288 170 288 236 292L236 322C160 328 80 338 0 350z" fill="url(#soil)"/>'
            + "".join(f'<path d="M0 {y}C90 {y - 3} 170 {y - 4} 236 {y - 2}" fill="none" stroke="#7a4f2c" stroke-width="2.5" opacity=".7"/>' for y in (302, 314, 326))
            + _bale(640, 318, 26) + _bale(700, 330, 22) + _bale(590, 344, 18)
            + _tractor(250, 238, 1.0) + '</svg>')


def _tile(cx, cy, top, side, w=56, h=28, d=10):
    return (f'<path d="M{cx} {cy - h / 2}l{w / 2} {h / 2}l{-w / 2} {h / 2}l{-w / 2} {-h / 2}z" fill="{top}"/>'
            f'<path d="M{cx - w / 2} {cy}l{w / 2} {h / 2}v{d}l{-w / 2} {-h / 2}z" fill="{side}"/>'
            f'<path d="M{cx + w / 2} {cy}l{-w / 2} {h / 2}v{d}l{w / 2} {-h / 2}z" fill="{side}" opacity=".8"/>')


def _crop(cx, cy, kind):
    if kind == "wheat":
        return "".join(f'<path d="M{cx + dx} {cy + 4}v-14" stroke="#c9962f" stroke-width="3"/><ellipse cx="{cx + dx}" cy="{cy - 12}" rx="3" ry="6" fill="#e7b94a"/>' for dx in (-12, -4, 4, 12))
    if kind == "carrot":
        return "".join(f'<path d="M{cx + dx} {cy}l-4 -10M{cx + dx} {cy}l4 -10" stroke="#4f8a45" stroke-width="3"/><circle cx="{cx + dx}" cy="{cy + 2}" r="3" fill="#e8863a"/>' for dx in (-10, 0, 10))
    return "".join(f'<path d="M{cx + dx} {cy + 4}v-18" stroke="#3f7f3c" stroke-width="4"/><path d="M{cx + dx} {cy - 6}l7 -6" stroke="#5ea24f" stroke-width="3"/>' for dx in (-10, 2, 12))


def _icon(cx, cy, inner):
    return f'<g transform="translate({cx} {cy})" filter="url(#sh)"><circle r="30" fill="#fff"/>{inner}</g>'


def phone_scene():
    tiles, crops = "", ""
    kinds = ["wheat", "carrot", "corn"]
    for r in range(3):
        for c in range(3):
            cx, cy = 400 + (c - r) * 28, 196 + (c + r) * 14
            tiles += _tile(cx, cy, "#c79a5f" if (r + c) % 2 else "#b88a52", "#8a5c35")
            crops += _crop(cx, cy, kinds[(r + 2 * c) % 3])
    cow = ('<g transform="translate(448 300)"><ellipse cx="0" cy="0" rx="20" ry="12" fill="#fff"/><circle cx="-6" cy="-2" r="5" fill="#2e2b26"/>'
           '<circle cx="18" cy="-8" r="8" fill="#fff"/><rect x="-14" y="8" width="4" height="10" fill="#fff"/><rect x="8" y="8" width="4" height="10" fill="#fff"/></g>')
    coin = '<circle r="15" fill="#f0c94a"/><circle r="10" fill="none" stroke="#c99a1e" stroke-width="3"/>'
    egg = '<ellipse cx="0" cy="2" rx="12" ry="15" fill="#f6ead4" stroke="#e2cfa8" stroke-width="2"/>'
    milk = '<rect x="-9" y="-10" width="18" height="24" rx="4" fill="#fff" stroke="#9cc6d9" stroke-width="2"/><rect x="-6" y="-16" width="12" height="7" fill="#9cc6d9"/>'
    wheat = "".join(f'<path d="M{dx} 14L{dx * 1.6} -12" stroke="#c9962f" stroke-width="3"/><ellipse cx="{dx * 1.6}" cy="-14" rx="3" ry="6" fill="#e7b94a"/>' for dx in (-6, 0, 6))
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="11" transform="rotate({a} {x} {y})" fill="#a9cc92" opacity=".55"/>'
                     for x, y, a in ((80, 360, -30), (120, 330, 20), (720, 90, 35), (690, 60, -15), (60, 60, 40)))
    return (HEAD.format("Illustratie: boerderijspel op een telefoon met akkers, schuur en een koe") + _defs()
            + '<rect width="800" height="420" fill="url(#bg2)"/>' + leaves
            + '<g transform="rotate(-5 400 210)" filter="url(#sh)"><rect x="290" y="26" width="220" height="372" rx="34" fill="#24211c"/>'
            + '<rect x="302" y="38" width="196" height="348" rx="24" fill="#d8ecf2"/>'
            + '<path d="M302 230h196v132a24 24 0 0 1-24 24H326a24 24 0 0 1-24-24z" fill="#9fc48c"/>'
            + '<rect x="370" y="44" width="60" height="10" rx="5" fill="#24211c"/>'
            + '<rect x="314" y="64" width="78" height="22" rx="11" fill="#fff" opacity=".9"/><circle cx="326" cy="75" r="7" fill="#f0c94a"/>'
            + '<rect x="338" y="71" width="44" height="8" rx="4" fill="#d9cfb9"/>'
            + '<rect x="408" y="64" width="78" height="22" rx="11" fill="#fff" opacity=".9"/><path d="M420 68l7 7-7 7-7-7z" fill="#5fb0d6"/>'
            + '<rect x="434" y="71" width="40" height="8" rx="4" fill="#d9cfb9"/>'
            + '<g transform="translate(300 96) scale(.5)">' + _barn(40, 60, 1) + '</g>'
            + tiles + crops + cow
            + '<rect x="330" y="346" width="140" height="28" rx="14" fill="#2f6b3a"/><path d="M394 352l14 8-14 8z" fill="#fff"/></g>'
            + _icon(170, 130, coin) + _icon(140, 250, egg) + _icon(640, 170, milk) + _icon(660, 300, wheat) + '</svg>')


def _sunflower(x, y, s=1.0):
    petals = "".join(f'<ellipse cx="0" cy="-13" rx="5" ry="10" fill="#f3c33b" transform="rotate({a})"/>' for a in range(0, 360, 30))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0v58" stroke="#4f8a45" stroke-width="5"/>'
            '<ellipse cx="10" cy="34" rx="12" ry="5" fill="#5c9a50" transform="rotate(-30 10 34)"/>'
            f'{petals}<circle r="9" fill="#6b4a2f"/></g>')


def _combine(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh)">'
            '<rect x="-60" y="44" width="56" height="26" rx="4" fill="#d9b23a"/>'
            + "".join(f'<path d="M{dx} 44v26" stroke="#b8901f" stroke-width="3"/>' for dx in range(-54, -4, 9)) +
            '<rect x="0" y="10" width="150" height="62" rx="10" fill="url(#green)"/>'
            '<path d="M18 10V-36h62l10 46z" fill="url(#green)"/><path d="M26 4V-28h48l8 32z" fill="url(#glass)"/>'
            '<path d="M100 10l40 -40h14l-30 40z" fill="#2a6335"/>'
            + _wheel(110, 76, 34) + _wheel(30, 82, 26) + '</g>')


def browser_scene():
    flowers = "".join(_sunflower(x, y, s) for x, y, s in ((170, 262, .9), (215, 278, 1), (520, 270, .95), (570, 284, 1.05), (620, 266, .9), (650, 292, 1)))
    rows = "".join(f'<path d="M{x} 368L{400 + (x - 400) * .3:.0f} 236" stroke="#c99f4c" stroke-width="4" opacity=".6"/>' for x in range(100, 701, 60))
    cursor = '<path d="M598 330l0 48 13 -12 10 22 9 -4 -10 -22 18 0z" fill="#fff" stroke="#24211c" stroke-width="3" stroke-linejoin="round"/>'
    return (HEAD.format("Illustratie: boerderijspel in een browservenster met zonnebloemen en een maaidorser") + _defs()
            + '<rect width="800" height="420" fill="url(#bg2)"/>'
            + '<g filter="url(#sh)"><rect x="90" y="34" width="620" height="350" rx="16" fill="#fff"/></g>'
            + '<rect x="90" y="34" width="620" height="44" rx="16" fill="#3a3833"/><rect x="90" y="62" width="620" height="16" fill="#3a3833"/>'
            + '<circle cx="114" cy="56" r="6" fill="#e0715b"/><circle cx="134" cy="56" r="6" fill="#f0c94a"/><circle cx="154" cy="56" r="6" fill="#8fc27a"/>'
            + '<rect x="180" y="46" width="130" height="22" rx="7" fill="#faf7f0"/><rect x="192" y="53" width="80" height="8" rx="4" fill="#d9cfb9"/>'
            + '<rect x="320" y="49" width="300" height="16" rx="8" fill="#55524b"/>'
            + '<svg x="102" y="78" width="596" height="294" viewBox="102 78 596 294">'
            + '<rect x="102" y="78" width="596" height="294" fill="url(#sky)"/><circle cx="600" cy="130" r="70" fill="url(#sun)"/><circle cx="600" cy="130" r="28" fill="#f8d878"/>'
            + _cloud(230, 120, .8) + '<path d="M102 236C230 206 360 210 470 228S630 236 698 220V372H102z" fill="url(#hill2)"/>'
            + _tree(140, 220, .7) + _tree(660, 212, .75)
            + '<path d="M102 248H698V372H102z" fill="url(#field)"/>' + rows + flowers
            + _combine(300, 232, .95) + '</svg>' + cursor + '</svg>')
