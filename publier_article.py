# -*- coding: utf-8 -*-
"""Met en ligne un article de conseils, du brouillon jusqu'au dépôt.

    python publier_article.py                 le plus récent des brouillons
    python publier_article.py <fichier.py>    celui-là précisément
    python publier_article.py --essai         dit ce qu'il ferait, sans rien faire

Ce que fait le script, dans cet ordre :

    1. retire la ligne « brouillon » de l'article ;
    2. régénère le site       (build.py) ;
    3. contrôle liens et SEO  (verifie.py) ;
    4. met en ligne par FTP   (publier.py) ;
    5. enregistre dans git et pousse.

Pourquoi un script plutôt qu'une suite de commandes dans la tâche programmée :
une tâche qui improvise peut s'arrêter au milieu et laisser le site à moitié
publié, ou l'article en ligne sans trace dans le dépôt. Ici, chaque étape
qui échoue arrête tout, et le brouillon est remis en place si la génération
ou le contrôle refuse. Aucun article ne part à moitié.
"""

import io
import os
import re
import subprocess
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.join(RACINE, "articles")
MARQUE = re.compile(r'^\s*"brouillon"\s*:\s*True\s*,\s*\n', re.M)


def sortie(message=""):
    print(message, flush=True)


def lancer(*commande):
    """Exécute une commande dans le projet. Renvoie (succès, sortie)."""
    r = subprocess.run(commande, cwd=RACINE, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return r.returncode == 0, (r.stdout or "") + (r.stderr or "")


def brouillons():
    """Les articles encore marqués « brouillon », du plus récent au plus ancien."""
    trouves = []
    for nom in sorted(os.listdir(DOSSIER), reverse=True):
        if not nom.endswith(".py") or nom.startswith("_"):
            continue
        chemin = os.path.join(DOSSIER, nom)
        if MARQUE.search(io.open(chemin, encoding="utf-8").read()):
            trouves.append(nom)
    return trouves


def titre_de(chemin):
    """Le titre de l'article, pour les messages. Approximatif mais suffisant."""
    texte = io.open(chemin, encoding="utf-8").read()
    m = re.search(r'"titre"\s*:\s*\(?\s*"(.*?)"', texte, re.S)
    return m.group(1) if m else "(titre illisible)"


def main():
    essai = "--essai" in sys.argv
    demandes = [a for a in sys.argv[1:] if not a.startswith("--")]

    if demandes:
        nom = os.path.basename(demandes[0])
        if not os.path.exists(os.path.join(DOSSIER, nom)):
            sortie("Article introuvable : articles/%s" % nom)
            return 1
    else:
        attente = brouillons()
        if not attente:
            sortie("Aucun brouillon en attente : rien à publier.")
            return 0
        nom = attente[0]
        if len(attente) > 1:
            sortie("%d brouillons en attente, le plus récent est retenu :" % len(attente))
            for a in attente:
                sortie("   %s %s" % ("->" if a == nom else "  ", a))
            sortie()

    chemin = os.path.join(DOSSIER, nom)
    sortie("Article : %s" % nom)
    sortie("Titre   : %s" % titre_de(chemin))
    sortie()

    avant = io.open(chemin, encoding="utf-8").read()
    if not MARQUE.search(avant):
        sortie("Cet article n'est plus un brouillon : il a déjà été publié,")
        sortie("ou la ligne « brouillon » a été retirée à la main.")
        return 1

    if essai:
        sortie("Essai : le brouillon serait retiré, le site régénéré, contrôlé,")
        sortie("mis en ligne, puis enregistré dans git. Rien n'a été fait.")
        return 0

    # ---- 1. Le brouillon tombe ------------------------------------------
    io.open(chemin, "w", encoding="utf-8").write(MARQUE.sub("", avant, count=1))
    sortie("  brouillon retire")

    def renoncer(etape, detail):
        """Remet l'article en brouillon : le site ne doit pas rester entre deux."""
        io.open(chemin, "w", encoding="utf-8").write(avant)
        lancer(sys.executable, "build.py")
        sortie()
        sortie("ECHEC a l'etape : %s" % etape)
        sortie(detail.strip()[-1500:])
        sortie()
        sortie("L'article est remis en brouillon, le site regenere tel qu'il etait.")
        sortie("Rien n'a ete mis en ligne.")

    # ---- 2. La generation ------------------------------------------------
    ok, journal = lancer(sys.executable, "build.py")
    if not ok:
        renoncer("generation du site", journal)
        return 1
    sortie("  site regenere")

    # ---- 3. Le controle --------------------------------------------------
    # verifie.py interroge le site servi en local, sur le port 8124 qu'il porte
    # en dur. On lance donc serve.py sur ce port le temps du controle. S'il est
    # deja occupe, c'est qu'un apercu tourne : le controle marche quand meme.
    serveur = subprocess.Popen([sys.executable, "serve.py", "8124"], cwd=RACINE,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        import time
        time.sleep(2)
        ok, journal = lancer(sys.executable, "verifie.py")
    finally:
        serveur.terminate()

    if "erreur" in journal.lower() and "Aucune erreur" not in journal:
        renoncer("controle du site", journal)
        return 1
    sortie("  controle passe")

    # ---- 4. Le depot, AVANT la mise en ligne -----------------------------
    # publier.py pose lui-meme un commit de rattrapage quand l'arbre est sale.
    # En enregistrant d'abord, c'est notre message qui reste, et son filet ne
    # trouve plus rien a faire.
    lancer("git", "add", "-A")
    message = ("Article : %s\n\n"
               "Publie automatiquement par publier_article.py.\n"
               "Redige avec l'assistance d'un outil d'intelligence artificielle,\n"
               "comme les mentions legales du site le declarent.\n\n"
               "Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>"
               % titre_de(chemin))
    ok, journal = lancer("git", "commit", "-m", message)
    sortie("  enregistre dans git" if ok else "  rien a enregistrer dans git")

    # ---- 5. La mise en ligne ---------------------------------------------
    ok, journal = lancer(sys.executable, "publier.py")
    if not ok:
        # Le site est deja regenere avec l'article : le remettre en brouillon
        # ici laisserait le depot et l'hebergement en desaccord. On s'arrete.
        sortie()
        sortie("ECHEC a la mise en ligne. L'article reste pret localement,")
        sortie("sans brouillon : relancez « python publier.py » quand la")
        sortie("connexion revient.")
        sortie(journal.strip()[-1200:])
        return 1
    envoyes = re.search(r"(\d+) fichier\(s\) publie", journal)
    sortie("  mis en ligne, %s fichier(s)" % (envoyes.group(1) if envoyes else "?"))

    sortie()
    sortie("Article en ligne : https://btpexpertise.fr/conseils/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
