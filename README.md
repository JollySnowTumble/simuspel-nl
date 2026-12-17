# SimuSpel NL

Nederlandstalige blog over simulatiegames, onderdeel van het SpelletjesHiHi-netwerk.
Live: https://simuspel-nl.pages.dev/

## Bouwen
```
python3 build.py   # schrijft de site naar public/
```
Alleen de standaardbibliotheek van Python 3 is nodig.

## Deploy (Cloudflare Pages)
- Build command: `python3 build.py`
- Build output directory: `public`
- Elke push naar `main` publiceert automatisch.

## Nieuw artikel toevoegen
1. Voeg een dict toe aan `ARTIKELEN` in `content.py` (nieuwste bovenaan).
2. Elk spel krijgt `spel(...)` met een fiche en minstens één bron-URL.
3. Links naar Poki krijgen automatisch `rel="nofollow noopener"`.
4. `python3 build.py` en controleer `public/`.
