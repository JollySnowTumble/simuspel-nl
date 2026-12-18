"""Eigen SVG-illustratie voor de categorie Rijden (geen screenshots of merkbeelden)."""
from art import HEAD, _defs, _wheel


def _lantaarn(x, y):
    return (f'<g transform="translate({x} {y})"><path d="M0 -14v6" stroke="#5b5346" stroke-width="2"/>'
            '<ellipse cx="0" cy="4" rx="9" ry="12" fill="#e0715b"/><rect x="-6" y="-9" width="12" height="3" fill="#f0c94a"/>'
            '<rect x="-6" y="15" width="12" height="3" fill="#f0c94a"/></g>')


def _tempel(x, y):
    dak = '<path d="M-90 0Q-60 -8 -50 -26H50Q60 -8 90 0z" fill="#b5523b"/><path d="M-96 2Q-60 -4 -52 -22" fill="none" stroke="#8f3f2d" stroke-width="4"/>'
    return (f'<g transform="translate({x} {y})"><rect x="-64" y="0" width="128" height="70" fill="#e9d9a6"/>'
            '<rect x="-14" y="24" width="28" height="46" fill="#8f3f2d"/>'
            + "".join(f'<rect x="{c}" y="6" width="8" height="64" fill="#b5523b"/>' for c in (-56, -32, 24, 48))
            + dak + '<g transform="translate(0 -30) scale(.7)">' + dak + '</g>'
            '<path d="M-6 -50q6 -10 12 0" fill="none" stroke="#f0c94a" stroke-width="4"/></g>')


def _scooter(x, y):
    return (f'<g transform="translate({x} {y})" filter="url(#sh)">'
            '<path d="M-40 20h70l14 -20h10l-10 30h-90z" fill="#5fb0d6"/><rect x="-46" y="-6" width="40" height="14" rx="7" fill="#3a3833"/>'
            '<rect x="-52" y="-30" width="30" height="24" rx="4" fill="#e0715b"/><path d="M40 0l12 -40" stroke="#3a3833" stroke-width="6"/>'
            '<path d="M44 -40h18" stroke="#3a3833" stroke-width="6" stroke-linecap="round"/>'
            '<circle cx="-14" cy="-46" r="14" fill="#f0c94a"/><path d="M-20 -32l8 30h20" fill="none" stroke="#2f6b3a" stroke-width="12" stroke-linecap="round"/>'
            '<path d="M-6 -28l40 -10" stroke="#2f6b3a" stroke-width="9" stroke-linecap="round"/>'
            + _wheel(-34, 34, 18) + _wheel(46, 34, 18) + '</g>')


def _auto(x, y):
    return (f'<g transform="translate({x} {y})" filter="url(#sh)">'
            '<path d="M-90 30v-26q0 -10 10 -12l30 -6 26 -30h80l30 30 26 6q12 3 12 14v24z" fill="#f0c94a"/>'
            '<path d="M-42 -16l22 -24h34v24zM22 -16v-24h28l22 24z" fill="url(#glass)"/>'
            '<rect x="-60" y="-56" width="46" height="16" rx="3" fill="#3a3833"/><rect x="-54" y="-52" width="34" height="8" fill="#faf7f0"/>'
            '<rect x="104" y="8" width="16" height="8" rx="3" fill="#fff3c4"/>'
            + _wheel(-48, 32, 26) + _wheel(80, 32, 26) + '</g>')


def stad_scene():
    lichtjes = "".join(_lantaarn(x, 92 + (x % 3) * 6) for x in range(70, 760, 64))
    gevels = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{300 - y}" fill="{k}"/>'
                     + "".join(f'<rect x="{x + 10 + i * 22}" y="{y + 16 + j * 34}" width="12" height="16" fill="#fff3c4" opacity=".8"/>'
                               for i in range(max(1, (w - 20) // 22)) for j in range((280 - y) // 34))
                     for x, y, w, k in ((0, 120, 110, "#c9b99a"), (110, 150, 90, "#d8c7a4"), (590, 130, 100, "#c9b99a"), (690, 104, 110, "#bfae8c")))
    streep = "".join(f'<rect x="{x}" y="356" width="54" height="7" rx="3" fill="#faf7f0" opacity=".8"/>' for x in range(20, 800, 110))
    return (HEAD.format("Illustratie: een scooter en een auto rijden door een stadsstraat met een tempel en lampionnen") + _defs()
            + '<rect width="800" height="420" fill="url(#sky)"/><circle cx="420" cy="90" r="90" fill="url(#sun)"/>'
            + gevels + _tempel(400, 200)
            + '<path d="M40 86Q400 120 760 86" fill="none" stroke="#5b5346" stroke-width="2"/>' + lichtjes
            + '<rect x="0" y="292" width="800" height="16" fill="#d9cfb9"/><rect x="0" y="308" width="800" height="112" fill="#6d6a63"/>'
            + streep + _auto(560, 330) + _scooter(230, 340) + '</svg>')
