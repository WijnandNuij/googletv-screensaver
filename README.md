# Google TV – Informatieve Screensaver (Infographics)

Een Android TV / Google TV screensaver-app die rustige, leerzame infographics toont voor kinderen (tot en met 10 jaar). De inhoud wordt gegenereerd met behulp van een LLM.

> **Status:** Conceptfase — dit plan wordt later verder uitgewerkt.

---

## Doelplatform & Hardware

- **Platform:** Android TV / Google TV (Android-app als screensaver / *DreamService*)
- **Doelapparaat:** Philips 48OLED936
- **Aandachtspunt scherm:** OLED-paneel (rustige wisselingen en subtiele beweging zijn prettig voor de ogen én helpen tegen inbranden)

---

## Doelgroep

- **Kinderen tot en met 10 jaar**
- Begrijpelijke taal, visueel aantrekkelijk, nieuwsgierig makend en leerzaam

---

## Concept & Kernfunctionaliteit

### 1. Activatie
- De screensaver start automatisch na **X minuten inactiviteit** (instelbare wachttijd via Android TV-instellingen of app-instellingen).

### 2. Informatieve infographics
- Elke infographic is gericht op **iets uitleggen** en heeft:
  - Een **duidelijke titel**
  - Een **duidelijk doel / kernvraag** (wat leer je hier?)
  - Gestructureerde, visuele uitleg op kinderniveau
- **Brede thema's:** de onderwerpen mogen zeer divers zijn (natuur, ruimte, techniek, geschiedenis, het menselijk lichaam, dagelijkse verschijnselen, enz.), zolang het leerzaam is en er echt iets over uit te leggen valt.

### 3. Rustige, functionele beweging
- **Geen** drukke GIF's, flitsende overgangen of onrustige animaties.
- **Wel** zeer rustige beweging die de uitleg ondersteunt, bijvoorbeeld:
  - Een tekstvak (textbox) dat rustig in beeld verschijnt
  - Een element of pijl die langzaam beweegt om een proces of verband uit te leggen
  - Geleidelijke opbouw van stappen in een uitleg

### 4. Contentgeneratie via LLM
- De infographics (structuur, tekst en/of visuele opbouw) worden gegenereerd door een **LLM** (mogelijk **Google Gemini** — definitieve keuze volgt later).

---

## Nog uit te werken (later aan te vullen)

- [ ] **Architectuur & rendering:** hoe worden infographics opgebouwd en gerenderd (bijv. gestructureerde JSON/SVG/HTML of Jetpack Compose-componenten)?
- [ ] **LLM-integratie:** welk model (bijv. Google Gemini), waar draait de generatie (backend / periodieke batch / on-device via API) en hoe waarborgen we kindvriendelijkheid en feitelijke juistheid?
- [ ] **Caching & offline gebruik:** vooraf genereren en lokaal opslaan op de TV
- [ ] **Instellingen & bediening:** wachttijd, themavoorkeuren, leeftijdsniveau, pauzeren of handmatig naar de volgende infographic gaan met de afstandsbediening
- [ ] **OLED-bescherming:** donkere thema's, pixel-shift en rotatie-interval tussen infographics
