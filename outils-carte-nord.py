# -*- coding: utf-8 -*-
"""Génère la carte SVG de l'Île-de-France et de l'Oise.

Pendant de `outils-carte.py`, qui dessine la Côte d'Azur commune par commune.
Ici le tracé s'arrête au département, pour deux raisons : l'Île-de-France et
l'Oise comptent près de 1 950 communes — plus de 600 Ko de tracés — et, à
1 000 px de large, les communes de la petite couronne seraient des confettis
illisibles.

Les deux zones partagent une seule carte parce qu'elles sont limitrophes :
le Val-d'Oise touche l'Oise, et le dessin le montre.

Contours : france-geojson (gregoiredavid), repris du découpage administratif
officiel. Projection équirectangulaire corrigée par la latitude moyenne et
simplification Douglas-Peucker, comme pour l'autre carte.

    python outils-carte-nord.py <chemin-du-departements.geojson>

Écrit `_carte_nord.py`, à relire puis à renommer en `carte_nord.py`.
"""
import io
import json
import math
import sys

LARGEUR = 1000.0      # largeur du viewBox
TOLERANCE = 0.8       # simplification, en unites du viewBox

# Chaque departement, avec la zone a laquelle il appartient : la feuille de
# style teinte l'Oise autrement que l'Ile-de-France.
DEPARTEMENTS = [
    ("75", "Paris", "ile-de-france"),
    ("77", "Seine-et-Marne", "ile-de-france"),
    ("78", "Yvelines", "ile-de-france"),
    ("91", "Essonne", "ile-de-france"),
    ("92", "Hauts-de-Seine", "ile-de-france"),
    ("93", "Seine-Saint-Denis", "ile-de-france"),
    ("94", "Val-de-Marne", "ile-de-france"),
    ("95", "Val-d'Oise", "ile-de-france"),
    ("60", "Oise", "oise"),
]

# Reperes : une poignee seulement, sinon la carte devient illisible.
VILLES = [
    ("Paris", "ile-de-france", 2.3522, 48.8566),
    ("Versailles", "ile-de-france", 2.1301, 48.8014),
    ("Cergy", "ile-de-france", 2.0631, 49.0361),
    ("Meaux", "ile-de-france", 2.8783, 48.9601),
    ("Melun", "ile-de-france", 2.6594, 48.5392),
    ("Évry", "ile-de-france", 2.4290, 48.6238),
    # Creil est volontairement absent : son repère tombe sur celui de Senlis,
    # à quinze kilomètres, et les deux étiquettes se chevauchent.
    ("Beauvais", "oise", 2.0810, 49.4295),
    ("Senlis", "oise", 2.5868, 49.2069),
    ("Compiègne", "oise", 2.8261, 49.4179),
]


def anneaux_du_feature(geometry):
    """Les contours extérieurs, qu'il y ait un polygone ou plusieurs."""
    if geometry["type"] == "Polygon":
        return [geometry["coordinates"][0]]
    if geometry["type"] == "MultiPolygon":
        return [poly[0] for poly in geometry["coordinates"]]
    return []


def charger(chemin):
    data = json.load(io.open(chemin, encoding="utf-8"))
    par_code = {}
    for f in data["features"]:
        par_code[f["properties"]["code"]] = f["geometry"]

    sortie = []
    for code, nom, zone in DEPARTEMENTS:
        if code not in par_code:
            raise SystemExit("departement %s absent du fichier" % code)
        sortie.append({
            "code": code, "nom": nom, "zone": zone,
            "anneaux": anneaux_du_feature(par_code[code]),
        })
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
    l_geo = (lon_max - lon_min) * k
    h_geo = lat_max - lat_min
    echelle = LARGEUR / l_geo
    hauteur = round(h_geo * echelle, 1)

    def projeter(lon, lat):
        return ((lon - lon_min) * k * echelle,
                (lat_max - lat) * echelle)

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

    total = sum(len(t[3]) for t in traces)
    print("%d departements, %d Ko de trace, viewBox 0 0 %d %.0f"
          % (len(traces), total / 1024, LARGEUR, hauteur))

    lignes = ["# -*- coding: utf-8 -*-",
              '"""Trace SVG de l\'Ile-de-France et de l\'Oise.',
              "",
              "Genere par outils-carte-nord.py a partir des contours officiels",
              "(france-geojson, decoupage administratif). Projection equirectangulaire",
              "corrigee par la latitude moyenne, simplification Douglas-Peucker.",
              "",
              "Ne pas editer a la main : relancer le script si les contours changent.",
              '"""',
              "",
              'CARTE_NORD_VIEWBOX = "0 0 %d %.0f"' % (LARGEUR, hauteur),
              "",
              "CARTE_NORD_DEPARTEMENTS = ["]
    for code, nom, zone, d in traces:
        lignes.append('    ("%s", "%s", "%s",\n     "%s"),'
                      % (code, nom.replace('"', "'"), zone, d))
    lignes.append("]")

    lignes += ["", "CARTE_NORD_VILLES = ["]
    for nom, zone, lon, lat in VILLES:
        x, y = projeter(lon, lat)
        lignes.append('    ("%s", "%s", %.1f, %.1f),' % (nom, zone, x, y))
    lignes.append("]")

    io.open("_carte_nord.py", "w", encoding="utf-8").write("\n".join(lignes) + "\n")
    print("donnees ecrites dans _carte_nord.py")


if __name__ == "__main__":
    main()
