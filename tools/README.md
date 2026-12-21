# `tools/` — outillage du dépôt

↑ [Retour au README du dépôt](../README.md) · [Index général](../EXPANSION.md)

Un seul outil, sans dépendance, en lecture seule : il ne corrige rien, il constate. Un
ménage qui n'est pas outillé se défait en trois semaines.

## [`verifier_depot.py`](verifier_depot.py)

```bash
python tools/verifier_depot.py              # vérifie, code de sortie 0 ou 1
python tools/verifier_depot.py --manifest   # régénère MANIFESTE_FICHIERS.sha256
python tools/verifier_depot.py --liste      # détail de ce qui a été contrôlé
```

Neuf contrôles — six d'origine, trois ajoutés le 2026-12-21 (audit externe du 2026-12-16, point C) :

| # | Contrôle | Ce qu'il attrape |
|---|---|---|
| 1 | Liens internes | fichier cité inexistant. **Le suffixe `:N` est retiré avant vérification** — l'oublier produit des dizaines de faux positifs |
| 2 | Doublons exacts (sha256) | copies non déclarées. Les trois copies de `hf/space/` sont déclarées assumées |
| 3 | Copies de déploiement | divergence entre `src/` (ou `mpvr-glocal/src/`) et `hf/space/` |
| 4 | **Navigation** | document **inatteignable** depuis le README (il existe, il est publié, personne n'y arrive), dossier sans porte d'entrée `README.md`/`INDEX.md`. C'est un lien mort invisible : aucun 404, juste un fichier que personne ne trouve |
| 5 | Affirmations | réapparition d'un décompte de fichiers périmé ou d'un badge de version périmé ; disparition d'un chiffre qui doit rester (seuil `0,6849`, DOI de version) |
| 6 | Manifeste | fichier non inscrit, absent, ou empreinte modifiée |
| 7 | **DOI** *(2026-12-21)* | DOI `10.5281/zenodo.<n>` cité sans rôle déclaré dans la table `DOIS` du vérificateur. C'est ce contrôle qui aurait vu que `23869556` (v1.2.1) n'apparaissait nulle part dans le README |
| 8 | **Lignes `:N`** *(2026-12-21)* | lien `fichier.md:N` dont la ligne cible n'existe pas — un numéro de ligne est un fait, il se vérifie contre la longueur réelle du fichier |
| 9 | **Sigles** *(2026-12-21)* | développement faux d'un sigle — les trois formes retirées le 2026-12-21 sont listées dans la table `SIGLES_INTERDITS` du vérificateur, elles ne sont pas recopiées ici pour ne pas retomber dans le contrôle ; ou sigle dont aucun développement canonique n'apparaît (MTTV, FLP, MPVR, SCS) |

État au 2026-12-21 : **`VERDICT : dépôt cohérent`**, 9 contrôles sur 9 — 146 citations de DOI
vérifiées contre 8 rôles déclarés, 115 liens `:N` vérifiés contre la longueur réelle des fichiers.

## [`inventaire_api.py`](inventaire_api.py) — le pendant en ligne

Le vérificateur est **hors ligne** par construction. L'inventaire, lui, interroge les API —
GitHub, Hugging Face (`girard444`), Zenodo — et compare aux chiffres déclarés dans
[`../ADRESSES.md`](../ADRESSES.md) § 4 (12 datasets, 1 Space, 0 modèle) :

```bash
python tools/inventaire_api.py            # code 0 conforme, 1 écart, 2 API muette
python tools/inventaire_api.py --detail   # liste les datasets
```

**Un seul essai par API, aucune relance automatique** : une API qui ne répond pas est un état
(code 2, « inventaire non vérifiable »), pas une erreur à corriger en boucle.

## Quand le lancer

Avant **chaque** release, et après toute modification d'un lien, d'un chiffre cité ou
d'un fichier de `hf/space/`. Si le manifeste change, c'est un choix : le régénérer et
l'inscrire dans le même commit.

## Où aller ensuite

- **Ce que le manifeste recense** → [`../MANIFESTE_FICHIERS.sha256`](../MANIFESTE_FICHIERS.sha256)
- **L'historique des versions** → [`../CHANGELOG.md`](../CHANGELOG.md)
