# Codebase Summary

| Bestand | Rol |
|---|---|
| `build.py` | Genereert home, /artikelen/, /categorie/<slug>/, /artikel/<slug>/, /over/, /privacy/, 404, sitemap.xml, robots.txt |
| `content.py` | `CATS` en `ARTIKELEN`; helpers `spel()` (spelsectie + fiche) en `tabel()` |
| `art.py` | Eigen SVG-illustraties (logo, tractor, telefoon, browser) |
| `static/style.css` | Licht magazine-ontwerp: crème papier, serif koppen, groen accent |

Flow: `content.py` → `build.py` → `public/` → GitHub `main` → Cloudflare Pages.
