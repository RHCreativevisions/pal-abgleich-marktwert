---
name: pal-abgleich-marktwert
description: Erstellt eine Marktwert-Einschätzung für ein Haus in Berlin nach dem Pal-Abgleich, als 5-seitiges PDF und als teilbare Webseite mit Kontakt-Button. Rechnet mit amtlichen Daten des Gutachterausschusses Berlin (Bodenrichtwert live vom Geoportal, Kaufpreise je Bauart, Baujahr und Wohnlage aus dem Immobilienmarktbericht 2025/26), passt sie offen an Grundstück, Größe und Zustand an und schlägt eine Spanne und einen Startpreis vor. Auf Wunsch mit Straßenansicht des Hauses (Google Street View) auf dem Deckblatt, die Claude vorher auf Verpixelung, Verdeckung und falsches Haus prüft, und mit der Regel, wann das Dokument an einen Lead rausgeht. Immer verwenden, wenn jemand eine Immobilienbewertung, Marktwert-Einschätzung, Wertermittlung, Ersteinschätzung, Preiseinschätzung oder einen Pal-Abgleich für einen Lead oder Eigentümer in Berlin machen will, auch wenn nur „bewerte das Haus in Kladow“, „was ist das Haus wert“ oder „mach die Bewertung für den neuen Lead“ fällt.
---

# Pal-Abgleich · Marktwert-Einschätzung für Häuser in Berlin

Der Pal-Abgleich hat drei Schritte.
1. **Amtliche Verkaufspreise** statt Angebotspreise. Ausgangswert ist der Mittelwert der passenden Vergleichsgruppe des Gutachterausschusses (Bauart × Baujahr × Wohnlage).
2. **Anpassung an das Haus.** Grundstück (über den Bodenrichtwert), Hausgröße, Zustand und Ausstattung, jede Anpassung offen ausgewiesen.
3. **Startpreis.** Im oberen Teil der Spanne, knapp unter runden Suchgrenzen der Portale.

Ergebnis sind ein PDF (5 Seiten) und eine Webseite (eine HTML-Datei) im Design aus `marke.json`.

## Voraussetzungen

- Python 3.9 oder neuer, nur Standardbibliothek
- Für die Straßenansicht (optional) ein Google-Maps-Schlüssel mit freigeschalteter Street View Static API in der Umgebungsvariable `GOOGLE_MAPS_API_KEY`. Ohne Schlüssel entsteht das Dokument wie bisher ohne Bild
- Google Chrome, Chromium oder Edge für das PDF (sonst Pfad in `CHROME_PATH`)
- Internet für das Geoportal Berlin (Bodenrichtwert, Wohnlage) und Nominatim (Adresse → Koordinate)

## Ablauf

### 1. Angaben einsammeln

Pflicht sind Straße, PLZ, Ortsteil, Haustyp, Baujahr, Wohnfläche und Grundstücksfläche. Hausnummer macht Bodenrichtwert und Wohnlage genauer. Fehlt etwas, frag nach statt zu raten.

| Feld | Werte |
|---|---|
| `typ` | `freistehend`, `doppelhaus` oder `reihenhaus` |
| `ortsteil` | amtlicher Name wie in `daten/ortsteile.json` (z. B. `Kladow`, `Lichterfelde`). Bei Unklarheit über `plz` in derselben Datei nachschlagen |
| `empfaenger`, `datum` | z. B. „Familie Muster“, „27.11.2026“ |
| `ausstattung`, `modernisiert`, `im_original` | kurze Listen, erscheinen so im Dokument |
| `anpassungen` | Zu- und Abschläge in Prozent, siehe Schritt 2 |
| `spanne_prozent` | Standard 6. Bei vielen Unbekannten 8, nach Besichtigung 4 |
| `beispiel` | `true` setzt den Stempel „Beispiel“, für echte Leads `false` |
| `strassenansicht` | Pfad zum geprüften Street-View-Bild aus Schritt 3, oder `false` |
| `foto`, `foto_quelle` | eigenes Foto des Hauses (Besichtigung, Eigentümer), geht vor der Straßenansicht. Nur mit Nutzungsrecht, Quelle z. B. „Foto: Eigentümer“ |
| `preis_vorgabe`, `preis_vorgabe_text` | Mitte, die der Berater nach eigener Marktkenntnis setzt, siehe Schritt 5 |

Vorlage ist `objekte/beispiel_kladow.json`. Für jeden Lead eine eigene Datei `objekte/<kurzname>.json` anlegen. Lead-Dateien sind per `.gitignore` vom Repo ausgeschlossen und dürfen nie committet werden.

### 2. Anpassungen festlegen

Grundstück und Hausgröße rechnet das Skript selbst, nicht doppelt eintragen. Für Zustand, Ausstattung und Mikrolage gelten diese Erfahrungswerte (keine amtlichen Werte, im Zweifel den Berater fragen).

| Merkmal | Anpassung |
|---|---|
| Dach, Fassade, Fenster im Original, Energieklasse E bis H | −4 bis −10 % |
| Sichtbarer Sanierungsstau (Feuchte, alte Elektrik, Asbest) | −5 bis −15 % |
| Heizung, Bad oder Fenster in den letzten 15 Jahren erneuert | +2 bis +5 % |
| Kernsaniert oder Energieklasse A/B | +8 bis +15 % |
| Vollkeller, Garage, Kamin, Wintergarten | je +0,5 bis +1 %, zusammen höchstens +3 % |
| Hauptstraße, Bahn, Fluglärm | −3 bis −8 % |
| Wasser- oder Waldrandlage, ruhige Sackgasse | +3 bis +10 % |

Zusammen liegen die Anpassungen meist zwischen −15 und +15 %. Liegt die Summe darüber, die Angaben noch einmal prüfen. Jede Anpassung bekommt einen Satz, den der Eigentümer versteht, z. B. „Dach und Fassade im Original, Energieklasse E“.

### 3. Straßenansicht holen und abwägen

Nur mit Hausnummer und `GOOGLE_MAPS_API_KEY`. Fehlt eins davon, Schritt überspringen.

```bash
python3 scripts/strassenansicht.py objekte/<kurzname>.json
```

Das Skript nimmt das nächste Panorama im Umkreis von 60 m, richtet den Blick vom Panorama auf den Adresspunkt und speichert `ausgabe/<kurzname>_strassenansicht.jpg` mit Datum und Abstand daneben. Ohne Panorama oder bei zu großem Abstand bricht es ab, dann gibt es kein Bild.

Danach das Bild **selbst ansehen** und abwägen. Ins Dokument kommt es nur, wenn alle Punkte passen.

| Prüfen | Nein, wenn … |
|---|---|
| Verpixelt | Fassade oder ganzes Haus verwischt. In Deutschland haben viele Eigentümer das beantragt, eine weiche Fläche statt Fenstern und Kanten heißt Nein |
| Sichtbar | vor allem Hecke, Zaun, Mauer, Baugerüst, Lkw oder Mülltonnen im Bild, das Haus nur zu erahnen |
| Richtiges Haus | Blick geht über die Straße, auf das Nachbarhaus oder in eine Einfahrt. Haustyp (frei stehend, Doppelhaus, Reihenhaus, Mehrfamilienhaus bei Wohnungen) muss zu den Angaben passen |
| Aktuell | Aufnahme älter als etwa 8 Jahre und das Haus sieht erkennbar anders aus als beschrieben (z. B. Neubau statt Altbau) |
| Personen | Menschen oder lesbare Kennzeichen groß im Bild |
| Wirkung | Bild zieht das Haus herunter (grau, dunkel, Baustelle davor). Das Dokument soll Vertrauen schaffen |

Knapp daneben (Haus angeschnitten, Blick etwas schief) einmal nachjustieren, z. B. `--blick` ±30 Grad oder `--fov 90` für mehr Weite, `--neigung 15` bei hohen Häusern. Klappt es dann nicht, kein Bild. Das Dokument funktioniert ohne Bild genauso, es gibt keinen Platzhalter.

Passt das Bild, im Objekt `"strassenansicht": "ausgabe/<kurzname>_strassenansicht.jpg"` eintragen. Es erscheint auf dem Deckblatt neben der Überschrift und auf der Webseite, mit Bildunterschrift „Google Street View, Aufnahme MM/JJJJ · © Google“.

Aufbereitet wird nur über das Layout (weißer Rahmen, Schatten, Bildunterschrift). Pixel nicht verändern, nicht per KI hochrechnen oder retuschieren und den Google-Vermerk stehen lassen. Die Nutzungsbedingungen der Google Maps Platform begrenzen außerdem das Speichern und Weitergeben der Bilder, ob der Versand im PDF gedeckt ist, muss der Nutzer des Skills selbst klären. Ein eigenes Foto über `foto` ist immer die sauberere Wahl.

### 4. Erzeugen

```bash
python3 scripts/bewertung.py objekte/<kurzname>.json     # PDF + HTML + Rechenweg (JSON)
python3 scripts/webseite.py  objekte/<kurzname>.json     # Webseite, legt das PDF als Download daneben
```

Ausgabe landet in `ausgabe/` (anderer Ort über `PAL_AUSGABE`). Die Konsole zeigt Bodenrichtwert, Wohnlage, Vergleichsgruppe, Anpassungen, Spanne und Startpreis.

### 5. Prüfen, bevor es rausgeht

- Bodenrichtwert gefunden und Nutzung beginnt mit `W` (Wohngebiet). Liegt die Adresse in einer Sonderfläche, die Hausnummer prüfen.
- Vergleichsgruppe hat mindestens 5 Verkäufe, sonst nimmt das Skript automatisch alle Wohnlagen und sagt das im Dokument.
- Ergebnis je m² Wohnfläche liegt innerhalb der Bezirksspanne (Seite 3, Diagramm). Liegt es außerhalb, Anpassungen prüfen.
- Bodenanteil (Seite 4) liegt bei Berliner Einfamilienhäusern meist zwischen 35 und 70 %.
- Der Berater liest die Zahl gegen. Wirkt sie für die Lage falsch, trägt er seine Mitte als `preis_vorgabe` ein (z. B. `650000`) und in `preis_vorgabe_text` einen Satz, den der Eigentümer versteht. Das Skript weist die Differenz als eigene Anpassung aus, Spanne und Startpreis rechnen sich daraus neu. Weicht die Vorgabe mehr als 10 % ab, warnt die Konsole, dann die Angaben noch einmal prüfen.
- Mit Straßenansicht nach dem Erzeugen Seite 1 ansehen. Bild nicht verzerrt, Bildunterschrift vollständig.
- PDF hat genau 5 Seiten, nichts ragt in die Fußzeile. Seiten ansehen, z. B. mit `pdftoppm -png -r 80`.

### 6. Webseite teilen

`ausgabe/web/<kurzname>/` enthält `index.html` (alle Bilder eingebettet) und das PDF. Die Seite ist `noindex`. Weil Name und Adresse des Eigentümers darauf stehen, nur unter einem nicht erratbaren Pfad hochladen (z. B. `/marktwert/k7x2-kladow`), nie in ein öffentliches Verzeichnis mit Liste.

### 7. Wann das Dokument rausgeht

Das Dokument ist für Leads gedacht, die telefonisch nicht erreicht wurden. Wer am Telefon ist, bekommt im Gespräch eine grobe Spanne und eine Mail mit Signatur, aber kein schriftliches Dokument. Schriftlich und enger gibt es das nach der Besichtigung vor Ort.

1. Lead kommt rein, erster Anruf so schnell wie möglich.
2. Nicht erreicht, zweiter Anruf am selben Tag zu einer anderen Tageszeit (einmal vormittags, einmal nachmittags).
3. Auch dann nicht erreicht, ist der Moment vorbei, in dem der Eigentümer gerade an seine Immobilie denkt. Jetzt geht das Dokument per Mail raus, PDF im Anhang oder als Link zur Webseite.
4. Nachfass-Anruf ein bis zwei Werktage später mit neuem Einstieg. „Ich wollte stichprobenartig nachfragen, wie die Einschätzung bei Ihnen angekommen ist. Was ist denn der Anlass?“ Danach läuft das Gespräch wie ein normaler Erstkontakt.
5. Nicht erreichte Leads weiter regelmäßig anrufen, bis jemand rangeht oder absagt.

Einzelne Leads, die nur den Wert sehen wollten, gehen dabei verloren. Die hätte man auch ohne Dokument verloren, und bei den anderen steigt das Vertrauen.

Vorlage für die Mail, an den Fall anpassen und im Ton des Beraters halten.

> Betreff: Ihre Marktwert-Einschätzung für {Adresse}
>
> Guten Tag {Anrede Name},
>
> Sie hatten bei uns eine Einschätzung für Ihre Immobilie in {Ortsteil} angefragt. Wir haben Sie telefonisch leider nicht erreicht, deshalb kommt Ihre erste Einschätzung schon einmal schriftlich. Sie finden sie im Anhang.
>
> Die Spanne beruht auf amtlichen Verkaufsdaten und auf Ihren Angaben. Enger wird sie, wenn wir kurz über Zustand und Besonderheiten sprechen oder uns die Immobilie vor Ort ansehen. Rufen Sie gern an unter {Telefon} oder antworten Sie einfach auf diese Mail.
>
> Viele Grüße
> {Berater}

## Regeln für Text und Recht

- Nie „Höchstpreis“, „garantiert“ oder feste Verkaufsdauer versprechen.
- Das Dokument ist eine Marktwert-Einschätzung, kein Gutachten. Nie „Gutachten“, „Gutachter“ oder „Verkehrswert“ für das eigene Ergebnis verwenden. Der Hinweis auf Seite 5 bleibt immer drin.
- Der Gutachterausschuss gibt keine einzelnen Kaufverträge heraus, nur Mittel und Spannen je Gruppe. Deshalb immer „Vergleichsgruppe mit n Verkäufen“, nie „echte Notarpreise aus Ihrer Straße“.
- Jede Zahl steht mit Quelle im Dokument. Kein Wappen und kein Anschein einer Zusammenarbeit mit dem Gutachterausschuss.
- Im Fließtext keine Sätze mit Doppelpunkt-Aufzählung, lieber zwei Sätze.

## Eigene Marke

Alles Markenspezifische steht in `marke.json` (Name, Firma, Adresse, Telefon, WhatsApp, E-Mail, Impressum, Datenschutz, Methodenname, Berater, Foto, Logos, drei Farben). Logos als PNG nach `assets/` legen (`logo_hell` auf dunklem Grund, `logo_dunkel` auf hellem). Ein Objekt darf `berater`, `berater_rolle` und `berater_foto` überschreiben, wenn ein Kollege den Lead betreut.

## Daten und Grenzen

- `scripts/marktdaten.py` enthält die Tabellen des Immobilienmarktberichts Berlin 2025/26 (S. 49–57, Lizenz dl-de/zero-2-0). Der nächste Bericht erscheint im Sommer 2027, dann die Tabellen tauschen.
- Bodenrichtwerte kommen live aus den WFS-Diensten `brw2026`, `brw2025`, `brw2024` auf `gdi.berlin.de`. Für den Stichtag 01.01.2027 in `BRW_LAYER` (scripts/bewertung.py) einen Eintrag ergänzen und den Layernamen per `GetCapabilities` prüfen.
- Wohnlage kommt aus dem Straßenverzeichnis zum Mietspiegel 2024 (`wohnlagenadr2024`) und dient als Näherung für die Lageklasse im Marktbericht.
- Nur Ein- und Zweifamilienhäuser, Doppelhaushälften und Reihenhäuser in Berlin. Eigentumswohnungen und Brandenburg deckt der Skill noch nicht ab.
- Ohne Hausnummer nimmt das Skript den Punkt der Straße und die häufigste Wohnlage der Straße.

## Rechenweg im Detail

1. Geschossfläche = Wohnfläche / 0,81 (amtlicher Mittelwert, S. 49)
2. Ausgangswert = Geschossfläche × Ø Kaufpreis je m² Geschossfläche der Vergleichsgruppe
3. Grundstück = (Grundstück − Ø Grundstück der Gruppe) × Bodenrichtwert, als Prozent vom Ausgangswert, höchstens ±8 %
4. Hausgröße = −25 % × relative Abweichung von der Ø Geschossfläche der Gruppe, höchstens ±5 %
5. Plus die Anpassungen aus dem Objekt
5a. Mit `preis_vorgabe` kommt die Differenz zwischen Rechenweg und Vorgabe als eigene Anpassung dazu, die Mitte ist dann die Vorgabe (auf 5.000 € gerundet)
6. Mitte auf 5.000 € gerundet, Spanne ± `spanne_prozent` auf 5.000 € abgerundet bzw. aufgerundet
7. Startpreis = Mitte + 60 % des Wegs zur Obergrenze, liegt er bis 1,5 % über einer runden 50.000er-Grenze, dann 5.000 € unter dieser Grenze
