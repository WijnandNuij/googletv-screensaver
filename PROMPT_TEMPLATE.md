# Prompt- & Ontwerpcontract voor Nieuwe Infographics (Gemini Pro / LLM)

Met onderstaande prompt kun je via je eigen **Gemini Pro-abonnement** (zonder extra API-kosten) nieuwe full-bleed 16:9 OLED-infographics genereren die direct passen in `infographics/shell.html`.

Elke infographic krijgt bewust een **eigen OLED-sfeerachtergrond**, een **eigen compositie** (nooit steeds dezelfde 2-koloms mal!) en **tekst geïntegreerd op verschillende plekken in het ontwerp**.

---

## Kopieerbare Prompt

Vervang `[ONDERWERP OF CATEGORIE]` en kies (of laat Gemini kiezen uit) één van de compositie-stijlen:

```text
Je ontwerpt één visueel spectaculaire, maar zeer rustige TV-infographic in het Nederlands voor kinderen van 7 tot 10 jaar, voor een 48-inch 4K OLED-televisie op 3 meter kijkafstand.

Onderwerp / categorie: [ONDERWERP OF CATEGORIE]
Gewenste compositie: [KIES ÉÉN: Full-bleed blueprint met zwevende aanwijslijnen | Diagonaal licht-/procespanorama met titel rechtsboven | Symmetrische midden-atlas met tekst links & rechts | Boven diagram + onder horizontaal kalender-/stappenlint | Horizontale 4-etappes story-strip met afwisselende tekst boven/onder | Dramatisch tweeluik links vs. rechts | Historische kaart + horizontale 3-staps tijdlijn onderaan]
(Vermijd bestaande onderwerpen: vliegtuig vliegen, regenboog ontstaan, hart bloed pompen, maanfasen, bijen honing, 5 mei, Koningsdag)

BELANGRIJK — Ontwerpcontract (v1.1 Full-Bleed):
1. Lever TWEE delen:
   - Deel A: een JSON-object voor `catalog.json` (met `id`, `title`, `goal`, `category`, `ageRange: "7-10"`, `file: "items/<id>.html"`, en alleen bij feest-/seizoensdagen een `specialDay: {"label": "...", "from": "MM-DD", "to": "MM-DD"}`).
   - Deel B: een zelfstandig HTML-fragment voor `infographics/items/<id>.html` (GEEN `<html>`, `<head>`, `<body>` of `<script>` tags; `shell.html` levert de 1920x1080 canvas, OLED pixel-shift, klok rechtsboven en voortgangslijn al!).

2. Opbouw van Deel B (Full-Bleed 1920x1080):
   - Begin met een korte `<style>` met een UNIEKE donkere OLED-achtergrond voor dit thema (bijv. diep bosgroen, warm amber-zwart, bordeaux-zwart, diepe ruimte, koninklijk indigo, oceaandiepte — GEEN grote witte of felverlichte vlakken) plus 1–3 heel rustige CSS/SVG-animaties.
   - Eén `<div class="scene mijn-thema-scene">` met:
     - Een full-bleed `<svg class="scene-bg" viewBox="0 0 1920 1080">` die het hele scherm vult met sfeer, subtiele achtergrondtextuur (bijv. sterren, raster, honingraat, kaart, golven) én de grote hoofdillustratie.
     - Een `<div class="scene-layer">` met titel (`.scene-title`), korte ondertitel (`.scene-goal`, zónder label als "Wat leer je?"), categorie-badge (`.pill` of `.pill pill-special`) en de uitlegblokken (`.callout`, `.fact-strip`, of eigen compacte kaarten) vrij geplaatst op plekken die logisch aansluiten op de illustratie.
   - Houd rechtsboven een kleine vrije zone (~150×60 px) vrij voor de subtiele klok van `shell.html`.

3. Rustige, gevarieerde beweging (GEEN drukke GIF-achtige effecten):
   - Gebruik de ingebouwde rustige reveal-klassen uit `base.css` met eigen `--delay` (verspreid over de eerste 20–25 seconden): `anim-fade`, `anim-up`, `anim-left`, `anim-right`, `anim-scale`.
   - Varieer in hoe de uitleg verschijnt (bijv. zelf-tekenende aanwijslijnen via `stroke-dashoffset`, een route/straal die zich ontvouwt, links-naar-rechts oplichtende stappen, of subtiel ademende elementen van 3–10 seconden).
   - Belangrijke SVG-regel: zet een CSS `transform`-animatie NOOIT op dezelfde `<g>` als een SVG `transform="translate(...)"`-attribuut; gebruik daarvoor altijd een geneste `<g>`.
   - Gebruik GEEN externe afbeeldingen, GEEN externe fonts, GEEN externe URL's en GEEN `<script>`.

4. Leesbaarheid & inhoud voor kinderen (7–10 jaar):
   - Korte, heldere Nederlandse zinnen (max ~22 woorden per blok), feitelijk kloppend en positief.
   - Minimale lettergrootte voor uitlegtekst: `20–22px`; SVG-labels minstens `18px`. Voorkom elke tekst-overlap.
```

---

## Zo voeg je een nieuwe infographic toe

1. Sla **Deel B** op als `infographics/items/<id>.html`.
2. Voeg **Deel A** toe aan `"items"` in `infographics/catalog.json`.
3. Draai `python preview.py` om hem direct op 16:9 in je browser te checken (zet *Tempo* op *Snel testen* en druk eventueel op **H** + **F11** voor een echt TV-gevoel).
