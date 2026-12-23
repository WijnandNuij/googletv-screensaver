# Google TV – Informatieve Screensaver (Infographics)

Een zelfstandige Android TV / Google TV screensaver-app die rustige, leerzame infographics toont voor kinderen (tot en met 10 jaar), specifiek ontworpen voor een **Philips 48OLED936**.

In **v1** draait de app volledig kostenloos (€0 API-kosten) op een lokaal/batchgewijs met een LLM gegenereerde bibliotheek van HTML/SVG-infographics. De architectuur is direct voorbereid om in **v2** uit te breiden met automatische LLM API-calls (Google Gemini) vanaf de TV.

> **Status:** Fase 1 afgerond (gedeeld 16:9 OLED-raamwerk, 7 voorbeeld-infographics & Gemini-promptcontract staan klaar) — klaar voor Fase 2 (Android TV Kotlin-app).

---

## 1. Kernconcept & Doelgroep

- **Doel:** Een 100% stille, rustige screensaver die op een visuele en nieuwsgierig makende manier concrete onderwerpen uitlegt.
- **Doelgroep:** Kinderen tot en met 10 jaar — primair afgestemd op **7–10 jaar** (korte, heldere zinnen met sterke visuele ondersteuning, zodat ook jongere kinderen het goed kunnen volgen; leeftijdsbereik later instelbaar).
- **Taal:** Nederlands.
- **Opbouw per infographic:**
  - Een **duidelijke titel**
  - Een **duidelijk leerdoel / kernvraag** (*wat leer je hier?*)
  - Gestructureerde visuele uitleg met een uniek diagram of illustratie

---

## 2. Doelplatform, Hardware & Installatie

- **Platform:** Native Android TV / Google TV-app in **Kotlin** (`DreamService` voor de screensaver + reguliere TV-app voor instellingen, voorvertoning en beheer).
- **Doelapparaat:** Philips 48OLED936 (48" 4K OLED, Android TV 10/11).
- **Launcher:** **Projectivy Launcher** — werkt probleemloos samen met een Android `DreamService` (zolang Projectivy het scherm niet geforceerd wakker houdt). Met Back/Home keer je direct terug naar Projectivy, en sideloaded apps zijn er eenvoudig op het startscherm te plaatsen.
- **Activatie:** Start automatisch na **X minuten inactiviteit** (via Android systeeminstellingen / ADB). De inactiviteitstijd wordt iets korter ingesteld dan Philips' eigen ingebouwde OLED-screensaver, zodat onze infographics altijd als eerste starten.
- **Distributie (persoonlijk gebruik):**
  - Sideloading via **ADB over wifi** op de Philips TV.
  - **Eenmalige ADB-configuratie** (indien Philips third-party screensavers verbergt in het TV-instellingenmenu), o.a. via `screensaver_components`, `screensaver_activate_on_sleep` en de gewenste inactiviteitstijd (`screen_off_timeout`).
- **Configuratie:**
  - Dagelijkse instellingen (weergavetijd, categorieën, bibliotheek) zijn met de afstandsbediening aan te passen in de TV-app.
  - In **v1** is geen API-key nodig. Wanneer we in **v2** automatische API-calls toevoegen, kan de key eenvoudig via `local.properties` / build-config (of optioneel via lokale QR/webpagina vanaf telefoon) worden ingesteld.

---

## 3. Visuele Stijl, Beweging & OLED-bescherming

### Rendering: Gedeeld HTML/CSS-raamwerk + vrije SVG-infographics
- Elke infographic wordt weergegeven in een **sandboxed Android `WebView`** op een vaste 16:9 TV-viewport (`1920×1080`) voor haarscherpe vector-rendering op 4K TV.
- **Gedeeld basisraamwerk in de app (`shell.html` + `base.css`):** De app levert het consistente OLED-kleurenpalet, de TV-veilige marges, leesbare typografie, titel-/leerdoelbalk en standaard rustige fade-/opbouw-animaties.
- **Unieke inhoud per onderwerp:** Elke infographic levert alleen zijn eigen compacte **SVG-illustratie/diagram** en **stapsgewijze uitlegblokken** (plus metadata).
  - Voordeel: altijd consistente TV-kwaliteit én **50–60% minder tokens** per infographic (ideaal voor zowel batch-generatie nu als API-calls later).

### Rustige, functionele beweging
- **Geen** drukke GIF's, flitsende overgangen of onrustige animaties.
- **Wel** zeer rustige CSS/SVG-beweging die de uitleg actief ondersteunt:
  - Stapsgewijs en langzaam in beeld verschijnen van tekstvakken (textboxes)
  - Subtiel bewegende elementen, pijlen of getekende paden om een proces of verband uit te leggen

### Ritme, OLED-vriendelijkheid & Overlay
- **Donker OLED-thema:** Diepe donkere achtergrond (antraciet/nachtblauw/zwart) met rustige, goed contrasterende accentkleuren — prettig in de woonkamer én zuinig/veilig voor het OLED-paneel.
- **Weergavetijd:** Ca. **90–120 seconden** per infographic (instelbaar), zodat kinderen rustig kunnen lezen en de stapsgewijze opbouw kunnen volgen, gevolgd door een zachte crossfade naar de volgende.
- **OLED-bescherming:** Subtiele periodieke pixel-shift (zowel voor de infographic als voor de vaste overlay-elementen) en vermijden van felle, grote witte vlakken.
- **Geluid:** Volledig stil (geen audio).
- **Minimalistische overlay:**
  - Heel subtiele **tijd/klok** in een hoek (met pixel-shift)
  - Een dunne **voortgangslijn** die rustig meeloopt over de 90–120 seconden
  - Korte **bedieningshints** verschijnen uitsluitend tijdelijk wanneer er een knop op de afstandsbediening wordt ingedrukt

---

## 4. Bediening met de Philips-afstandsbediening

De screensaver draait als een **interactieve `DreamService`** (`isInteractive = true`), zodat kinderen of ouders rustig kunnen bladeren zonder de screensaver te sluiten:

| Knop (afstandsbediening) | Actie |
|---|---|
| **Links / Rechts** | Vorige / volgende infographic |
| **OK** | Pauzeren / hervatten (om langer te lezen; subtiel pauze-icoon) |
| **Omhoog / Menu** | Huidige infographic verbergen/verwijderen (vangnet bij minder geslaagde infographic) |
| **Back / Home** | Screensaver direct afsluiten en terug naar TV (Projectivy Launcher) |

---

## 5. Contentgeneratie, Variatie & Bibliotheek

### Aanpak v1 (nu — €0 extra API-kosten): Gecureerde batch-bibliotheek
- Infographics worden vooraf in batches gegenereerd met behulp van een LLM (bijv. via je bestaande Gemini Pro-abonnement of hier in de ontwikkelomgeving) en direct visueel getest in de PC-browser op 16:9.
- De set wordt opgeslagen als losse infographic-bestanden + een `catalog.json` (met titel, leerdoel, categorie, datum/feestdag-geldigheid) en meegebundeld in de Android-app (100% offline, directe opstarttijd).
- **Makkelijk bijvullen zonder app-rebuild:** naast meegebundelde infographics kan de app ook een lokale map op de TV inlezen (bijv. bij te vullen via `adb push`, of optioneel gratis synchroniseren vanaf een eigen GitHub-repository).

### Aanpak v2 (later — optioneel): Automatische aanvulling via Gemini API
- De app wordt zo opgezet dat er later eenvoudig een `InfographicGenerator` (via **Google Gemini API**, bijv. een zuinig Flash-model met instelbare modelnaam) en een `WorkManager`-taak (bijv. 1 nieuwe per dag of enkele per week, met harde limiet) bijgeschakeld kunnen worden.
- Dankzij het gedeelde HTML/CSS-raamwerk blijft het tokenverbruik daarbij minimaal.

### Thema-diversiteit (Categorie-mixer & Datum-/feestdagthema's)
Om variatie te waarborgen en clichés te voorkomen, dekt de bibliotheek (en later de automatische generator) een breed scala aan onderwerpen:
- **Brede categorieën:**
  - Natuur & dieren
  - Ruimte & sterrenkunde
  - Het menselijk lichaam
  - Techniek & uitvindingen (*hoe werkt...?*)
  - Aardrijkskunde, weer & klimaat
  - Geschiedenis & oudheid
  - Alledaagse wetenschap & natuurkunde
  - Voeding, sport, muziek & kunst
- **Datum- & feestdagafhankelijke thema's:** De app houdt rekening met de kalender en geeft rond **Nederlandse feest-, gedenk- en bijzondere dagen** (zoals Koningsdag, 4 & 5 mei, Kerst, Sinterklaas, Pasen, Dierendag, Prinsjesdag of de start van een nieuw seizoen) voorrang aan passende, leerzame infographics (bijv. *Waarom vieren we 5 mei?*, *Hoe werkt het koningshuis?* of *Waarom worden de dagen in de winter korter?*). Zulke datumgebonden infographics verschijnen alleen in hun relevante periode.
- **Anti-herhaling:** Eerder getoonde of bestaande titels worden bijgehouden zodat kinderen steeds frisse onderwerpen zien.

---

## 6. Kwaliteitscontrole & Kindveiligheid

1. **In v1 (directe controle vooraf):** Elke gegenereerde infographic wordt eerst op de PC in 16:9 bekeken op leesbaarheid, feitelijke juistheid, rustige beweging en kindvriendelijkheid voordat hij in de bibliotheek gaat.
2. **Ontwerpcontract & technische sandboxing in de app:**
   - Vaste 16:9 TV-layout (`1920×1080`), minimale lettergroottes voor ~3 meter kijkafstand, ruime TV-overscan marges, donkere OLED-achtergrond.
   - Zelfvoorzienende inline HTML/SVG/CSS zonder externe afbeeldingen, fonts of scripts.
   - **Sandboxed `WebView`:** netwerktoegang voor paginacontent geblokkeerd (`blockNetworkLoads = true`), lokale bestands- en contenttoegang afgeschermd, JS-console-errors en render-fouten afgevangen (automatisch overslaan bij fout).
   - Voorbereid op v2 met `HtmlValidator` voor automatisch gegenereerde content.
3. **Vangnet via afstandsbediening:**
   - Met één actie op de afstandsbediening kan een minder duidelijke infographic direct worden verborgen.

---

## 7. Technische Architectuur (Android TV / Kotlin)

```text
app/
├── src/main/assets/infographics/
│   ├── shell.html                     # Gedeeld 16:9 OLED-raamwerk (layout, typografie, rustige animatie-CSS)
│   ├── catalog.json                   # Overzicht met metadata (titel, categorie, datum/feestdag-geldigheid)
│   └── items/*.html                   # Losse, compacte SVG/uitleg-infographics (v1 basisbibliotheek)
└── src/main/java/.../
    ├── dream/
    │   ├── InfographicDreamService.kt # Interactieve DreamService (KeyEvents, lifecycle)
    │   └── OverlayController.kt       # Subtiele klok, voortgangslijn, pixel-shift, bedieningshints
    ├── renderer/
    │   ├── SandboxedInfographicWebView.kt # Beveiligde 16:9 WebView + foutdetectie + crossfade
    │   └── HtmlValidator.kt           # Validatie van infographic-bestanden (geen externe bronnen)
    ├── data/
    │   ├── InfographicRepository.kt   # Laadt assets + lokale map, slimme rotatie & NL feestdag-prioriteit
    │   ├── InfographicMetadata.kt     # Titel, categorie, geldigheidsperiode (feestdag), pad, verborgen-status
    │   ├── SpecialDayCalendar.kt      # Nederlandse feest-, gedenk- en seizoensdagen
    │   └── SettingsStore.kt           # DataStore (weergavetijd, categorieën, verborgen items)
    ├── generator/                     # [v2 – later uit te breiden]
    │   ├── GeminiApiClient.kt         # Directe REST-client voor Google Gemini API (Flash-model)
    │   ├── PromptBuilder.kt           # System prompt, ontwerpcontract, leeftijdsniveau
    │   ├── CategoryMixer.kt           # Categorie-rotatie + anti-herhalingslijst
    │   └── InfographicSyncWorker.kt   # WorkManager-taak met strakke dag-/weeklimiet
    └── ui/
        ├── MainTvActivity.kt          # TV-app startscherm: voorvertoning, bibliotheek, handmatig starten
        └── SettingsScreen.kt          # Eenvoudige D-pad-vriendelijke instellingen
```

---

## 8. Tech Stack & Benodigdheden

- **Programmeertaal & Build:** **Kotlin** + Gradle (Kotlin hoeft niet los geïnstalleerd te worden; Gradle downloadt de compiler en dependencies automatisch).
- **Ontwikkelomgeving op deze PC (geverifieerd ✅):**
  - **Android Studio:** geïnstalleerd (`C:\Program Files\Android\Android Studio`, met ingebouwde JBR / OpenJDK `25.0.4.1`).
  - **Android SDK:** geïnstalleerd (`%LOCALAPPDATA%\Android\Sdk`) met platform **`android-37.0`**, Build-Tools **`36.0.0`** en Emulator.
  - **Omgevingsvariabelen & PATH:** `JAVA_HOME`, `ANDROID_HOME`, `java` (OpenJDK `25.0.4.1`) en `adb` (versie `37.0.3`) zijn volledig ingesteld en geverifieerd.
  - **Python:** Python `3.15` aanwezig.
- **Android-versies (API-levels):**
  - `minSdk = 29` (Android 10 — geschikt voor de Philips 48OLED936 op Android TV 10/11 en nieuwere Google TV's).
  - `compileSdk` / `targetSdk`: afgestemd op de geïnstalleerde Android SDK (API 35–37).
- **Nog eenmalig in te stellen (vóór testen op de TV):**
  - [ ] **Philips 48OLED936:** Ontwikkelaarsopties inschakelen (*Instellingen → Apparaatvoorkeuren → Info → 7× op Build*) en **USB-/Netwerkfoutopsporing (ADB)** aanzetten op hetzelfde wifi-netwerk.
  - [ ] *(Optioneel)* **Android TV Emulator (AVD)** aanmaken in Android Studio Device Manager om de TV-layout en `DreamService` ook op de PC te kunnen testen (momenteel staat er alleen `Medium_Phone_API_37.0`).
  - [ ] *(Pas nodig in v2)* **Google Gemini API-key** aanmaken via [Google AI Studio](https://aistudio.google.com).

---

## 9. Gefaseerd Stappenplan

- [x] **Fase 1 – Gedeeld OLED-raamwerk & eerste infographic-set (v1):** Ontwerpen van `shell.html` + `base.css` (16:9 donkere OLED-stijl + rustige stapsgewijze beweging), het prompt-/ontwerpcontract ([PROMPT_TEMPLATE.md](PROMPT_TEMPLATE.md)), lokale browser-preview (`preview.py`) én de eerste 7 voorbeeld-infographics (incl. 5 mei en Koningsdag).
- [ ] **Fase 2 – Basis Android TV-app & `DreamService` (v1):** Kotlin-project opzetten, sandboxed `WebView`-renderer, minimalistische overlay (klok, voortgangslijn, pixel-shift), interactieve afstandsbediening-navigatie, `SpecialDayCalendar` en de bibliotheek testen op de Philips 48OLED936 via ADB.
- [ ] **Fase 3 – Instellingen, bibliotheek-updates & Philips OLED fine-tuning (v1):** TV-instellingenscherm (weergavetijd, categorieën, verborgen items herstellen), makkelijk nieuwe batches toevoegen (`adb push` of gratis GitHub-sync) en finetunen met Projectivy Launcher + Philips OLED-inactiviteitstijd.
- [ ] **Fase 4 – Automatische LLM-generatie via Gemini API (v2 – optioneel):** Uitbreiden met `GeminiApiClient`, `PromptBuilder`, `CategoryMixer`, `HtmlValidator` en `WorkManager` met strakke dag-/weeklimiet zodra automatische aanvulling gewenst is.
