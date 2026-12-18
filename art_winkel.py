"""Eigen SVG-illustratie voor de categorie Winkel & restaurant (geen screenshots of merkbeelden)."""
from art import HEAD, _defs


def _beker(x, y, thee, s=1.0):
    parels = "".join(f'<circle cx="{px}" cy="{py}" r="4" fill="#4a3426"/>' for px, py in ((-10, 40), (0, 43), (10, 40), (-5, 34), (6, 35)))
    return (f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh)">'
            f'<path d="M-22 -30h44l-6 78h-32z" fill="{thee}"/>' + parels
            + '<path d="M-22 -30h44l-6 78h-32z" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/>'
            '<rect x="-25" y="-36" width="50" height="8" rx="3" fill="#faf7f0"/>'
            '<path d="M6 -36l12 -36" stroke="#e0715b" stroke-width="7" stroke-linecap="round"/></g>')


def _klant(x, y, k):
    return (f'<g transform="translate({x} {y})"><circle cy="-34" r="11" fill="#e9c9a6"/>'
            f'<path d="M-14 0q0 -22 14 -22t14 22z" fill="{k}"/></g>')


def winkel_scene():
    rij = "".join(_klant(90 + i * 46, 150 + (i % 2) * 4, k) for i, k in enumerate(("#5fb0d6", "#b5523b", "#8fc27a", "#f0c94a", "#9c84c8", "#5fb0d6", "#e0715b", "#8fc27a", "#b5523b", "#f0c94a", "#5fb0d6", "#9c84c8", "#e0715b", "#8fc27a")))
    collega = ('<g transform="translate(690 262)"><circle cy="-70" r="20" fill="#e9c9a6"/><rect x="-24" y="-50" width="48" height="62" rx="12" fill="#3f8a4b"/>'
               '<rect x="-10" y="-62" width="22" height="34" rx="4" fill="#24211c" transform="rotate(-12)"/><rect x="-6" y="-58" width="14" height="24" fill="#a9cbd6" transform="rotate(-12)"/>'
               '</g>')
    return (HEAD.format("Illustratie: een bubble-teawinkel met een lange rij klanten, bekers met tapiocaparels en een collega op zijn telefoon") + _defs()
            + '<rect width="800" height="420" fill="url(#bg2)"/>'
            + '<rect x="40" y="40" width="720" height="150" rx="14" fill="url(#glass)" opacity=".75"/>'
            + '<path d="M40 40h720v34H40z" fill="#b5523b"/>' + "".join(f'<path d="M{x} 74q20 22 40 0" fill="#e0715b"/>' for x in range(40, 760, 40))
            + rij
            + '<rect x="0" y="250" width="800" height="170" fill="#c79a5f"/><rect x="0" y="240" width="800" height="18" fill="#8a5c35"/>'
            + collega
            + _beker(200, 300, "#d9b38c") + _beker(300, 310, "#c9a2d6", .9) + _beker(400, 300, "#a8d08d")
            + '<g transform="translate(520 296)" filter="url(#sh)"><rect x="-40" y="-40" width="80" height="60" rx="8" fill="#3a3833"/>'
            + '<rect x="-30" y="-32" width="60" height="22" rx="4" fill="#8fc27a"/><text x="0" y="-15" font-family="Arial" font-size="15" font-weight="700" text-anchor="middle" fill="#24211c">33</text></g>'
            + '</svg>')
