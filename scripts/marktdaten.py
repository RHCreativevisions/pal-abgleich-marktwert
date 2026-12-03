"""Amtliche Marktdaten für den Pal-Abgleich.

Quelle: Immobilienmarktbericht Berlin 2025/2026, Gutachterausschuss für Grundstückswerte
in Berlin (Stand 31.07.2026, Berichtsjahr 2025, Lizenz dl-de/zero-2-0).
PDF: https://www.berlin.de/gutachterausschuss/_assets/amarktinformationen/amarktanalyse/04-03-010-2500.pdf

Segmentwerte in €/m² WERTRELEVANTE GESCHOSSFLÄCHE (WGF). Umrechnung Wohnfläche/WGF
im Mittel 81/100 (Bericht S. 49).
Tupel: (anzahl, grund_von, grund_bis, grund_mittel, wgf_von, wgf_bis, wgf_mittel,
        preis_von, preis_bis, preis_mittel)
"""

QUELLE = "Immobilienmarktbericht Berlin 2025/2026, Gutachterausschuss für Grundstückswerte in Berlin"
QUELLE_KURZ = "Gutachterausschuss Berlin, Marktbericht 2025/26"
UMRECHNUNG_WF_WGF = 0.81  # S. 49

BAUJAHRSGRUPPEN = [
    ("bis1919", None, 1919, "bis 1919"),
    ("1920-1948", 1920, 1948, "1920 bis 1948"),
    ("1949-1970", 1949, 1970, "1949 bis 1970"),
    ("1971-1990", 1971, 1990, "1971 bis 1990"),
    ("1991-2021", 1991, 2021, "1991 bis 2021"),
    ("ab2022", 2022, None, "ab 2022"),
]

# S. 52/53
FREISTEHEND = {
    "bis1919":   {"em": (5, 666, 1130, 807, 192, 419, 283, 2360, 4025, 3059),
                  "gut": (6, 669, 1232, 924, 104, 339, 214, 3990, 18889, 6934),
                  "ges": (10, 666, 1130, 835, 104, 339, 228, 2360, 5560, 3801)},
    "1920-1948": {"em": (209, 450, 962, 691, 92, 224, 154, 1688, 4744, 3175),
                  "gut": (48, 475, 1140, 806, 87, 334, 206, 2500, 7356, 4583),
                  "ges": (260, 439, 996, 700, 84, 250, 160, 1716, 5099, 3318)},
    "1949-1970": {"em": (123, 438, 947, 676, 78, 210, 139, 1852, 5256, 3486),
                  "gut": (28, 542, 1278, 903, 84, 284, 181, 2256, 6646, 4465),
                  "ges": (149, 438, 989, 700, 75, 227, 143, 1772, 5618, 3664)},
    "1971-1990": {"em": (152, 400, 852, 590, 93, 246, 165, 2262, 4371, 3279),
                  "gut": (23, 400, 1075, 684, 83, 258, 173, 2475, 5238, 3790),
                  "ges": (174, 400, 874, 594, 93, 250, 166, 2183, 4602, 3351)},
    "1991-2021": {"em": (172, 400, 836, 569, 109, 222, 165, 3030, 5195, 4085),
                  "gut": (14, 427, 888, 573, 123, 249, 174, 2794, 5000, 4026),
                  "ges": (184, 400, 842, 572, 109, 226, 164, 3030, 5195, 4094)},
    "ab2022":    {"em": (10, 401, 798, 523, 156, 208, 192, 2089, 4513, 3647),
                  "gut": None,
                  "ges": (11, 401, 798, 514, 142, 208, 187, 2089, 4718, 3754)},
}

# S. 54/55
DOPPELHAUS = {
    "bis1919":   {"em": (11, 295, 573, 428, 97, 331, 204, 1360, 4033, 2526), "gut": None,
                  "ges": (10, 295, 573, 428, 97, 239, 180, 1360, 4536, 2727)},
    "1920-1948": {"em": (51, 358, 658, 516, 88, 160, 120, 2151, 5078, 3628),
                  "gut": (6, 451, 638, 547, 104, 398, 218, 3846, 5952, 4614),
                  "ges": (59, 358, 658, 519, 73, 180, 124, 2265, 5078, 3711)},
    "1949-1970": {"em": (24, 291, 599, 425, 97, 154, 126, 1984, 4710, 3304),
                  "gut": (7, 215, 500, 399, 116, 365, 197, 3017, 10366, 5424),
                  "ges": (31, 291, 535, 426, 78, 185, 126, 1622, 5455, 3444)},
    "1971-1990": {"em": (45, 226, 431, 323, 94, 162, 124, 2410, 4468, 3523),
                  "gut": (9, 289, 590, 428, 107, 155, 128, 2392, 5038, 3703),
                  "ges": (54, 226, 465, 335, 94, 162, 124, 2205, 4468, 3448)},
    "1991-2021": {"em": (38, 236, 470, 345, 119, 182, 150, 2685, 5000, 3825),
                  "gut": (5, 321, 500, 379, 119, 220, 174, 3931, 8678, 6060),
                  "ges": (44, 240, 470, 348, 119, 186, 153, 2685, 5177, 3901)},
    "ab2022":    {"em": (12, 207, 467, 312, 84, 189, 144, 3163, 6417, 4393), "gut": None,
                  "ges": (12, 207, 467, 312, 84, 189, 144, 3163, 6417, 4393)},
}

# S. 56/57
REIHENHAUS = {
    "bis1919":   {"em": None, "gut": None, "ges": None},
    "1920-1948": {"em": (45, 129, 413, 253, 79, 150, 114, 1869, 5725, 3736),
                  "gut": (11, 170, 552, 288, 104, 180, 147, 4819, 6571, 5959),
                  "ges": (54, 129, 413, 251, 79, 165, 118, 2137, 6507, 4293)},
    "1949-1970": {"em": (66, 129, 436, 259, 92, 146, 114, 2232, 4543, 3308),
                  "gut": (10, 231, 567, 362, 102, 143, 117, 3025, 5487, 4164),
                  "ges": (76, 129, 449, 268, 92, 146, 115, 2232, 4554, 3354)},
    "1971-1990": {"em": (33, 181, 399, 286, 102, 183, 132, 2406, 4095, 3260),
                  "gut": (9, 200, 659, 317, 113, 177, 144, 2277, 5254, 3796),
                  "ges": (40, 181, 399, 284, 102, 179, 132, 2277, 4194, 3246)},
    "1991-2021": {"em": (60, 130, 381, 243, 123, 198, 159, 2583, 4801, 3581), "gut": None,
                  "ges": (61, 130, 381, 245, 123, 198, 160, 2583, 4801, 3581)},
    "ab2022":    {"em": (10, 222, 235, 227, 125, 240, 211, 3313, 4166, 3742), "gut": None,
                  "ges": (10, 222, 235, 227, 125, 240, 211, 3313, 4166, 3742)},
}

HAUSTYPEN = {
    "freistehend": {"name": "Freistehendes Ein-/Zweifamilienhaus", "plural": "freistehende Ein- und Zweifamilienhäuser",
                    "titel": "Freistehende Ein- und Zweifamilienhäuser", "dativ": "freistehenden Ein- und Zweifamilienhäuser", "kurz": "freistehend",
                    "tabelle": FREISTEHEND, "seiten": "S. 52–53", "mittel_kaufpreis": 670000,
                    "typische": {"vor1949": (400000, 850000), "1949-1989": (430000, 700000), "ab1990": (590000, 930000)},
                    "typ_seite": "S. 52"},
    "doppelhaus": {"name": "Doppelhaushälfte", "plural": "Doppelhaushälften",
                   "titel": "Doppelhaushälften", "dativ": "Doppelhaushälften", "kurz": "Doppelhaushälfte",
                   "tabelle": DOPPELHAUS, "seiten": "S. 54–55", "mittel_kaufpreis": 551000,
                   "typische": {"vor1949": (370000, 830000), "1949-1989": (350000, 610000), "ab1990": (475000, 780000)},
                   "typ_seite": "S. 54"},
    "reihenhaus": {"name": "Reihenhaus", "plural": "Reihenhäuser",
                   "titel": "Reihenhäuser", "dativ": "Reihenhäuser", "kurz": "Reihenhaus",
                   "tabelle": REIHENHAUS, "seiten": "S. 56–57", "mittel_kaufpreis": 542000,
                   "typische": {"vor1949": (375000, 965000), "1949-1989": (325000, 530000), "ab1990": (455000, 710000)},
                   "typ_seite": "S. 56"},
}

# S. 50, €/m² WOHNFLÄCHE, Ein- und Zweifamilienhäuser 2025: (anzahl, von, bis, mittel, mittel_2024)
ALTBEZIRK_HAUS = {
    "Wedding": (3, 3418, 6098, 5016, 4544), "Weißensee": (44, 2870, 6098, 4497, 4287),
    "Pankow": (53, 2700, 6520, 4723, 4871), "Charlottenburg": (16, 4689, 8841, 6273, 6838),
    "Wilmersdorf": (13, 5983, 10583, 8073, 8789), "Grunewald": (8, 4446, 20326, 9650, 12120),
    "Schmargendorf": (6, 6098, 8826, 7543, 7901), "Spandau": (169, 2413, 5956, 4133, 3994),
    "Steglitz": (87, 3078, 7104, 5037, 5313), "Zehlendorf": (54, 4129, 9417, 6487, 5551),
    "Dahlem": (7, 5302, 15635, 9120, 8645), "Tempelhof": (104, 2841, 5543, 4224, 4188),
    "Neukölln": (187, 2683, 5768, 4223, 3934), "Treptow": (74, 2977, 5333, 4253, 4317),
    "Köpenick": (44, 2856, 6002, 4496, 4314), "Marzahn": (67, 2956, 6137, 4312, 4101),
    "Hellersdorf": (113, 2790, 6017, 4461, 4042), "Lichtenberg": (28, 2924, 6695, 5062, 5380),
    "Hohenschönhausen": (35, 2623, 6554, 4659, 4323), "Reinickendorf": (226, 2689, 5861, 4182, 4189),
}
BERLIN_HAUS = (1321, 2533, 6307, 4366, 4336)


def baujahrsgruppe(baujahr):
    for key, von, bis, label in BAUJAHRSGRUPPEN:
        if (von is None or baujahr >= von) and (bis is None or baujahr <= bis):
            return key, label
    raise ValueError(baujahr)


def typische_spanne(typ, baujahr):
    t = HAUSTYPEN[typ]["typische"]
    if baujahr < 1949:
        return t["vor1949"], "vor 1949"
    if baujahr <= 1989:
        return t["1949-1989"], "1949 bis 1989"
    return t["ab1990"], "ab 1990"


# ================================================================ Eigentumswohnungen
# Alle Werte 2025, €/m² WOHNFLÄCHE (ohne Keller/Hobbyräume), Preis inkl. Grundstücksanteil.
# Tupel: (anzahl, von, bis, mittel). von/bis None = Bericht nennt nur das gewichtete Mittel (Zeile „Gesamt“).

# Bereiche des Stadtgebiets nach Abb. 14 (S. 23), ganze Ortsteile
REGION = {}
for _r, _ots in {
    "City": ["Mitte", "Moabit", "Hansaviertel", "Tiergarten", "Prenzlauer Berg", "Friedrichshain", "Kreuzberg",
             "Charlottenburg", "Halensee", "Wilmersdorf", "Schöneberg", "Friedenau", "Tempelhof", "Neukölln"],
    "Nord": ["Wedding", "Gesundbrunnen", "Charlottenburg-Nord", "Reinickendorf", "Tegel", "Konradshöhe", "Heiligensee",
             "Frohnau", "Hermsdorf", "Waidmannslust", "Lübars", "Wittenau", "Märkisches Viertel", "Borsigwalde",
             "Pankow", "Blankenfelde", "Buch", "Französisch Buchholz", "Niederschönhausen", "Rosenthal", "Wilhelmsruh",
             "Weißensee", "Blankenburg", "Heinersdorf", "Karow", "Stadtrandsiedlung Malchow"],
    "Ost": ["Malchow", "Wartenberg", "Falkenberg", "Neu-Hohenschönhausen", "Alt-Hohenschönhausen", "Fennpfuhl",
            "Lichtenberg", "Rummelsburg", "Friedrichsfelde", "Karlshorst", "Marzahn", "Biesdorf", "Kaulsdorf",
            "Mahlsdorf", "Hellersdorf"],
    "Südost": ["Alt-Treptow", "Plänterwald", "Baumschulenweg", "Johannisthal", "Niederschöneweide", "Altglienicke",
               "Adlershof", "Bohnsdorf", "Oberschöneweide", "Köpenick", "Friedrichshagen", "Rahnsdorf", "Grünau",
               "Müggelheim", "Schmöckwitz", "Britz", "Buckow", "Rudow", "Gropiusstadt", "Mariendorf", "Marienfelde",
               "Lichtenrade"],
    "Südwest": ["Westend", "Grunewald", "Schmargendorf", "Steglitz", "Lichterfelde", "Lankwitz", "Zehlendorf",
                "Dahlem", "Nikolassee", "Wannsee", "Schlachtensee"],
    "West": ["Spandau", "Haselhorst", "Siemensstadt", "Staaken", "Gatow", "Kladow", "Hakenfelde",
             "Falkenhagener Feld", "Wilhelmstadt"],
}.items():
    for _o in _ots:
        REGION[_o] = _r
REGION_SEITE = "Abb. 14, S. 23"

# S. 59 und S. 61
WOHNUNG_BERLIN_MITTEL = 5511          # Ø aller Verkäufe 2025 €/m² WF (S. 59)
WOHNUNG_MITTLERE_FLAECHE = 70.92      # m² (S. 59)
# S. 61, Altbezirk bzw. Ortsteil: (anzahl, von, bis, mittel, mittel_2024), nach Ausreißerbereinigung 10 %
ALTBEZIRK_WOHNUNG = {
    "Mitte": (779, 3501, 15914, 9374, 7070), "Tiergarten": (301, 3097, 8477, 5486, 4906),
    "Wedding": (307, 2546, 6078, 4197, 4104), "Friedrichshain": (832, 3844, 8060, 5887, 5957),
    "Kreuzberg": (458, 3160, 8212, 5647, 5544), "Prenzlauer Berg": (663, 3911, 8656, 6300, 6161),
    "Weißensee": (162, 3139, 7629, 5563, 5531), "Pankow": (540, 2751, 7673, 5194, 4415),
    "Charlottenburg": (936, 3019, 7583, 5201, 5236), "Wilmersdorf": (761, 3251, 8009, 5547, 5440),
    "Grunewald": (61, 4005, 8560, 6111, 5957), "Schmargendorf": (106, 3166, 7558, 5183, 4877),
    "Spandau": (456, 1981, 4579, 3235, 3291), "Steglitz": (712, 2435, 6428, 4390, 4381),
    "Zehlendorf": (271, 2833, 6892, 4768, 4638), "Dahlem": (57, 4400, 8340, 6427, 6689),
    "Schöneberg": (677, 3253, 7566, 5421, 5238), "Tempelhof": (495, 2474, 5707, 4011, 3810),
    "Neukölln": (500, 2200, 6776, 4425, 4301), "Treptow": (320, 2220, 6184, 4066, 4441),
    "Köpenick": (711, 2158, 11841, 7134, 4658), "Marzahn": (45, 2336, 4500, 3372, 4222),
    "Hellersdorf": (56, 1735, 5354, 3356, 3320), "Lichtenberg": (311, 2985, 6925, 4990, 4798),
    "Rummelsburg": (41, 2948, 7789, 5538, 6823), "Hohenschönhausen": (104, 2227, 5059, 3494, 3404),
    "Reinickendorf": (539, 2262, 5528, 3755, 3637),
}
BERLIN_WOHNUNG = (11110, 2347, 7999, 5017, 4796)
ALTBEZIRK_WOHNUNG_HINWEIS = {
    "Köpenick": "Im Altbezirk Köpenick wurden 2025 viele Mikroapartments über 10.000 €/m² verkauft, ohne sie liegt das Mittel bei 5.321 €/m² (S. 61).",
}

# 5.5.2.1 Weiterverkäufe von Wohnungen, die schon als Eigentumswohnung gebaut wurden (S. 64–66).
# Bezugsfrei und vermietet gemischt, 2025 rd. 77 % bezugsfrei. Spalten em = einfach+mittel, gut = gut+sehr gut.
_G = None
WE_WEITERVERKAUF = {
    "1949-1970": {"seiten": "S. 64–65",
                  "City": {"em": (19, 3335, 6562, 5087), "gut": (13, 4832, 6275, 5435)},
                  "Nord": {"em": (41, 2726, 4596, 3695), "gut": (6, 2953, 6031, 4497)},
                  "Ost": {"em": None, "gut": None},
                  "Südost": {"em": (41, 2789, 4550, 3712), "gut": None},
                  "Südwest": {"em": (40, 2633, 5078, 3774), "gut": (66, 3333, 5888, 4623)},
                  "West": {"em": (40, 2430, 4169, 3396), "gut": None},
                  "Gesamt": {"em": (181, _G, _G, 3796), "gut": (85, _G, _G, 4738)}},
    "1971-1990": {"seiten": "S. 65",
                  "City": {"em": (16, 3529, 6425, 4779), "gut": (16, 4620, 6726, 5540)},
                  "Nord": {"em": (21, 2937, 4533, 3723), "gut": (9, 2818, 4574, 3735)},
                  "Ost": {"em": None, "gut": None},
                  "Südost": {"em": (46, 2474, 4233, 3355), "gut": None},
                  "Südwest": {"em": (38, 2690, 5083, 3908), "gut": (76, 3034, 6538, 4806)},
                  "West": {"em": (17, 2802, 4079, 3497), "gut": None},
                  "Gesamt": {"em": (138, _G, _G, 3746), "gut": (102, _G, _G, 4819)}},
    "ab1991": {"seiten": "S. 66",
               "City": {"em": (237, 5108, 9633, 7507), "gut": (608, 4461, 16604, 10531)},
               "Nord": {"em": (182, 2140, 6753, 4283), "gut": (15, 3994, 7163, 5572)},
               "Ost": {"em": (92, 2670, 5653, 4197), "gut": (6, 2151, 4975, 3983)},
               "Südost": {"em": (202, 3026, 5915, 4467), "gut": (20, 3898, 6437, 5254)},
               "Südwest": {"em": (49, 3667, 6650, 5108), "gut": (67, 4042, 8775, 6303)},
               "West": {"em": (28, 2478, 5207, 3648), "gut": None},
               "Gesamt": {"em": (790, _G, _G, 5316), "gut": (716, _G, _G, 9829)}},
}
WE_WEITERVERKAUF_BEZUGSFREI_ANTEIL = 0.77  # S. 64
WE_WEITERVERKAUF_MITTEL_KAUFPREIS = 451932  # S. 64

# 5.5.3.1 Umgewandelte frühere Mietwohnungen, Altbau nach Bereich (S. 67–68): v = vermietet, b = bezugsfrei
UMG_ALTBAU = {
    "bis1919": {"seiten": "S. 67", "label": "bis 1919",
                "City": {"v": (669, 2844, 5788, 4270), "b": (1726, 4346, 7920, 6082)},
                "Nord": {"v": (94, 2173, 4682, 3370), "b": (186, 3500, 5890, 4645)},
                "Ost": {"v": (20, 2568, 4418, 3414), "b": (42, 3797, 5691, 4713)},
                "Südost": {"v": (51, 2123, 4364, 3114), "b": (60, 3202, 6129, 4745)},
                "Südwest": {"v": (53, 1957, 5245, 3478), "b": (133, 3800, 7478, 5650)},
                "West": {"v": (17, 1432, 3790, 2742), "b": (30, 2371, 4552, 3407)},
                "Gesamt": {"v": (904, _G, _G, 4017), "b": (2177, _G, _G, 5833)}},
    "1920-1948": {"seiten": "S. 68", "label": "1920 bis 1948",
                  "City": {"v": (101, 2244, 4862, 3446), "b": (182, 3890, 6943, 5382)},
                  "Nord": {"v": (70, 2146, 3797, 2940), "b": (118, 2928, 5261, 3978)},
                  "Ost": {"v": (12, 2706, 4164, 3457), "b": (32, 3921, 5429, 4648)},
                  "Südost": {"v": (64, 2208, 3583, 2844), "b": (59, 3119, 4629, 3940)},
                  "Südwest": {"v": (66, 2048, 4629, 3251), "b": (131, 3849, 6181, 5007)},
                  "West": {"v": (24, 1797, 3494, 2674), "b": (24, 3079, 4309, 3665)},
                  "Gesamt": {"v": (337, _G, _G, 3134), "b": (546, _G, _G, 4714)}},
}
UMG_MITTEL_KAUFPREIS = 344145  # S. 67

# Umgewandelt ab 1949, freifinanziert, sozialer Wohnungsbau: Gebiet City/restl × Wohnlage × v/b (S. 68–71)
UMG_NEU = {
    "1949-1970": {"seiten": "S. 68–69",
                  "City": {"einfach": {"v": (7, 2252, 4726, 3500), "b": (7, 3691, 6448, 5153)},
                           "mittel": {"v": (34, 2744, 5232, 4031), "b": (50, 4200, 6842, 5548)},
                           "gut": {"v": (38, 2633, 5865, 3983), "b": (96, 4792, 6964, 5907)}},
                  "restl": {"einfach": {"v": (7, 1935, 3018, 2762), "b": (17, 2938, 4023, 3436)},
                            "mittel": {"v": (22, 2826, 4107, 3337), "b": (37, 3120, 5531, 4324)},
                            "gut": {"v": (10, 2679, 5681, 4166), "b": (21, 3124, 6170, 4662)}},
                  "Gesamt": {"v": (118, _G, _G, 3791), "b": (228, _G, _G, 5249)}},
    "1971-1990": {"seiten": "S. 69",
                  "City": {"einfach": {"v": (3, 3464, 6119, 4579), "b": (14, 3333, 6852, 5013)},
                           "mittel": {"v": (9, 2473, 6464, 4189), "b": (32, 4375, 7182, 5855)},
                           "gut": {"v": (5, 2838, 5173, 4270), "b": (11, 4905, 6722, 5523)}},
                  "restl": {"einfach": {"v": (10, 2543, 3801, 3055), "b": (25, 2753, 4674, 3660)},
                            "mittel": {"v": (7, 2451, 4082, 3219), "b": (39, 2596, 4858, 3581)},
                            "gut": {"v": (32, 901, 4186, 2430), "b": (43, 3582, 5828, 4692)}},
                  "Gesamt": {"v": (66, _G, _G, 3085), "b": (164, _G, _G, 4581)}},
    "ab1991": {"seiten": "S. 70",
               "City": {"einfach": {"v": None, "b": None},
                        "mittel": {"v": (4, 4126, 6712, 5431), "b": (8, 4765, 7600, 5757)},
                        "gut": {"v": (7, 3516, 6809, 4829), "b": (15, 5802, 8696, 7357)}},
               "restl": {"einfach": {"v": (4, 2042, 3016, 2454), "b": (8, 3584, 4404, 4016)},
                         "mittel": {"v": (11, 2651, 4828, 3857), "b": (27, 3255, 4995, 4147)},
                         "gut": {"v": (6, 1518, 9111, 3818), "b": (8, 2718, 9621, 5855)}},
               "Gesamt": {"v": (33, _G, _G, 4118), "b": (68, _G, _G, 5263)}},
    "sozial": {"seiten": "S. 70–71",
               "City": {"einfach": {"v": (12, 1858, 4861, 3450), "b": (32, 3131, 6737, 4930)},
                        "mittel": {"v": (38, 2513, 5239, 3788), "b": (120, 3952, 6276, 5058)},
                        "gut": {"v": (49, 2295, 5643, 3820), "b": (137, 4429, 6831, 5620)}},
               "restl": {"einfach": {"v": (77, 1895, 3502, 2631), "b": (248, 2883, 4508, 3674)},
                         "mittel": {"v": (59, 1775, 3832, 2762), "b": (119, 2742, 4790, 3764)},
                         "gut": {"v": (23, 2459, 5474, 3935), "b": (58, 3493, 5701, 4476)}},
               "Gesamt": {"v": (258, _G, _G, 3212), "b": (714, _G, _G, 4416)}},
}
# Plattenbauten 1960–1990 im östlichen Stadtgebiet (S. 71), nur einfache und mittlere Wohnlage
PLATTENBAU = {"einfach": {"v": (18, 2174, 3438, 2840), "b": (49, 2630, 3904, 3262)},
              "mittel": {"v": (35, 2457, 4144, 3212), "b": (100, 2740, 5873, 4057)},
              "Gesamt": {"v": (53, _G, _G, 3086), "b": (149, _G, _G, 3796)}}
# Ausgebaute Dachgeschosse, Weiterverkäufe (S. 72), überwiegend bezugsfrei
DACHGESCHOSS = {"City": (141, 4287, 9516, 6777), "restl": (81, 2503, 5998, 4099)}

WOHNUNGSARTEN = {
    "eigentum": "als Eigentumswohnung gebaut",
    "umgewandelt": "umgewandelte frühere Mietwohnung",
    "sozial": "umgewandelt, früher sozialer Wohnungsbau",
    "plattenbau": "Plattenbau (komplexer Wohnungsbau 1960–1990)",
    "dachgeschoss": "ausgebautes Dachgeschoss",
}


def _ok(z, mind=5):
    return z is not None and z[0] >= mind


def wohnung_segment(region, baujahr, wol, art, vermietet):
    """Wählt die amtliche Vergleichsgruppe für eine Eigentumswohnung.

    Liefert dict(seg, titel, seiten, gemischt, hinweis, alternativ=[(kurz, lang, seg), ...]).
    gemischt=True heißt, die Gruppe trennt nicht nach vermietet/bezugsfrei (Zu- oder Abschlag nötig).
    """
    wl = {"sehr gut": "gut"}.get(wol, wol) or "mittel"
    vb = "v" if vermietet else "b"
    vb_txt = "vermietet" if vermietet else "bezugsfrei"
    vb_anders = "b" if vermietet else "v"
    vb_anders_txt = "bezugsfrei" if vermietet else "vermietet"
    city = "City" if region == "City" else "restl"
    city_txt = "City (innerhalb S-Bahn-Ring)" if region == "City" else "übriges Stadtgebiet"
    hinweis, alt = None, []
    adj = {"einfach": "einfache", "mittel": "mittlere", "gut": "gute"}

    if art == "dachgeschoss":
        seg = DACHGESCHOSS[city]
        return dict(seg=seg, titel=f"Ausgebaute Dachgeschosse, Weiterverkäufe, {city_txt}", seiten="S. 72",
                    gemischt=False, hinweis="Überwiegend bezugsfrei verkauft, alle Baujahre.",
                    alternativ=[(f"Dachgeschosse, {'übrige Stadt' if city == 'City' else 'City'}",
                                 f"Ausgebaute Dachgeschosse, Weiterverkäufe, {'übriges Stadtgebiet' if city == 'City' else 'City (innerhalb S-Bahn-Ring)'}",
                                 DACHGESCHOSS["restl" if city == "City" else "City"])], bj_label="alle Baujahre")
    if baujahr <= 1948:
        k = "bis1919" if baujahr <= 1919 else "1920-1948"
        t = UMG_ALTBAU[k]
        seg = t[region][vb]
        bereich = f"Bereich {region}"
        if not _ok(seg):
            seg, hinweis, bereich = t["Gesamt"][vb], "Zu wenige Kauffälle im Bereich, daher ganz Berlin.", "ganz Berlin"
        alt = [(f"Gleiche Gruppe, {vb_anders_txt}", f"Altbauwohnungen Baujahr {t['label']}, Bereich {region}, {vb_anders_txt}",
                t[region][vb_anders])]
        return dict(seg=seg, titel=f"Altbauwohnungen Baujahr {t['label']}, {bereich}, {vb_txt}",
                    seiten=t["seiten"], gemischt=False, hinweis=hinweis, alternativ=alt, bj_label=t["label"])
    if art == "plattenbau":
        w = wl if wl in ("einfach", "mittel") else "mittel"
        seg = PLATTENBAU[w][vb]
        if not _ok(seg):
            seg, hinweis = PLATTENBAU["Gesamt"][vb], "Zu wenige Kauffälle in der Wohnlage, daher alle Lagen."
            w = "alle"
        lage_txt = "alle Wohnlagen" if w == "alle" else f"{adj[w]} Wohnlage"
        return dict(seg=seg, titel=f"Plattenbauwohnungen 1960–1990, {lage_txt}, {vb_txt}", seiten="S. 71",
                    gemischt=False, hinweis=hinweis, alternativ=[(f"Gleiche Gruppe, {vb_anders_txt}", f"Plattenbauwohnungen 1960–1990, {lage_txt}, {vb_anders_txt}",
                                                                    PLATTENBAU.get(w, {}).get(vb_anders))],
                    bj_label="1960 bis 1990")
    bj = "1949-1970" if baujahr <= 1970 else "1971-1990" if baujahr <= 1990 else "ab1991"
    bj_label = {"1949-1970": "1949 bis 1970", "1971-1990": "1971 bis 1990", "ab1991": "ab 1991"}[bj]
    if art in ("umgewandelt", "sozial"):
        t = UMG_NEU["sozial" if art == "sozial" else bj]
        seg = t[city][wl][vb]
        ort_txt = f"{city_txt}, {adj[wl]} Wohnlage"
        if not _ok(seg):
            seg, hinweis = t["Gesamt"][vb], "Zu wenige Kauffälle in Gebiet und Wohnlage, daher ganz Berlin."
            ort_txt = "ganz Berlin, alle Wohnlagen"
        art_txt = "frühere Sozialwohnungen" if art == "sozial" else f"umgewandelte Mietwohnungen Baujahr {bj_label}"
        alt = [(f"Gleiche Gruppe, {vb_anders_txt}", f"Gleiche Gruppe ({city_txt}, {adj[wl]} Wohnlage), {vb_anders_txt}",
                t[city][wl][vb_anders])]
        return dict(seg=seg, titel=f"{art_txt[0].upper() + art_txt[1:]}, {ort_txt}, {vb_txt}",
                    seiten=t["seiten"], gemischt=False, hinweis=hinweis, alternativ=alt,
                    bj_label="ab 1950" if art == "sozial" else bj_label)
    # Standard: als Eigentumswohnung gebaut, Weiterverkauf
    t = WE_WEITERVERKAUF[bj]
    lk = "gut" if wl == "gut" else "em"
    lk_txt = {"gut": "gute Wohnlage", "em": "einfache/mittlere Wohnlage"}[lk]
    seg = t[region][lk]
    bereich = f"Bereich {region}"
    if not _ok(seg):
        anders = "em" if lk == "gut" else "gut"
        if _ok(t[region][anders]):
            seg = t[region][anders]
            hinweis = f"Zu wenige Kauffälle in {lk_txt}, daher die andere Lageklasse im Bereich {region}."
            lk_txt = {"gut": "gute Wohnlage", "em": "einfache/mittlere Wohnlage"}[anders]
        else:
            seg = t["Gesamt"][lk]
            hinweis = f"Im Bereich {region} zu wenige Kauffälle dieser Art, daher ganz Berlin."
            bereich = "ganz Berlin"
    anders = "em" if lk == "gut" else "gut"
    anders_txt = "gute Wohnlage" if anders == "gut" else "einfache/mittlere Wohnlage"
    alt = [(f"Gleiches Baujahr, {'gute' if anders == 'gut' else 'einf./mittl.'} Lage",
            f"Eigentumswohnungen Baujahr {bj_label}, Weiterverkäufe, Bereich {region}, {anders_txt}", t[region][anders])]
    return dict(seg=seg, titel=f"Eigentumswohnungen Baujahr {bj_label}, Weiterverkäufe, {bereich}, {lk_txt}",
                seiten=t["seiten"], gemischt=True, hinweis=hinweis, alternativ=alt, bj_label=bj_label)
