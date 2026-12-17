# Adresses du corpus — pointeurs stables

Ce fichier existe parce qu'un lien correct n'est pas encore un lien **atteignable par un tiers**. Il rassemble les adresses canoniques, la règle de branche, les trois formes d'URL GitHub et les pièges de nommage connus.

Dernière vérification : **2026-10-21**, commit `ce66be4`, branche `main`.
Contrôle effectué anonymement, sans authentification : 6 fichiers + 3 pages = HTTP 200, 0 lien mort.

Complément du **2026-12-09** : § 4 (nœuds publics, codes mesurés) et § 5 (ramifications
conceptuelles). Deux liens du corpus ne répondent pas 200 — c'est écrit, pas contourné.

---

## Règle de branche

Le dépôt porte **quatre branches** :

| Branche | Rôle |
|---|---|
| `main` | ligne courante, **seule à citer** |
| `master` | ligne ancienne, figée |
| `evolution/tetravalent-core` | travaux en cours |
| `our-files` | dépôt de fichiers |

Un lien qui n'indique pas `main` (ou un hash de commit) peut aboutir ailleurs ou à une version périmée. C'est la première cause de « je ne trouve rien » chez un lecteur.

**Forme recommandée pour un message public** : citer le hash, pas la branche.

```
https://github.com/gaillard111/mttv-flp-core/tree/ce66be4
```

---

## Les trois formes d'URL, et quand les utiliser

| Forme | Exemple | Poids servi | Usage |
|---|---|---|---|
| `tree/` (dossier) | `.../tree/main/expansion_v2026.5` | 216 Ko de HTML | navigation humaine |
| `blob/` (fichier) | `.../blob/main/EXPANSION.md` | 271 Ko de HTML pour 6 Ko de contenu | navigation humaine |
| `raw.` (brut) | `.../main/EXPANSION.md` | 6 Ko de texte pur | **lecture par une IA ou un outil** |

Le ratio est de l'ordre de **39:1** : une page GitHub sert 271 Ko de HTML pour rendre 7 Ko de markdown. Un outil qui plafonne la taille de récupération, qui extrait le texte sans exécuter JavaScript, ou qui refuse le HTML, échoue — alors que le fichier est parfaitement accessible.

**Pour une IA, donnez toujours l'URL `raw.githubusercontent.com`.** Elle répond 200 avec un `User-Agent` de robot (testé avec `GPTBot`), sans cookie ni JavaScript.

---

## 1. Expansion V2026.5 — quatre livrables

Dossier : `expansion_v2026.5/`

| Livrable | URL brute |
|---|---|
| Axe 1 — code exécutable | `https://raw.githubusercontent.com/gaillard111/mttv-flp-core/main/expansion_v2026.5/axe1_bgate_v2026_5.py` |
| Axe 2 — cinq graines | `https://raw.githubusercontent.com/gaillard111/mttv-flp-core/main/expansion_v2026.5/axe2_graines_v2026.5.md` |
| Axe 3 — system instructions | `https://raw.githubusercontent.com/gaillard111/mttv-flp-core/main/expansion_v2026.5/axe3_system_instructions_miroir_transduction.md` |
| Axe 4 — moirage transculturel | `https://raw.githubusercontent.com/gaillard111/mttv-flp-core/main/expansion_v2026.5/axe4_moirage_transculturel.md` |

Version figée (dossier) :
`https://github.com/gaillard111/mttv-flp-core/tree/ce66be4/expansion_v2026.5`

---

## 2. Feuillet d'arbitrages

| Forme | URL |
|---|---|
| lisible | `https://github.com/gaillard111/mttv-flp-core/blob/main/docs/arbitrages_expansion_v2026.5.md` |
| brute | `https://raw.githubusercontent.com/gaillard111/mttv-flp-core/main/docs/arbitrages_expansion_v2026.5.md` |
| figée | `https://github.com/gaillard111/mttv-flp-core/blob/ce66be4/docs/arbitrages_expansion_v2026.5.md` |

⚠️ **Deux fichiers voisins, à ne pas confondre** :

- `docs/arbitrages_expansion_v2026.5.md` — les trois points de la version 2026.5 (veto, κ, igic). Clos.
- `docs/arbitrages_rmp.md` — fichier **antérieur**, distinct, **toujours ouvert**.

---

## 2 bis. Protocole d'épreuve de la B-Gate

Outil isolé, distinct des deux B-Gate du corpus (voir § 7 de la page).

| Forme | URL |
|---|---|
| protocole (lisible) | `https://github.com/gaillard111/mttv-flp-core/blob/main/docs/protocole_epreuve_bgate.md` |
| protocole (brut) | `https://raw.githubusercontent.com/gaillard111/mttv-flp-core/main/docs/protocole_epreuve_bgate.md` |
| script (brut — celui à donner à une IA) | `https://raw.githubusercontent.com/gaillard111/mttv-flp-core/main/experiments/b_gate_mttv_flp_epreuve.py` |
| balayage (brut) | `https://raw.githubusercontent.com/gaillard111/mttv-flp-core/main/experiments/b_gate_balayage_parametres.py` |

---

## 3. Point d'entrée unique

```
https://github.com/gaillard111/mttv-flp-core/blob/main/EXPANSION.md
```

Index stable, sans numéro de version : carte du dépôt, tableau des expansions, notions concernées, section « Deux B-Gate distinctes », et section « vérifier plutôt que croire ».

Si un seul lien doit circuler, c'est celui-là.

---

## 4. Nœuds publics — contrôle du 2026-12-09, inventaire HF reconstitué le 2026-12-17

Codes relevés par `curl`, anonyme, `User-Agent` de robot, redirections suivies. Inventaire Hugging
Face reconstitué par l'API (`datasets?author=girard444`, `spaces?author=girard444`,
`models?author=girard444`) le **2026-12-17** : **12 datasets, 1 Space, 0 modèle**.

| Nœud | Adresse | Code | Remarque |
|---|---|---|---|
| GitHub — noyau | `https://github.com/gaillard111/mttv-flp-core` | 200 | branche `main` |
| GitHub — agent Ouroboros | `https://github.com/gaillard111/ouroboros-mttv` | 200 | |
| GitHub — corpus énergie | `https://github.com/gaillard111/energy-flow-optimization` | 200 | |
| GitHub — snippets | `https://github.com/gaillard111/mttv-snippets` | 200 | |
| GitHub — bac à sable | `https://github.com/gaillard111/mttv-test-sandbox` | 200 | |
| Hugging Face — compte | `https://huggingface.co/girard444` | 200 | nom de compte ≠ GitHub : deux hébergements d'un même projet |
| HF — Space handshake | `https://huggingface.co/spaces/girard444/mttv-mycelial-handshake` | 200 | démonstrateur statique ; **seul Space** du compte |
| HF — modèles du compte | `https://huggingface.co/api/models?author=girard444` | 200 | **0 modèle** le 2026-12-17 |
| HF — dataset graine neutre v10 | `https://huggingface.co/datasets/girard444/mttv-graine-neutral-v10` | 200 | licence `mit` |
| HF — dataset runs du quorum | `https://huggingface.co/datasets/girard444/mttv-mpvr-quorum-runs` | 200 | licence `cc-by-nc-sa-4.0` |
| HF — dataset mpvr-glocal | `https://huggingface.co/datasets/girard444/mttv-flp-mpvr-glocal` | 200 | licence `cc0-1.0` |
| HF — dataset énergie | `https://huggingface.co/datasets/girard444/mttv-energy-flow-optimization` | 200 | licence `cc-by-sa-4.0` |
| HF — dataset snippets | `https://huggingface.co/datasets/girard444/mttv-snippets` | 200 | **sans licence** dans la carte |
| HF — dataset membrane v1 | `https://huggingface.co/datasets/girard444/mttv-flp-membrane-v1` | 200 | licence `cc-by-4.0` |
| HF — dataset flp-eval | `https://huggingface.co/datasets/girard444/mttv-flp-eval` | 200 | licence `cc-by-4.0` ; config `t4_v1` (dev/test) |
| HF — dataset flp-alignment | `https://huggingface.co/datasets/girard444/mttv-flp-alignment` | 200 | **sans licence** dans la carte |
| HF — dataset post-riemann | `https://huggingface.co/datasets/girard444/mttv-post-riemann` | 200 | licence `cc-by-nc-sa-4.0` ; 3 fichiers (PDF + README) — **aucune ligne de données** |
| HF — dataset test-sandbox | `https://huggingface.co/datasets/girard444/mttv-test-sandbox` | 200 | |
| HF — dataset MPVR-v1 | `https://huggingface.co/datasets/girard444/MPVR-v1` | 200 | licence `mit` |
| HF — dataset SOPH-IA-Teaser | `https://huggingface.co/datasets/girard444/SOPH-IA-Teaser` | 200 | licence `mit` |
| HF — « modèle graines v13 » | `https://huggingface.co/girard444/mttv-graine-neutral-v13` | **401** | **non public / indisponible** (modèle privé, supprimé ou jamais publié) ; l'API `models?author=girard444` ne renvoie aucun modèle sous ce compte au 2026-12-09. Cité par `SYNTHESE_MTTV_FLP.md` § 1, marqué là-bas comme non téléchargeable |
| Zenodo — concept | `https://doi.org/10.5281/zenodo.20830060` | 200 | résout vers la **1.2.1** (`23869556`, 2026-11-01) |
| Zenodo — version 1.2.1 | `https://doi.org/10.5281/zenodo.23869556` | 200 | noyau exécutable, invariants consolidés |
| Zenodo — version 1.1.0 | `https://doi.org/10.5281/zenodo.23671596` | 200 | état cité par `README.md` et `CITATION.cff` |
| Zenodo — SOPH-IA v2.0 | `https://doi.org/10.5281/zenodo.21414425` | 200 | teaser `soph-ia/` |
| Zenodo — premier dépôt | `https://doi.org/10.5281/zenodo.17940301` | 200 | 2025-12-15 |
| Medium — article de synthèse | `https://medium.com/@girard444` | **403** | anti-robot : non vérifiable sans navigateur ; un 403 ne dit **pas** que l'article a disparu |
| Site — accueil | `https://filsdelapensee.ch` | 200 | |
| Site — pages clés | `/carte`, `/expert`, `/sas/proto`, `/login` | 200 | mesurées une par une |

Deux non-200, deux causes différentes : le 401 de Hugging Face est un **fait de contenu**
(l'objet nommé n'est pas public), le 403 de Medium est un **filtre de client** (l'objet peut
exister). Les confondre ferait déclarer morte une page vivante — ou l'inverse.

Les licences du compte Hugging Face sont **hétérogènes** — `mit`, `cc-by-4.0`, `cc-by-sa-4.0`,
`cc0-1.0`, `cc-by-nc-sa-4.0`, ou **absentes** (deux datasets sans licence déclarée) : la colonne
Remarque fait foi, et une licence lue sur un dépôt ne s'étend pas aux autres.

---

## 5. Ramifications conceptuelles

Deux niveaux, tenus séparés. Le vocabulaire ci-dessous est **additif** : aucun fichier du dépôt
ne l'implémente aujourd'hui, et il ne doit pas être lu comme une couche existante.

| Terme | Niveau | Définition courte | État |
|---|---|---|---|
| **Sophopore** | local — organe de seuil | Seuil dual de type mTORC1/mTORC2 : décide localement de poursuivre ou de suspendre, porte la friction éthique, régénère Ψ, et ne perçoit que son environnement immédiat. Pas de vue d'ensemble, donc pas de souveraineté. | défini ici, sans code |
| **Sporophore / Carpophore** | émergent — **reporté** | Fructification et dissémination : ce qui apparaît quand des sophopores locaux tiennent ensemble. Reporté « très en aval » : aucune spécification, aucun seuil, aucun code. Citer ce niveau comme existant serait un abus. | reporté |

Un sophopore qui décide d'un ensemble qu'il ne perçoit pas a changé de niveau sans que rien ne
l'ait mesuré : c'est exactement le glissement que ce tableau interdit.

- Index machine-lisible, concepts et graines : [`ramifications.yml`](ramifications.yml)
- Index crawlable, une phrase de contexte par entrée : [`llms.txt`](llms.txt)

---

## Quatre pièges de nommage

1. `axe2_graines_v2026.5.md` utilise un **point**, les trois autres fichiers un **souligné** (`v2026_5`). Une frappe approximative casse un seul des quatre liens, silencieusement.
2. Le dossier s'appelle `expansion_v2026.5` : aucun fichier ne porte ce nom. Un lien vers `.../blob/main/expansion_v2026.5` renvoie 404.
3. Il n'existe **aucune** version `V2026.4` dans le dépôt. Citer cette étiquette renvoie à rien.
4. Deux « B-gate » coexistent : celle de décodage/logits (`experiments/`) et celle de décision/gouvernance (`expansion_v2026.5/`). Voir la section correspondante d'`EXPANSION.md`.

---

## Protocole de vérification pour un tiers — humain ou IA

Si un lecteur, humain ou machine, déclare « l'accès échoue », ne pas discuter : demander trois choses.

1. **L'URL exacte essayée.** Une confusion `tree`/`blob`/`raw`, ou un nom de dossier pris pour un nom de branche, suffit à produire un échec.
2. **Le code HTTP obtenu.** 404 = l'adresse est fausse. 403/429 = quota ou filtrage côté client. 200 = le fichier est servi, l'échec est en aval (taille, JavaScript, extraction).
3. **La première ligne du contenu.** Si elle est citée, l'accès a fonctionné ; sinon, l'échec est réel et localisable.

Une IA qui ne peut pas joindre le réseau ne peut produire aucun code HTTP : c'est le seul discriminant fiable entre « je n'ai pas accès » et « je n'ai pas essayé ».

---

## Commande de contrôle

```bash
curl -s -o /dev/null -w "%{http_code} %{size_download}\n" \
  https://raw.githubusercontent.com/gaillard111/mttv-flp-core/main/EXPANSION.md
```

Attendu : `200` suivi d'une taille non nulle. Toute autre sortie signale un problème d'adresse ou de réseau, jamais un problème de contenu.
