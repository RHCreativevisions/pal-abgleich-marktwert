#!/usr/bin/env python3
"""Straßenansicht des Hauses (Google Street View) für die Marktwert-Einschätzung holen.

Aufruf:  python3 scripts/strassenansicht.py objekte/<kurzname>.json [--blick 120] [--fov 75] [--neigung 8]
Braucht: Umgebungsvariable GOOGLE_MAPS_API_KEY (Street View Static API im Google-Cloud-Projekt aktiviert)
Ergebnis: ausgabe/<kurzname>_strassenansicht.jpg und ausgabe/<kurzname>_strassenansicht.json

Das Skript prüft nur, was sich messen lässt (Panorama vorhanden, Abstand zum Haus, Alter der Aufnahme)
und richtet den Blick vom Panorama auf das Haus. Ob das Bild ins Dokument kommt, entscheidet danach
Claude beim Ansehen nach der Prüfliste in SKILL.md (verpixelt, verdeckt, falsches Haus ...).

Exit-Codes: 0 Bild geholt · 2 kein Schlüssel · 3 kein brauchbares Panorama · 4 Fehler beim Abruf
"""
import datetime, json, math, os, sys, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bewertung import AUSGABE, UA, geocode

API = "https://maps.googleapis.com/maps/api/streetview"
MAX_ABSTAND_M = 60     # weiter weg zeigt das Panorama meist ein anderes Haus
ALT_JAHRE = 8          # ältere Aufnahmen zeigen oft einen anderen Zustand


def arg(name, standard):
    if name in sys.argv:
        return float(sys.argv[sys.argv.index(name) + 1])
    return standard


def abstand_m(lat1, lon1, lat2, lon2):
    r = 6371000
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def richtung(lat1, lon1, lat2, lon2):
    """Kompassrichtung von Punkt 1 (Panorama) zu Punkt 2 (Haus), 0 = Norden."""
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dl = math.radians(lon2 - lon1)
    x = math.sin(dl) * math.cos(p2)
    y = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    return (math.degrees(math.atan2(x, y)) + 360) % 360


def hol(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main():
    pfad = sys.argv[1]
    o = json.load(open(pfad))
    name = os.path.splitext(os.path.basename(pfad))[0]
    key = os.environ.get("GOOGLE_MAPS_API_KEY")
    if not key:
        print("Kein GOOGLE_MAPS_API_KEY gesetzt. Dokument ohne Straßenansicht bauen "
              "oder ein eigenes Foto über \"foto\" im Objekt eintragen.")
        sys.exit(2)
    if not o.get("hausnummer") and not o.get("lat"):
        print("Ohne Hausnummer zeigt Street View nur irgendeinen Punkt der Straße. Keine Straßenansicht.")
        sys.exit(3)

    if o.get("lat"):
        lat, lon = o["lat"], o["lon"]
    else:
        lat, lon = geocode(o["strasse"], o.get("hausnummer"), o["plz"])

    # 1. Metadaten (kostenlos): gibt es ein Panorama in der Nähe, wo steht es, wie alt ist es?
    q = {"location": f"{lat},{lon}", "radius": MAX_ABSTAND_M, "source": "outdoor", "key": key}
    meta = json.loads(hol(f"{API}/metadata?" + urllib.parse.urlencode(q)))
    if meta.get("status") != "OK":
        print(f"Kein Panorama im Umkreis von {MAX_ABSTAND_M} m (Status {meta.get('status')}). Keine Straßenansicht.")
        sys.exit(3)
    plat, plon = meta["location"]["lat"], meta["location"]["lng"]
    abst = abstand_m(plat, plon, lat, lon)
    blick = arg("--blick", round(richtung(plat, plon, lat, lon)))

    hinweise = []
    if abst > MAX_ABSTAND_M:
        print(f"Panorama steht {abst:.0f} m vom Haus entfernt. Keine Straßenansicht.")
        sys.exit(3)
    if abst < 8:
        hinweise.append("Panorama liegt fast auf dem Adresspunkt, die Blickrichtung kann danebenliegen. "
                        "Bild genau prüfen, notfalls mit --blick nachjustieren.")
    datum = meta.get("date", "")  # Format JJJJ-MM
    if datum[:4].isdigit() and datetime.date.today().year - int(datum[:4]) > ALT_JAHRE:
        hinweise.append(f"Aufnahme von {datum}, älter als {ALT_JAHRE} Jahre. Zustand kann heute anders sein.")

    # 2. Bild genau aus diesem Panorama, Blick auf das Haus
    q = {"size": "640x400", "pano": meta["pano_id"], "heading": blick, "pitch": arg("--neigung", 8),
         "fov": arg("--fov", 75), "return_error_code": "true", "key": key}
    try:
        bild = hol(f"{API}?" + urllib.parse.urlencode(q))
    except Exception as e:
        print(f"Abruf des Bildes fehlgeschlagen: {e}")
        sys.exit(4)

    os.makedirs(AUSGABE, exist_ok=True)
    jpg = os.path.join(AUSGABE, f"{name}_strassenansicht.jpg")
    open(jpg, "wb").write(bild)
    info = {"datei": jpg, "datum": datum, "copyright": meta.get("copyright", "© Google"),
            "abstand_m": round(abst), "blick": blick, "pano_id": meta["pano_id"], "hinweise": hinweise}
    json.dump(info, open(os.path.join(AUSGABE, f"{name}_strassenansicht.json"), "w"), ensure_ascii=False, indent=1)

    print(f"Straßenansicht geholt: {jpg}")
    print(f"Aufnahme {datum or 'ohne Datum'} · Panorama {abst:.0f} m vom Haus · Blick {blick:.0f}°")
    for h in hinweise:
        print("Hinweis:", h)
    print("Jetzt das Bild ansehen und nach der Prüfliste in SKILL.md entscheiden. "
          f"Passt es, im Objekt \"strassenansicht\": \"{jpg}\" eintragen, sonst \"strassenansicht\": false.")


if __name__ == "__main__":
    main()
