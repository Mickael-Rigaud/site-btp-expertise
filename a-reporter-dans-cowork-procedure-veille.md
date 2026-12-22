# À reporter dans le projet Cowork « BTP expertise »

Fichier visé : `06-vivier-experts-amo/procedure-veille-du-lundi.md`, section de la
rotation des zones. Cette session n'a aucun accès aux fichiers d'un projet Cowork
(`project_read` n'existe pas ici, et `SendToProject` ne sait que poster un
message) : le texte ci-dessous est donc à coller là-bas, tel quel.

**Pourquoi.** Le cabinet a réduit sa zone d'intervention en Île-de-France à
QUATRE départements le 11/12/2026 (site btpexpertise.fr, commit 377c534 :
« pas les huit départements annoncés »). Le CRM est resté sur huit jusqu'au
22/12/2026, où `DEPS`, `DEPS_IDF` et `REGIONS.IDF` ont été resserrés d'un coup
(CRM Groupe, commit bc54a55, en production et vérifié sur le fichier servi). La
procédure du lundi, elle, décrit encore l'ancienne rotation : tant qu'elle n'est
pas reprise, elle enverra démarcher dans le 77, le 78, le 91 et le 94.

**Ce texte est extrait du fichier d'instructions de la veille, sans être
retouché** : deux documents qui disent la même chose avec des mots différents
finissent par ne plus la dire pareil.

---

## Rotation des zones

Zone d'attaque de la semaine : cycle de 8 positions, alternant Sud et Nord, calculé sur le numéro de semaine ISO du lot → position = ((numéro de semaine − 1) mod 8) + 1 :

- 1 — Sud : Nice et Antibes/Cannes/Mougins (06)
- 2 — Nord : Paris intra-muros (75)
- 3 — Sud : Sophia Antipolis/Valbonne/Biot/Cagnes/Villeneuve-Loubet (06)
- 4 — Nord : Oise, priorité sud du département (Creil, Chantilly, Senlis, Compiègne, Beauvais — 60)
- 5 — Sud : Grasse/Menton/Monaco (06 — un profil qui exerce à Monaco s'enregistre avec `dep` = 06 et « Monaco » dans `ville`)
- 6 — Nord : Hauts-de-Seine (92)
- 7 — Sud : Est-Var (Fréjus, Saint-Raphaël, Draguignan — 83)
- 8 — Nord : Seine-Saint-Denis et Val-d'Oise (93, 95)

Le 77, le 78, le 91 et le 94 NE SONT PAS des zones d'attaque et ne doivent pas être démarchés : le cabinet a réduit sa zone d'intervention à ces quatre départements le 11/12/2026, et le CRM a suivi le 22/12. Ne « complète » pas la couronne de ton propre chef — un profil saisi dans l'un des quatre retirés tombe dans « Ailleurs » et sa proximité vaut 1, comme Lyon.

Garde Nice/Antibes en fond permanent les semaines Sud, et Paris en fond les semaines Nord. Priorité aux familles encore peu représentées (inspecteurs, MOEX, OPC, conducteurs de travaux reconvertis, responsables SAV promoteur, dirigeants d'entreprises de rénovation tous corps d'état, économistes), en tenant le compte famille × secteur : une famille bien couverte au Sud reste à constituer au Nord.

---

## À vérifier aussi dans la procédure, pendant que tu y es

- **La liste des départements**, si elle y figure : `06|83|60|75|92|93|95|autre`.
  Le 77, le 78, le 91 et le 94 n'en sont plus.
- **Le contrôle de version du module de scoring** : `vivier-btp.js` doit être
  celui du 22/12/2026 ou postérieur — `DEPS` contient `['60', '60 · Oise']` et
  EXACTEMENT quatre franciliens, et `proximite()` rend 4 pour l'Oise et ces
  quatre, 1 pour le 77, le 78, le 91 et le 94.
- **Les compagnies d'experts** : cour d'appel de Paris pour le 75 et le 93,
  Versailles pour le 92 et le 95, Amiens pour le 60.
- **L'historique des veilles** : rien à y changer, les lots passés restent vrais.
