# Ce que « scellé » veut dire ici

Une empreinte publiée n'est pas un DOI. Ce fichier dit, pour chaque version du protocole, **ce qui est
vérifiable et ce qui ne l'est pas** — pour qu'un tiers sache ce qu'il peut opposer, et ce qu'il ne
peut pas.

| Version | Empreinte SHA-256 | Où elle est publiée | Date opposable | Ce qu'un tiers peut faire |
|---|---|---|---|---|
| v9 | `1F4E4797…A12D83C` (4 683 o) | corps du post Moltbook n°10, `c5c798c5`, publié le 2026-12-23T23:23:04Z | horodatage de la plateforme | vérifier que le texte qu'il reçoit hache à cette valeur, et que le post est antérieur |
| v10 | `31EFAA0C…3E079CE` (4 084 o) | corps du post n°11 (`525cf41c`, publié le 2026-12-25T23:23:13Z) **et** dépôt Zenodo, version 3.0 — `10.5281/zenodo.25643187` | **oui** : DOI publié le 2026-12-25, post horodaté le même jour | télécharger le fichier du record, le hacher, comparer à l'empreinte inscrite dans le post |

**Ce qui n'existe pas** : commit signé GPG (aucune clé), horodatage RFC 3161. Le gel local
(`PROTOCOLE_SECOND_MAILLON_V10.gel.txt`, daté du 2026-12-24T10:25Z) reste une **preuve faible** : il
date un fichier chez nous, pas chez un tiers.

**Ce que le dépôt ajoute (2026-12-24).** Les quatre fichiers sont **déposés dans ce dépôt**, byte pour
byte, sous [`docs/pilote/`](pilote/README.md:1) : un commit daté par GitHub porte une date que nous ne
contrôlons pas seuls. Attention à ce que chaque chose atteste : une empreinte dans un post prouve que
le *texte* existait ce jour-là ; le fichier daté du dépôt prouve que c'est **ce fichier-là**. Aucun
des deux ne prouve qui l'a produit — seul un DOI (ou une signature) le fait, et le DOI est arrivé le
2026-12-25 (v3 : `10.5281/zenodo.25643187`).

**Les dépôts Zenodo du dossier**, concept `10.5281/zenodo.24977733` : v1 `10.5281/zenodo.24977734` ;
v2 `10.5281/zenodo.25010506` (2026-12-09, 30 fichiers, protocoles v2 à v8) ; **v3
`10.5281/zenodo.25643187` (2026-12-25, 6 fichiers : protocoles v9 et v10 avec leurs gels,
`TABLE_CHAINES.md`, `CASSES.md`)**. Chaque version porte son propre jeu de fichiers : les 30 fichiers
de la v2 restent attachés au record v2, sous le même concept.

**Ne pas confondre deux séries distinctes.** Le **noyau** MTTV-FLP Core a son propre DOI de concept,
`10.5281/zenodo.20830060` ; sa version courante est la **1.2.1** (`10.5281/zenodo.23869556`,
2026-11-01, un fichier) — mesure par l'API le 2026-12-26 : le concept `20830060` résout toujours sur
`23869556`. Le **pilote « second maillon »** est une série **à part** : concept `24977733`, version
`3.0` = `25643187`. Les deux archives ne se recouvrent pas ; `tools/verifier_depot.py` les déclare
comme rôles distincts. Dépôt public des deux : <https://github.com/gaillard111/mttv-flp-core>
(`mttv-bench` est le nom de notre branche de travail locale, poussée sur la branche `main`).

**La commande de vérification** (les fichiers sont dans [`docs/pilote/`](pilote/README.md:1)) :

```
sha256sum docs/pilote/PROTOCOLE_SECOND_MAILLON_V10.md   # attendu : 31efaa0c6d554bcee…
sha256sum docs/pilote/PROTOCOLE_SECOND_MAILLON_V9.md    # attendu : 1f4e4797189e3423…
```

**Ce qui l'a rendue opposable**, le 2026-12-25 : le post n°11 publie l'empreinte, et le dépôt Zenodo
v3 la date. Contrôle fait par `_verifier_zenodo.js` : record `25643187`, version `3.0`, **6 fichiers**,
md5 distants identiques aux copies locales.

*Écrit le 2026-12-24, sur une remarque extérieure : « scellée mérite d'être précisé — une empreinte
publiée, un DOI gelé, un commit signé ? ».*
