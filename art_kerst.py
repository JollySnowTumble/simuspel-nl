"""Eigen SVG-illustratie voor de categorie Arcade: rendier in een kooi op een besneeuwd dak (geen screenshots)."""
from art import HEAD, _defs


def _huis(x, b, h, k):
    y = 420 - h
    ramen = "".join(f'<rect x="{x + b * f - 11}" y="{y + r}" width="22" height="30" rx="3" fill="#f7d774"/>'
                    for r in range(34, h - 40, 52) for f in (.3, .7))
    return (f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="{k}"/>{ramen}'
            f'<rect x="{x - 6}" y="{y - 12}" width="{b + 12}" height="18" rx="9" fill="#fff"/>')


def _pakje(x, y, k, lint):
    return (f'<g transform="translate({x} {y})"><rect x="-17" y="-30" width="34" height="30" rx="3" fill="{k}"/>'
            f'<path d="M-3 -30h6v30h-6zM-17 -18h34v6h-34z" fill="{lint}"/>'
            f'<path d="M0 -30q-14 -14 -14 -4t14 4q14 -14 14 -4t-14 4" fill="none" stroke="{lint}" stroke-width="4"/></g>')


def _rendier(x, y):
    gewei = "".join(f'<path d="M{s * 6} -84q{s * 4} -18 {s * 18} -24M{s * 10} -96l{s * 1} -14" fill="none" stroke="#6b4a2f" stroke-width="5" stroke-linecap="round"/>' for s in (-1, 1))
    poten = "".join(f'<rect x="{p}" y="-22" width="8" height="22" fill="#7d5636"/>' for p in (-24, -10, 8, 20))
    return (f'<g transform="translate({x} {y})">{poten}<rect x="-30" y="-54" width="62" height="36" rx="17" fill="#a87547"/>{gewei}'
            '<ellipse cy="-70" rx="17" ry="20" fill="#b98554"/><circle cx="-6" cy="-75" r="3" fill="#24211c"/><circle cx="6" cy="-75" r="3" fill="#24211c"/>'
            '<circle cy="-60" r="6" fill="#d8412f"/><rect x="-15" y="-52" width="30" height="8" rx="4" fill="#3f8a4b"/></g>')


def _kooi(x, y):
    tralies = "".join(f'<path d="M{t} -126V0" stroke="#c9a14a" stroke-width="5"/>' for t in range(-60, 61, 24))
    return (f'<g transform="translate({x} {y})">{tralies}<rect x="-68" y="-134" width="136" height="12" rx="6" fill="#e0b95a"/>'
            '<rect x="-68" y="-8" width="136" height="12" rx="4" fill="#e0b95a"/></g>')


def kerst_scene():
    sneeuw = "".join(f'<circle cx="{(i * 137) % 800}" cy="{(i * 71) % 300}" r="{2 + i % 3}" fill="#fff" opacity=".8"/>' for i in range(46))
    return (HEAD.format("Illustratie: een rendier in een kooi op een besneeuwd dak, met kerstpakjes en grachtenhuizen bij nacht") + _defs()
            + '<rect width="800" height="420" fill="#23395b"/><circle cx="660" cy="80" r="38" fill="#f6ecc8"/>' + sneeuw
            + _huis(0, 120, 190, "#8a4b3c") + _huis(132, 110, 240, "#5d6f86") + _huis(560, 110, 230, "#9a5a3f") + _huis(684, 116, 180, "#4f7a6b")
            + _huis(256, 290, 130, "#6f4334")
            + _rendier(430, 280) + _kooi(430, 280)
            + _pakje(290, 280, "#c8412f", "#f7d774") + _pakje(328, 280, "#3f8a4b", "#fff") + _pakje(526, 280, "#3d78b5", "#f7d774")
            + '</svg>')
