# Google TV – Informatieve Screensaver (Infographics)

Een zelfstandige Android TV / Google TV screensaver-app die rustige, leerzame infographics toont voor kinderen (tot en met 10 jaar), aangedreven door de **Google Gemini API**. Specifiek ontworpen voor een **Philips 48OLED936**.

> **Status:** Ontwerp & technisch plan uitgewerkt — nog geen code geschreven.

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
- **Configuratie & API-key:**
  - De Gemini API-key wordt eenvoudig ingesteld via `local.properties` / build-config (of optioneel later via een QR-code / lokale webpagina vanaf telefoon), zodat er niet met de TV-afstandsbediening getypt hoeft te worden.
  - Dagelijkse instellingen (weergavetijd, categorieën, voorraad) zijn met de afstandsbediening aan te passen in de TV-app.

---

## 3. Visuele Stijl, Beweging & OLED-bescherming

### Rendering: Vrije HTML/SVG-infographics
- Elke infographic is een zelfstandige, door het LLM gegenereerde **HTML/SVG/CSS-pagina**, opgemaakt voor een vaste 16:9 TV-viewport (`1920×1080`).
- Weergave gebeurt in een **sandboxed Android `WebView`** op volledig scherm (scherpe vector-rendering op 4K TV).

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
| **Omhoog / Menu** | Huidige infographic verwijderen/verbergen (vangnet bij minder geslaagde generatie) |
| **Back / Home** | Screensaver direct afsluiten en terug naar TV |

---

## 5. Contentgeneratie, Variatie & Caching (Google Gemini)

De app werkt **volledig zelfstandig** op de TV (geen externe server of PC-pipeline nodig).

### LLM-integratie
- **Provider:** **Google Gemini API** via directe REST-aanroep vanuit de Android-app.
- **Model:** Standaard een snel/sterk Gemini-model (bijv. Gemini Flash of Pro), met de **modelnaam instelbaar** zodat upgraden eenvoudig blijft.

### Thema-diversiteit (Categorie-mixer & Datum-/feestdagthema's)
Om te voorkomen dat het LLM steeds dezelfde clichés kiest (zoals enkel vulkanen of het zonnestelsel), stuurt de app de onderwerpkeuze actief aan:
- **Brede categorie-mixer:** Roteert over uiteenlopende leerzame domeinen, zoals:
  - Natuur & dieren
  - Ruimte & sterrenkunde
  - Het menselijk lichaam
  - Techniek & uitvindingen (*hoe werkt...?*)
  - Aardrijkskunde, weer & klimaat
  - Geschiedenis & oudheid
  - Alledaagse wetenschap & natuurkunde
  - Voeding, sport, muziek & kunst
- **Datum- & feestdagafhankelijke thema's:** De app houdt rekening met de kalender en kan rond **Nederlandse feest-, gedenk- en bijzondere dagen** (zoals Koningsdag, 4 & 5 mei, Kerst, Sinterklaas, Pasen, Dierendag, Prinsjesdag of de start van een nieuw seizoen) automatisch een passend leerzaam onderwerp genereren en uitleggen (bijv. *Waarom vieren we 5 mei?*, *Hoe werkt het koningshuis?* of *Waarom worden de dagen in de winter korter?*). Zulke datumgebonden infographics kunnen op de betreffende dag(en) voorrang krijgen in de weergave.
- **Anti-herhalingslijst:** Eerder gegenereerde titels worden meegestuurd in de prompt zodat dubbele onderwerpen worden vermeden.
- **Uitbreidbaar:** Later kunnen categorieën aan/uit worden gezet of eigen gewenste onderwerpen worden toegevoegd.

### Lokale voorraad & Achtergrond-aanvulling
- **Meegebundelde basisset:** Enkele handgemaakte/vooraf geteste voorbeeld-infographics zitten standaard in de app, zodat de screensaver vanaf het eerste moment direct en offline werkt.
- **Lokale cache:** Alle gegenereerde HTML/SVG-bestanden en metadata (titel, categorie, aanmaakdatum, weergavecount, verwijderd-status) worden lokaal op de TV opgeslagen.
- **Periodiek bijgenereren (`WorkManager`):** Op de achtergrond genereert de app automatisch bijv. **2–3 nieuwe infographics per dag** bij (met een harde daglimiet en maximale voorraadgrootte).
  - Voordeel: de screensaver start altijd direct zonder wachttijd, werkt ook als wifi/API even hapert, en de API-kosten blijven volledig voorspelbaar.

---

## 6. Kwaliteitscontrole & Kindveiligheid

Omdat de app vrije HTML/SVG live genereert, wordt kwaliteit en veiligheid op drie lagen geborgd:

1. **Strenge system prompt & ontwerpcontract:**
   - Kindveilige, positieve, feitelijk kloppende uitleg op niveau 7–10 jaar in het Nederlands.
   - Vaste 16:9 TV-layout (`1920×1080`), minimale lettergroottes voor leesbaarheid op ~3 meter afstand, ruime marges (TV-overscan safe area), donkere OLED-achtergrond.
   - Zelfvoorzienende inline HTML/SVG/CSS: geen externe afbeeldingen, geen externe fonts/CDN's, geen externe scripts.
   - Duidelijke animatieregels: langzame, vloeiende CSS-overgangen/keyframes passend binnen de eerste 25–40 seconden, zonder knipperende effecten.
2. **Technische validatie & sandboxing in de app:**
   - Structuurcheck na generatie (geldige HTML/SVG, geen verboden externe URL's of netwerkverzoeken, redelijke bestandsgrootte).
   - **Sandboxed `WebView`:** netwerktoegang voor paginacontent volledig geblokkeerd (`blockNetworkLoads = true`), lokale bestands- en contenttoegang afgeschermd, JS-console-errors en render-fouten worden afgevangen.
   - Bij een foutieve infographic schakelt de screensaver stil door naar de volgende en markeert de defecte versie als ongeldig.
3. **Menselijk vangnet via afstandsbediening:**
   - Met één actie op de afstandsbediening kan een minder duidelijke of visueel rommelige infographic direct worden verwijderd uit de lokale bibliotheek.

---

## 7. Technische Architectuur (Android TV / Kotlin)

```text
app/
├── dream/
│   ├── InfographicDreamService.kt    # Interactieve DreamService (KeyEvents, lifecycle)
│   └── OverlayController.kt          # Subtiele klok, voortgangslijn, pixel-shift, bedieningshints
├── renderer/
│   ├── SandboxedInfographicWebView.kt # Beveiligde 16:9 WebView + foutdetectie + crossfade
│   └── HtmlValidator.kt              # Validatie van LLM-output (HTML/SVG, geen externe bronnen)
├── generator/
│   ├── GeminiApiClient.kt            # Directe REST-client voor Google Gemini API
│   ├── PromptBuilder.kt              # System prompt, ontwerpcontract, leeftijdsniveau
│   ├── CategoryMixer.kt              # Categorie-rotatie, NL feestdagen/kalender + anti-herhalingslijst
│   └── InfographicSyncWorker.kt      # WorkManager-taak (2–3 per dag, daglimiet)
├── data/
│   ├── InfographicRepository.kt      # Beheer van lokale bibliotheek + meegebundelde startset
│   ├── InfographicMetadata.kt        # Titel, categorie, datum/geldigheid (bijv. feestdag), pad, status, weergavehistorie
│   └── SettingsStore.kt              # DataStore (weergavetijd, modelnaam, daglimiet, categorieën)
└── ui/
    ├── MainTvActivity.kt             # TV-app startscherm: voorvertoning, bibliotheek, handmatig starten
    └── SettingsScreen.kt             # Eenvoudige D-pad-vriendelijke instellingen
```

---

## 8. Tech Stack & Benodigdheden

- **Programmeertaal & Build:** **Kotlin** + Gradle (Kotlin hoeft niet los geïnstalleerd te worden; Gradle downloadt de compiler en dependencies automatisch).
- **Ontwikkelomgeving op deze PC (geverifieerd ✅):**
  - **Android Studio:** geïnstalleerd (`C:\Program Files\Android\Android Studio`, met ingebouwde JBR / OpenJDK `25.0.4.1`).
  - **Android SDK:** geïnstalleerd (`%LOCALAPPDATA%\Android\Sdk`) met platform **`android-37.0`**, Build-Tools **`36.0.0`** en Emulator.
  - **Omgevingsvariabelen & PATH:** `JAVA_HOME` (Android Studio JBR), `ANDROID_HOME` en Android SDK `platform-tools` / `emulator` zijn ingesteld; `adb` verwijst nu direct naar SDK-versie `37.0.3` (oude `C:\adb` en Oracle Java 8 PATH-regels verwijderd).
  - **Python:** Python `3.15` aanwezig (handig voor snel lokaal testen van Gemini-prompts in Fase 1).
- **Android-versies (API-levels):**
  - `minSdk = 29` (Android 10 — geschikt voor de Philips 48OLED936 op Android TV 10/11 en nieuwere Google TV's).
  - `compileSdk` / `targetSdk`: afgestemd op de geïnstalleerde Android SDK (API 35–37; standaard API 35/36 of `android-37.0` afhankelijk van de gekozen AGP-versie).
- **Nog eenmalig in te stellen:**
  - [ ] **Philips 48OLED936:** Ontwikkelaarsopties inschakelen (*Instellingen → Apparaatvoorkeuren → Info → 7× op Build*) en **USB-/Netwerkfoutopsporing (ADB)** aanzetten op hetzelfde wifi-netwerk.
  - [ ] **Google Gemini API-key:** aanmaken via [Google AI Studio](https://aistudio.google.com).
  - [ ] *(Optioneel)* **Android TV Emulator (AVD)** aanmaken in Android Studio Device Manager om de TV-layout en `DreamService` ook op de PC te kunnen testen (momenteel staat er alleen `Medium_Phone_API_37.0`).

---

## 9. Gefaseerd Stappenplan

- [ ] **Fase 1 – Prompt & Design-contract:** Ontwerpen en lokaal testen van de Gemini system prompt en 3–5 gouden HTML/SVG-voorbeelden (op 16:9 donkere OLED-stijl met rustige stapsgewijze beweging).
- [ ] **Fase 2 – Basis Android TV-app & `DreamService`:** Kotlin-project opzetten, sandboxed `WebView`-renderer, minimalistische overlay (klok, voortgangslijn, pixel-shift), interactieve afstandsbediening-navigatie en meegebundelde start-infographics testen op de Philips 48OLED936 via ADB.
- [ ] **Fase 3 – Gemini API, Validatie & Caching:** `GeminiApiClient`, `CategoryMixer`, `HtmlValidator`, lokale opslag en `WorkManager` achtergrond-aanvulling met daglimiet.
- [ ] **Fase 4 – Instellingen & Fine-tuning:** TV-instellingenscherm (weergavetijd, modelnaam, categorieën, bibliotheekbeheer/verwijderen) en finetunen op de Philips 48OLED936 (ADB-screensaveractivatie, inactiviteitstijd, leesbaarheid vanaf de bank).
