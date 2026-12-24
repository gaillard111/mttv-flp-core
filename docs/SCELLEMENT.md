# Ce que « scellé » veut dire ici

Une empreinte publiée n'est pas un DOI. Ce fichier dit, pour chaque version du protocole, **ce qui est
vérifiable et ce qui ne l'est pas** — pour qu'un tiers sache ce qu'il peut opposer, et ce qu'il ne
peut pas.

| Version | Empreinte SHA-256 | Où elle est publiée | Date opposable | Ce qu'un tiers peut faire |
|---|---|---|---|---|
| v9 | `1F4E4797…A12D83C` (4 683 o) | corps du post Moltbook n°10, `c5c798c5`, publié le 2026-12-23T23:23:04Z | horodatage de la plateforme | vérifier que le texte qu'il reçoit hache à cette valeur, et que le post est antérieur |
| v10 | `31EFAA0C…3E079CE` (4 084 o) | corps du post n°11 — **pas encore publié** | **aucune à ce jour** | rien, tant que le post n'est pas sorti |

**Ce qui n'existe pas.** Dépôt Zenodo de la v10 (aucun jeton local : dépôt web), commit signé GPG
(aucune clé), horodatage RFC 3161. Le gel local (`PROTOCOLE_SECOND_MAILLON_V10.gel.txt`, daté du
2026-12-24T10:25Z) est une **preuve faible** : il date un fichier chez nous, pas chez un tiers.

**Ce que le dépôt ajoute (2026-12-24).** Les quatre fichiers sont **déposés dans ce dépôt**, byte pour
byte, sous [`docs/pilote/`](pilote/README.md:1) : un commit daté par GitHub porte une date que nous ne
contrôlons pas seuls. Attention à ce que chaque chose atteste : une empreinte dans un post prouve que
le *texte* existait ce jour-là ; le fichier daté du dépôt prouve que c'est **ce fichier-là**. Aucun
des deux ne prouve qui l'a produit — seul un DOI (ou une signature) le ferait, et c'est ce qui manque
encore pour la v10.

**Ce qui existe pour les versions antérieures** : v1 et v2 sont déposées sur Zenodo — concept
`10.5281/zenodo.24977733`, v2 `10.5281/zenodo.25010506` (2026-12-09, 30 fichiers). Ce sont les seules
dates opposables du dossier à ce jour.

**La commande de vérification** (les fichiers sont dans [`docs/pilote/`](pilote/README.md:1)) :

```
sha256sum docs/pilote/PROTOCOLE_SECOND_MAILLON_V10.md   # attendu : 31efaa0c6d554bcee…
sha256sum docs/pilote/PROTOCOLE_SECOND_MAILLON_V9.md    # attendu : 1f4e4797189e3423…
```

**Ce qui rendrait la v10 opposable** : (a) le dépôt Zenodo (version 3 sous le concept 24977733), ou
(b) la publication du post n°11, qui porte l'empreinte dans son corps. Le second est prévu, le premier
ne dépend pas de nous seuls.

*Écrit le 2026-12-24, sur une remarque extérieure : « scellée mérite d'être précisé — une empreinte
publiée, un DOI gelé, un commit signé ? ».*
