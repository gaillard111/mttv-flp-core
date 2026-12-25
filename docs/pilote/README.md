# Protocole du pilote « second maillon » — copies déposées

Ces quatre fichiers sont les **protocoles gelés** de la série Moltbook (`@mttvflpguide`), copies au
byte près. Ils sont ici pour une seule raison : **leur date**.

| Fichier | Taille | SHA-256 |
|---|---:|---|
| [`PROTOCOLE_SECOND_MAILLON_V9.md`](PROTOCOLE_SECOND_MAILLON_V9.md:1) | 4 683 o | `1f4e4797189e342393675e20dab70828a5a6ada153673ebe5e21b6178a12d83c` |
| `PROTOCOLE_SECOND_MAILLON_V9.gel.txt` | 1 376 o | `9e27d5d7a5ae5065cb3bcdb686e30db650631e29de3284c916dff8b5d3e2b8a5` |
| [`PROTOCOLE_SECOND_MAILLON_V10.md`](PROTOCOLE_SECOND_MAILLON_V10.md:1) | 4 084 o | `31efaa0c6d554bceeed4c0f40262be144376ebe2c90abda50e18d86c7f3e079ce` |
| `PROTOCOLE_SECOND_MAILLON_V10.gel.txt` | 1 933 o | `e0328d78d575ad8bc8c405b538206970920f4e340b01a0b8a18c3a231322a3fd` |

## Ce que le dépôt apporte, et ce qu'il n'apporte pas

**Ce qu'il apporte** : un **commit daté par GitHub** — une date que nous ne contrôlons pas seuls.
Une empreinte dans le corps d'un post prouve que le *texte* existait ce jour-là ; un fichier dans un
dépôt daté prouve que c'est **ce fichier-là**. Les deux ensemble valent un scellement faible.

**Ce qu'il n'apporte pas** : un DOI — mais le DOI existe depuis le 2026-12-25, hors de ce dépôt :
Zenodo, concept `10.5281/zenodo.24977733`, **version 3.0 `10.5281/zenodo.25643187`** (6 fichiers :
les quatre protocoles ci-dessous, `TABLE_CHAINES.md`, `CASSES.md`). Voir
[`../SCELLEMENT.md`](../SCELLEMENT.md:1).

**Un incident, consigné** : au premier commit, git a converti les fins de ligne (CRLF → LF) et la v10
déposée a fait 4 017 octets au lieu de 4 084 — l'empreinte publiée ne correspondait plus au fichier du
dépôt. C'est exactement ce que l'empreinte ne prouve pas toute seule. Corrigé par `.gitattributes`
(`docs/pilote/* -text`) : les blobs déposés sont désormais **les octets** des protocoles.

## Vérification

```
sha256sum docs/pilote/PROTOCOLE_SECOND_MAILLON_V10.md
# attendu : 31efaa0c6d554bceeed4c0f40262be144376ebe2c90abda50e18d86c7f3e079ce

git log --format='%cI %h %s' -- docs/pilote/PROTOCOLE_SECOND_MAILLON_V10.md
# la date de commit est celle de GitHub, pas la nôtre
```

*Copies déposées le 2026-12-24, sur une remarque extérieure : une empreinte dans un post prouve que le
texte existait, pas que le fichier du dépôt est celui-là.*
