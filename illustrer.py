# -*- coding: utf-8 -*-
"""Cherche une photo libre de droit sur Pixabay et l'installe dans le site.

    python illustrer.py "fissure facade maison"
        montre les candidats, sans rien telecharger

    python illustrer.py "cracked wall facade" --nom fissures-var --choix 2
        installe le candidat 2 sous site/assets/img/fissures-var.webp

Options utiles :
    --ancrage centre|gauche|droite|haut|bas   ou recadrer (defaut : centre)
    --largeur 1280 --hauteur 720              format vise
    --verticales                              cherche aussi les photos hautes

Pourquoi deux temps, et non une seule commande qui prend la premiere photo :
une illustration mal choisie se remarque plus qu'une absence d'illustration.
Les candidats portent leurs mots-cles, ce qui permet de choisir sur autre
chose que le hasard du classement.

POURQUOI PIXABAY
    Pexels a suspendu l'emission de nouvelles cles. Unsplash impose, par ses
    conditions d'API, d'afficher l'image depuis ses propres serveurs et de
    crediter l'auteur a chaque affichage : incompatible avec un site statique
    qui heberge ses images. Pixabay autorise le telechargement sur son
    serveur et n'exige aucune mention sous la photo.

LA CLE
    pixabay.ini a la racine du projet, hors depot :

        [pixabay]
        cle = votre_cle

    Elle s'affiche sur https://pixabay.com/api/docs/ une fois connecte.

LA LICENCE
    Usage commercial autorise, attribution non requise sous la photo. En
    contrepartie de l'API gratuite, Pixabay demande que la provenance soit
    indiquee quelque part : c'est fait dans les mentions legales du site.
    Le script note en plus l'auteur et la page d'origine de chaque photo dans
    site/assets/img/_sources.json — le jour ou une image est contestee, il
    faut pouvoir dire d'ou elle vient.

    Interdits par la licence, a verifier a l'oeil avant d'installer :
    une marque ou un logo reconnaissable, une personne identifiable presentee
    defavorablement, et tout usage trompeur — une photo d'illustration ne
    doit jamais pouvoir passer pour un chantier du cabinet.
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
CONFIG = os.path.join(RACINE, "pixabay.ini")
API = "https://pixabay.com/api/"


def sortie(message=""):
    print(message, flush=True)


def cle_api():
    if not os.path.exists(CONFIG):
        sortie("Fichier pixabay.ini absent a la racine du projet.")
        sortie("Creez-le a partir de pixabay.ini.exemple. La cle s'affiche sur")
        sortie("https://pixabay.com/api/docs/ une fois connecte a Pixabay.")
        sys.exit(1)
    cp = configparser.ConfigParser()
    cp.read(CONFIG, encoding="utf-8")
    try:
        cle = cp.get("pixabay", "cle").strip()
    except Exception:
        cle = ""
    if not cle or cle.startswith("VOTRE"):
        sortie("pixabay.ini ne contient pas de cle utilisable.")
        sys.exit(1)
    return cle


def chercher(requete, cle, verticales=False, combien=15):
    params = {
        "key": cle,
        "q": requete,
        "image_type": "photo",
        "per_page": str(combien),
        "safesearch": "true",
        "lang": "fr",
    }
    if not verticales:
        params["orientation"] = "horizontal"

    adresse = API + "?" + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(adresse, timeout=30) as r:
            donnees = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 400:
            sortie("Pixabay refuse la requete (400) : cle invalide, le plus souvent.")
        elif e.code == 429:
            sortie("Trop de requetes (429). Attendez une minute.")
        else:
            sortie("Pixabay a repondu %s." % e.code)
        sys.exit(1)
    except Exception as erreur:
        sortie("Pixabay injoignable : %s" % erreur)
        sys.exit(1)

    # Une recherche en francais ne donne parfois rien : Pixabay indexe
    # surtout en anglais. On le dit plutot que de rendre une liste vide.
    return donnees.get("hits", []), donnees.get("totalHits", 0)


def montrer(photos, total, requete):
    if not photos:
        sortie("Aucune photo pour « %s »." % requete)
        sortie()
        sortie("Pixabay indexe surtout en anglais : essayez les memes mots")
        sortie("traduits, et plus concrets. « reception de travaux » ne donne")
        sortie("rien ; « construction site handover » donne quelque chose.")
        return
    sortie("%d candidats montres sur %d trouves pour « %s » :" % (len(photos), total, requete))
    sortie()
    for i, p in enumerate(photos, 1):
        sortie("  %2d. %s" % (i, (p.get("tags") or "")[:86]))
        sortie("      %sx%s, %s — %s" % (p["imageWidth"], p["imageHeight"],
                                         p.get("user", "?"), p["pageURL"]))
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
    registre = {}
    if os.path.exists(SOURCES):
        try:
            registre = json.loads(io.open(SOURCES, encoding="utf-8").read())
        except Exception:
            registre = {}
    registre[nom] = {
        "source": "Pixabay",
        "licence": "Licence Pixabay — usage commercial autorise, attribution non requise",
        "auteur": photo.get("user"),
        "page_photo": photo.get("pageURL"),
        "mots_cles": photo.get("tags"),
        "recherche": requete,
    }
    io.open(SOURCES, "w", encoding="utf-8").write(
        json.dumps(registre, ensure_ascii=False, indent=1, sort_keys=True))


def installer(photo, nom, largeur, hauteur, ancrage, requete):
    from PIL import Image

    # largeImageURL fait 1280 px de large au plus avec l'acces standard.
    # Viser plus haut reviendrait a agrandir une image, donc a la flouter.
    adresse = photo.get("largeImageURL") or photo["webformatURL"]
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
        if image.width < largeur:
            sortie("  ATTENTION : la source fait %s px de large, moins que les %s"
                   % (image.width, largeur))
            sortie("  demandes. L'image serait agrandie, donc floue. Choisissez")
            sortie("  une autre photo, ou reduisez --largeur.")
            return 1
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
        sortie("  Choisissez une photo moins chargee en details.")

    noter_source(nom + ".webp", photo, requete)
    sortie("  provenance notee dans site/assets/img/_sources.json")
    sortie()
    sortie('Dans l\'article : "image": "%s.webp",' % nom)
    return 0


def argument(nom, defaut=None):
    if nom in sys.argv:
        i = sys.argv.index(nom)
        if i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return defaut


def main():
    mots = [a for a in sys.argv[1:] if not a.startswith("--")]
    for opt in ("--nom", "--choix", "--ancrage", "--largeur", "--hauteur"):
        v = argument(opt)
        if v in mots:
            mots.remove(v)
    requete = " ".join(mots).strip()

    if not requete:
        sortie(__doc__.strip())
        return 1

    photos, total = chercher(requete, cle_api(), verticales="--verticales" in sys.argv)

    choix = argument("--choix")
    nom = argument("--nom")

    if not choix:
        montrer(photos, total, requete)
        return 0

    if not nom:
        sortie("Il manque --nom : sous quel nom enregistrer le fichier ?")
        return 1

    try:
        photo = photos[int(choix) - 1]
    except (ValueError, IndexError):
        sortie("Choix invalide : il y a %d candidats." % len(photos))
        return 1

    return installer(photo, nom.replace(".webp", ""),
                     int(argument("--largeur", 1280)),
                     int(argument("--hauteur", 720)),
                     argument("--ancrage", "centre"),
                     requete)


if __name__ == "__main__":
    sys.exit(main())
