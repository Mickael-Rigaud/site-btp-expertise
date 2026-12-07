# Les articles de conseils

Un fichier = un article. Le nom du fichier commence par la date, donc le dossier
est toujours rangé du plus ancien au plus récent.

Le site les affiche sur **btpexpertise.fr/conseils/**, du plus récent au plus
ancien — l'ordre vient de la date écrite dans le fichier, pas de son nom.

---

## Le rythme mensuel

Le **1er de chaque mois vers 9h**, une tâche programmée écrit l'article,
l'illustre et **le met en ligne elle-même**. Le déroulé :

1. Elle cherche un sujet d'actualité dans le 06 et le 83.
2. Elle télécharge une photo libre de droit sur Unsplash (`illustrer.py`).
3. Elle écrit l'article ici, en brouillon, puis **se relit**.
4. Elle lance `python publier_article.py`, qui retire le brouillon, régénère
   le site, le contrôle, enregistre dans git et met en ligne.
5. Elle vous laisse un compte rendu avec l'adresse de l'article.

**Il n'y a plus de validation humaine avant publication.** C'est un choix
assumé : les mentions légales du site le déclarent, et chaque article porte
en pied de page la mention qu'il est rédigé avec l'assistance d'une IA.

Le **5 du mois**, une seconde tâche vérifie que l'article est bien en ligne,
et le publie si la première s'est interrompue — typiquement parce que
l'application était fermée le 1er.

Vous gardez évidemment la main : un article publié se retire en remettant
`"brouillon": True,` puis en republiant (voir plus bas).

---

## Le filet de sécurité : `brouillon`

Tant que cette ligne est présente en haut du fichier :

```python
"brouillon": True,
```

l'article **n'existe pas sur le site** : pas de page, pas de vignette dans la
liste des conseils, pas de mention dans le plan du site. Il reste sur votre
ordinateur, même si vous publiez d'autres modifications entre-temps.

C'est ce qui permet de publier une correction de tarif un 3 du mois sans
emmener au passage un article encore en cours d'écriture.

Pour mettre l'article en ligne, **supprimez cette ligne** — c'est ce que fait
`publier_article.py`. Pour l'en retirer, remettez-la et republiez.

---

## Écrire ou corriger un article

Ouvrez le fichier avec le **Bloc-notes** (clic droit → Ouvrir avec), modifiez le
texte entre les guillemets, enregistrez avec **Ctrl+S** — jamais « Enregistrer
sous », qui ajouterait `.txt` et rendrait le fichier invisible pour le site.

Pour en créer un de zéro : copiez `_modele.py`, renommez la copie
`AAAA-MM-JJ-titre-avec-des-tirets.py`, et remplissez. Le modèle liste tous les
champs et tous les types de blocs disponibles.

`_modele.py` commence par un souligné : il est ignoré par le site, il ne sera
jamais publié.

---

## Le champ « zone »

Chaque article indique la zone dont il parle : `"cote-azur"`, `"ile-de-france"`
ou `"oise"`. Le site ne s'en sert pas — rien ne change sur la page. Il sert à la
tâche qui écrit les articles : elle le lit pour ne pas traiter deux fois de
suite la même région. Si vous écrivez un article à la main, remplissez-le quand
même, sinon la rotation se dérègle.

---

## Changer l'image

Le champ `"image"` nomme un fichier de `site/assets/img/`. Pour en changer,
déposez la nouvelle image dans ce dossier et écrivez son nom ici. Format `.webp`
de préférence, 1600 pixels de large environ.

---

## Si quelque chose casse

Une virgule oubliée suffit à rendre un fichier illisible. Dans ce cas
`python build.py` s'arrête et **nomme le fichier fautif** — il ne publie pas un
site amputé en silence. Rouvrez le fichier cité, la faute est à la ligne
indiquée.

En dernier recours, remettez `"brouillon": True,` : l'article sort du site et
vous laisse le temps de le reprendre.
