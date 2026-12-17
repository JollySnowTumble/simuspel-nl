# CLAUDE.md

## Role
Inhoud en code van de satellietblog SimuSpel (NL) bijhouden: artikelen over simulatiegames, elk spel met een echte, gecontroleerde bron-URL, en een knop naar https://spelletjeshihi.com/ onder elk artikel.

## Workflows
- Skill quy tắc: @C:\Users\admin\.claude\skills\quy_tac_tao_tool.md (brainstorm → plan → phases)
- Plans: `plans/261217-1545-simuspel-nl/`

## Modularization
- Code-bestanden ≤ 200 regels; content.py is data en mag langer zijn.
- `build.py` = pagina's, `art.py` = SVG-illustraties, `content.py` = artikelen, `static/style.css` = stijl.

## Stack
Python 3 (alleen standaardbibliotheek) → statische HTML in `public/` → Cloudflare Pages.

## Commands
`python3 build.py`

## Content rules
- Alleen feiten uit de bron die bij het spel staat; geen verzonnen cijfers, prijzen of releasedata.
- Concurrerende portals (Poki e.d.) = nofollow; officiële sites, App Store, Steam = gewone link.
- Geen screenshots of merklogo's: alleen eigen SVG-illustraties.

## Git conventions
Korte commitberichten in het Nederlands, bv. "Nieuw artikel: …".
