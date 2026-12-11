# -*- coding: utf-8 -*-
"""Génère la carte SVG de la France entière, avec les trois zones.

Troisième carte du site, et la seule qui réponde d'un coup d'œil à la
question « où intervenez-vous ? ». Les deux autres zooment :
`outils-carte.py` descend à la commune sur le 06 et le 83,
`outils-carte-nord.py` s'arrête au département sur l'Île-de-France et l'Oise.

Ici on dessine les 96 départements métropolitains. Ceux qui nous
concernent sont teintés, les autres restent gris : c'est le contraste qui
porte l'information, pas les étiquettes.

Le problème de cette échelle, ce sont les étiquettes. Nice, Cannes et Antibes
tiennent dans dix-sept pixels de viewBox — trois mots posés là se
chevaucheraient. Chaque nom est donc déporté dans le vide (la mer, l'Italie,
la Manche) et relié à son point par un filet. Les décalages sont choisis à la
main, en pixels, dans ETIQUETTES : c'est la seule partie de ce script qu'il
faut reprendre à l'œil si le cadrage change.

    python outils-carte-france.py <chemin-du-departements.geojson>

Écrit `_carte_france.py`, à relire puis à renommer en `carte_france.py`.
"""
import io
import json
import math
import sys

LARGEUR = 1000.0      # largeur utile du trace, avant marges
TOLERANCE = 1.6       # simplification, en unites du viewBox

# Les sept departements des trois zones. Tous les autres restent muets.
# L'Ile-de-France s'arrete a quatre departements depuis le 2026-12-11 :
# le 77, le 78, le 91 et le 94 n'en font plus partie.
ZONES_DEPARTEMENTS = {
    "06": "cote-azur", "83": "cote-azur",
    "75": "ile-de-france", "92": "ile-de-france",
    "93": "ile-de-france", "95": "ile-de-france",
    "60": "oise",
}

# Les points poses sur la carte : lon, lat.
REPERES = [
    ("Nice", "cote-azur", 7.2620, 43.7102),
    ("Antibes", "cote-azur", 7.1251, 43.5804),
    ("Cannes", "cote-azur", 7.0174, 43.5528),
    ("Paris", "ile-de-france", 2.3522, 48.8566),
    ("Beauvais", "oise", 2.0810, 49.4295),
]

# (texte, zone, repere d'ancrage, dx, dy, alignement).
#
# dx/dy sont des pixels de viewBox comptes depuis le point.
#
# Les trois villes azureennes tiennent dans dix-sept pixels : leurs noms
# s'ouvrent en eventail vers la droite, en colonne a x = 940, dans le vide de
# l'Italie. Les dx different parce que les trois points ne sont pas alignes et
# que la colonne, elle, doit l'etre. Les dy restent au-dessus de y = 800 :
# plus bas commence la Corse, et « Cannes » lui tombait dessus.
#
# Au nord, les deux etiquettes partent vers la gauche — alignement « end » —
# pour ne pas retomber sur Paris ni sur les departements teintes.
ETIQUETTES = [
    ("Nice", "cote-azur", "Nice", 82, -89, "start"),
    ("Antibes", "cote-azur", "Antibes", 92, -40, "start"),
    ("Cannes", "cote-azur", "Cannes", 99, 19, "start"),
    ("Île-de-France", "ile-de-france", "Paris", -74, 30, "end"),
    ("Oise", "oise", "Beauvais", -92, -42, "end"),
]

MARGE = 14.0          # autour du trace
MARGE_ETIQUETTES = 8.0  # en plus, pour que les mots ne soient pas rognes


def anneaux_du_feature(geometry):
    """Les contours extérieurs, qu'il y ait un polygone ou plusieurs."""
    if geometry["type"] == "Polygon":
        return [geometry["coordinates"][0]]
    if geometry["type"] == "MultiPolygon":
        return [poly[0] for poly in geometry["coordinates"]]
    return []


def charger(chemin):
    data = json.load(io.open(chemin, encoding="utf-8"))
    sortie = []
    for f in data["features"]:
        p = f["properties"]
        sortie.append({
            "code": p["code"],
            "nom": p["nom"],
            "zone": ZONES_DEPARTEMENTS.get(p["code"], ""),
            "anneaux": anneaux_du_feature(f["geometry"]),
        })
    sortie.sort(key=lambda d: (d["zone"] != "", d["code"]))
    return sortie


def bornes(departements):
    xs, ys = [], []
    for d in departements:
        for a in d["anneaux"]:
            for lon, lat in a:
                xs.append(lon)
                ys.append(lat)
    return min(xs), max(xs), min(ys), max(ys)


def simplifier_anneau(points, tol):
    """Simplifie un contour fermé.

    Douglas-Peucker s'applique à une ligne ouverte : sur un anneau, premier et
    dernier point coïncident, la droite de référence est dégénérée et tous les
    écarts valent zéro. On coupe donc l'anneau en deux arcs.
    """
    if len(points) > 1 and points[0] == points[-1]:
        points = points[:-1]
    if len(points) < 4:
        return points
    milieu = len(points) // 2
    a = simplifier(points[:milieu + 1], tol)
    b = simplifier(points[milieu:], tol)
    return a[:-1] + b[:-1]


def simplifier(points, tol):
    """Douglas-Peucker itératif, sur une ligne ouverte."""
    if len(points) < 3:
        return points
    garde = [False] * len(points)
    garde[0] = garde[-1] = True
    pile = [(0, len(points) - 1)]
    while pile:
        d, f = pile.pop()
        if f <= d + 1:
            continue
        x1, y1 = points[d]
        x2, y2 = points[f]
        dx, dy = x2 - x1, y2 - y1
        norme = math.hypot(dx, dy) or 1e-9
        pire, rang = 0.0, -1
        for i in range(d + 1, f):
            x, y = points[i]
            ecart = abs(dy * x - dx * y + x2 * y1 - y2 * x1) / norme
            if ecart > pire:
                pire, rang = ecart, i
        if pire > tol:
            garde[rang] = True
            pile.append((d, rang))
            pile.append((rang, f))
    return [p for p, g in zip(points, garde) if g]


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)

    departements = charger(sys.argv[1])
    lon_min, lon_max, lat_min, lat_max = bornes(departements)

    lat_moy = math.radians((lat_min + lat_max) / 2)
    k = math.cos(lat_moy)
    echelle = LARGEUR / ((lon_max - lon_min) * k)

    def projeter(lon, lat):
        return (MARGE + (lon - lon_min) * k * echelle,
                MARGE + (lat_max - lat) * echelle)

    traces = []
    for d in departements:
        morceaux = []
        for anneau in d["anneaux"]:
            pts = [projeter(lon, lat) for lon, lat in anneau]
            pts = simplifier_anneau(pts, TOLERANCE)
            if len(pts) < 3:
                continue
            morceaux.append("M" + " ".join("%.1f %.1f" % p for p in pts) + "Z")
        if morceaux:
            traces.append((d["code"], d["nom"], d["zone"], "".join(morceaux)))

    points = dict((nom, projeter(lon, lat)) for nom, _z, lon, lat in REPERES)

    # Le cadre tient compte des etiquettes deportees : sans cela, « Cannes »
    # sortirait a droite et « Ile-de-France » a gauche.
    xs = [MARGE, MARGE + LARGEUR]
    ys = [MARGE, MARGE + (lat_max - lat_min) * echelle]
    etiquettes = []
    for texte, zone, ancre, dx, dy, align in ETIQUETTES:
        ax, ay = points[ancre]
        ex, ey = ax + dx, ay + dy
        etiquettes.append((texte, zone, ancre, ex, ey, align))
        largeur_mot = len(texte) * 15.0   # Montserrat 800, ~26px
        xs += [ex - largeur_mot, ex + largeur_mot]
        ys += [ey - 20, ey + 20]

    x0 = min(xs) - MARGE_ETIQUETTES
    y0 = min(ys) - MARGE_ETIQUETTES
    viewbox = "%.1f %.1f %.1f %.1f" % (
        x0, y0, max(xs) - x0 + MARGE_ETIQUETTES, max(ys) - y0 + MARGE_ETIQUETTES)

    total = sum(len(t[3]) for t in traces)
    teintes = len([t for t in traces if t[2]])
    print("%d departements (%d teintes), %d Ko de trace"
          % (len(traces), teintes, total / 1024))
    print("viewBox %s" % viewbox)

    lignes = ["# -*- coding: utf-8 -*-",
              '"""Trace SVG de la France, avec les trois zones d\'intervention.',
              "",
              "Genere par outils-carte-france.py a partir des contours officiels",
              "(france-geojson, decoupage administratif). Projection equirectangulaire",
              "corrigee par la latitude moyenne, simplification Douglas-Peucker.",
              "",
              "Ne pas editer a la main : relancer le script si les contours changent.",
              '"""',
              "",
              'CARTE_FRANCE_VIEWBOX = "%s"' % viewbox,
              "",
              "# (code, nom, zone, trace) ; zone vide = departement muet.",
              "CARTE_FRANCE_DEPARTEMENTS = ["]
    for code, nom, zone, d in traces:
        lignes.append('    ("%s", "%s", "%s",\n     "%s"),'
                      % (code, nom.replace('"', "'"), zone, d))
    lignes.append("]")

    lignes += ["", "# (nom, zone, x, y) : les points poses sur la carte.",
               "CARTE_FRANCE_REPERES = ["]
    for nom, zone, _lon, _lat in REPERES:
        x, y = points[nom]
        lignes.append('    ("%s", "%s", %.1f, %.1f),' % (nom, zone, x, y))
    lignes.append("]")

    lignes += ["",
               "# (texte, zone, x_point, y_point, x_texte, y_texte, alignement) :",
               "# le filet va du point au texte.",
               "CARTE_FRANCE_ETIQUETTES = ["]
    for texte, zone, ancre, ex, ey, align in etiquettes:
        ax, ay = points[ancre]
        lignes.append('    ("%s", "%s", %.1f, %.1f, %.1f, %.1f, "%s"),'
                      % (texte, zone, ax, ay, ex, ey, align))
    lignes.append("]")

    io.open("_carte_france.py", "w", encoding="utf-8").write("\n".join(lignes) + "\n")
    print("donnees ecrites dans _carte_france.py")


if __name__ == "__main__":
    main()
