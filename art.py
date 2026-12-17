"""Eigen SVG-illustraties voor SimuSpel (geen screenshots of merkbeelden)."""

LOGO = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="44" height="44" aria-hidden="true">'
        '<circle cx="32" cy="32" r="30" fill="#2f6b3a"/>'
        '<path d="M10 40c8-6 16-6 22 0s14 6 22 0v14H10z" fill="#e9d9a6"/>'
        '<rect x="22" y="20" width="20" height="16" rx="2" fill="#faf7f0"/>'
        '<path d="M20 21l12-9 12 9z" fill="#b5523b"/>'
        '<rect x="29" y="27" width="6" height="9" fill="#2f6b3a"/></svg>')

_SKY = '<rect width="800" height="420" fill="#eef3ea"/><circle cx="660" cy="90" r="42" fill="#f3d27a"/>'
_HILLS = ('<path d="M0 260c120-50 230-50 360 0s260 40 440-10v170H0z" fill="#cfe0c3"/>'
          '<path d="M0 310c160-40 300-30 430 10s250 30 370 0v100H0z" fill="#e9d9a6"/>')
_ROWS = ''.join(f'<path d="M{x} 420l{40 + x // 10} -100" stroke="#d2bd7c" stroke-width="6"/>' for x in range(-40, 820, 70))


def _tractor(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<rect x="40" y="10" width="90" height="55" rx="8" fill="#2f6b3a"/>'
            '<rect x="60" y="-30" width="55" height="45" rx="6" fill="#24542d"/>'
            '<rect x="68" y="-22" width="38" height="28" rx="3" fill="#dfeedd"/>'
            '<rect x="0" y="30" width="50" height="30" rx="6" fill="#2f6b3a"/>'
            '<rect x="12" y="0" width="8" height="32" fill="#3a3833"/>'
            '<circle cx="100" cy="75" r="34" fill="#3a3833"/><circle cx="100" cy="75" r="14" fill="#e9d9a6"/>'
            '<circle cx="22" cy="82" r="20" fill="#3a3833"/><circle cx="22" cy="82" r="8" fill="#e9d9a6"/></g>')


def _barn(x, y):
    return (f'<g transform="translate({x} {y})"><rect x="0" y="40" width="120" height="90" fill="#b5523b"/>'
            '<path d="M-10 44L60 0l70 44z" fill="#8f3f2d"/><rect x="40" y="75" width="40" height="55" fill="#faf7f0"/>'
            '<path d="M40 75l40 55M80 75l-40 55" stroke="#b5523b" stroke-width="5"/></g>')


def tractor_scene():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 420" role="img" aria-label="Illustratie van een tractor op het veld">'
            + _SKY + _HILLS + _ROWS + _barn(560, 160) + _tractor(250, 250, 1.4) + '</svg>')


def phone_scene():
    plot = ''.join(f'<rect x="{318 + c * 58}" y="{150 + r * 58}" width="50" height="50" rx="6" fill="{"#cfe0c3" if (r + c) % 2 else "#e9d9a6"}"/>'
                   for r in range(3) for c in range(3))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 420" role="img" aria-label="Illustratie van een boerderijspel op een telefoon">'
            + _SKY + _HILLS +
            '<rect x="290" y="40" width="220" height="360" rx="30" fill="#24211c"/>'
            '<rect x="304" y="70" width="192" height="300" rx="10" fill="#faf7f0"/>'
            '<rect x="304" y="70" width="192" height="44" fill="#2f6b3a"/>'
            '<circle cx="330" cy="92" r="10" fill="#f3d27a"/><rect x="350" y="86" width="90" height="12" rx="6" fill="#dfeedd"/>'
            + plot + '<rect x="330" y="330" width="140" height="26" rx="13" fill="#2f6b3a"/></svg>')


def browser_scene():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 420" role="img" aria-label="Illustratie van een boerderijspel in een browservenster">'
            + _SKY +
            '<rect x="110" y="50" width="580" height="330" rx="14" fill="#24211c"/>'
            '<rect x="122" y="88" width="556" height="280" rx="6" fill="#eef3ea"/>'
            '<circle cx="140" cy="69" r="6" fill="#b5523b"/><circle cx="160" cy="69" r="6" fill="#f3d27a"/><circle cx="180" cy="69" r="6" fill="#cfe0c3"/>'
            '<rect x="205" y="61" width="300" height="16" rx="8" fill="#3a3833"/>'
            '<path d="M122 270c120-40 230-40 330 0s160 30 226 0v98H122z" fill="#e9d9a6"/>'
            + _barn(500, 160) + _tractor(200, 205, 0.9) + '</svg>')
