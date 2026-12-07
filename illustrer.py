# -*- coding: utf-8 -*-
"""Cherche une photo libre de droit sur Pexels et l'installe dans le site.

    python illustrer.py "fissure facade maison"
        montre les candidats, sans rien telecharger

    python illustrer.py "fissure facade maison" --nom fissures-var --choix 2
        installe le candidat 2 sous site/assets/img/fissures-var.webp

Options utiles :
    --ancrage centre|gauche|droite|haut|bas   ou recadrer (defaut : centre)
    --largeur 1600 --hauteur 900              format vise
    --verticales                              cherche aussi les photos hautes

Pourquoi deux temps, et non une seule commande qui prend la premiere photo :
une illustration mal choisie se remarque plus qu'une absence d'illustration.
Les candidats portent leur description, ce qui permet de choisir sur autre
chose que le hasard du classement.

LA CLE
    pexels.ini a la racine du projet, hors depot :

        [pexels]
        cle = votre_cle

    Elle se cree gratuitement sur https://www.pexels.com/api/

LA LICENCE
    La licence Pexels autorise l'usage commercial et n'exige aucune mention.
    Le script enregistre tout de meme l'auteur, l'adresse d'origine et la
    licence dans site/assets/img/_sources.json : le jour ou une photo est
    contestee, il faut pouvoir dire d'ou elle vient.
"""

import configparser
import io
import json
import os
import sys
import urllib.parse
import urllib.request

RACINE = os.path.dirname(os.path.abspath(__file__))
IMAGES = os.path.join(RACINE, "site", "assets", "img")
SOURCES = os.path.join(IMAGES, "_sources.json")
CONFIG = os.path.join(RACINE, "pexels.ini")
API = "https://api.pexels.com/v1/search"


def sortie(message=""):
    print(message, flush=True)


def cle_api():
    if not os.path.exists(CONFIG):
        sortie("Fichier pexels.ini absent a la racine du projet.")
        sortie("Creez-le a partir de pexels.ini.exemple, avec une cle obtenue")
        sortie("gratuitement sur https://www.pexels.com/api/")
        sys.exit(1)
    cp = configparser.ConfigParser()
    cp.read(CONFIG, encoding="utf-8")
    try:
        cle = cp.get("pexels", "cle").strip()
    except Exception:
        cle = ""
    if not cle:
        sortie("pexels.ini ne contient pas de cle utilisable.")
        sys.exit(1)
    return cle


def chercher(requete, cle, verticales=False, combien=12):
    params = {
        "query": requete,
        "per_page": str(combien),
        "locale": "fr-FR",
    }
    if not verticales:
        params["orientation"] = "landscape"
    adresse = API + "?" + urllib.parse.urlencode(params)
    demande = urllib.request.Request(adresse, headers={"Authorization": cle})
    try:
        with urllib.request.urlopen(demande, timeout=30) as r:
            return json.loads(r.read().decode("utf-8")).get("photos", [])
    except urllib.error.HTTPError as e:
        if e.code == 401:
            sortie("Pexels refuse la cle (401). Verifiez pexels.ini.")
        else:
            sortie("Pexels a repondu %s." % e.code)
        sys.exit(1)
    except Exception as erreur:
        sortie("Pexels injoignable : %s" % erreur)
        sys.exit(1)


def montrer(photos, requete):
    if not photos:
        sortie("Aucune photo pour « %s »." % requete)
        sortie("Essayez des mots plus concrets, et en anglais si besoin :")
        sortie("Pexels indexe surtout en anglais.")
        return
    sortie("%d candidats pour « %s » :" % (len(photos), requete))
    sortie()
    for i, p in enumerate(photos, 1):
        description = (p.get("alt") or "").strip() or "(sans description)"
        sortie("  %2d. %s" % (i, description[:86]))
        sortie("      %sx%s, %s — %s" % (p["width"], p["height"],
                                         p.get("photographer", "?"), p["url"]))
    sortie()
    sortie("Pour en installer un :")
    sortie('  python illustrer.py "%s" --nom <nom-du-fichier> --choix <numero>' % requete)


def recadrer(image, largeur, hauteur, ancrage):
    """Recadre au bon rapport, puis redimensionne. Sans deformer."""
    from PIL import Image

    vise = largeur / float(hauteur)
    actuel = image.width / float(image.height)

    if actuel > vise:                       # trop large : on coupe les cotes
        neuve = int(image.height * vise)
        if ancrage == "gauche":
            x = 0
        elif ancrage == "droite":
            x = image.width - neuve
        else:
            x = (image.width - neuve) // 2
        image = image.crop((x, 0, x + neuve, image.height))
    elif actuel < vise:                     # trop haute : on coupe en hauteur
        neuve = int(image.width / vise)
        if ancrage == "haut":
            y = 0
        elif ancrage == "bas":
            y = image.height - neuve
        else:
            y = (image.height - neuve) // 2
        image = image.crop((0, y, image.width, y + neuve))

    return image.resize((largeur, hauteur), Image.LANCZOS)


def noter_source(nom, photo, requete):
    """Garde la trace de la provenance, meme si la licence ne l'exige pas."""
    registre = {}
    if os.path.exists(SOURCES):
        try:
            registre = json.loads(io.open(SOURCES, encoding="utf-8").read())
        except Exception:
            registre = {}
    registre[nom] = {
        "source": "Pexels",
        "licence": "Licence Pexels — usage commercial autorise, attribution non requise",
        "auteur": photo.get("photographer"),
        "page_auteur": photo.get("photographer_url"),
        "page_photo": photo.get("url"),
        "description": photo.get("alt"),
        "recherche": requete,
    }
    io.open(SOURCES, "w", encoding="utf-8").write(
        json.dumps(registre, ensure_ascii=False, indent=1, sort_keys=True))


def installer(photo, nom, largeur, hauteur, ancrage, requete):
    from PIL import Image

    adresse = photo["src"].get("original") or photo["src"]["large2x"]
    sortie("Telechargement : %s" % adresse)
    demande = urllib.request.Request(adresse, headers={"User-Agent": "BTP-Expertise"})
    with urllib.request.urlopen(demande, timeout=60) as r:
        brut = r.read()

    import tempfile
    with tempfile.NamedTemporaryFile(delete=False, suffix=".img") as f:
        f.write(brut)
        temporaire = f.name

    try:
        image = Image.open(temporaire).convert("RGB")
        sortie("  source  : %sx%s, %.0f Ko" % (image.width, image.height, len(brut) / 1024))
        image = recadrer(image, largeur, hauteur, ancrage)
        destination = os.path.join(IMAGES, nom + ".webp")
        image.save(destination, "WEBP", quality=82, method=6)
    finally:
        os.unlink(temporaire)

    poids = os.path.getsize(destination) / 1024.0
    sortie("  installee : %sx%s, %.0f Ko" % (largeur, hauteur, poids))
    sortie("  fichier   : site/assets/img/%s.webp" % nom)
    if poids > 350:
        sortie("  ATTENTION : au-dela de 350 Ko, la page devient lente.")
        sortie("  Reduisez la largeur, ou choisissez une photo moins chargee.")

    noter_source(nom + ".webp", photo, requete)
    sortie("  provenance notee dans site/assets/img/_sources.json")
    sortie()
    sortie('Dans l\'article : "image": "%s.webp",' % nom)


def argument(nom, defaut=None):
    if nom in sys.argv:
        i = sys.argv.index(nom)
        if i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return defaut


def main():
    mots = [a for a in sys.argv[1:] if not a.startswith("--")]
    # Les valeurs d'option ne sont pas la requete.
    for opt in ("--nom", "--choix", "--ancrage", "--largeur", "--hauteur"):
        v = argument(opt)
        if v in mots:
            mots.remove(v)
    requete = " ".join(mots).strip()

    if not requete:
        sortie(__doc__.strip())
        return 1

    photos = chercher(requete, cle_api(), verticales="--verticales" in sys.argv)

    choix = argument("--choix")
    nom = argument("--nom")

    if not choix:
        montrer(photos, requete)
        return 0

    if not nom:
        sortie("Il manque --nom : sous quel nom enregistrer le fichier ?")
        return 1

    try:
        index = int(choix)
        photo = photos[index - 1]
    except (ValueError, IndexError):
        sortie("Choix invalide : il y a %d candidats." % len(photos))
        return 1

    installer(photo, nom.replace(".webp", ""),
              int(argument("--largeur", 1600)),
              int(argument("--hauteur", 900)),
              argument("--ancrage", "centre"),
              requete)
    return 0


if __name__ == "__main__":
    sys.exit(main())
