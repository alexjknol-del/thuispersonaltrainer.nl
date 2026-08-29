# thuispersonaltrainer.nl

Statische site voor wie na jaren stilzitten opnieuw wil beginnen. Geen build-stap nodig.

## Opnieuw genereren
`python3 bouw.py` schrijft alle pagina's, `sitemap.xml` en `robots.txt` opnieuw weg.
Teksten staan in `bouw.py`, opmaak in `start.css`.

## Interactief onderdeel
De wegwijzer "Waar sta je nu" op de homepage draait op vanilla JavaScript, ingesloten onderaan
`index.html` (gegenereerd uit `WIJZER_JS` in `bouw.py`). Vier vragen, geen mailadres, niets wordt
opgeslagen of verstuurd.

Let op de regel in `toon()`: wie aangeeft onder behandeling te zijn, krijgt altijd het advies om
eerst met de behandelaar te overleggen, ongeacht de score op de andere vragen.

## Beeld
De negen foto's plus de animatie `begin-loop` (webm, mp4, posterframe).
De animatie is 800x640 met trage kruisvervagingen en een opwaartse drift. Afmetingen zijn een
veelvoud van 16 met vaste keyframes, om decodeproblemen te voorkomen.

## Waarom alles plat in de hoofdmap staat
Zelfde reden als bij de zustersite: de webinterface van GitHub bewaart mapstructuur alleen bij het
slepen van een map. Alles staat daarom op één niveau.
