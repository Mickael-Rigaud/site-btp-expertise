# -*- coding: utf-8 -*-
"""Dit si la tâche programmée doit publier un article aujourd'hui.

    python planifier.py

Le site publie **deux articles par mois**, mais jamais aux mêmes dates d'un
mois sur l'autre. La tâche se réveille donc quatre fois par mois — les 4, 11,
19 et 26 — et ce script tire au sort lesquels de ces réveils aboutissent à une
publication, de façon à ce qu'il y en ait exactement deux à la fin du mois.

Le tirage est pondéré : à chaque réveil, la probabilité de publier vaut
« articles restants / occasions restantes ». Si deux articles manquent et
qu'il ne reste que deux réveils, la probabilité vaut 1 et la publication est
obligatoire. Le compte est donc toujours juste, et les dates changent.

Sortie : la première ligne vaut PUBLIER ou PASSER, suivie de l'explication.
Code de retour 0 s'il faut publier, 1 sinon — pour pouvoir enchaîner.
"""

import datetime
import io
import os
import random
import re
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.join(RACINE, "articles")

JOURS = (4, 11, 19, 26)   # les réveils de la tâche, dans le mois
QUOTA = 2                 # articles attendus par mois

NOM = re.compile(r"^(\d{4})-(\d{2})-(\d{2})-.+\.py$")


def articles_du_mois(annee, mois):
    """Les articles déjà écrits ce mois-ci, brouillons compris.

    Un brouillon compte : il sera publié par le même script, et le compter
    évite d'en écrire un second par-dessus si une publication a échoué.
    """
    trouves = []
    for nom in sorted(os.listdir(DOSSIER)):
        m = NOM.match(nom)
        if m and int(m.group(1)) == annee and int(m.group(2)) == mois:
            trouves.append(nom)
    return trouves


def main():
    aujourdhui = datetime.date.today()
    deja = articles_du_mois(aujourdhui.year, aujourdhui.month)
    restants = QUOTA - len(deja)

    print("Mois en cours : %04d-%02d" % (aujourdhui.year, aujourdhui.month))
    for nom in deja:
        print("   deja ecrit : %s" % nom)

    if restants <= 0:
        print()
        print("PASSER")
        print("Le quota du mois est atteint : %d article(s) sur %d."
              % (len(deja), QUOTA))
        return 1

    # Les réveils encore à venir ce mois-ci, celui d'aujourd'hui compris.
    occasions = len([j for j in JOURS if j >= aujourdhui.day])

    if occasions <= 0:
        # Après le dernier réveil : c'est le filet de fin de mois qui parle.
        print()
        print("PUBLIER")
        print("Plus aucun reveil d'ici la fin du mois et %d article(s) "
              "manquant(s) : publication obligatoire." % restants)
        return 0

    if restants >= occasions:
        print()
        print("PUBLIER")
        print("%d article(s) manquant(s) pour %d occasion(s) restante(s) : "
              "publication obligatoire." % (restants, occasions))
        return 0

    chance = float(restants) / occasions
    tirage = random.random()
    publier = tirage < chance

    print()
    print("PUBLIER" if publier else "PASSER")
    print("%d article(s) manquant(s), %d occasion(s) restante(s) : "
          "une chance sur %.2f (tirage %.3f)."
          % (restants, occasions, 1.0 / chance, tirage))
    if not publier:
        suivants = [j for j in JOURS if j > aujourdhui.day]
        if suivants:
            print("Prochain reveil : le %d." % suivants[0])
        else:
            print("Prochain reveil : le mois prochain.")
    return 0 if publier else 1


if __name__ == "__main__":
    sys.exit(main())
