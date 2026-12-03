# Pal-Abgleich · Marktwert-Einschätzung für Häuser und Wohnungen in Berlin

Ein Claude-Skill, der aus wenigen Angaben zu einem Haus oder einer Eigentumswohnung eine Marktwert-Einschätzung baut. Heraus kommen ein PDF mit 5 Seiten und eine Webseite zum Teilen, beide mit Kontakt-Button zum Berater.

![Vorschau der fünf Seiten](beispiel/vorschau.png)

**Beispiel ansehen:** [PDF Haus](beispiel/ImmoPal_Marktwert_beispiel_kladow.pdf) · [PDF Wohnung](beispiel/ImmoPal_Marktwert_beispiel_wohnung_charlottenburg.pdf) · Webseite als Datei in [`beispiel/webseite.html`](beispiel/webseite.html) (herunterladen und im Browser öffnen)

## Was drinsteht

- **Spanne, Mittelwert und Startpreis** auf der ersten Seite
- **Straßenansicht des Hauses** (Google Street View, optional) auf dem Deckblatt, vorher von Claude auf Verpixelung, Verdeckung und falsches Haus geprüft. Braucht einen eigenen `GOOGLE_MAPS_API_KEY`
- **Bodenrichtwert** der Adresse, live vom Geoportal Berlin, mit Verlauf seit 2024 und Karte der Nachbarzonen
- **Amtliche Vergleichsgruppen** aus dem Immobilienmarktbericht des Gutachterausschusses, passend zu Bauart, Baujahr und Wohnlage, bei Wohnungen zu Wohnungsart (Altbau, als Eigentum gebaut, umgewandelt, Plattenbau, Dachgeschoss), Stadtbereich und Vermietung, mit Anzahl der Verkäufe
- **Jede Anpassung offen**, beim Haus Grundstück, Größe, Zustand und die Aufteilung in Boden und Gebäude, bei der Wohnung Vermietung, Größe, Zustand und Etage
- **Startpreis** knapp unter runden Suchgrenzen der Portale
- **Eigene Zahl des Beraters** über `preis_vorgabe`, offen als Anpassung ausgewiesen
- **Kontakt-Button** mit Foto, WhatsApp mit vorausgefülltem Text und Telefon
- **Quellen und Hinweis**, dass es kein Gutachten ist

## Installation

**Claude Code** (empfohlen, braucht Internet und Chrome für das PDF)

```bash
git clone https://github.com/RHCreativevisions/pal-abgleich-marktwert ~/.claude/skills/pal-abgleich-marktwert
```

Danach in Claude Code einfach schreiben, z. B. „Mach eine Marktwert-Einschätzung für das Haus in der Musterstraße 12, 14089 Kladow, Baujahr 1979, 145 m² Wohnfläche, 720 m² Grundstück“ oder „Bewerte die Wohnung in der Musterstraße 5, 10625 Charlottenburg, Altbau 1905, 82 m², 2. OG, bezugsfrei“. Claude fragt fehlende Angaben nach.

**Ohne Claude**

```bash
python3 scripts/strassenansicht.py objekte/beispiel_kladow.json   # optional, braucht GOOGLE_MAPS_API_KEY und Hausnummer
python3 scripts/bewertung.py objekte/beispiel_kladow.json
python3 scripts/webseite.py  objekte/beispiel_kladow.json
```

Ergebnis in `ausgabe/`. Für einen neuen Lead `objekte/beispiel_kladow.json` (Haus) oder `objekte/beispiel_wohnung_charlottenburg.json` (Wohnung) kopieren und ausfüllen.

## Eigene Marke

Name, Kontaktdaten, Berater, Farben und Logos stehen in [`marke.json`](marke.json), Bilder in `assets/`. Mehr steht nicht im Code.

## Datenschutz

Lead-Dateien in `objekte/` und alles in `ausgabe/` sind per `.gitignore` ausgeschlossen. Webseiten mit Namen und Adresse eines Eigentümers nur unter einem nicht erratbaren Link teilen, sie sind auf `noindex` gestellt.

## Quellen und Lizenz

- Immobilienmarktbericht Berlin 2025/2026, Gutachterausschuss für Grundstückswerte in Berlin, dl-de/zero-2-0
- Bodenrichtwerte 01.01.2024 bis 01.01.2026 und Wohnlagen zum Mietspiegel 2024, Geoportal Berlin
- Adresssuche über Nominatim/OpenStreetMap

Code unter MIT-Lizenz. Logos, Markenname und Berater-Foto gehören der ImmoPal UG und sind nicht Teil der Lizenz.

Gebaut von R&H Creativevisions für ImmoPal.
